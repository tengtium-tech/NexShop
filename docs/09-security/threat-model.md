# Demonstration threat model

Version 0.1 | October 2026 | Status: Drafted

Scope: threats to the existing demonstration and normal account/staff journeys. This is a design review input, not a security assessment of running software. Controls trace to existing rules, permissions and Proposed service contracts. The additional request budgets below remain Proposed, and DEC-180 defers their adoption.

## Sources and assets

Use the [architecture trust view](../06-architecture/security-and-trust-boundaries.md), [permission matrix](role-permission-matrix.md), [service specifications](../06-architecture/services/README.md), [contract conventions](../07-data-and-contracts/contract-conventions.md), [access requirements](../03-domains/access-and-identity.md) and [confirmed access policy](../02-business/remaining-business-policy-decision-batch.md#access-and-recovery-limits).

| Asset | Authority and confidentiality |
| --- | --- |
| Normal credentials, authenticator material, proof and recovery codes | Access owns issuance and validation. Confidential delivery carries only what the intended recipient needs. Never publish normal secrets through commerce events, logs, fixtures or a sample inbox. |
| Session, guest grant, role and visit membership | Access and Demonstration establish authority; each business owner rechecks current resource and visit scope. Displayed sample credentials authorize only synthetic identities in the current visit. |
| Accepted purchases, unit claims, stock and promotion capacity | Ordering and Inventory own their records. A browser, callback or projection cannot rewrite accepted terms or invent available units. |
| Payment evidence, refund capacity and approval history | Payments owns financial progress. Preparation, authorization, handoff and completion are separate facts. |
| Customer contact and shipping/case information | The relevant owner permits task-specific reads. The data dictionary's confidentiality annotations supplement the business rules; an absent annotation does not make a password, code or private recipient public. |
| Audit, operation identity and recovery records | Each owner preserves the evidence needed to reconcile its work. Retirement and retention cannot silently erase an unresolved external effect. Exact remaining retention is OPEN. |

## Trust boundaries and abuse actors

Treat the browser and displayed role/persona values as untrusted. Distinguish the browser-to-owner boundary, service-to-service delegation, confidential proof delivery, external callback adapters, owner-private storage, and deployment/recovery operations. Share no private-store authority across services.

Consider an unauthenticated visitor, a customer seeking another order, a visitor seeking another workspace, an operations identity seeking administrator authority, an administrator attempting self-approval, a forged workload or callback sender, and a caller sending repeated or oversized requests. These are abuse scenarios, not claims about any person.

The API catalog's term public operation means contract-exposed, not anonymous. Each operation's declared security and owner checks still apply. Test and simulated callbacks remain untrusted inputs until their provenance and association are checked.

## Threats, existing controls and Planned checks

| Threat and consequence | Owner control / source | Planned adversarial check |
| --- | --- | --- |
| Guess an order reference, enumerate a recipient or send proof to an attacker-selected mailbox. | Access gets the stored recipient through OP-ORD-007, issues purpose-bound proof and gives a generic pre-verification response. BR-006/063; PERM-013. | Compare known and unknown order/account responses; submit a foreign destination; deny access without exposing another recipient. |
| Reuse an expired, consumed or wrong-purpose guest/recovery code. | OP-ACC-003/004/005 apply DEC-172. A guest grant remains tied to the current association version; linked orders are account-only. BR-006/063; PERM-007/008/013. | Reuse proof across purposes/orders, resend then submit the older code, replay consumed proof and use a stale grant after linking. |
| Bypass normal staff authentication or turn password reset into authenticator removal. | Normal staff require password and authenticator, or external evidence of both (DEC-224); different-administrator recovery and the separate owner procedure remain controlled. BR-007/063; PERM-020/021/022/035. | Try password-only entry, unfinished activation, reused recovery material and a customer reset as staff recovery. |
| Use forged or replayed external sign-in evidence, or a matching email, to take over an account. | Access validates the evidence, maps the permanent identifier and requires the password before connecting an existing account. A customer sign-in never opens staff work. BR-005/007; PERM-006/021. | Replay evidence; send evidence meant for another application; match an existing email without its password; claim a staff role. |
| Change a caller's role, access another visit or keep using a reset/retired visit. | Each owner checks identity, original actor, resource ownership and live visit state through its contracted authority. BR-010/011/065; PERM-036 through PERM-040. | Substitute record/visit/persona identifiers; delay retirement events; deny old grants while preserving the other visitor's data. |
| Forge a workload identity or delegated actor to perform privileged work. | Services authenticate their caller and repeat action/resource checks; a forwarded role or header is not authority. BR-008/010; PERM-023/030/032/033/034. | Call service-only operations as a browser; alter delegated actor or scope; attempt cross-owner storage access. |
| Forge, replay or reorder a payment, tracking or email-channel result. | The integration adapter verifies the provider's original signature and hands the result over under its own authenticated identity (DEC-187). The owner then checks that identity, the expected source, operation/record association and current state. Payments also checks accepted amount/currency. OP-PAY-004, OP-FUL-008, OP-NTF-008; BR-019/026/043. | Invalid signature, altered body, foreign operation, duplicate evidence and older evidence after a terminal outcome cannot create another effect. Exact adapter protocols remain Batch 2 work. |
| Approve one's own refund, revise approved terms or exploit a suspended approver. | Payments binds preparer, different eligible approver and exact proposal revision. Recheck authority before an unhanded-off effect; reconcile work already handed off. BR-040/066/067; PERM-028/029. | Switch persona/role, change amount after approval, suspend the approver and retry an uncertain execution. Preserve per-payment limits. |
| Replay checkout, cancellations or remedies to oversell or obtain both replacement and refund. | Owner operation identity, conditional unit/allocation/financial guards and recorded recovery outcomes. BR-017/020/028/032/061/067; PERM-011/015/016/017/018. | Competing confirmations, reused identity with altered terms, duplicate events, expiry races and overlapping case claims retain one eligible effect. |
| Introduce malicious search/description content or evade confirmed filters. | Treat all inputs as data, apply existing schemas and owner checks, and encode displayed content. Discovery cannot read private account/commerce records or invent product facts. BR-012/013/068; PERM-001/002. | Control characters, markup, long text and crafted queries cannot execute content, expose another record or relax hard constraints. Remaining input-size limits stay Proposed or OPEN. |
| Leak normal proof or confidential fields through logs, events, samples or evidence. | Access controls confidential delivery; owners redact diagnostics and minimize responses. BR-006/010/043/056/064; PERM-014/039. | Inspect serialized responses, event examples, diagnostics and the sample inbox. Search for seeded secret sentinels and verify their absence outside the intended path. |
| Use invitations, corrections or stock tools for an administrator override. | Demo invitations/global changes stay disabled. Ordinary stock is administrator-only; factual correction needs the recorded different-administrator decision. BR-048/049/057/062/066; PERM-025/027/032/034/035. | Deny operations stock correction, self role changes, last-admin removal, self-authorized evidence correction and deadline-waiver attempts. |
| Exhaust free resources or bypass mute through retries. | Bounded admission/recovery, no paid overages, existing access limits and preference checks before handoff/retry. BR-001/044/059/063; PERM-019/036. | Abuse repeated starts/searches/commands; preserve truthful busy/unavailable state and the same operation identity. Suppressed messages stay suppressed. |

## Access limits and Proposed additional budgets

DEC-172 and BR-063 are authoritative for normal email proof, attempts, resends, sessions, invitations, recovery-code sets and sign-in throttling. Do not duplicate their numerical values here or override them through a general request budget. See [confirmed access limits](../02-business/remaining-business-policy-decision-batch.md#access-and-recovery-limits).

The following budgets cover different request classes. They are Proposed engineering controls, not Confirmed business limits or current contract behavior. DEC-180 defers their adoption until normal guided tasks have been measured, and implementation design is still required.

| Request class | Proposed budget and scope | Consequence / Planned check |
| --- | --- | --- |
| New visit creation | Three fresh starts per request source per minute; evaluate repeat delivery of the same operation against its recorded result rather than create another visit. | Shared-network visitors may need retry. This is not a global three-visitor cap and does not extend startup timing. The Proposed startup profile spaces waves at least one minute apart per source or uses independent documented sources, and reports source-throttled starts separately from actual startup misses. Exercise several visitors behind one source before adopting the budget. |
| Catalog/search reads | One hundred twenty requests per minute per authorized visit, with a burst of twenty. | Legitimate rapid input may be throttled; debounce is a branch/UI choice. Denial must not relax filters or switch to another visitor's scope. |
| Non-access commerce/staff mutations | Thirty requests per minute per authenticated actor within its visit/store scope, with a burst of ten. | Repeated clicks cannot duplicate effects. Account/staff sign-in and proof issuance retain DEC-172 instead. Check normal guided tasks against the budget before adoption. |

Use the existing ERR-CMN-010 rate-limit response where an adopted control applies. Do not add a new schema field or change the contracts in this batch. Global request limits, callback burst handling, input/body-size bounds and any exact authenticator verification controls not set by DEC-172 remain OPEN for contract/security design. A callback limit must not silently lose financial evidence. No new live payment, shipping, invitation or email authorization follows from this model.

## Residual risk and review boundary

Shared request sources can cause unfair throttling. Free quotas and idle sleep can deny service despite correct controls. A delayed event cannot be the sole revocation mechanism. Last-administrator recovery needs a branch procedure and evidence without a public bypass. Normal recipient data remains confidential even though commerce fixtures are synthetic.

Prioritize ownership/proof leaks, unauthorized financial effects, callback forgery and live-visit revocation in the first applicable milestone. Then review resource abuse and truthful degraded behavior at the declared workload. No numerical probability or production-risk rating is assigned here.

The [test strategy](../10-testing/test-strategy.md) maps these checks to milestones. The [quality profile](../11-operations/quality-requirements.md) defines Proposed workload/timing measurements. Privacy/data-lifecycle writing, provider-neutral ports and later contract/screen review remain separate batches. No threat is marked resolved and no application security case is Executed by this document.
