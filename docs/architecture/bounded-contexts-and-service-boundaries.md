# Bounded contexts and service boundaries

Version 0.1 | October 2026 | Status: shared context/service grouping and ownership baseline adopted under DEC-153 through DEC-155; detailed contracts, implementation and deployment remain unverified.

## Purpose and decision status

This baseline translates NexShop's accepted workflows into business-model boundaries, independently deployable service responsibilities and authoritative ownership. DEC-153 through DEC-155 adopt the twelve-context/ten-service grouping and the ownership/coordination assignments below. Existing policy gaps, detailed models and contracts remain unfinished.

DDD, microservices and explicit service-owned data remain confirmed under [DEC-152](../project/decisions-and-open-questions.md#confirmed-decisions). Internal component architecture remains a branch decision. The [system context](system-context.md) is the outside view; this document records the adopted responsibilities inside it. The [business-area catalog](../domains/domain-catalog.md) groups source documentation rather than prescribing deployments.

The BC and SVC assignments below are **adopted as the shared responsibility baseline**, including coordination and data ownership. DEC-153 / PQA-166 keeps catalog and discovery together; DEC-154 / PQA-167 keeps ordering and promotions together; DEC-155 / PQA-168 adopts the remaining map. Accepted behavior remains authoritative in the linked journey/domain records. This acceptance adds no business role, deletion/publication policy, privileged override, financial exception or recovery authority. It does not approve unfinished algorithms, schemas, contracts or hosting resources.

## Boundary method

Group concepts whose business meaning, lifecycle and consistency needs belong together. Separate a shopping intention from an accepted purchase, a stock promise from a payment outcome, and a refund approval from financial completion. Give every authoritative fact one owner; other components keep references or explicitly identified read copies.

A bounded context defines a model and its language; a service is an independently deployable responsibility. The adopted baseline has twelve contexts grouped into ten independently deployable service responsibilities. Catalog/discovery and ordering/promotions each share a service boundary for the reasons below. These are accepted logical boundaries, not a proven $0 footprint or approval of ten provider resources. Later boundary changes require an updated shared decision rather than a silent branch-specific split or merge. There is no automatic rule that a documentation area, context, screen or worker needs its own runtime.

## Context and service map

| Context | Model responsibility and important distinctions | Service | Why this boundary |
| --- | --- | --- | --- |
| BC-001 Access and identity | Normal accounts, verified identity/proof, staff roles/factors and scoped guest access proof. Authentication is not ownership of every order. | SVC-001 Access | Identity and credential lifecycles differ from purchase and case lifecycles. |
| BC-002 Demonstration | Visit lifetime, synthetic persona linkage, start/reset/retirement progress and guide progress. Demo is a mode using existing business roles. | SVC-002 Demonstration | Isolated sample lifecycle must not become normal account administration or uncontrolled commerce-data access. |
| BC-003 Catalog | Products, variants, categories, attributes and current catalog prices. A current price is not an accepted purchase price. | SVC-003 Catalog and discovery | Keep product meaning and variant identity authoritative in one place. |
| BC-004 Discovery | Query interpretation, confirmed filters, matching-variant selection, ranking and catalog-backed explanations. Search results are read views, not stock promises. | SVC-003 Catalog and discovery | Initially place closely related product/query models together; retain a distinct read model and vocabulary. A later separation requires revisiting the shared boundary decision. |
| BC-005 Inventory | Single-location stock, saleable quantity, holds/allocations, releases and recorded adjustments. Receipt/inspection alone does not imply resale stock. | SVC-004 Inventory | One owner must protect competing stock commitments for checkout and replacements. |
| BC-006 Basket | Guest/account shopping intent, requested quantities, merge identity/version and outcome. Basket quantities neither reserve stock nor freeze prices. | SVC-005 Basket | Basket continuity and retry/merge behavior have a different lifecycle from purchase admission. |
| BC-007 Ordering | Accepted purchase terms, ownership/linking, purchase-unit entitlement/adjustment history, admission and cancellation coordination. An accepted order is distinct from verified payment or dispatch. | SVC-006 Ordering and promotions | Keep the purchase snapshot and its permitted changes coherent; coordinate rather than claim ownership of money, stock or shipping evidence. |
| BC-008 Promotions | Administrator-managed code rules, admission eligibility, limited-use holds/consumption and accepted discount references. Refunds do not restore consumed uses. | SVC-006 Ordering and promotions | Co-locate promotion admission with purchase admission initially because of their shared checkout deadline and accepted allocations. Preserve explicit internal ownership; this does not make inventory admission a local transaction. |
| BC-009 Payments and refunds | Verified test payment evidence, refund proposal/approval, execution, financial adjustment history and reconciliation. Approval and completion remain separate. | SVC-007 Payments | Keep captured/refunded value and duplicate protection under one financial owner. |
| BC-010 Fulfillment and delivery | Delivery quotes/source, parcel preparation, packing/handover/tracking evidence and delivery investigations. Label creation is not dispatch. | SVC-008 Fulfillment | The owner of physical progress must establish the packing/dispatch facts used by other workflows. |
| BC-011 After-sales | Return/exchange requests, inspection, accepted replacement quote and remedy coordination, including remedies after confirmed delivery loss. Case eligibility is not money or stock completion. | SVC-009 After-sales | Keep post-purchase case decisions together while obtaining authoritative purchase, delivery, stock and financial facts from their owners. |
| BC-012 Customer notifications | Milestone-to-recipient mapping, commerce-email preferences, notification attempts and private synthetic message presentation. Sending cannot create commerce completion. | SVC-010 Notifications | Channel attempts and recipient preferences have their own lifecycle; notification failure must not rewrite the business outcome. |

Context/service names and identifiers identify the adopted responsibility baseline, not source folders, hostnames, APIs, database schemas or final aggregate designs. Catalog editing, staff management and stock adjustment actions remain limited by the existing [permission matrix](../security/role-permission-matrix.md) and workflow gaps.

## Service relationship diagram

```mermaid
flowchart LR
    Catalog["SVC-003 Catalog / discovery"] -->|"Current product / price facts"| Ordering["SVC-006 Ordering / promotions"]
    Basket["SVC-005 Basket"] -->|"Reviewed shopping intent"| Ordering
    Ordering -->|"Stock admission requests"| Inventory["SVC-004 Inventory"]
    Ordering -->|"Payment / refund coordination"| Payments["SVC-007 Payments"]
    Ordering -->|"Eligible purchase / cancellation coordination"| Fulfillment["SVC-008 Fulfillment"]
    AfterSales["SVC-009 After-sales"] -->|"Purchase entitlement checks"| Ordering
    AfterSales -->|"Replacement / resale requests"| Inventory
    AfterSales -->|"Refund / extra payment requests"| Payments
    AfterSales -->|"Delivery evidence / replacement dispatch"| Fulfillment
    Payments -->|"Verified financial milestones"| Notifications["SVC-010 Notifications"]
    Fulfillment -->|"Recorded delivery milestones"| Notifications
    Demo["SVC-002 Demonstration"] -->|"Visit / synthetic persona linkage"| Access["SVC-001 Access"]
```

Arrows identify selected business relationships and requested facts/work; they do not specify call order, source dependencies, synchronous transport or message schemas. Responses, failures and additional relationships are summarized below rather than all drawn. Every service must enforce the applicable identity, customer ownership and visit scope; the Access/Demonstration edge does not grant those services blanket commerce permissions. Ordering and After-sales also supply their recorded milestones to Notifications.

## Authoritative data and decision ownership

The adopted owners below control updates through their later specified contracts. Other services cannot read/write their private storage. Shared database hosting remains permitted only with isolated ownership and credentials. Read copies must identify their source and cannot authorize consequential changes solely from stale projections.

| Business fact or decision | Owner | Consumers and ownership limit |
| --- | --- | --- |
| Identity, verified email, staff role/factor and proof purpose/result | Access | Commerce owners use validated identity/scope evidence and still enforce action, resource ownership and current state. Access does not approve a refund. |
| Visit validity, synthetic persona membership and reset/retirement progress | Demonstration | Every owner scopes sample records and work to the authorized visit. Initialization and cleanup use owner-controlled operations, never shared database credentials or real staff invitations. |
| Product/variant identity, current price and catalog attributes | Catalog and discovery | Basket, Ordering and After-sales obtain current facts. Historical accepted prices remain with the purchase/quote owner. Discovery owns derived search views, not stock or accepted totals. |
| Stock balance, available quantity, hold/commit/release and resale adjustment | Inventory | Ordering and After-sales request allocations. After-sales supplies inspection/resale decisions; Inventory records an eligible adjustment without treating every accepted return as saleable. |
| Basket contents and successful merge outcome | Basket | Sign-in triggers a merge using Access identity evidence. Checkout cannot proceed while an uncertain/failed merge is unresolved; retries cannot add the guest quantities twice. |
| Accepted order terms, address, line quantities and discount/tax/delivery component snapshot | Ordering and promotions | Financial, fulfillment and case owners refer to the accepted purchase rather than recompute historical prices. Allocation/rounding follows DEC-159/160/162/163; execution lineage/contracts remain OPEN-005/014. |
| Purchase-unit eligibility/admission history across cancellation and post-purchase claims | Ordering and promotions | Adopted responsibility for guarding competing/overlapping requests. After-sales owns case/inspection records; Fulfillment owns packing/dispatch evidence. Exact admission/finalization/release and replacement lineage need design; this table does not claim an atomic cross-service check. |
| Promotion rules and reserved/consumed global redemption capacity | Ordering and promotions | The promotion context is the internal authority. Checkout uses its accepted result; catalog/search and later refunds cannot rewrite code usage. DEC-164 fixes admitted eligibility and the capacity floor; concurrent edit/admission contracts remain OPEN-014. |
| Payment evidence, financial references, refund proposal/preparer/approver and actual refund outcome | Payments | Ordering/After-sales establish the permitted business reason and eligible purchase/case terms. Payments rechecks authorized amount, distinct approver and remaining financial capacity. Neither a request nor an approved proposal proves refund completion. |
| Packing start, parcel/handover/tracking evidence and loss/non-receipt finding | Fulfillment | Ordering needs current evidence for cancellation; After-sales needs it for case windows/remedies. Customer claims do not themselves establish loss. Shipment timing corrections remain OPEN-007. |
| Return/exchange authorization, handover/receipt/inspection, saleability decision, quote and selected remedy progress | After-sales | Distinguish case decisions from Inventory adjustments, Payments approvals/outcomes and Fulfillment dispatch. For delivery loss, consume the recorded finding before coordinating a remedy; do not repeat the investigation decision. |
| Commerce-email preference, recipient-scoped messages and actual channel attempt/result | Notifications | Identity proof codes remain issued/validated by Access. Notifications can deliver a purpose-bound request or synthetic sample message but cannot verify a code, expose normal codes in a sample inbox or infer payment success from an email. |

Amounts/currency, quantity/unit, party, item, order and shipment semantics will be aligned with the selected UBL 2.4 reference in the [shared dictionary/contract work](../data-and-contracts/README.md). These are conceptual responsibilities, not invented columns, JSON schemas, UBL documents or final aggregate boundaries.

## Relationship and contract expectations

| Relationship | Authoritative exchange to design | Boundary to retain |
| --- | --- | --- |
| Access with all commerce owners | Identity, verification, role and authorized proof scope; owner-controlled order-email lookup/association where guest proof needs it. | No order-reference-only access. Orders own account linking; successful linking invalidates old guest access through coordinated revocation. The exact protocol is not selected. |
| Demonstration with all sample-data owners | Scoped initialization/readiness, persona linkage and retirement progress. | No direct seeding/deleting another service's records, global override or automatic replay of commerce actions. Partial initialization/expiry handling remains OPEN-002/009. |
| Catalog/discovery with Inventory and checkout | Product facts and explicitly sourced availability views; current admission facts at purchase commitment. | Displayed availability is informative; only Inventory can allocate. Search preserves hard filters and labeled fallback regardless of deployment grouping. |
| Basket with Ordering | Recoverable checkout input tied to the reviewed basket/version. | Basket is preserved after rejected admission; no stock or promotion held merely by browsing/adding items. Exact snapshot/clear behavior needs its own contract. |
| Ordering with Inventory, Payments and Fulfillment | Admission, allocation evidence, verified financial outcome and current cancellation/packing boundary. | No distributed database transaction assumed. Unknown payment is reconciled before another payment; cancellation and packing require an explicit competing-action protocol. |
| After-sales with Ordering, Inventory, Payments and Fulfillment | Eligible-unit claims, inspection/quote facts, replacement allocation, extra payment/refund evidence and dispatch eligibility. | No inspection-implies-restock, refund-approved-implies-completed, or expired-hold-implies-case-closed shortcut. |
| Business owners with Notifications | Recorded milestones, authorized recipient references and factual outcome updates. | Reliable publication, duplicate protection and preference/recipient rules need contracts; channel failure cannot roll back the business outcome. |

JSON remains the selected service exchange format. Immediate decisions versus asynchronous updates, publication/consumption mechanisms, versioning, trust/authentication, errors, timeouts and retry behavior remain later shared contract/foundation work. This map does not select a universal orchestration engine, gateway, event broker, shared library or deployment provider.

## Journey ownership and coordination

Every journey below already has an authoritative business specification. The coordinator column records the adopted responsibility for tracking overall progress; it does not transfer a participant's authoritative decisions or add staff authority.

| Journey and authoritative workflow | Coordinator and participants | Important handoff / unresolved detail |
| --- | --- | --- |
| [BW-001: demonstration](../workflows/journeys/bw-001.md) | Demonstration; Access and all owners of seeded sample records, plus Notifications. | Ready only after required scoped participants are ready. Keep two-hour idle/one-day maximum lifetime, own-reset isolation and the unverified 60-second startup target. |
| [BW-002: identity and ownership](../workflows/journeys/bw-002.md) | Access for account/proof; Ordering for order linking; Basket for its merge. | Identity verification is evidence, not automatic order attachment. Linking/proof invalidation and merge completion need owner handoffs. |
| [BW-003: staff and management](../workflows/journeys/bw-003.md) | Access for staff setup; each business owner for its management task. | One role-based staff workspace is not a single business service. Product/variant, price, stock, promotion and staff lifecycle gaps remain explicit. |
| [BW-004: product discovery](../workflows/journeys/bw-004.md) | Catalog and discovery; Inventory supplies availability facts. | Variant price basis, hard filters, clarification, explanations and sorting remain accepted rules; exact ranking/evaluation remains OPEN-008. |
| [BW-005: basket continuity](../workflows/journeys/bw-005.md) | Basket; Access for sign-in scope and Catalog/Inventory for review facts. | Save merge once, preserve unavailable/short lines and block checkout until unresolved merge is reconciled. |
| [BW-006: checkout/payment](../workflows/journeys/bw-006.md) | Ordering and promotions; Catalog, Basket, Inventory, Payments and Fulfillment quotes. | Shared fixed 15-minute admission deadline; all-or-nothing outcome, zero-total path and late stock/promotion recovery require detailed sequences. Co-location does not solve cross-service admission. |
| [BW-007: fulfillment/tracking](../workflows/journeys/bw-007.md) | Fulfillment; Ordering, Inventory and Payments provide eligibility/commitment facts. | One original parcel; handover establishes dispatch. Inventory consumption and cancellation/packing competition need explicit design. |
| [BW-008: cancellation](../workflows/journeys/bw-008.md) | Ordering; Fulfillment supplies cutoff facts, Inventory releases eligible allocations, Payments handles proposed refunds. | Selected quantities preserve the remaining purchase. Confirmed cancellation and completed refund are separate outcomes. |
| [BW-009: returns/inspection](../workflows/journeys/bw-009.md) | After-sales; Ordering, Fulfillment, Inventory and Payments. | Guard eligible units, inclusive request deadline and timely return handover; saleability/restock and refund approval stay separate. |
| [BW-010: exchanges](../workflows/journeys/bw-010.md) | After-sales; Catalog, Ordering, Inventory, Payments and Fulfillment. | Accepted quote/inspection precede stock hold. Preserve 15-minute extra-payment hold, applicable 24-hour refund-approval hold and late-extra-payment compensation boundary. |
| [BW-011: delivery problems](../workflows/journeys/bw-011.md) | Fulfillment for investigation/finding; After-sales for subsequent remedy coordination. Ordering, Inventory and Payments participate. | Distinguish claim from confirmed loss; store-covered same-item replacement or eligible refund, with staff review of late arrival and duplicate-remedy protection. |
| [BW-012: refunds](../workflows/journeys/bw-012.md) | Payments for proposal/approval/execution/reconciliation; Ordering or After-sales supplies eligible reason/value. | Ordinary approval needs a different administrator identity. Narrow technical compensation remains limited to already accepted cases; no generic automatic-refund permission. |
| [BW-013: notifications](../workflows/journeys/bw-013.md) | Notifications; authoritative business owner supplies each milestone, Access supplies purpose-bound delivery requests. | In-app progress remains factual; separate commerce mute preferences from requested verification/recovery, and synthetic inbox from normal delivery. |

For cross-boundary cases, the initiating owner tracks incomplete progress and requests reconciliation from the actual decision owner. A timeout is not evidence of failure or permission to repeat financial/stock effects. Detailed sequence diagrams, duplicate/concurrent handling and compensation protocols are still required; accepting coordination ownership does not complete those designs.

The [checkout and payment collaboration draft](checkout-and-payment-collaboration.md) expands the BW-006 handoff into three sequence views and recovery checkpoints. It advances BND-002/003 without closing detailed guard/contract work or the remaining checklist gates.

The [complete architecture draft and coverage review](architecture-review-and-completion.md) now links all journey collaborations, model/consistency guards, reliability, trust and operational views. Architecture writing is complete as a first draft; detailed review, policy/contract inputs and execution gates remain separate.

## Material review points and existing blockers

| Review point | Accepted responsibility or remaining work | Source / specification blocked |
| --- | --- | --- |
| BND-001 Context-to-service grouping | Resolved at baseline level by DEC-153 through DEC-155: twelve contexts / ten services, including catalog with discovery and ordering with promotions. Any later split/merge needs shared review; hosting fit is still BND-006. | [Domain catalog](../domains/domain-catalog.md), ARC-001/002/010; service responsibility baseline. |
| BND-002 Purchase-unit and financial authority | DEC-155 adopts Ordering's shared claim/admission responsibility and Payments' cumulative financial guard, with case-specific decisions retained by After-sales/Fulfillment. Exact reservation/finalization and prior-remedy lineage are unfinished. | OPEN-004/005/006/007/014 and GAP-EXP-003/004/008; aggregate/invariant and recovery contracts. |
| BND-003 Cross-boundary coordinators | DEC-155 adopts checkout/cancellation under Ordering, investigation under Fulfillment, remedy under After-sales and financial execution under Payments. Define the cancellation/packing conflict protocol and uncertain/partial outcomes. | BW-006 through BW-012; OPEN-004/005/006/007; collaboration/sequence design. |
| BND-004 Identity and demonstration lifecycle | Define scoped proof/link revocation, sample initialization/expiry/reset contracts and authority for controlled staff recovery. No new bypass is selected. | OPEN-001/002/009/011/012/013 and GAP-EXP-002/005/007; security, experience and service contracts. |
| BND-005 Remaining workflow/data detail | Finish management workflows, evidence/corrections, money allocations, query evaluation, message recipient/preference mappings and UBL concepts/constraints. | GAP-EXP-001 through GAP-EXP-009 and OPEN-003/008/014/015/016; affected workflow, dictionary and screen/contract specifications. |
| BND-006 Deployment feasibility | Measure whether the reviewed service grouping can fit strict $0/no-card hosting, three simultaneous isolated visits and the 60-second startup target. Ten adopted service boundaries do not mean ten approved hosts or a verified running-hour/resource budget. | VERIFY-001 through VERIFY-010 and OPEN-009; deferred hosting proof. Do not silently replace microservices with one process or reduce accepted scope to fit a candidate host. |

These review points reference existing gaps instead of reopening settled shopping policies. Engineering mechanisms can be designed under those policies; ask for a product decision only if the design would change accepted behavior, permissions, cost constraints or scope.

## Review checklist and next documents

- [x] Adopt the context/service grouping and authoritative ownership baseline under DEC-153 through DEC-155 / PQA-166 through PQA-168.
- [x] Adopt the BW-001 through BW-013 coordinator/participant assignments under DEC-155 / PQA-168; existing rules and permissions still apply.
- [ ] Review the drafted conceptual model, purchase-unit/financial guards and cancellation/packing protocol; finalize dependent data/policy/contracts.
- [ ] Review the drafted collaboration/recovery package for every principal journey and finalize its concrete interface contracts and policy inputs.
- [ ] Complete shared glossary, UBL mappings and data/API/event/authorization/error/version contracts from those reviewed boundaries.
- [ ] Resolve affected workflow/screen gaps before prototype design; incorporate prototype findings and complete/review required specifications before application coding under DEC-150.
- [ ] Verify implementation isolation, contracts and recovery through executed tests later; perform the deferred hosting proof separately before claiming deployment suitability.

The checked items record explicit acceptance of the boundary/ownership baseline, not completion inferred from a link or diagram check. The remaining checklist items stay open. This document produces no code, API schema, database structure, application test, service instance or deployment.
