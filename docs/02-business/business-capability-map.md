# Business capability map

Version 0.1 | October 2026 | Status: accepted scope mapped to actors, journeys, policy sources and remaining business work; no implementation completion claimed.

## Scope and identifiers

This map reuses CAP-001 through CAP-010 from the [complete-demonstration acceptance catalog](product-specification.md#acceptance-catalog-for-the-complete-demonstration). It creates no new release capability identifiers or service decomposition. The [role/interaction matrix](../05-experience/role-and-interaction-coverage.md) retains action-level detail; the [business review](business-review-and-open-decisions.md) distinguishes confirmed policy from incomplete task/contract/screen work.

| Existing capability | Business goal and actor | Principal journeys | Policy / remaining work |
| --- | --- | --- | --- |
| CAP-001 | Recruiter enters labeled sample access or chooses guest/guide/project links. | [BW-001](../04-workflows/journeys/bw-001.md) | Login-first entry confirmed; exact credentials, copy and guide presentation are design content. |
| CAP-002 | Guest/customer proves ownership; staff obtain only authorized access/actions. | [BW-002](../04-workflows/journeys/bw-002.md), [BW-003](../04-workflows/journeys/bw-003.md) | Account/guest/staff proof and different refund approver confirmed. Staff lifecycle now includes controlled other-staff role/suspension actions; proof/security limits and owner recovery remain open. |
| CAP-003 | Shopper chooses a variant, reviews/merges basket; administrator maintains catalog/stock. | [BW-003](../04-workflows/journeys/bw-003.md), [BW-004](../04-workflows/journeys/bw-004.md), [BW-005](../04-workflows/journeys/bw-005.md) | Draft/active/archive lifecycle and administrator-only ordinary receipts/corrections confirmed. Exact sample catalog content and detailed forms remain. |
| CAP-004 | Guest/verified customer confirms reviewed purchase with coherent stock, promotion and payment outcomes. | [BW-006](../04-workflows/journeys/bw-006.md) | Holds, uncertainty/late recovery and zero total confirmed. Discount/tax rounding, allocation, admitted promotion terms and first-exchange valuation now selected; exact contracts and remaining case policies still need review. |
| CAP-005 | Permitted operations/admin packs and dispatches the remaining original purchase with truthful tracking. | [BW-007](../04-workflows/journeys/bw-007.md) | One parcel, recorded handover and test/simulator distinction confirmed; shipping content/evidence/correction details remain. |
| CAP-006 | Customer requests eligible cancellation/return/exchange/delivery remedy; staff inspect, prepare and authorize within role limits. | [BW-008](../04-workflows/journeys/bw-008.md), [BW-009](../04-workflows/journeys/bw-009.md), [BW-010](../04-workflows/journeys/bw-010.md), [BW-011](../04-workflows/journeys/bw-011.md), [BW-012](../04-workflows/journeys/bw-012.md) | Confirmed windows/conditions/refund authority preserved. Eligible unresolved-payment cancellation pauses fulfillment while reconciling. Exchange settlement follows DEC-163; DEC-169/170 fix non-saleable hold and partial missing-content remedies. Factual corrections, replacement-parcel/mixed-remedy lineage and remaining case policies require review. |
| CAP-007 | Shopper finds products through strict-filter discovery with truthful explanations/fallback. | [BW-004](../04-workflows/journeys/bw-004.md) | Core search policy confirmed; sample vocabulary, ties and evaluation fixtures remain design/evaluation work. |
| CAP-008 | Customer receives factual progress and permitted messages; can mute commerce email. | [BW-013](../04-workflows/journeys/bw-013.md) | Milestones, private sample inbox and separate proof messages confirmed. DEC-167/168 select account-wide customer/per-order guest scope and pre-send/no-backlog policy; recipient changes and concrete contracts remain. |
| CAP-009 | Recruiter explores isolated personas and seeded scenarios, resets only their visit and respects expiry. | [BW-001](../04-workflows/journeys/bw-001.md) and supported commerce journeys | Persona counts, isolation and lifetime confirmed; exact scenario content, activity/retirement policy and guide remain. |
| CAP-010 | Recruiter gets usable startup/status and truthful capacity/dependency feedback. | [BW-001](../04-workflows/journeys/bw-001.md) | 60-second/three-visitor verification targets and busy/retry behavior confirmed; measured feasibility belongs to deferred hosting proof. |

## Business responsibilities

Customer storefront and shared staff workspace remain distinct experiences. Business policies specify actors, eligible actions, preconditions, decisions, consequences and outcome meanings. The [adopted architecture](../06-architecture/README.md) maps those responsibilities to owners without replacing policy with technical mechanisms.

Normal accounts and optional synthetic access are both in scope. Guest browsing, complete post-purchase scope and all confirmed roles remain in the full recruiter release; phased delivery must report incomplete capabilities honestly. No external EDI trading-partner integration, real payment/delivery or additional warehouse is introduced.

## Business review order

Complete the [administration/stock policies](administration-and-stock-policies.md), [money/cancellation policies](money-allocation-and-cancellation-policies.md) and remaining material decisions in the [review register](business-review-and-open-decisions.md). Update affected domain/workflow/permission/screen and acceptance sources together. Detailed data/API/event schemas, branch implementation choices and actual hosting evidence remain separate work.
