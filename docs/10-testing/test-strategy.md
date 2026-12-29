# Demonstration test strategy

Version 1.0 | December 2026 | Status: first version.

This strategy defines Planned verification for the existing portfolio demonstration. It does not create application tests, approve Proposed contracts or report execution. The existing documentation validator checks documents and fixtures; that result is separate from an implementation test result.

DEC-150 still requires completion and review of required specifications before application coding. DEC-176 adopts M0 through M9 as the build order, including the Deferred deployment proof at M1 before the executable foundation. This strategy changes neither gate nor release scope.

## Sources and authority

Use [AS acceptance scenarios](acceptance-scenarios.md), [BW specifications](../04-workflows/journeys/README.md), [workflow traceability](../12-traceability/workflow-verification-matrix.md), the domain TV catalogs and [five service specifications](../06-architecture/services/README.md). Written rules remain authoritative. A diagram or generated example cannot add a business policy.

The [API catalog](../07-data-and-contracts/api-catalog.md), [OpenAPI documents](../07-data-and-contracts/openapi/access.json), [event catalog](../07-data-and-contracts/event-catalog.md), [event envelope](../07-data-and-contracts/schemas/event-envelope.json), [common definitions](../07-data-and-contracts/schemas/common.json), [error catalog](../07-data-and-contracts/error-catalog.md) and [permission catalog](../07-data-and-contracts/permission-catalog.md) are the Proposed contract inputs. Implementation branches choose tools; the shared strategy chooses no framework or provider.

The [quality requirements](../11-operations/quality-requirements.md) and [threat model](../09-security/threat-model.md) add Proposed measurements and Planned abuse cases. Their existence is not owner acceptance of a new target or abuse budget.

## Verification levels

| Level | Planned scope | Evidence required later |
| --- | --- | --- |
| Document and fixture checks | Run the repository validator over links, identifiers, counts, contract structure, seed arithmetic and query expectations. | Command, revision, generated report and limitations. This is not a service or end-to-end test. |
| Owner rule checks | Money/rounding, unit funding, eligibility, fixed deadlines, permission predicates and state transitions within one owner. | Cases using known clocks and exact accepted values; normal, boundary and denial outcomes. |
| Provider/consumer contract checks | Actual service requests/responses, errors, event payloads and consumer behavior against the Proposed contracts after review. | Operation/event reference, serialized messages, expected security and actual response; no confidential content in evidence. |
| Owner persistence and concurrency | Atomic decision/operation/publication intent, deduplication, revision conflicts, allocation/claim/refundable capacity. | Before/after authoritative records and deliberately competing requests, with zero duplicate business effects. |
| Cross-service collaboration | Checkout, linking, cancellation guards, exchanges, refund approval, notification handoff and retirement. | Correlated owner outcomes across partial success, reordered facts, timeouts, restart and reconciliation. |
| Browser/task journey | Permitted customer, guest and staff tasks, visible pending/denied/failed/success states and ownership checks. | Actor, screen/task path, starting data, actual outcome and accessible feedback. Screens remain subject to later detail. |
| Integration, quality and operations | Controlled test-provider/simulator modes, startup/load, dependency recovery and checkpoint restore. | Explicit mode/environment, observations and limitations. Simulator evidence does not establish external provider behavior. |

Prefer a focused owner test for arithmetic and a focused collaboration test for a cross-owner race. Do not duplicate every case at every level. Add a full journey when it establishes the user-visible behavior that lower levels cannot.

## Contract-test approach

