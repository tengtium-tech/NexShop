# System components and deployment view

Version 0.1 | October 2026 | Status: shared architecture design draft; logical responsibilities specified, provider/resource allocation and deployment proof pending.

## Scope

This view completes the inside view beside the [system context](system-context.md) and [adopted service boundaries](bounded-contexts-and-service-boundaries.md). Ten independently deployable service responsibilities remain the baseline under DEC-153 through DEC-155. A service, internal component, process, database host and provider resource are different concepts. This view specifies responsibilities without selecting languages, frameworks, internal architecture patterns or vendors.

## Logical component view

```mermaid
flowchart TB
    Store["Customer storefront"] --> Access["SVC-001 Access"]
    Staff["Shared staff workspace"] --> Access
    Store --> Demo["SVC-002 Demonstration"]
    Store --> Catalog["SVC-003 Catalog / discovery"]
    Store --> Basket["SVC-005 Basket"]
    Store --> Order["SVC-006 Ordering / promotions"]
    Staff --> Fulfill["SVC-008 Fulfillment"]
    Staff --> Cases["SVC-009 After-sales"]
    Staff --> Money["SVC-007 Payments"]
    Order --> Stock["SVC-004 Inventory"]
    Order --> Money
    Cases --> Order
    Cases --> Stock
    Cases --> Money
    Cases --> Fulfill
    Order --> Fulfill
    Money --> Pay["External payment test environment"]
    Fulfill --> Ship["External shipping test environment / labeled simulator"]
    Order --> Notices["SVC-010 Notifications"]
    Notices --> Mail["Normal email / private synthetic inbox"]
```

The diagram highlights primary paths rather than every authorized management/read interaction. Staff catalog, stock, promotion and access actions reach their respective owners. All entry paths require server-side identity/action/resource checks. Arrows are logical relationships, not a mandatory gateway, a selected transport or a source-dependency diagram.

## Components within each service responsibility

| Service | Required logical components | Private state / recovery responsibility |
| --- | --- | --- |
| SVC-001 Access | Account/staff proof, role grants, guest proof, recovery and scope validation. | Credential/proof lifecycle and security audit; confidential delivery requests separated from commerce facts. |
| SVC-002 Demonstration | Visit admission, persona membership, bootstrap coordinator, reset/retirement and guide state. | Owner-specific initialization/retirement progress; cannot seed another service by private storage access. |
| SVC-003 Catalog / discovery | Catalog authority, administrator actions, query interpretation, read projection and search fallback. | Catalog revisions and rebuildable search views; price history on accepted purchases remains with Ordering. |
| SVC-004 Inventory | Availability admission, allocation state, conditional release/commit and authorized stock adjustments. | Stock/hold/adjustment ledger, deadlines and duplicate protection shared by purchase/replacement consumers. |
| SVC-005 Basket | Guest/account content, conditional edits, merge coordinator and review projection. | Merge identity/outcome and source revisions; recover uncertain saving before retiring the guest basket. |
| SVC-006 Ordering / promotions | Purchase admission, accepted terms, quantity-claim authority, cancellation coordination and promotion rules/usage. | Purchase/resolution history, guarded claims, code capacity and reliable handoffs. Distinct context models share this deployment responsibility. |
| SVC-007 Payments | Payment evidence, proposal/approval, refundable-capacity guard, test execution and reconciliation. | Bound financial operations and external outcomes; ordinary versus qualified compensation authority stays distinct. |
| SVC-008 Fulfillment | Quote adapter/simulator, packing/cancellation serialization, parcels, handover/tracking and investigations. | Physical progress, conditional change guards and evidence history; label creation cannot mark dispatch. |
| SVC-009 After-sales | Request eligibility, inspection, exchange quote, remedy coordinator and saleability decision. | Case/claim lineage, inspection/quote history and separate stock/money/dispatch progress. |
| SVC-010 Notifications | Recipient/preference resolution, milestone delivery, private sample inbox and channel reconciliation. | Scoped notification intent, duplicate handling and actual delivery attempts; no commerce authority. |

Logical components may use branch-selected patterns. Background processing remains owned by the service whose records it changes; a separate worker process does not gain cross-service data permissions. Read models, reliable-publication records and scheduled reconciliation are components rather than additional approved business services.

## Deployment and route constraints

- Independently version/build/release each service while preserving compatible contracts. A monorepo does not create a shared runtime or shared domain-code dependency.
- Keep the storefront separate from the staff experience logically; a shared frontend artifact or separate artifacts is a branch deployment choice. Normal staff sign-in remains dedicated, with one role-based staff workspace.
- Publish only required external routes. Browser-to-service routing or a thin edge intermediary is a branch choice; neither may become an alternative authorization or business-policy authority. Internal credentials never reach the browser.
- Demonstration branch choice, December 2026: a thin gateway sits between the two web experiences and the services. The experiences forward service calls to it; it routes each call to its owner, admits only calls carrying the experiences' entry credential, limits each visitor per minute and records correlated traces. Services still refuse calls that bypass it and still make every identity and authorization decision themselves. On free hosting the gateway and services keep public addresses that refuse strangers, apps sleep when idle, and floods are only stopped inside the gateway; private networking and an edge filter need paid hosting.
- Private service storage may share infrastructure only with separate owner credentials and enforced access isolation. Each owner migrates/exports/restores its own records. No shared application credential or foreign private-table query is permitted.
- Payment/shipping callbacks enter only their relevant integration owner, validate origin/evidence, then cause owner-controlled state transitions. Synthetic shipping/inbox behavior remains clearly labeled.
- Durable operation/publication/reconciliation records survive process sleep/restart. A timer need not be a continuously running worker, but delayed scheduling cannot make an expired hold valid or an expired visit accessible.

## Failure boundaries and resource feasibility

Catalog/keyword browsing can remain usable when semantic interpretation is unavailable; payment uncertainty must instead block new financial effects. A reachable frontend shows project/source links and factual backend status when commerce cannot run. Demo startup uses the confirmed busy/retry behavior and does not queue new visitors invisibly.

The branch must map these logical responsibilities to actual resources, secure connectivity, storage limits, worker wake behavior and measured quotas before deployment approval. Ten services do not imply ten approved provider instances or a demonstrated free-hour budget. Idle sleep is allowed, the startup target is 60 seconds, and three simultaneous isolated visitors is a verification target rather than a hard cap. Strict $0/no-card constraints and the deferred proof remain unchanged.

See [operational qualities](operations-observability-and-quality.md), [reliability](messaging-reliability-and-recovery.md) and the [architecture completion review](architecture-review-and-completion.md). This document specifies a logical deployment view, not running infrastructure.
