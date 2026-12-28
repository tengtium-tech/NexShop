#!/usr/bin/env python3
"""Validate the NexShop shared documentation set.

Uses only the Python standard library. Run from anywhere:

    python -I scripts/validate-docs.py [--write-report]

Exit status is 1 when any structural check fails. Completeness gaps against
the documentation standard are reported separately and do not fail the run.
The identifier register is read from docs/01-project/documentation-standard.md,
so the register and the checks cannot drift apart.
"""
import argparse
import datetime
import os
import re
import sys
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(ROOT, 'docs')
STANDARD = os.path.join(DOCS, '01-project', 'documentation-standard.md')
REPORT = os.path.join(DOCS, '13-delivery', 'validation-report.md')
DASHBOARD = os.path.join(DOCS, '13-delivery', 'readiness-dashboard.md')

# Technology and provider names that must not appear in the shared baseline.
# Comparison and reference documents are exempt because they discuss other
# projects or standards by name.
NEUTRALITY_TERMS = [
    'React', 'C#', '.NET', 'ASP.NET', 'PostgreSQL', 'MongoDB', 'MySQL', 'SQLite',
    'Redis', 'RabbitMQ', 'Kafka', 'Azure', 'AWS', 'Vercel', 'Netlify', 'Render',
    'Supabase', 'Neon', 'Upstash', 'CloudAMQP', 'Stripe', 'EasyPost', 'Shippo',
    'SendGrid', 'Mailgun', 'Docker', 'Kubernetes', 'Terraform',
]
NEUTRALITY_EXEMPT = {
    '06-architecture/cloud-views.md',
    '13-delivery/documentation-audit-and-completion-plan.md',
    '13-delivery/validation-report.md',
    '01-project/documentation-standard.md',
}
# Families that are fixed catalogs: a range from 001 is expected to end at the last entry.
CATALOG_FAMILIES = {'BR', 'BW', 'AS', 'LC', 'CAP'}
PLACEHOLDER =re.compile(r'\b(TODO|TBD|FIXME|XXX|lorem ipsum)\b|\[insert|<placeholder>', re.I)
ISO_DATE = re.compile(r'\b20\d\d-(0[1-9]|1[0-2])-(0[1-9]|[12]\d|3[01])\b')
LONG_DATE = re.compile(
    r'\b(January|February|March|April|May|June|July|August|September|October|'
    r'November|December)\s+\d{1,2},\s+20\d\d\b')
MIN_BYTES = 600


def rel(path):
    return os.path.relpath(path, DOCS).replace(os.sep, '/')


def read(path):
    with open(path, 'rb') as f:
        raw = f.read()
    return raw, raw.decode('utf-8', errors='replace')


def slug(heading):
    h = heading.strip().lower()
    h = re.sub(r'[`*_]', '', h)
    h = re.sub(r'[^\w\s-]', '', h)
    return re.sub(r'\s', '-', h)


class Check:
    def __init__(self, cid, title):
        self.cid, self.title = cid, title
        self.problems = []
        self.detail = ''

    @property
    def result(self):
        return 'FAIL' if self.problems else 'PASS'


class Gap:
    def __init__(self, gid, title):
        self.gid, self.title = gid, title
        self.items = []


def load():
    md, mmd, svg = {}, [], []
    for d, _, fs in os.walk(DOCS):
        for f in sorted(fs):
            p = os.path.normpath(os.path.join(d, f))
            if f.endswith('.md'):
                md[p] = read(p)
            elif f.endswith('.mmd'):
                mmd.append(p)
            elif f.endswith('.svg'):
                svg.append(p)
    return md, mmd, svg


def parse_register(md):
    """Return {prefix: dict(form, regex, kind, primary_paths)} from the standard."""
    text = md[os.path.normpath(STANDARD)][1]
    start = text.index('## Identifier register')
    section = text[start:]
    register = {}
    for line in section.splitlines():
        m = re.match(r'\|\s*`([A-Z-]+)`\s*\|\s*([A-Za-z-]+(?:-[A-Za-z]+)*-nnn(?:-nn)?)\s*\|(.*?)\|(.*)\|\s*$', line)
        if not m:
            continue
        prefix, form = m.group(1), m.group(2)
        links = re.findall(r'\]\(([^)]+)\)', m.group(4))
        paths = []
        for link in links:
            target = link.split('#')[0]
            paths.append(os.path.normpath(os.path.join(os.path.dirname(STANDARD), target)))
        body = form.replace('AAA', r'[A-Z]{2,6}')
        body = re.sub(r'nnn', lambda _: r'\d{3}', body)
        body = re.sub(r'(?<=-)nn$', lambda _: r'\d{2}', body)
        regex = re.compile(r'\b' + body + r'\b')
        kind = 'area' if 'AAA' in form else ('case' if form.endswith('-nn') else 'sequence')
        register[prefix] = dict(form=form, regex=regex, kind=kind, paths=paths)
    return register


def definition_regex(idregex):
    return re.compile(r'^(?:\|\s*|#+\s*|[-*]\s+\*\*|\*\*)(' + idregex.pattern + r')', re.M)


def load_json(path):
    with open(path, encoding='utf-8') as f:
        return __import__('json').load(f)


def resolve_ref(ref, ctx):
    """Resolve a $ref to (schema, ctx). ctx is (document, directory)."""
    doc, directory = ctx
    file_part, _, pointer = ref.partition('#')
    if file_part:
        path = os.path.normpath(os.path.join(directory, file_part))
        if not os.path.exists(path):
            return None, ctx
        doc, directory = load_json(path), os.path.dirname(path)
    node = doc
    for part in [p for p in pointer.split('/') if p]:
        part = part.replace('~1', '/').replace('~0', '~')
        if isinstance(node, dict) and part in node:
            node = node[part]
        else:
            return None, ctx
    return node, (doc, directory)


def collect_refs(node, out):
    if isinstance(node, dict):
        for k, v in node.items():
            if k == '$ref' and isinstance(v, str):
                out.append(v)
            else:
                collect_refs(v, out)
    elif isinstance(node, list):
        for v in node:
            collect_refs(v, out)


DATETIME_RX = re.compile(r'^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(\.\d+)?(Z|[+-]\d{2}:\d{2})$')


def js_validate(inst, schema, ctx, path='$'):
    """Validate against the JSON Schema subset the contracts use. Returns a list of problems."""
    errs = []
    if '$ref' in schema:
        target, ctx2 = resolve_ref(schema['$ref'], ctx)
        if target is None:
            return [f'{path}: unresolved {schema["$ref"]}']
        return js_validate(inst, target, ctx2, path)
    if 'oneOf' in schema:
        ok = [s for s in schema['oneOf'] if not js_validate(inst, s, ctx, path)]
        return [] if len(ok) == 1 else [f'{path}: matches {len(ok)} of the oneOf alternatives']
    t = schema.get('type')
    types = t if isinstance(t, list) else ([t] if t else [])
    pytypes = {'string': str, 'integer': int, 'boolean': bool, 'array': list, 'object': dict, 'null': type(None), 'number': (int, float)}
    if types:
        good = False
        for tt in types:
            if tt == 'integer' and isinstance(inst, bool):
                continue
            if isinstance(inst, pytypes[tt]):
                good = True
        if not good:
            return [f'{path}: expected {"/".join(types)}, got {type(inst).__name__}']
    if 'const' in schema and inst != schema['const']:
        errs.append(f'{path}: expected constant {schema["const"]!r}')
    if 'enum' in schema and inst not in schema['enum']:
        errs.append(f'{path}: {inst!r} is not one of {schema["enum"]}')
    if isinstance(inst, str):
        if 'pattern' in schema and not re.search(schema['pattern'], inst):
            errs.append(f'{path}: {inst!r} does not match {schema["pattern"]}')
        if 'minLength' in schema and len(inst) < schema['minLength']:
            errs.append(f'{path}: shorter than {schema["minLength"]}')
        if 'maxLength' in schema and len(inst) > schema['maxLength']:
            errs.append(f'{path}: longer than {schema["maxLength"]}')
        if schema.get('format') == 'date-time' and not DATETIME_RX.match(inst):
            errs.append(f'{path}: not an RFC 3339 instant')
        if schema.get('format') == 'email' and not re.match(r'^[^@\s]+@[^@\s]+\.[^@\s]+$', inst):
            errs.append(f'{path}: not an email address')
    if isinstance(inst, int) and not isinstance(inst, bool):
        if 'minimum' in schema and inst < schema['minimum']:
            errs.append(f'{path}: below {schema["minimum"]}')
        if 'maximum' in schema and inst > schema['maximum']:
            errs.append(f'{path}: above {schema["maximum"]}')
    if isinstance(inst, list):
        if 'minItems' in schema and len(inst) < schema['minItems']:
            errs.append(f'{path}: fewer than {schema["minItems"]} items')
        if 'maxItems' in schema and len(inst) > schema['maxItems']:
            errs.append(f'{path}: more than {schema["maxItems"]} items')
        if 'items' in schema:
            for i, x in enumerate(inst):
                errs += js_validate(x, schema['items'], ctx, f'{path}[{i}]')
    if isinstance(inst, dict):
        for r in schema.get('required', []):
            if r not in inst:
                errs.append(f'{path}: missing {r}')
        props = schema.get('properties', {})
        for k, v in inst.items():
            if k in props:
                errs += js_validate(v, props[k], ctx, f'{path}.{k}')
            elif schema.get('additionalProperties') is False:
                errs.append(f'{path}: unexpected field {k}')
    return errs