1. Load the reviewed contract revision and its referenced common definitions. Keep generated catalogs and hand-maintained contract files aligned. Never relax a contract solely to fit an implementation result.
2. For each contract-exposed operation, check the declared caller/security, headers, request schema, supported outcome and associated error shape. Contract-exposed does not mean anonymous. Service-only operations stay service-only; internal operations have no public endpoint.
3. Check representative valid inputs and meaningful invalid boundaries: missing required values, wrong types, unsupported enum values, fractional cents/quantities, invalid revisions and malformed references. Validate formats and composition rules used by the contract. The repository's structural validator is not a complete runtime contract validator.
4. For commands, repeat the same operation identity and terms, then reuse it with changed terms. Check the recorded outcome and capacity effects. Exercise stale If-Match and changed checkout terms without silently charging a revised amount.
5. For each published event, verify the envelope, event identity/version, source owner, payload, scope and confidentiality. Exercise duplicate, late and reordered delivery. Include consumers that tolerate compatible extra fields; do not invent an event for a service that publishes none.
6. Check Unresolved separately from a definitive rejection or failure. A 202 response or missing acknowledgment does not authorize a new charge, refund, claim or shipment. Reconcile against the same operation and inspect owner state.
7. Exercise the adapterAuth operations through controlled valid and invalid adapter handoffs. OP-PAY-004, OP-FUL-008 and OP-NTF-008 must not accept untrusted source/association claims. Exact provider-neutral port tests follow Batch 2; no provider protocol is invented here.
8. Check actual producer and consumer boundaries, not only local example validation. Contract compatibility and authorization require implementation evidence; the current JSON examples supply none.

## Traceability without new case catalogs

| Existing source | How it maps to execution levels |
| --- | --- |
| AS release scenarios | User-visible acceptance, usually a browser/task or cross-service scenario. Attach lower-level supporting evidence where needed. |
| VC-BW cases in each journey | Normal and material alternative/recovery paths. Map each applicable case to collaboration and, where useful, owner or task tests. Preserve its original identifier. |
| Domain TV cases | Detailed business boundaries, denied access, duplicate/concurrent actions and failure handling. Run at the smallest level that can establish the outcome. |
| OP, EVT, ERR and permission catalogs | Contract cases and caller/owner authority checks. Link these to the relevant AS/VC-BW/TV case rather than create a competing business rule. |
| NFR-DEM targets and threat rows | Proposed performance/recovery profiles and Planned adversarial checks. Record scope and owner acceptance before treating a new numerical target as binding. |

Maintain one execution manifest per run. List every applicable source case and its planned level, then record actual results only after execution. An unexecuted case remains Planned. If a case cannot run because a policy or contract input is OPEN, record the dependency; do not count it as evidence. No new AS, TV or VC-BW identifiers are allocated in this batch.

## Data, clocks and isolation

Use the canonical [demonstration pack](../02-business/07-demonstration-sample-data.md) and its linked JSON seed files. Keep generated test copies outside the canonical files. Label all financial/shipping facts as seeded, simulated or provider test evidence, as applicable. Never use normal credentials, live payment data or another project's data.

Create three independent visits for concurrency, with distinct session contexts and copies of owner data. Also use the two customer personas within one visit to test customer ownership. A role switch in one visit is not another independent visitor. Switching administrators does not erase the refund preparer identity or create independent real people.

Use a controlled clock for owner tests. Cases at a deadline use the exact inclusive boundary and immediately before/after it; delayed processing must preserve the original request/handover time. Browser/deployment runs use recorded real elapsed time. Do not modify a public visitor's clock or add an unapproved time-travel control.

Exercise normal proof delivery through controlled test mailboxes or a labelled delivery test double. Demo proof stays in its own synthetic inbox. Clear test identities according to the Confirmed policies while preserving minimal unresolved recovery evidence. Do not invent a retention period for financial, approval or idempotency records.

For search, use the [labelled evaluation set](search-evaluation-set.md) and machine-readable query fixture. Compare exact hard-filter membership, featured variant, supported sort, explicit-filter precedence, clarification and mode label. Report ranking measures and latency separately for semantic and keyword runs. Do not claim semantic improvement or choose a new relevance cutoff from an unreviewed metric.

## Planned milestone exit criteria

