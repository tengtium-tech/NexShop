# Documentation audit and completion plan

Version 0.1 | October 2026 | Status: audit of the shared documentation baseline with a prioritized completion plan; recommendations are proposals until accepted.

## Conclusion

The business, workflow and first architecture layers are unusually complete and internally consistent. What remains is the contract layer, the cross-cutting specifications that are still index-only, the open business decisions, and one structural risk: the status documents repeat each other and have started to drift.

Under DEC-150, required specifications must be complete before application coding. Today that gate is not met, mainly because of the contract, quality-requirement, security-parameter and open-decision gaps below.

## Mechanical checks performed

Run over all 127 tracked files under the repository root.

| Check | Result |
| --- | --- |
| Relative Markdown links and heading anchors in `docs/` | 0 broken |
| BR-001 to BR-100, BW-001 to BW-013, AS-001 to AS-033, DEC-001 to DEC-225, PQA-001 to PQA-238, OPEN-001 to OPEN-016, VERIFY-001 to VERIFY-010, INT/PERM-001 to 041, SCR-001 to 035, LC-001 to 011, SVC-001 to 010, BC-001 to 012 | Every referenced identifier has a definition |
| BW and LC diagrams | 24 source/render pairs present |
| Counts stated in the README and docs index | Match the catalogs |

These are document checks only; no application behavior exists to test.

## Defects found

| ID | Finding | Location | Fix | Status |
| --- | --- | --- | --- | --- |
| AUD-001 | Stated the business-rule range as ending at BR-046; the catalog now ends at BR-061 | [specification-completeness-review.md](specification-completeness-review.md) line 11 | Update the range | Fixed |
| AUD-002 | Five status documents restate the same coverage and gap picture (coverage assessment, completeness review, workflow package review, architecture review, business review). AUD-001 shows they drift | `13-delivery/`, `06-architecture/`, `02-business/` | Keep one readiness dashboard (see P1-6) and reduce the others to their own scope | Dashboard added and linked from the coverage assessment and completeness review. The architecture, business and workflow-package reviews still restate status and are not yet trimmed |
| AUD-003 | The domain catalog lists ten areas but only eight domain documents exist. Basket, Inventory, Ordering and Promotions live inside the access, catalog and checkout documents. [Documentation structure](../01-project/documentation-structure.md) says no workflow or policy should be hidden inside a general catalog | `03-domains/` | Add the missing area sections or explicit exclusions and ownership notes to those documents | Fixed: each host document now has a "Purpose, areas and exclusions" section naming the areas, requirement IDs and boundaries. Splitting them into separate files was not done |
| AUD-004 | The eight-point area template is not applied uniformly. `access-and-identity`, `cancellation-and-refunds` and `customer-notifications` have no exclusions or out-of-scope statement | `03-domains/` | Add purpose and exclusions to each | Fixed |
| AUD-005 | Every document is stamped Version 0.1 with a month-only date, and no document carries a change history. The decision register records decisions but not document revisions | all | Add a short revision note to canonical documents, or rely on Git history and say so once in the documentation structure | Fixed: the documentation structure now states that Git history and the decision register are the revision record |
| AUD-006 | A local `implementations/` copy of `docs/` is git-ignored but is easy to edit by mistake and doubles search results | repository root | Note in the contributor guidance that only `docs/` is canonical on `main` | Fixed: noted in the documentation structure |

## Missing for completeness

### P0: blocks the DEC-150 gate

1. **Resolve the remaining business policy groups in one batch.** Return and delivery evidence, access and recovery limits, notification routing and retention, demonstration content, and stock/staff exceptions (OPEN-001/002/003/005/006/007/011/012/013/014/015). Propose a default for each, label it, and accept or change all of them in one review rather than question by question.
2. **Shared data dictionary and UBL 2.4 mapping** (OPEN-016, AS-030, FR-DAT-001). Per-record field tables for every owned record family in the [domain model](../06-architecture/domain-model-and-consistency-boundaries.md): identifier format, money as integer cents with USD, quantity, UTC timestamps, enumerations taken from the [lifecycles](../04-workflows/business-lifecycles.md), and the UBL element each applicable field maps to or the reason it does not.
3. **Service contracts.** Only one file mentions OpenAPI, AsyncAPI or JSON Schema today. Needed for SVC-001 to SVC-010:
   - an operation catalog with caller, authorization, idempotency key, success and error outcomes;
   - an event catalog with producer, consumers, payload, ordering and deduplication rules;
   - one error taxonomy and a versioning/compatibility rule.

   Write these as machine-readable files (OpenAPI 3.1, AsyncAPI, JSON Schema) under `07-data-and-contracts/`, so contract tests can later read them. Start with the checkout and payment slice (BW-006), which already has the most design.
4. **Service specifications.** Done as a draft: [ten specifications](../06-architecture/services/README.md) with Proposed operations and events. Original scope: one specification per service, SVC-001 to SVC-010, following the area template in the documentation structure: responsibilities and exclusions, owned data, operations and events in and out, lifecycles, permissions, quality requirements and verification links. Most of the content exists in the architecture and domain documents; this assembles it into the unit a developer will actually build from.