def walk_properties(schema, path, out):
    """Collect (path, property schema) for every property in a schema tree."""
    if not isinstance(schema, dict):
        return
    for k, v in schema.get('properties', {}).items():
        out.append((f'{path}.{k}', v))
        walk_properties(v, f'{path}.{k}', out)
    if isinstance(schema.get('items'), dict):
        walk_properties(schema['items'], path + '[]', out)
    for alt in schema.get('oneOf', []):
        walk_properties(alt, path, out)


def main():
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8')
    ap = argparse.ArgumentParser()
    ap.add_argument('--write-report', action='store_true')
    args = ap.parse_args()

    md, mmd, svg = load()
    docs_md = {p: v for p, v in md.items() if p != os.path.normpath(REPORT)}
    register = parse_register(md)
    checks, gaps = [], []

    def new_check(cid, title):
        c = Check(cid, title)
        checks.append(c)
        return c

    # V01 links and anchors -------------------------------------------------
    c = new_check('V01', 'Every relative Markdown link and heading anchor resolves')
    anchors = {}
    for p, (_, t) in md.items():
        anchors[p] = {slug(m.group(1)) for m in re.finditer(r'^#{1,6}\s+(.*)$', t, re.M)}
    links = 0
    for p, (_, t) in md.items():
        t_nocode = re.sub(r'```.*?```', '', t, flags=re.S)
        for m in re.finditer(r'\[[^\]]*\]\(([^)\s]+)\)', t_nocode):
            link = m.group(1)
            if link.startswith(('http://', 'https://', 'mailto:')):
                continue
            links += 1
            target, _, frag = link.partition('#')
            tp = os.path.normpath(os.path.join(os.path.dirname(p), target)) if target else p
            if not os.path.exists(tp):
                c.problems.append(f'{rel(p)}: missing file {link}')
            elif frag and tp.endswith('.md') and frag not in anchors.get(tp, set()):
                c.problems.append(f'{rel(p)}: missing anchor {link}')
    c.detail = f'{links} relative links checked'

    # V02 register parsed ---------------------------------------------------
    c = new_check('V02', 'The identifier register parses and every canonical location exists')
    if not register:
        c.problems.append('no rows found in the identifier register')
    for prefix, r in register.items():
        for path in r['paths']:
            if not os.path.exists(path):
                c.problems.append(f'{prefix}: canonical location missing: {rel(path)}')
    c.detail = f'{len(register)} identifier families registered'

    # Gather references and definitions per family ---------------------------
    text_files = {p: v[1] for p, v in docs_md.items()}
    refs = defaultdict(set)
    defs = defaultdict(lambda: defaultdict(set))  # prefix -> id -> files
    for prefix, r in register.items():
        dre = definition_regex(r['regex'])
        for p, t in text_files.items():
            for m in r['regex'].finditer(t):
                refs[prefix].add(m.group(0))
            for m in dre.finditer(t):
                defs[prefix][m.group(1)].add(p)

    # V03 every referenced identifier is defined in its canonical location ----
    c = new_check('V03', 'Every referenced identifier is defined in its canonical location')
    total_refs = 0
    for prefix, r in register.items():
        total_refs += len(refs[prefix])
        for ident in sorted(refs[prefix]):
            files = defs[prefix].get(ident, set())
            if not files:
                c.problems.append(f'{ident}: referenced but never defined at a line start')
                continue
            # A README link means the whole directory is canonical for the family.
            ok = any(any((f == path) or
                         (os.path.basename(path) == 'README.md' and f.startswith(os.path.dirname(path) + os.sep))
                         for path in r['paths']) for f in files)
            if r['paths'] and not ok:
                c.problems.append(f'{ident}: defined only outside its canonical location '
                                  f'({", ".join(sorted(rel(f) for f in files))})')
    c.detail = f'{total_refs} distinct identifiers checked'

    # V04 unregistered prefixes ------------------------------------------------
    c = new_check('V04', 'Every identifier prefix in use is registered')
    token = re.compile(r'\b([A-Z]{2,6}(?:-[A-Z]{2,6})?)-\d{3}\b')
    area_prefixes = {p for p, r in register.items() if r['kind'] == 'area'}
    unregistered = defaultdict(set)
    for p, t in text_files.items():
        for m in token.finditer(re.sub(r'`[^`]*`', '', t)):
            pre = m.group(1)
            if pre in register or pre.split('-')[0] in area_prefixes:
                continue
            unregistered[pre].add(rel(p))
    for pre, files in sorted(unregistered.items()):
        c.problems.append(f'{pre}: not registered (used in {", ".join(sorted(files)[:3])})')
    c.detail = 'prefixes found compared with the register'

    # V05 sequences contiguous -------------------------------------------------
    c = new_check('V05', 'Sequential identifiers are contiguous from 001')
    maxima = {}
    for prefix, r in register.items():
        if r['kind'] != 'sequence':
            continue
        nums = sorted({int(i.rsplit('-', 1)[1]) for i in defs[prefix]})
        if not nums:
            continue
        maxima[prefix] = nums[-1]
        missing = [n for n in range(1, nums[-1] + 1) if n not in nums]
        if missing:
            c.problems.append(f'{prefix}: missing {", ".join(f"{prefix}-{n:03d}" for n in missing[:8])}')
        if nums[0] != 1:
            c.problems.append(f'{prefix}: sequence does not start at 001')
    c.detail = f'{len(maxima)} sequences checked'

    # V06 stated ranges agree with the registers --------------------------------
    c = new_check('V06', 'Every stated "X-001 through X-nnn" catalog range ends at the real maximum')
    stated = 0
    for p, t in text_files.items():
        for m in re.finditer(r'\b([A-Z]{2,6}(?:-[A-Z]{2,6})?)-001\s+(?:through|to)\s+\1-(\d{3})\b', t):
            pre, end = m.group(1), int(m.group(2))
            # Only fixed catalogs are checked; a range from 001 in a growing register
            # (for example VERIFY-001 through VERIFY-005) can be a legitimate subset.
            if pre in CATALOG_FAMILIES and pre in maxima:
                stated += 1
                if end != maxima[pre]:
                    c.problems.append(f'{rel(p)}: {pre}-001 through {pre}-{end:03d}, but the last is {pre}-{maxima[pre]:03d}')
    c.detail = f'{stated} stated ranges checked'

    # V07 INT / PERM correspondence ---------------------------------------------
    c = new_check('V07', 'Permission records and role interactions correspond one to one')
    ints = {i.rsplit('-', 1)[1] for i in defs['INT']}
    perms = {i.rsplit('-', 1)[1] for i in defs['PERM']}
    for n in sorted(ints - perms):
        c.problems.append(f'INT-{n} has no PERM-{n}')
    for n in sorted(perms - ints):
        c.problems.append(f'PERM-{n} has no INT-{n}')
    c.detail = f'{len(ints)} interactions, {len(perms)} permissions'

    # V08 domain workflows in the verification matrix -----------------------------
    c = new_check('V08', 'Every domain workflow appears in the workflow verification matrix')
    matrix = os.path.normpath(os.path.join(DOCS, '12-traceability', 'workflow-verification-matrix.md'))
    mtext = text_files.get(matrix, '')
    wf_ids = sorted(refs['WF'])
    for w in wf_ids:
        if w not in mtext:
            c.problems.append(f'{w}: not in the verification matrix')
    c.detail = f'{len(wf_ids)} domain workflows'

    # V09 workflow package -----------------------------------------------------------
    c = new_check('V09', 'Each business workflow has a specification, 16 sections, diagram pair and catalog entry')
    catalog = text_files.get(os.path.normpath(os.path.join(DOCS, '04-workflows', 'workflow-catalog.md')), '')
    bws = sorted(defs['BW'])
    for bw in bws:
        n = bw.split('-')[1]
        spec = os.path.normpath(os.path.join(DOCS, '04-workflows', 'journeys', f'bw-{n}.md'))
        if spec not in text_files:
            c.problems.append(f'{bw}: journey specification missing')
        else:
            heads = [int(m.group(1)) for m in re.finditer(r'^## (\d+)\.', text_files[spec], re.M)]
            if heads != list(range(1, 17)):
                c.problems.append(f'{bw}: sections {heads} do not match the 16-section template')
            cases = set(re.findall(rf'VC-BW-{n}-\d{{2}}', text_files[spec]))
            if len(cases) < 2:
                c.problems.append(f'{bw}: fewer than two planned verification cases')
        for ext in ('mmd', 'svg'):
            if not os.path.exists(os.path.join(DOCS, '04-workflows', 'diagrams', f'bw-{n}.{ext}')):
                c.problems.append(f'{bw}: diagram .{ext} missing')
        if f'## {bw}' not in catalog:
            c.problems.append(f'{bw}: no section in the workflow catalog')
    c.detail = f'{len(bws)} workflows'

    # V10 diagrams -------------------------------------------------------------------
    c = new_check('V10', 'Every diagram source has a non-empty render, a valid type and a registry entry')
    types = ('flowchart', 'graph', 'sequenceDiagram', 'stateDiagram', 'erDiagram', 'classDiagram')
    registry = mtext
    svg_set = {os.path.splitext(p)[0] for p in svg}
    mmd_set = {os.path.splitext(p)[0] for p in mmd}
    for base in sorted(mmd_set - svg_set):
        c.problems.append(f'{rel(base)}.mmd has no .svg')
    for base in sorted(svg_set - mmd_set):
        c.problems.append(f'{rel(base)}.svg has no .mmd')
    for p in svg:
        if os.path.getsize(p) == 0:
            c.problems.append(f'{rel(p)}: empty')
    for p in mmd:
        body = re.sub(r'\A---.*?---\s*', '', read(p)[1], flags=re.S)
        first = next((ln.strip() for ln in body.splitlines()
                      if ln.strip() and not ln.strip().startswith('%%')), '')
        if not first.startswith(types):
            c.problems.append(f'{rel(p)}: no recognised diagram type')
        stem = os.path.splitext(os.path.basename(p))[0].upper()
        if stem.startswith(('BW-', 'LC-')):
            if f'DG-{stem}' not in registry:
                c.problems.append(f'{rel(p)}: DG-{stem} not in the verification matrix')
    c.detail = f'{len(mmd)} sources, {len(svg)} renders'

    # V11 headers -----------------------------------------------------------------------
    c = new_check('V11', 'Every document carries a version, month and year header')
    header = re.compile(r'^Version\s+\d+(\.\d+)*\s*\|\s*(January|February|March|April|May|June|July|'
                        r'August|September|October|November|December)\s+20\d\d', re.M)
    for p, t in text_files.items():
        if not header.search('\n'.join(t.splitlines()[:8])):
            c.problems.append(f'{rel(p)}: no "Version | Month year" header in the first lines')
    c.detail = f'{len(text_files)} documents'

    # V12 dates ----------------------------------------------------------------------------
    c = new_check('V12', 'Dates are month and year only')
    for p, t in text_files.items():
        scrub = re.sub(r'\]\([^)]*\)', ']()', t)
        for rx in (ISO_DATE, LONG_DATE):
            for m in rx.finditer(scrub):
                c.problems.append(f'{rel(p)}: full date "{m.group(0)}"')
    c.detail = 'ISO and long-form dates scanned'

    # V13 placeholders ------------------------------------------------------------------------
    c = new_check('V13', 'No placeholder or unfinished text')
    for p, t in text_files.items():
        for m in PLACEHOLDER.finditer(t):
            c.problems.append(f'{rel(p)}: "{m.group(0)}"')
    c.detail = 'placeholder markers scanned'

    # V14 stubs ----------------------------------------------------------------------------------
    c = new_check('V14', f'No stub document (under {MIN_BYTES} bytes)')
    for p, (raw, _) in md.items():
        if p != os.path.normpath(REPORT) and len(raw) < MIN_BYTES:
            c.problems.append(f'{rel(p)}: {len(raw)} bytes')
    c.detail = f'{len(md)} Markdown files'

    # V15 orphans ----------------------------------------------------------------------------------
    c = new_check('V15', 'Every document is linked from another document')
    inbound = defaultdict(set)
    for p, (_, t) in md.items():
        for m in re.finditer(r'\[[^\]]*\]\(([^)\s#]+)(?:#[^)]*)?\)', t):
            link = m.group(1)
            if link.startswith(('http://', 'https://', 'mailto:')):
                continue
            tp = os.path.normpath(os.path.join(os.path.dirname(p), link))
            if tp != p:
                inbound[tp].add(p)
    root_readme = os.path.join(ROOT, 'README.md')
    if os.path.exists(root_readme):
        for m in re.finditer(r'\]\(([^)\s#]+)', read(root_readme)[1]):
            inbound[os.path.normpath(os.path.join(ROOT, m.group(1)))].add(root_readme)
    for p in sorted(md):
        if not inbound.get(p):
            c.problems.append(f'{rel(p)}: no inbound link')
    c.detail = 'inbound links from documents and the root README'

    # V16 technology neutrality -------------------------------------------------------------------------
    c = new_check('V16', 'No technology or provider names in the shared baseline')
    for p, t in text_files.items():
        if rel(p) in NEUTRALITY_EXEMPT:
            continue
        scrub = re.sub(r'\]\([^)]*\)', ']()', t)
        for term in NEUTRALITY_TERMS:
            pat = r'(?<![\w.])' + re.escape(term) + r'(?![\w])'
            if re.search(pat, scrub):
                c.problems.append(f'{rel(p)}: "{term}"')
    c.detail = f'{len(NEUTRALITY_TERMS)} terms scanned; {len(NEUTRALITY_EXEMPT)} reference documents exempt'

    # V17 encoding ---------------------------------------------------------------------------------------
    c = new_check('V17', 'Text files are UTF-8 without a byte order mark')
    for p, (raw, _) in md.items():
        if raw.startswith(b'\xef\xbb\xbf'):
            c.problems.append(f'{rel(p)}: byte order mark')
        try:
            raw.decode('utf-8')
        except UnicodeDecodeError:
            c.problems.append(f'{rel(p)}: not valid UTF-8')
    c.detail = f'{len(md)} files'

    # V18 dashboard counts ---------------------------------------------------------------------------------
    c = new_check('V18', 'Test-case counts in the readiness dashboard match the domain documents')
    dash = text_files.get(os.path.normpath(DASHBOARD), '')
    tv_counts = defaultdict(int)
    for i in defs['TV']:
        tv_counts[i.rsplit('-', 1)[0]] += 1
    checked = 0
    for m in re.finditer(r'(\d+)\s*\((TV-[A-Z]+)\)', dash):
        checked += 1
        stated_n, fam = int(m.group(1)), m.group(2)
        if tv_counts.get(fam, 0) != stated_n:
            c.problems.append(f'dashboard says {stated_n} {fam}, documents define {tv_counts.get(fam, 0)}')
    c.detail = f'{checked} stated counts'

    # V19 service specifications -----------------------------------------------------------------------------
    c = new_check('V19', 'Service operation and event counts agree with the services index and are contiguous')
    idx = text_files.get(os.path.normpath(os.path.join(DOCS, '06-architecture', 'services', 'README.md')), '')
    per = defaultdict(lambda: defaultdict(set))
    for prefix in ('OP', 'EVT'):
        for ident in defs.get(prefix, {}):
            _, code, num = ident.split('-')
            per[prefix][code].add(int(num))
    total_ops = total_evt = 0
    for m in re.finditer(r'^\|[^|]*\|[^|]*\|[^|]*\| ([A-Z]{3}) \| (\d+) \| (\d+) \|\s*$', idx, re.M):
        code, n_ops, n_evt = m.group(1), int(m.group(2)), int(m.group(3))
        ops, evt = per['OP'].get(code, set()), per['EVT'].get(code, set())
        total_ops += len(ops)
        total_evt += len(evt)
        if len(ops) != n_ops:
            c.problems.append(f'{code}: index says {n_ops} operations, specification defines {len(ops)}')
        if len(evt) != n_evt:
            c.problems.append(f'{code}: index says {n_evt} events, specification defines {len(evt)}')
        for label, nums in (('OP', ops), ('EVT', evt)):
            if nums and sorted(nums) != list(range(1, max(nums) + 1)):
                c.problems.append(f'{code}: {label} numbers are not contiguous from 001')
    unlisted = set(per['OP']) | set(per['EVT'])
    for code in sorted(unlisted):
        if not re.search(rf'\| {code} \|', idx):
            c.problems.append(f'{code}: has operations or events but is not in the services index')
    c.detail = f'{total_ops} operations, {total_evt} events across the services index'

    # V20 journey rule lists agree across header, section 14 and the matrix ---------------------------------------
    c = new_check('V20', 'Each journey lists the same business rules in its header, section 14 and the verification matrix')

    def expand_rules(text):
        out = set()
        for m in re.finditer(r'BR-(\d{3})(?:\s+(?:through|to)\s+BR-(\d{3}))?', text):
            lo = int(m.group(1))
            hi = int(m.group(2)) if m.group(2) else lo
            out |= {f'BR-{n:03d}' for n in range(lo, hi + 1)}
        return out

    for bw in bws:
        n = bw.split('-')[1]
        spec = os.path.normpath(os.path.join(DOCS, '04-workflows', 'journeys', f'bw-{n}.md'))
        st = text_files.get(spec, '')
        hm = re.search(r'^\| Rules \| (.*?) \|\s*$', st, re.M)
        sm = re.search(r'^Rules: (.*?)\. Full definitions', st, re.M)
        mm = re.search(rf'^\| \[BW-{n}\]\([^)]*\) \| ([^|]*?) \|', mtext, re.M)
        sets = {'header': expand_rules(hm.group(1)) if hm else None,
                'section 14': expand_rules(sm.group(1)) if sm else None,
                'matrix': expand_rules(mm.group(1)) if mm else None}
        missing = [k for k, v in sets.items() if v is None]
        if missing:
            c.problems.append(f'BW-{n}: no rule list found in {", ".join(missing)}')
            continue
        if not (sets['header'] == sets['section 14'] == sets['matrix']):
            diffs = []
            for a, b in (('header', 'section 14'), ('header', 'matrix')):
                d = sorted(sets[a] ^ sets[b])
                if d:
                    diffs.append(f'{a} vs {b}: {", ".join(d)}')
            c.problems.append(f'BW-{n}: ' + '; '.join(diffs))
    c.detail = f'{len(bws)} journeys'

    # JSON data files -------------------------------------------------------------------------------------------
    import json
    from decimal import Decimal, ROUND_HALF_UP
    json_paths = []
    for d, _, fs in os.walk(DOCS):
        for f in sorted(fs):
            if f.endswith('.json'):
                json_paths.append(os.path.normpath(os.path.join(d, f)))
    jdata = {}
    c = new_check('V21', 'Every JSON data file parses and is UTF-8 without a byte order mark')
    for p in json_paths:
        raw = open(p, 'rb').read()
        if raw.startswith(b'\xef\xbb\xbf'):
            c.problems.append(f'{rel(p)}: byte order mark')
        try:
            jdata[os.path.basename(p)] = json.loads(raw.decode('utf-8'))
        except Exception as e:  # noqa: BLE001
            c.problems.append(f'{rel(p)}: {e}')
    c.detail = f'{len(json_paths)} JSON files'

    def rhu(x):
        return int(Decimal(x).quantize(Decimal('1'), rounding=ROUND_HALF_UP))

    catalog = jdata.get('catalog.json')
    c = new_check('V22', 'The sample catalog has 24 products, four in each of six categories, with valid variants')
    sku_price, sku_prod, prod_ids = {}, {}, set()
    if not catalog:
        c.problems.append('catalog.json not found')
    else:
        schema = catalog['attribute_schema']
        cats = [x['id'] for x in catalog['categories']]
        by_cat = defaultdict(int)
        n_var = 0
        for p in catalog['products']:
            if p['id'] in prod_ids:
                c.problems.append(f'{p["id"]}: duplicate product id')
            prod_ids.add(p['id'])
            by_cat[p['category']] += 1
            if p['category'] not in schema:
                c.problems.append(f'{p["id"]}: category {p["category"]} has no attribute schema')
                continue
            if not p['variants']:
                c.problems.append(f'{p["id"]}: no variants')
            for v in p['variants']:
                n_var += 1
                if v['sku'] in sku_price:
                    c.problems.append(f'{v["sku"]}: duplicate sku')
                sku_price[v['sku']] = v['price_cents']
                sku_prod[v['sku']] = p['id']
                if not (isinstance(v['price_cents'], int) and v['price_cents'] > 0):
                    c.problems.append(f'{v["sku"]}: price must be positive whole cents')
                if not (isinstance(v['stock'], int) and v['stock'] >= 0):
                    c.problems.append(f'{v["sku"]}: stock must be a whole number of zero or more')
                eff = dict(p['attributes'])
                eff.update(v['attributes'])
                for key, rule in schema[p['category']].items():
                    if key not in eff:
                        c.problems.append(f'{v["sku"]}: missing attribute {key}')
                        continue
                    val = eff[key]
                    if rule == 'bool' and not isinstance(val, bool):
                        c.problems.append(f'{v["sku"]}: {key} must be true or false')
                    elif rule == 'int_min' and not (isinstance(val, int) and not isinstance(val, bool)):
                        c.problems.append(f'{v["sku"]}: {key} must be a whole number')
                    elif isinstance(rule, list) and val not in rule:
                        c.problems.append(f'{v["sku"]}: {key}={val} is not one of {rule}')
                for key in eff:
                    if key not in schema[p['category']]:
                        c.problems.append(f'{v["sku"]}: unknown attribute {key}')
        if len(catalog['products']) != 24:
            c.problems.append(f'{len(catalog["products"])} products, expected 24')
        for cid in cats:
            if by_cat[cid] != 4:
                c.problems.append(f'category {cid} has {by_cat[cid]} products, expected 4')
        stocks = [v['stock'] for p in catalog['products'] for v in p['variants']]
        if not any(s == 0 for s in stocks):
            c.problems.append('no out-of-stock variant for the unavailable-variant scenario')
        if not any(all(v['stock'] == 0 for v in p['variants']) for p in catalog['products']):
            c.problems.append('no product that is entirely out of stock')
        c.detail = f'{len(catalog["products"])} products, {n_var} variants'
        catalog_counts = (len(catalog['products']), n_var)

    sample = jdata.get('sample-cases.json')
    personas = jdata.get('personas.json')
    promos = jdata.get('promotions.json')
    c = new_check('V23', 'Sample orders recompute exactly from the catalog and the money policy, and cases reference real records')
    if not (sample and catalog and personas):
        c.problems.append('sample-cases.json, catalog.json or personas.json missing')
    else:
        pids = {x['id'] for x in personas['personas']}
        pc = {x['code']: x for x in (promos or {}).get('promotions', [])}
        oids = set()
        for o in sample['orders']:
            oids.add(o['id'])
            owner = o['owner']
            if not (owner in pids or owner.startswith('guest:')):
                c.problems.append(f'{o["id"]}: unknown owner {owner}')
            items = 0
            units = []
            for ln in o['lines']:
                if ln['sku'] not in sku_price:
                    c.problems.append(f'{o["id"]}: unknown sku {ln["sku"]}')
                    continue
                if ln['unit_price_cents'] != sku_price[ln['sku']]:
                    c.problems.append(f'{o["id"]}: {ln["sku"]} price differs from the catalog')
                items += ln['unit_price_cents'] * ln['quantity']
                units += [ln['unit_price_cents']] * ln['quantity']
            t = o['totals']
            disc = t['discount_cents']
            if o.get('promotion_code'):
                pr = pc.get(o['promotion_code'])
                if not pr:
                    c.problems.append(f'{o["id"]}: unknown promotion {o["promotion_code"]}')
                elif pr['type'] == 'percentage':
                    want = rhu(Decimal(items) * Decimal(pr['value']) / Decimal(100))
                    if disc != min(want, items):
                        c.problems.append(f'{o["id"]}: discount {disc}, expected {min(want, items)}')
            elif disc != 0:
                c.problems.append(f'{o["id"]}: discount without a promotion code')
            # proportional per-unit allocation, largest remainder, stable unit order
            shares = [Decimal(disc) * Decimal(u) / Decimal(items) if items else Decimal(0) for u in units]
            floors = [int(x) for x in shares]
            for i in sorted(range(len(units)), key=lambda i: (-(shares[i] - floors[i]), i))[:disc - sum(floors)]:
                floors[i] += 1
            nets, i = [], 0
            for ln in o['lines']:
                nets.append(ln['unit_price_cents'] * ln['quantity'] - sum(floors[i:i + ln['quantity']]))
                i += ln['quantity']
            tax = sum(rhu(Decimal(n) * Decimal('0.08')) for n in nets)
            dtax = rhu(Decimal(t['delivery_cents']) * Decimal('0.08'))
            exp = {'items_cents': items, 'net_items_cents': sum(nets), 'item_tax_cents': tax,
                   'delivery_tax_cents': dtax, 'total_cents': sum(nets) + tax + t['delivery_cents'] + dtax}
            for k, v in exp.items():
                if t[k] != v:
                    c.problems.append(f'{o["id"]}: {k} is {t[k]}, expected {v}')
            tl = o.get('timeline_days') or {}
            seq = [tl[k] for k in ('placed', 'packing_started', 'handover', 'delivered') if k in tl]
            if seq != sorted(seq):
                c.problems.append(f'{o["id"]}: timeline days are out of order')
        for cs in sample['cases']:
            if 'order' in cs and cs['order'] not in oids:
                c.problems.append(f'{cs["id"]}: unknown order {cs["order"]}')
            for key in ('sku', 'replacement_sku'):
                if key in cs and cs[key] not in sku_price:
                    c.problems.append(f'{cs["id"]}: unknown sku {cs[key]}')
            if cs.get('prepared_by') and cs['prepared_by'] not in pids:
                c.problems.append(f'{cs["id"]}: unknown persona {cs["prepared_by"]}')
            q = cs.get('quote')
            if q:
                settle = (q['replacement_item_cents'] + q['replacement_tax_cents'] + q['replacement_delivery_cents']
                          + q['replacement_delivery_tax_cents'] - q['credit_item_cents'] - q['credit_tax_cents'])
                if settle != q['settlement_cents']:
                    c.problems.append(f'{cs["id"]}: settlement {q["settlement_cents"]}, expected {settle}')
        roles = [x['role'] for x in personas['personas']]
        if sorted(roles) != ['administrator', 'administrator', 'customer', 'customer', 'operations']:
            c.problems.append('personas must be two customers, one operations and two administrators')
        c.detail = f'{len(sample["orders"])} orders, {len(sample["cases"])} cases, {len(personas["personas"])} personas'
        sample_counts = (len(sample['orders']), len(sample['cases']))

    queries = jdata.get('search-queries.json')
    c = new_check('V24', 'The search evaluation set matches the catalog: expected products, order and judgments recompute')
    if not (queries and catalog):
        c.problems.append('search-queries.json or catalog.json missing')
    else:
        schema = catalog['attribute_schema']

        def search(constraints, category):
            res = {}
            for p in catalog['products']:
                if category and p['category'] != category:
                    continue
                best = None
                for v in p['variants']:
                    eff = dict(p['attributes'])
                    eff.update(v['attributes'])
                    ok = True
                    if 'price_min_cents' in constraints and v['price_cents'] < constraints['price_min_cents']:
                        ok = False
                    if 'price_max_cents' in constraints and v['price_cents'] > constraints['price_max_cents']:
                        ok = False
                    if constraints.get('in_stock') and v['stock'] <= 0:
                        ok = False
                    for k, want in constraints.get('attributes', {}).items():
                        if k not in schema[p['category']]:
                            ok = False
                            break
                        have = eff.get(k)
                        if isinstance(want, dict):
                            if have is None or have < want['min']:
                                ok = False
                        elif have != want:
                            ok = False
                    if ok and (best is None or v['price_cents'] < best):
                        best = v['price_cents']
                if best is not None:
                    res[p['id']] = best
            return res

        seen = set()
        for q in queries['queries']:
            if q['id'] in seen:
                c.problems.append(f'{q["id"]}: duplicate query id')
            seen.add(q['id'])
            e = q['expected']
            if e['clarification']:
                if e['products']:
                    c.problems.append(f'{q["id"]}: a clarification query must list no products')
                continue
            got = search(e['constraints'], e['category'])
            if sorted(got) != sorted(e['products']):
                c.problems.append(f'{q["id"]}: expected {sorted(e["products"])}, catalog gives {sorted(got)}')
            if q['sort'] in ('price_asc', 'price_desc'):
                sign = 1 if q['sort'] == 'price_asc' else -1
                order = [k for k, _ in sorted(got.items(), key=lambda kv: (sign * kv[1], kv[0]))]
                if order != e['order']:
                    c.problems.append(f'{q["id"]}: expected order {e["order"]}, catalog gives {order}')
            if q.get('judgments'):
                for pid, g in q['judgments'].items():
                    if pid not in e['products']:
                        c.problems.append(f'{q["id"]}: judged {pid} is not a hard-filter match')
                    if g not in (0, 1, 2):
                        c.problems.append(f'{q["id"]}: grade {g} is not 0, 1 or 2')
        if len(queries['queries']) < 30:
            c.problems.append(f'{len(queries["queries"])} queries, expected at least 30')
        c.detail = f'{len(queries["queries"])} queries'
        query_count = len(queries['queries'])

    c = new_check('V25', 'Counts stated in the sample-data and search-evaluation documents match the data files')
    sd = text_files.get(os.path.normpath(os.path.join(DOCS, '02-business', 'demonstration-sample-data.md')), '')
    ev = text_files.get(os.path.normpath(os.path.join(DOCS, '10-testing', 'search-evaluation-set.md')), '')
    m = re.search(r'Counts: (\d+) products, (\d+) variants, (\d+) sample orders, (\d+) cases', sd)
    if not m:
        c.problems.append('business/demonstration-sample-data.md has no "Counts:" line')
    elif catalog and sample:
        got = tuple(int(x) for x in m.groups())
        want = catalog_counts + sample_counts
        if got != want:
            c.problems.append(f'sample-data document says {got}, data files give {want}')
    m = re.search(r'Counts: (\d+) queries', ev)
    if not m:
        c.problems.append('testing/search-evaluation-set.md has no "Counts:" line')
    elif queries and int(m.group(1)) != query_count:
        c.problems.append(f'search-evaluation document says {m.group(1)} queries, data file has {query_count}')
    c.detail = 'document counts compared with data'

    # Contracts for the ten services ------------------------------------------------------------------------
    CONTRACTS = {'ACC': 'access', 'DEM': 'demonstration', 'CAT': 'catalog-and-discovery', 'INV': 'inventory', 'BSK': 'basket',
                 'ORD': 'ordering-and-promotions', 'PAY': 'payments', 'FUL': 'fulfillment', 'AFT': 'after-sales', 'NTF': 'notifications'}
    cdir = os.path.join(DOCS, '07-data-and-contracts')
    err_defs = set(defs.get('ERR', {}))
    common_doc = jdata.get('common.json')
    envelope = jdata.get('event-envelope.json')
    openapi = {code: jdata.get(cslug + '.json') for code, cslug in CONTRACTS.items()}

    c = new_check('V26', 'Every OpenAPI document is well formed: references resolve, security is declared and error codes exist')
    for code, doc in openapi.items():
        name = CONTRACTS[code] + '.json'
        if not doc:
            c.problems.append(f'{name}: missing')
            continue
        if doc.get('openapi') != '3.1.0':
            c.problems.append(f'{name}: openapi version must be 3.1.0')
        ctx = (doc, os.path.join(cdir, 'openapi'))
        refs = []
        collect_refs(doc, refs)
        for r in sorted(set(refs)):
            target, _ = resolve_ref(r, ctx)
            if target is None:
                c.problems.append(f'{name}: unresolved reference {r}')
        schemes = set(doc.get('components', {}).get('securitySchemes', {}))
        params = set(doc.get('components', {}).get('parameters', {}))
        seen_ids = set()
        for p, item in doc['paths'].items():
            for method, o in item.items():
                tag = f'{name} {method.upper()} {p}'
                oid = o.get('operationId')
                if not oid or oid in seen_ids:
                    c.problems.append(f'{tag}: missing or duplicate operationId')
                seen_ids.add(oid)
                if not re.match(r'^OP-[A-Z]{3}-\d{3}$', o.get('x-op', '')):
                    c.problems.append(f'{tag}: x-op is missing or malformed')
                for sec in o.get('security', []):
                    for s in sec:
                        if s not in schemes:
                            c.problems.append(f'{tag}: security scheme {s} is not declared')
                if not any(k.startswith('2') for k in o.get('responses', {})):
                    c.problems.append(f'{tag}: no success response')
                for prm in o.get('parameters', []):
                    pref = prm.get('$ref', '')
                    if pref.startswith('#/components/parameters/') and pref.rsplit('/', 1)[1] not in params:
                        c.problems.append(f'{tag}: unknown parameter {pref}')
                for resp in o.get('responses', {}).values():
                    for ec in resp.get('x-error-codes', []):
                        if ec not in err_defs:
                            c.problems.append(f'{tag}: error code {ec} is not in the error catalog')
    c.detail = f'{len([d for d in openapi.values() if d])} OpenAPI documents'

    c = new_check('V27', 'OpenAPI operations match the service specifications exactly; internal operations are listed in the API catalog')
    api_cat = text_files.get(os.path.normpath(os.path.join(cdir, 'api-catalog.md')), '')
    total_api = total_internal = 0
    for code, cslug in CONTRACTS.items():
        spec = text_files.get(os.path.normpath(os.path.join(DOCS, '06-architecture', 'services', cslug + '.md')), '')
        rows = re.findall(rf'^\| (OP-{code}-\d{{3}}) \| (\w+) \| (Command|Query|Internal|Integration) \|', spec, re.M)
        spec_public = {i: n for i, n, k in rows if k != 'Internal'}
        spec_internal = {i: n for i, n, k in rows if k == 'Internal'}
        doc = openapi.get(code)
        have = {}
        if doc:
            for item in doc['paths'].values():
                for o in item.values():
                    have[o.get('x-op')] = o.get('operationId')
        for i in sorted(set(spec_public) - set(have)):
            c.problems.append(f'{i}: in the service specification but not in the OpenAPI document')
        for i in sorted(set(have) - set(spec_public)):
            c.problems.append(f'{i}: in the OpenAPI document but not a public operation of the specification')
        for i in sorted(set(spec_public) & set(have)):
            if spec_public[i] != have[i]:
                c.problems.append(f'{i}: named {spec_public[i]} in the specification and {have[i]} in OpenAPI')
        for i in spec_internal:
            if i not in api_cat:
                c.problems.append(f'{i}: internal operation is not listed in the API catalog')
        total_api += len(have)
        total_internal += len(spec_internal)
    c.detail = f'{total_api} public and {total_internal} internal operations'

    c = new_check('V28', 'The error catalog is contiguous per area, its counts agree and OpenAPI uses the catalog status codes')
    ec_text = text_files.get(os.path.normpath(os.path.join(cdir, 'error-catalog.md')), '')
    cat_status = {m.group(1): int(m.group(3)) for m in re.finditer(r'^\| (ERR-[A-Z]{3}-\d{3}) \| (\w+) \| (\d{3}) \|', ec_text, re.M)}
    by_area = defaultdict(list)
    for e in cat_status:
        by_area[e.split('-')[1]].append(int(e.split('-')[2]))
    for area, nums in by_area.items():
        if sorted(nums) != list(range(1, len(nums) + 1)):
            c.problems.append(f'ERR-{area}: numbers are not contiguous from 001')
    m = re.search(r'Counts: (\d+) errors', ec_text)
    if not m or int(m.group(1)) != len(cat_status):
        c.problems.append(f'error catalog says {m.group(1) if m else "nothing"}, defines {len(cat_status)}')
    for code, doc in openapi.items():
        for p, item in (doc or {}).get('paths', {}).items():
            for method, o in item.items():
                for st, resp in o.get('responses', {}).items():
                    for ec in resp.get('x-error-codes', []):
                        if ec in cat_status and str(cat_status[ec]) != st:
                            c.problems.append(f'{o.get("x-op")}: {ec} is {cat_status[ec]} in the catalog but listed under {st}')
    c.detail = f'{len(cat_status)} errors in {len(by_area)} areas'

    c = new_check('V29', 'Every event of every service has a schema and an example that validates against the envelope and its payload')
    n_events = 0
    for code, cslug in CONTRACTS.items():
        spec = text_files.get(os.path.normpath(os.path.join(DOCS, '06-architecture', 'services', cslug + '.md')), '')
        rows = dict(re.findall(rf'^\| (EVT-{code}-\d{{3}}) \| (\w+) \|', spec, re.M))
        doc = jdata.get('events-' + cslug + '.json')
        if not doc:
            if rows:
                c.problems.append(f'events-{cslug}.json: missing')
            continue
        xev = doc.get('x-events', {})
        for eid in sorted(set(rows) - set(xev)):
            c.problems.append(f'{eid}: in the service specification but has no schema')
        for eid in sorted(set(xev) - set(rows)):
            c.problems.append(f'{eid}: has a schema but is not in the service specification')
        ectx = (doc, os.path.join(cdir, 'schemas'))
        for eid, ev in xev.items():
            n_events += 1
            if rows.get(eid) and rows[eid] != ev['name']:
                c.problems.append(f'{eid}: named {rows[eid]} in the specification and {ev["name"]} in the schema')
            ex = ev['example']
            if envelope:
                for er in js_validate(ex, envelope, (envelope, os.path.join(cdir, 'schemas')), eid):
                    c.problems.append(f'{eid}: {er}')
            payload_schema, pctx = resolve_ref(ev['payload'], ectx)
            if payload_schema is None:
                c.problems.append(f'{eid}: payload reference {ev["payload"]} does not resolve')
            else:
                for er in js_validate(ex['payload'], payload_schema, pctx, eid + '.payload'):
                    c.problems.append(f'{eid}: {er}')
            if ex.get('event_code') != eid or ex.get('source_service') != cslug:
                c.problems.append(f'{eid}: example event_code or source_service is wrong')
    c.detail = f'{n_events} events'

    c = new_check('V30', 'Every property in the contracts has a description and the data dictionary counts match the schemas')
    n_sch = n_fld = 0
    to_check = []
    for code, doc in openapi.items():
        for sname, sch in (doc or {}).get('components', {}).get('schemas', {}).items():
            to_check.append((f'{CONTRACTS[code]}/{sname}', sch))
            n_sch += 1
            n_fld += len(sch.get('properties', {}))
    if common_doc:
        for sname, sch in common_doc['$defs'].items():
            to_check.append((f'common/{sname}', sch))
    for cslug in CONTRACTS.values():
        for sname, sch in (jdata.get('events-' + cslug + '.json') or {}).get('$defs', {}).items():
            to_check.append((f'events-{cslug}/{sname}', sch))
    for label, sch in to_check:
        if not sch.get('description'):
            c.problems.append(f'{label}: schema has no description')
        found = []
        walk_properties(sch, label, found)
        for ppath, ps in found:
            if not ps.get('description'):
                c.problems.append(f'{ppath}: property has no description')
    dd = text_files.get(os.path.normpath(os.path.join(cdir, 'data-dictionary.md')), '')
    m = re.search(r'Counts: (\d+) schemas, (\d+) fields', dd)
    if not m:
        c.problems.append('data-dictionary.md has no "Counts:" line')
    elif (int(m.group(1)), int(m.group(2))) != (n_sch, n_fld):
        c.problems.append(f'data dictionary says {m.group(1)} schemas and {m.group(2)} fields, schemas give {n_sch} and {n_fld}')
    c.detail = f'{n_sch} component schemas, {n_fld} top-level fields'

    c = new_check('V31', 'Counts in the API, permission and event catalogs match the contracts')
    pc = text_files.get(os.path.normpath(os.path.join(cdir, 'permission-catalog.md')), '')
    ev_cat = text_files.get(os.path.normpath(os.path.join(cdir, 'event-catalog.md')), '')
    m = re.search(r'Counts: (\d+) operations in OpenAPI, (\d+) internal', api_cat)
    if not m or (int(m.group(1)), int(m.group(2))) != (total_api, total_internal):
        c.problems.append(f'API catalog counts {m.groups() if m else None}, contracts give {(total_api, total_internal)}')
    m = re.search(r'Counts: (\d+) permissions', pc)
    if not m or int(m.group(1)) != total_api:
        c.problems.append(f'permission catalog counts {m.group(1) if m else None}, contracts give {total_api}')
    perm_codes = []
    for doc in openapi.values():
        for item in (doc or {}).get('paths', {}).values():
            for o in item.values():
                perm_codes.append(o.get('x-permission'))
                if o.get('x-permission') and f'`{o["x-permission"]}`' not in pc:
                    c.problems.append(f'{o["x-op"]}: permission {o["x-permission"]} is not in the permission catalog')
    if len(set(perm_codes)) != len(perm_codes):
        c.problems.append('permission codes are not unique')
    m = re.search(r'Counts: (\d+) events', ev_cat)
    if not m or int(m.group(1)) != n_events:
        c.problems.append(f'event catalog counts {m.group(1) if m else None}, contracts give {n_events}')
    c.detail = 'catalog counts compared with the contract files'

    c = new_check('V32', 'Markdown tables are well formed: no blank line between rows and the same number of columns in every row')
    n_tables = 0
    for p, t in text_files.items():
        lines = re.sub(r'```.*?```', lambda m: '\n' * m.group(0).count('\n'), t, flags=re.S).split('\n')

        def cols(line):
            return len(re.sub(r'`[^`]*`', '', line.replace('\\|', '')).strip().strip('|').split('|'))
        i = 0
        while i < len(lines):
            if lines[i].startswith('|') and i + 1 < len(lines) and re.match(r'^\|\s*:?-{3,}', lines[i + 1]):
                n_tables += 1
                width = cols(lines[i])
                j = i
                while j < len(lines) and lines[j].startswith('|'):
                    if cols(lines[j]) != width:
                        c.problems.append(f'{rel(p)}:{j + 1}: row has {cols(lines[j])} columns, header has {width}')
                    j += 1
                if j + 1 < len(lines) and lines[j].strip() == '' and lines[j + 1].startswith('|') and not (j + 2 < len(lines) and re.match(r'^\|\s*:?-{3,}', lines[j + 2])):
                    c.problems.append(f'{rel(p)}:{j + 1}: blank line inside a table, the rows after it would not render')
                i = j
            else:
                i += 1
    c.detail = f'{n_tables} tables checked'

    c = new_check('V33', 'The owner-decision queue, the contract review findings and the quality profiles have the required shape')
    odn_text = text_files.get(os.path.normpath(os.path.join(DOCS, '13-delivery', 'owner-decisions-needed.md')), '')
    odn_rows = re.findall(r'^\| (ODN-\d{3}) \|(.*)$', odn_text, re.M)
    for oid, rest in odn_rows:
        cells = [x.strip() for x in rest.rstrip().rstrip('|').split('|')]
        if len(cells) != 5:
            c.problems.append(f'{oid}: expected six columns, found {len(cells) + 1}')
            continue
        if not (re.search(r'\bA:', cells[1]) and re.search(r'\bB:', cells[1])):
            c.problems.append(f'{oid}: needs at least two lettered options (A: and B:)')
        if not re.match(r'(Proposed|Answered)\b', cells[2]):
            c.problems.append(f'{oid}: recommendation must start with Proposed or Answered')
        if not cells[0] or not cells[3] or not cells[4]:
            c.problems.append(f'{oid}: question, affected documents and blocked work must not be empty')
    crf_text = text_files.get(os.path.normpath(os.path.join(DOCS, '13-delivery', 'contract-review-findings.md')), '')
    crf_rows = re.findall(r'^\| (CRF-\d{3}) \|(.*)$', crf_text, re.M)
    for fid, rest in crf_rows:
        cells = [x.strip() for x in rest.rstrip().rstrip('|').split('|')]
        if len(cells) != 5:
            c.problems.append(f'{fid}: expected six columns, found {len(cells) + 1}')
            continue
        if cells[2] not in ('blocks coding', 'should fix', 'minor'):
            c.problems.append(f'{fid}: severity must be blocks coding, should fix or minor')
        if not re.match(r'(Yes|No)\b', cells[3]):
            c.problems.append(f'{fid}: the fixed column must start with Yes or No')
        if cells[2] == 'blocks coding' and not re.search(r'ODN-\d{3}', cells[4]):
            c.problems.append(f'{fid}: a blocking finding must name its ODN')
    nfr = defaultdict(list)
    for i in defs['NFR']:
        a, n = i.split('-')[1], int(i.split('-')[2])
        nfr[a].append(n)
    for a, nums in nfr.items():
        if sorted(nums) != list(range(1, len(nums) + 1)):
            c.problems.append(f'NFR-{a}: numbers are not contiguous from 001')
    c.detail = f'{len(odn_rows)} owner decisions, {len(crf_rows)} review findings, {sum(len(v) for v in nfr.values())} quality profiles'

    c = new_check('V34', 'The operation coverage matrix lists every public operation once and its counts, classes and gaps agree')
    mx = text_files.get(os.path.normpath(os.path.join(DOCS, '12-traceability', 'operation-coverage-matrix.md')), '')
    api_ops = {}
    for doc in openapi.values():
        for item in (doc or {}).get('paths', {}).values():
            for o in item.values():
                api_ops[o.get('x-op')] = o.get('operationId')
    mrows = re.findall(r'^\| (OP-[A-Z]{3}-\d{3}) \| (\w+) \| ([^|]*)\| ([^|]*)\| (Journey and TV|Journey only|Not yet mapped) \| ([^|]*)\| (M\d(?:, M\d)*) \|$', mx, re.M)
    seen = {}
    for op, name, bw, tvc, cls, lvl, ms in mrows:
        if op in seen:
            c.problems.append(f'{op}: appears more than once')
        seen[op] = (name, bw.strip(), tvc.strip(), cls)
        if op not in api_ops:
            c.problems.append(f'{op}: is not a public operation in the OpenAPI documents')
        elif api_ops[op] != name:
            c.problems.append(f'{op}: named {name} in the matrix and {api_ops[op]} in OpenAPI')
        for b in re.findall(r'BW-\d{3}', bw):
            if b not in defs['BW']:
                c.problems.append(f'{op}: journey {b} does not exist')
        if cls == 'Journey and TV' and (tvc.strip() in ('none', '') or not bw.strip()):
            c.problems.append(f'{op}: class Journey and TV needs a journey and at least one TV case')
        if cls == 'Journey only' and tvc.strip() != 'none':
            c.problems.append(f'{op}: class Journey only must have TV cases "none"')
        if cls == 'Not yet mapped' and (tvc.strip() != 'none' or bw.strip() != 'none'):
            c.problems.append(f'{op}: class Not yet mapped must have journey and TV cases "none"')
    for op in sorted(set(api_ops) - set(seen)):
        c.problems.append(f'{op}: public operation missing from the coverage matrix')
    m = re.search(r'Counts: (\d+) operations, (\d+) with journey and TV cases, (\d+) with journey cases only, (\d+) not yet mapped', mx)
    classes = defaultdict(int)
    for v in seen.values():
        classes[v[3]] += 1
    want = (len(api_ops), classes['Journey and TV'], classes['Journey only'], classes['Not yet mapped'])
    if not m:
        c.problems.append('the coverage matrix has no "Counts:" line')
    elif tuple(int(x) for x in m.groups()) != want:
        c.problems.append(f'matrix counts {m.groups()}, rows give {want}')
    gap_section = mx.split('## Coverage gaps', 1)[1] if '## Coverage gaps' in mx else ''
    gap_rows = dict(re.findall(r'^\| (OP-[A-Z]{3}-\d{3}) \| \w+ \| (.+) \|$', gap_section, re.M))
    expected_gaps = {o for o, v in seen.items() if v[3] != 'Journey and TV'}
    for o in sorted(expected_gaps - set(gap_rows)):
        c.problems.append(f'{o}: not covered by TV cases but missing from the coverage gaps section')
    for o in sorted(set(gap_rows) - expected_gaps):
        c.problems.append(f'{o}: listed as a gap but has TV cases')
    for o, why in gap_rows.items():
        if len(why.strip()) < 10:
            c.problems.append(f'{o}: a gap needs a reason')
    c.detail = f'{len(seen)} matrix rows, {len(gap_rows)} gaps'

    c = new_check('V35', 'Counts of operations, errors, events, interactions, permissions and screens stated in current documents match the records')
    historical = {'01-project/documentation-changelog.md', '13-delivery/contract-review-findings.md', '13-delivery/owner-decisions-needed.md',
                  '13-delivery/decision-application-plans.md', '13-delivery/documentation-audit-and-completion-plan.md', '13-delivery/validation-report.md'}
    stated = [(re.compile(r'\b(\d{1,3}) (?:public|contract) operations\b'), total_api, 'public operations'),
              (re.compile(r'\b(\d{1,3}) internal operations\b'), total_internal, 'internal operations'),
              (re.compile(r'\b(\d{1,3}) (?:error codes|shared and service error codes|errors)\b'), len(cat_status), 'errors'),
              (re.compile(r'\b(\d{1,3}) (?:events|event schemas)\b'), n_events, 'events')]
    ones = {'one': 1, 'two': 2, 'three': 3, 'four': 4, 'five': 5, 'six': 6, 'seven': 7, 'eight': 8, 'nine': 9, 'ten': 10, 'eleven': 11, 'twelve': 12,
            'thirteen': 13, 'fourteen': 14, 'fifteen': 15, 'sixteen': 16, 'seventeen': 17, 'eighteen': 18, 'nineteen': 19}
    tens = {'twenty': 20, 'thirty': 30, 'forty': 40, 'fifty': 50, 'sixty': 60, 'seventy': 70, 'eighty': 80, 'ninety': 90}

    def NUMBER_WORDS(w):
        w = w.lower()
        if w in ones:
            return ones[w]
        if w in tens:
            return tens[w]
        if '-' in w:
            a, b = w.split('-', 1)
            if a in tens and b in ones and ones[b] < 10:
                return tens[a] + ones[b]
        return None

    word_rx = re.compile(r'\b([A-Za-z]+(?:-[A-Za-z]+)?|\d{1,3}) (?:proposed )?(interactions|screen families|permission records|action records)\b')
    word_truth = {'interactions': len(defs['INT']), 'screen families': len(defs['SCR']), 'permission records': len(defs['PERM']), 'action records': len(defs['PERM'])}
    n_stated = 0
    for p, t in text_files.items():
        if rel(p).replace('\\', '/') in historical:
            continue
        body = re.sub(r'`[^`]*`', '', t)
        for m in word_rx.finditer(body):
            tok = m.group(1)
            val = int(tok) if tok.isdigit() else NUMBER_WORDS(tok)
            if val is None:
                continue
            n_stated += 1
            if val != word_truth[m.group(2)]:
                c.problems.append(f'{rel(p)}: states {tok} {m.group(2)}, the records give {word_truth[m.group(2)]}')
        for rx, want, label in stated:
            for m in rx.finditer(body):
                n_stated += 1
                if int(m.group(1)) != want:
                    c.problems.append(f'{rel(p)}: states {m.group(1)} {label}, the contracts give {want}')
    c.detail = f'{n_stated} stated counts compared with the contracts'

    # Gaps ---------------------------------------------------------------------------------------------------
    g = Gap('G01', 'Business rules not cited by any acceptance scenario')
    acc = text_files.get(os.path.normpath(os.path.join(DOCS, '10-testing', 'acceptance-scenarios.md')), '')
    cited = set(re.findall(r'BR-\d{3}', acc))
    for rid in sorted(defs['BR']):
        if rid not in cited:
            g.items.append(rid)
    gaps.append(g)

    g = Gap('G02', 'Documents whose header has no Status')
    for p, t in text_files.items():
        head = '\n'.join(t.splitlines()[:8])
        if header.search(head) and 'Status:' not in head:
            g.items.append(rel(p))
    gaps.append(g)

    g = Gap('G03', 'Business workflows with fewer than three planned verification cases')
    for bw in bws:
        n = bw.split('-')[1]
        spec = os.path.normpath(os.path.join(DOCS, '04-workflows', 'journeys', f'bw-{n}.md'))
        cases = set(re.findall(rf'VC-BW-{n}-\d{{2}}', text_files.get(spec, '')))
        if 0 < len(cases) < 3:
            g.items.append(f'{bw} ({len(cases)})')
    gaps.append(g)

    g = Gap('G04', 'Layers named in the standard with no document yet')
    for label, path in [
        ('Machine-readable contracts', '07-data-and-contracts/openapi'),
        ('Data dictionary', '07-data-and-contracts/data-dictionary.md'),
        ('Quality requirements', '11-operations/quality-requirements.md'),
        ('Threat model', '09-security/threat-model.md'),
        ('Test strategy', '10-testing/test-strategy.md'),
    ]:
        if not os.path.exists(os.path.join(DOCS, path)):
            g.items.append(f'{label} ({path})')
    gaps.append(g)

    # Counts ---------------------------------------------------------------------------------------------------
    counts = [
        ('Markdown documents', len(md)),
        ('Diagram sources (.mmd)', len(mmd)),
        ('Rendered diagrams (.svg)', len(svg)),
        ('Relative links checked', links),
        ('Identifier families registered', len(register)),
    ]
    for prefix in ('DEC', 'PQA', 'OPEN', 'VERIFY', 'ASM', 'RSK', 'BR', 'BW', 'AS', 'LC', 'INT', 'PERM', 'SCR', 'BC', 'SVC'):
        if prefix in defs:
            counts.append((f'{prefix} identifiers defined', len(defs[prefix])))
    for prefix in ('FR', 'WF', 'TV', 'VC-BW'):
        if prefix in defs:
            counts.append((f'{prefix} identifiers defined', len(defs[prefix])))

    failed = [c for c in checks if c.problems]
    status = 'FAIL' if failed else 'PASS'

    # Console output -----------------------------------------------------------------------------------------------
    for c in checks:
        print(f'{c.cid} {c.result}  {c.title}  [{c.detail}]')
        for pr in c.problems[:10]:
            print('     -', pr)
        if len(c.problems) > 10:
            print(f'     ... and {len(c.problems) - 10} more')
    print()
    for g in gaps:
        print(f'{g.gid} {len(g.items)} gap(s)  {g.title}')
    print(f'\nOverall: {status} ({len(failed)} of {len(checks)} checks failed)')

    if args.write_report:
        write_report(checks, gaps, counts, status)
        print('Wrote', os.path.relpath(REPORT, ROOT))
    return 1 if failed else 0