These criteria supplement the [delivery milestones](../13-delivery/documentation-and-github-plan.md#milestones-and-initial-backlog); they do not reorder them. Every later milestone retains applicable earlier regression cases. All application-level evidence below is absent today.

| Milestone | Planned verification and exit evidence |
| --- | --- |
| M0 | Required business/security/data/contracts and workflow/screen specifications are complete and reviewed under DEC-150. The validator reports no structural failures. OPEN items affecting a required behavior are resolved or explicitly prevent its implementation. A structural report alone does not satisfy the coding gate. |
| M1 | After the owner resumes the Deferred proof, collect actual $0/no-card provisioning, owned storage/communication, quota/sleep and test-integration evidence. Exercise the Confirmed startup/concurrent-visitor targets and label any simulator. Record the branch/resource limitations before M2; no account page alone closes a verification task. |
| M2 | A fresh branch checkout starts the executable foundation. Verify owner/service identity boundaries, isolated visit startup/retirement, staff sign-in/activation/recovery and staff-management permissions for BW-001/003. Deny incomplete factors, self changes, last-admin removal and cross-visit access. Establish owner-level persistence and contract smoke checks. |
| M3 | Verify catalog/variant/price lifecycle and administrator stock tools, keyword browsing and basket continuity for BW-003/004/005. Exercise stale revisions, unavailable lines, once-only merge and denied operations stock mutation. Use the Proposed sample pack and applicable read-latency profile. |
| M4 | Verify BW-002/003/006: purpose-bound proof/linking, promotion authority, accepted terms, all-or-nothing admission, zero total, decline, unknown and late payment. Competing requests, expired holds and changed terms cannot duplicate financial or stock effects. Check known amounts against the existing money/funding policy. |
| M5 | Inject duplicate/reordered messages, lost acknowledgments and owner/dependency restarts. Reconcile the same operations with coherent guards and publication intent. Verify BW-013 against the message catalog, preference, confidential-delivery and sample-inbox boundaries. Apply Proposed recovery/timing profiles only with their recorded review status. |
| M6 | Verify BW-007: one remaining original-order parcel, packing/cancellation serialization, recorded handover, callbacks and truthful test/simulator labels. A label alone cannot dispatch. Authenticate tracking evidence and protect ownership. Record provider support and its remaining limitations. |
| M7 | Verify BW-008 through BW-012: selected quantities, inclusive deadlines, controlled factual correction, receipt/inspection versus resale, non-saleable hold, same-product/repeat exchanges, per-payment ordinary refunds and missing-unit remedies. Deny self/stale approval and overlapping entitlements. Keep still-OPEN surplus-return behavior out of unsupported completion claims. |
| M8 | Execute the labelled search set against the implementation in available modes. Record exact hard-filter/sort/clarification outcomes, ranking measures, end-to-end latency and fallback labels. Indexing and query evidence must fit the verified branch resource limits; Proposed fixture expectations are not measured search results. |
| M9 | Execute the complete accepted recruiter path and retained regression set on the assembled deployment. Record startup, three independent visitors, ownership/security, recovery/restore, accessibility and actual provider/simulator modes. Link evidence and unresolved limitations. The owner separately controls publication; no earlier partial increment is labelled the full recruiter release. |

## Evidence and defect handling

For each future execution, record branch/revision, milestone, source identifiers, contract/fixture revision, environment and modes, starting state, actions, expected/actual outcomes and sanitized evidence. Include required operations and owner revisions so an uncertain effect can be traced without exposing secrets. Performance runs include the observations required by the quality profile.

Use the documentation vocabulary: cases are Planned until execution evidence exists. Execution records may contain pass, failure or blocked outcomes; none is a new business decision. A failure in ownership, financial/quantity invariants or expected authority blocks the applicable milestone. Do not average such a defect away with fast successful requests. A Proposed target needs owner review before it becomes a release commitment.

Update traceability with actual execution links when they exist. Do not mark current AS/VC-BW/TV cases Executed, close a delivery issue, approve the architecture or claim deployment from this document. Provider ports, privacy/data lifecycle, quote/basket inputs, UBL review and detailed demo-path screens remain subsequent batches. Stop at each batch boundary and report its files, identifiers, validator result and required decisions.