### P1: needed before the applicable implementation

5. **Quality-requirements catalog with numbers.** The sixty-second startup and three-visitor targets are the only measurable figures. Add latency, capacity, availability, backup and restore targets, data retention, logging, accessibility target, supported browsers and devices, and the measurement method for each. Mark each as target or verified.
6. **Readiness dashboard.** Done: [readiness-dashboard.md](readiness-dashboard.md) is hand-maintained as the only status summary (see AUD-002). Keep it updated in the same change that alters a status.
7. **Security specification.** The architecture view lists controls but leaves numeric parameters open. Add a threat model per trust boundary, rate limits and abuse controls (mentioned in one file), session and token lifetimes, proof-code and attempt limits (OPEN-011/012), secret handling, and audit-log content.
8. **Privacy and data lifecycle.** Classify personal data (email, address, order history), state retention and deletion per record type, and state what demo reset and expiry remove. Retention is open under OPEN-015.
9. **Platform-foundation specifications.** The section is an index. Write the audit-event record, outbox and inbox obligations, service-to-service identity, configuration rules and correlation-identifier convention as short normative documents.
10. **Test strategy and seed data.**
    - Test strategy: levels, contract and consistency tests, environments, definition of done.
    - Seed data: the 24 products with variants and stock, the five personas, sample orders and cases (OPEN-003), as machine-readable files. This is both product content and the fixture set for tests.
    - Search relevance: a labeled query set for OPEN-008.
11. **Low-fidelity screens.** Wireframes for the 42 screen families, once GAP-EXP-001 to GAP-EXP-006 are closed, plus copy and accessibility notes.

### P2: planning and hygiene

12. **Risk and assumption register.** The $0 constraint, free-tier suspension, cold starts and unverified providers (VERIFY-001 to VERIFY-010) are real project risks. The word "risk" appears in one file. Add owner, trigger and fallback for each.
13. **Release slicing** (OPEN-010). Thirteen journeys across ten services is a large first release for a solo project at $0. Define thin vertical slices and a build order, and decide whether DEC-150 can be read per slice instead of for the whole system.
14. **Decision register navigation.** 170 decisions in one 58 KB file. Add a topic index and a superseded/active marker so a reader can find the current answer.

## Comparison with the HMO and HRIS packages

The reference sets are the HMO SaaS package (latest is `hmo-saas-docs-v0.4.1-20261002`; v0.2 was an intermediate version) and the HRIS Enterprise Platform docs. HMO is the closer model: it is also documentation-first, workflow-led and unimplemented, and it records what it has not proven. HRIS is code-oriented and has useful single documents, but several of its numbered sections are empty.

HMO built up in stages: v0.1 foundation and workflows, v0.2 module specifications, data model and contracts, v0.3 screens, notifications, reports and integrations, v0.4 proof-of-concept operations, v0.4.1 corrections after an independent review. NexShop today is roughly at HMO v0.1 plus a stronger architecture and permission layer. The gaps below are the later HMO stages.

### Layer-by-layer