def write_report(checks, gaps, counts, status):
    now = datetime.date.today()
    month = now.strftime('%B %Y')
    lines = [
        '# Validation report', '',
        f'Version 0.1 | {month} | Status: generated by `scripts/validate-docs.py`; overall result **{status}**.', '',
        'This report is rewritten each time the script runs with `--write-report`. Do not edit it by hand. '
        'It checks the structure of the documents. It does not show that any rule is right, any design is '
        'reviewed, or any software works. See the [documentation standard](../01-project/documentation-standard.md).', '',
        '## Structural checks', '',
        '| ID | Check | Result | Detail |', '| --- | --- | --- | --- |',
    ]
    for c in checks:
        detail = c.detail if not c.problems else f'{len(c.problems)} problem(s); {c.detail}'
        lines.append(f'| {c.cid} | {c.title} | {c.result} | {detail} |')
    lines.append('')
    for c in checks:
        if c.problems:
            lines += [f'### {c.cid} problems', '']
            lines += [f'- {pr}' for pr in c.problems[:40]]
            if len(c.problems) > 40:
                lines.append(f'- and {len(c.problems) - 40} more')
            lines.append('')
    lines += ['## Completeness gaps', '',
              'Gaps are measured against the documentation standard. They do not fail the run.', '',
              '| ID | Gap | Count | Items |', '| --- | --- | --- | --- |']
    for g in gaps:
        shown = '; '.join(g.items[:12]) + (f'; and {len(g.items) - 12} more' if len(g.items) > 12 else '')
        lines.append(f'| {g.gid} | {g.title} | {len(g.items)} | {shown or "none"} |')
    lines += ['', '## Counts', '', '| Item | Count |', '| --- | --- |']
    lines += [f'| {k} | {v} |' for k, v in counts]
    lines += ['', '## How to run', '', '```bash', 'python -I scripts/validate-docs.py --write-report', '```', '']
    with open(REPORT, 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(lines))


if __name__ == '__main__':
    sys.exit(main())