| HMO v0.4.1 layer | What it holds | NexShop today | Gap |
| --- | --- | --- | --- |
| 00-project | Documentation standard (ID prefix register, status vocabulary, workflow template, diagram rules), change control and changelog, assumptions-risks-constraints, release plan, decision, open-decision, rule and evidence-gate registers | Registers exist (DEC, PQA, OPEN, VERIFY, BR). [Documentation structure](../01-project/documentation-structure.md) covers layout, not identifiers or status wording | Add the identifier register and status vocabulary, a risk and assumption register, a changelog, and a release roadmap (OPEN-010) |
| 01-business | Actors, capabilities, operating model, journeys, rules by area | Present and comparable: capability map, glossary, rules, interaction coverage | None material |
| 02-workflows | Catalog, 98 specifications with a fixed 20-field template, activity and sequence diagrams, lifecycles | 13 journeys on a 16-section template, 13 activity diagrams, 11 lifecycles, 34 domain WF specs | Granularity is coarser. Sequence diagrams for workflows exist only in architecture. HMO also requires at least two verification cases per workflow and one per rule; check NexShop against that |
| 03-domain | Ubiquitous language, context map, aggregates and invariants, commands and queries, domain events, integration patterns, 19 module specifications on a fixed template | Glossary, context map, conceptual model | No commands-and-queries catalog, no domain-event catalog, no per-service specification |
| 04-architecture | Solution view, modular design, isolation, trust boundaries, deployment, quality attributes, contract conventions, nine ADRs | Strong: 16 architecture documents | No ADR records, no contract conventions, quality attributes without numbers |
| 05-data | Conceptual model, data classification, audit and evidence model, retention and legal hold | Conceptual model in architecture only | Add classification, audit-record model and retention |
| 06-ui-ux | Surface catalog, principles, localization and formats, then 197 screen specifications | 42 screen families and a prototype checklist, which already goes beyond HMO's surface catalog | No per-screen specifications, design principles, or format and accessibility rules. HRIS adds a design system, navigation model and HTML wireframes |
| 07-security-and-privacy | Security architecture, access-control model, privacy controls, threat model, fraud and abuse controls | Permission matrix and architecture trust view | No threat model, privacy controls or abuse controls |
| 08-testing | Test strategy, verification-case register, gate verification, control cases | AS-001 to AS-033, 230 TV cases in domain documents, 39 VC cases | No strategy and no single verification register |
| 09-devops and operations | Delivery pipeline, 24 runbooks, vendor procedures | Operational qualities in architecture; runbooks belong to branches | Shared pipeline rules only (synthetic-data guard, rollback, evidence) |
| 10-project-management | Governance, backlog plan, Jira kit | [Documentation and GitHub plan](documentation-and-github-plan.md) | Issues are not yet derived from the specifications |
| 11-traceability | Matrices plus machine-readable CSV links and a permission matrix CSV | Markdown matrices only | Add CSV links so checks can run automatically |
| 12-reference | Source register | [EDI evaluation](../14-reference/edi-standards-evaluation.md) | Add a source register |
| 13-api-and-events | API, event, error and permission catalogs; one OpenAPI 3.1 file per module; JSON Schema per event set | Nothing | The largest gap |
| 14-database | Data dictionary per module, physical model, DDL executed and tested on PostgreSQL | Nothing | See the adaptation note below |
| 15-reports | Report definitions | Not applicable unless an administrator reporting scope is confirmed | Confirm there is none |
| 16-notifications | Notification catalog, template texts, channel and delivery rules | [Customer notifications](../03-domains/customer-notifications.md) | No message catalog (OPEN-015) |
| 17-integrations | One page per external interface, layouts, samples, a gateway port as OpenAPI | Providers are only named under VERIFY-006, 007, 008, 009, 010 | No interface specifications |
| validation report | 46 automated checks over links, IDs, counts, rule-to-case coverage, stubs, diagram hashes, contracts and SQL | Ad hoc checks run during this audit | Add a script and a generated report |

### What to adapt rather than copy

- **Folder names.** Both references use numeric prefixes. NexShop did not at the time of this audit. Its folders are numbered since December 2026.
- **Technology neutrality.** HMO fixes .NET and PostgreSQL in ADRs. NexShop's default branch is technology-neutral (DEC-152), so contracts (OpenAPI, JSON Schema) and a logical data dictionary belong on the default branch, while physical DDL and migrations belong on the implementation branch.
- **Isolation pattern.** HMO's tenant isolation design (a tenant key and a policy on every table, with a checked list) maps onto NexShop's visit isolation. Reuse the pattern for the data dictionary: every table names its owner service and its visit scope.
- **Provider-neutral ports.** HMO defines its notification gateway as a port with a signed callback. NexShop should do the same for test payment, test shipping and email, so any branch can plug in any provider that passes the port's checks.
- **Single sources.** HRIS keeps all non-functional targets in one document with `NFR-<category>-<number>` identifiers and has other documents reference it. Do the same for NexShop, rather than scattering numbers.
- **Continuity files.** HRIS keeps STATUS, NEXT-STEPS and gap lists at its root. The readiness dashboard covers status; add a short next-steps note only if you want session handoffs.

## Suggested order

Revised to follow the HMO build sequence.

1. Done: AUD-001 and AUD-003 to AUD-006 fixed and the readiness dashboard added. Remaining small item: trim status restatements in the architecture, business and workflow-package reviews (AUD-002).
2. **Foundations (HMO v0.1 gaps).** Done: [documentation standard](../01-project/documentation-standard.md) with the identifier register and status vocabulary, [assumptions and risks](../01-project/assumptions-and-risks.md), [changelog](../01-project/documentation-changelog.md), and `scripts/validate-docs.py` with its [generated report](validation-report.md). Remaining: run the P0-1 decision batch, and clear the four gaps the report lists.
3. **Contracts (HMO v0.2).** Commands-and-queries and domain-event catalogs, service specifications SVC-001 to SVC-010, logical data dictionary and UBL mapping, seed data, OpenAPI per service and JSON Schema per event set, error and permission catalogs. Start with checkout and payment (BW-006).
4. **Experience and integrations (HMO v0.3).** Per-screen specifications, notification message catalog, provider-neutral ports for payment, shipping and email with simulators and sample files.
5. **Quality and operations (HMO v0.4).** Numeric quality requirements, threat model, privacy and retention, test strategy and verification register, shared pipeline rules, risk review.
6. **Independent review (HMO v0.4.1).** Review the whole set with fresh eyes, record the findings, and correct them in a bounded revision, as HMO did.

## Boundary of this audit

This audit reads the shared documents and checks links and identifiers. It does not add business rules, accept any proposal above, or claim any test has run. The HMO and HRIS sets were read for structure and standards, not audited themselves.
