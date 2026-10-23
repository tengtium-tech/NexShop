# Role and interaction coverage

Version 0.1 | October 2026 | Status: shared coverage draft for review; workflow and prototype gaps remain.

## Purpose and authority

Connect every accepted user capability to an entry point, permitted interaction, system response, business outcome and existing workflow. This is the coverage map for the UI/UX preparation work, not a replacement for the detailed business rules or a declaration that the application specification is complete.

Read this map with the [role-permission matrix](../security/role-permission-matrix.md), [screen and navigation catalog](screen-and-navigation-catalog.md), [business rules](../business/business-rules.md) and [individual workflows](../workflows/journeys/README.md). INT identifiers describe interactions, PERM identifiers describe the corresponding authorization checks, and SCR identifiers describe proposed screen families. These identifiers are documentation references, not API or database identifiers.

## Actors and access states

| Actor | Interaction scope |
| --- | --- |
| Guest shopper | Public shopping and guest checkout; access to an unlinked purchase requires its stored-email proof. |
| Registered customer | Public shopping plus the account's own purchases and cases; verified email gates account checkout and guest-order linking. |
| Operations staff | Authorized fulfillment and post-purchase work, refund preparation and separate resale checks. |
| Store administrator | Permitted operations plus catalog, prices, stock, promotions, staff access and different-identity refund approval. |

Demonstration access is a mode using these roles inside one isolated visit, not an additional business permission role. The two customer personas and two administrator personas are distinct identities within their existing roles. An unverified customer, an invited staff member and a person recovering a factor are access states, not new roles. Staff identity does not automatically grant access to customer-account journeys as that customer.

Payment, shipping and email providers and background processing supply system facts; they are not human dashboard roles. Deployment ownership, global secrets and last-administrator recovery do not become storefront permissions.

## Coverage labels

- **Documented:** an explicit main business interaction and its principal restrictions exist in the linked sources. This does not mean its screen design, detailed contracts or tests are complete.
- **Partial:** the capability or authority is accepted, but its full task flow, permissions, inputs or outcomes need further specification.
- **Missing:** a required procedure has no usable normal flow yet; its existence is recorded as a gap rather than invented here.

Screen names and groupings are proposed design organization. The separate customer experience, dedicated normal staff sign-in and one staff workspace with role-based sections are confirmed under DEC-148 and DEC-149.

## Shopping and account interactions

| ID | Actor, goal and proposed entry | Action, system response and resulting outcome | Sources | Coverage and remaining detail |
| --- | --- | --- | --- | --- |
| INT-001 | Guest/customer: browse products; SCR-005 | Open the catalog and inspect available sample products; show fictional-product labels and current catalog facts without reserving stock. | [BW-004](../workflows/journeys/bw-004.md), FR-CAT-001 through FR-CAT-006 | Documented; exact sample content and screen detail remain GAP-EXP-001/006/009. |
| INT-002 | Guest/customer: find products; SCR-005 | Enter a query, review/edit filters, clarify ambiguity and change sorting; show qualifying variants, catalog-backed explanations, labeled fallback or an explained no-match result. | [BW-004](../workflows/journeys/bw-004.md), [search requirements](../domains/search-and-discovery.md#requirements) | Documented; query judgments, thresholds and presentation remain GAP-EXP-006/009. |
| INT-003 | Guest/customer: choose a sellable variant; SCR-006 | Select options; show the matching variant identity, price and availability and preserve that choice into the basket. Unavailable stock does not become purchasable. | [BW-004](../workflows/journeys/bw-004.md), FR-CAT-001 through FR-CAT-004 | Documented; exact attributes/assets remain GAP-EXP-001/006. |
| INT-004 | Guest/customer: prepare a basket; SCR-007 | Add, edit or remove requested quantities; show shopping intent and current review information. Basket actions do not reserve stock, promotion use or accepted prices. | [BW-005](../workflows/journeys/bw-005.md), FR-INV-005 | Partial; detailed ordinary basket operations, validation and persistence outcomes remain GAP-EXP-005/006/008. |
| INT-005 | Guest: create an account; SCR-002 | Submit registration information; establish the account journey and show that email verification is still required for account checkout/linking. Exact registration failure handling is not inferred. | [BW-002](../workflows/journeys/bw-002.md), FR-ACC-003/011/014 | Partial; account forms, proof/session limits and detailed outcomes remain GAP-EXP-005/006. |
| INT-006 | Customer: sign in; SCR-001 | Provide email/password; show the confirmed sign-in result and account state. Successful sign-in may start basket merging; it does not verify email or place an order. | [BW-002](../workflows/journeys/bw-002.md), FR-ACC-014/016 | Documented; session/error details remain GAP-EXP-005/006. |
| INT-007 | Customer: verify account email; SCR-003 | Enter purpose-specific emailed proof; show verified status only after valid proof. Permit account checkout/linking only after the gate is met. | [BW-002](../workflows/journeys/bw-002.md), FR-ACC-011/023 | Documented; code timing, attempt and resend rules remain GAP-EXP-005. |
| INT-008 | Customer: recover a password; SCR-004 | Request recovery and enter the account-email code before choosing a new password; show the actual recovery outcome without treating the code as staff-factor recovery. | [BW-002](../workflows/journeys/bw-002.md), FR-ACC-017 | Partial; session invalidation and proof/error rules remain GAP-EXP-005/006. |
| INT-009 | Verified customer: link guest orders; SCR-012 | Review eligible same-email guest orders and explicitly choose which to link; show confirmed linkage and require account access for those orders afterwards. | [BW-002](../workflows/journeys/bw-002.md), FR-ACC-009/021 | Partial; detailed eligibility, competing requests and presentation remain GAP-EXP-005/006/008. |
| INT-010 | Customer signing in: review merged basket; SCR-007 | Combine matching quantities once and save before retiring the guest basket; flag shortages/unavailable variants, reconcile uncertain saves and block checkout until a failed merge is resolved. | [BW-005](../workflows/journeys/bw-005.md), FR-ACC-040 through FR-ACC-046 | Documented; operation contracts and recovery presentation remain GAP-EXP-005/006/008. |

## Purchase and post-purchase interactions

Guest actions below require the applicable guest-order proof; customer actions require the owning account. The same business deadlines and quantity restrictions apply to both access paths.

| ID | Actor, goal and proposed entry | Action, system response and resulting outcome | Sources | Coverage and remaining detail |
| --- | --- | --- | --- | --- |
| INT-011 | Guest/verified customer: confirm a purchase; SCR-008 | Enter eligible synthetic delivery information, review test/simulated services, one promotion, prices and illustrative tax, then confirm. Admit stock/promotion capacity together or explain rejection and preserve the basket; zero-total acceptance has no provider charge. | [BW-006](../workflows/journeys/bw-006.md), [checkout requirements](../domains/checkout-and-payments.md#requirements) | Partial; exact input/quote validation and monetary allocations remain GAP-EXP-004/006/008. |
| INT-012 | Purchaser: follow payment resolution; SCR-009 | View actual pending, verified, declined or uncertain outcomes. A definitive decline permits fresh checkout review/new confirmation; uncertainty is reconciled before another payment. Late success follows accepted recovery/compensation rules. | [BW-006](../workflows/journeys/bw-006.md), FR-CHK-007 through FR-CHK-014 | Documented; complete state/error contracts remain GAP-EXP-004/006/008. |
| INT-013 | Guest: access an unlinked order; SCR-010 | Enter order reference and stored-email code; grant only the verified order scope. Linked orders require the owning account instead. | [BW-002](../workflows/journeys/bw-002.md), FR-ACC-007/008/021 | Documented; proof duration and session/error rules remain GAP-EXP-005/006. |
| INT-014 | Purchaser: follow a purchase; SCR-011 | Open authorized order/case detail; show accepted terms, remaining quantities, financial and fulfillment progress separately. Account history lists that customer's purchases; guest proof does not create an account-wide history. | [BW-007](../workflows/journeys/bw-007.md), [BW-013](../workflows/journeys/bw-013.md), FR-ACC-007 | Partial; precise list/detail information and corrected tracking presentation remain GAP-EXP-003/006. |
| INT-015 | Purchaser: cancel eligible quantities; SCR-013 | Select all or part of the eligible purchase. Before packing, apply the self-service rule; later pre-dispatch requests enter staff review. Show cancellation and any pending refund as separate outcomes. | [BW-008](../workflows/journeys/bw-008.md), [cancellation requirements](../domains/cancellation-and-refunds.md#requirements) | Partial; staff review authority and unit/component allocations remain GAP-EXP-003/004. |
| INT-016 | Purchaser: request a return or report a received-item fault; SCR-014 | Select eligible units/reason and submit within the applicable deadline; show the request, authorization/handover instructions and later inspection/result as distinct steps. Submission is not refund approval. | [BW-009](../workflows/journeys/bw-009.md), [return requirements](../domains/returns-and-exchanges.md#requirements) | Partial; evidence, instructions, exceptions and forms remain GAP-EXP-003/004/006. |
| INT-017 | Purchaser: resolve an exchange; SCR-015 | Choose a same-product variant and accept the eligible post-inspection quote; show stock holds, verified extra payment or approved difference refund separately from replacement dispatch. | [BW-010](../workflows/journeys/bw-010.md), [exchange requirements](../domains/returns-and-exchanges.md#requirements) | Partial; exact quote/tax allocations, destination and recovery presentation remain GAP-EXP-003/004/006. |
| INT-018 | Purchaser: report non-delivery; SCR-016 | Submit an authorized report within the delivered/non-delivered deadline; show investigation rather than automatic confirmed loss. Confirmed cases offer the established replacement/refund remedies. | [BW-011](../workflows/journeys/bw-011.md), [shipping requirements](../domains/shipping-and-fulfillment.md#requirements) | Partial; evidence, late-arrival resolution and remedy detail remain GAP-EXP-003/004/006. |
| INT-019 | Purchaser: follow notifications/change commerce-email preference; SCR-017 | View factual progress and milestone updates; mute commerce emails without hiding authoritative pages or requested proof/recovery messages. Guest preference scope is not silently treated as account-wide. | [BW-013](../workflows/journeys/bw-013.md), FR-NTF-001 through FR-NTF-009 | Partial; recipient/preference scope, queued messages, retention and unmute handling remain GAP-EXP-006/009. |

## Staff interactions

Operations staff and administrators use the same staff workspace and common task screens. Administrators receive the additional authorized sections. Staff access remains limited to the permitted store/workspace and action; hiding a menu is not the authorization check.

| ID | Actor, goal and proposed entry | Action, system response and resulting outcome | Sources | Coverage and remaining detail |
| --- | --- | --- | --- | --- |
| INT-020 | Invited staff member: activate access; SCR-019 | Follow an administrator invitation, set a password and enroll an authenticator before staff access becomes eligible. Invitation presence alone does not activate the role. | [BW-003](../workflows/journeys/bw-003.md), FR-ACC-020 | Partial; invitation proof/expiry and activation detail remain GAP-EXP-002/005. |
| INT-021 | Operations/administrator: sign in; SCR-018 | Use dedicated normal staff sign-in with password and authenticator; open only eligible sections of the shared staff workspace after successful proof. | [BW-003](../workflows/journeys/bw-003.md), FR-ACC-018, DEC-148/149 | Documented; session/error detail remains GAP-EXP-005/006. |
| INT-022 | Staff member/different administrator: recover a factor; SCR-020 | Use single-use recovery codes under the established proofs, or request controlled identity verification and different-administrator authorization for new enrollment. | [BW-003](../workflows/journeys/bw-003.md), FR-ACC-022/024 | Partial; controlled checks, code use and re-enrollment flow remain GAP-EXP-002/005. |
| INT-023 | Operations/administrator: fulfill an order; SCR-021 | Open authorized work, start packing, prepare the remaining purchase and record test/simulated handover/tracking evidence. One original-order parcel and dispatch-at-handover rules remain authoritative. | [BW-007](../workflows/journeys/bw-007.md), FR-SHP-006 | Partial; exact work-queue actions, shipping evidence and correction authority remain GAP-EXP-003/006. |
| INT-024 | Authorized staff: review a late cancellation request; SCR-021 | Review the pre-dispatch request and actual packing/dispatch state; show request, decision, cancelled quantities and financial follow-up separately. Exact decision authority remains unresolved. | [BW-008](../workflows/journeys/bw-008.md), FR-CAN-002/004/005 | Partial; OPEN-001/005 authority and review procedure remain GAP-EXP-003. |
| INT-025 | Operations/administrator: authorize and inspect returns/exchanges; SCR-023 | Review eligible requested units, authorize under policy and record physical receipt/inspection outcomes with audit. Neither inspection nor authorization completes a refund or makes goods saleable automatically. | [BW-009](../workflows/journeys/bw-009.md), [BW-010](../workflows/journeys/bw-010.md), FR-ACC-027 | Partial; inspection/evidence exceptions and receipt details remain GAP-EXP-003/004. |
| INT-026 | Operations/administrator: perform a resale check; SCR-024 | Record condition, saleability, quantity and staff identity; restock only eligible received goods once. This action does not grant general stock-adjustment powers to operations. | [BW-009](../workflows/journeys/bw-009.md), FR-ACC-026, FR-INV-012 | Documented; disposition and exact screen inputs remain GAP-EXP-003/006. |
| INT-027 | Operations/administrator: investigate non-delivery; SCR-022 | Review evidence and record an audited loss/non-receipt finding within scope; hand an eligible remedy to its separate stock/payment/approval workflow. | [BW-011](../workflows/journeys/bw-011.md), FR-ACC-029 | Partial; evidence and remedy/correction procedures remain GAP-EXP-003/004. |
| INT-028 | Operations/administrator: prepare a refund; SCR-025 | Identify eligible purchase/value, reason and existing adjustments; submit a proposal for a different administrator. Preparation is not approval or provider completion. | [BW-012](../workflows/journeys/bw-012.md), FR-RFD-001/003/004 | Documented; exact allocations and failure presentation remain GAP-EXP-004/006. |
| INT-029 | Different administrator: authorize a refund; SCR-026 | Review another identity's proposal and approve/reject it. Execute only the approved terms through the original test payment; show actual completion/failure/uncertainty separately. Self-approval is blocked even after role switching. | [BW-012](../workflows/journeys/bw-012.md), FR-ACC-010/012, FR-RFD-001 | Documented; financial contracts and screen details remain GAP-EXP-004/006/008. |

## Administrator management interactions

These accepted capabilities are not complete task workflows merely because a management screen is listed. They must not acquire undocumented deletion, publication, suspension or override behavior from a prototype.

| ID | Actor, goal and proposed entry | Action, system response and resulting outcome | Sources | Coverage and remaining detail |
| --- | --- | --- | --- | --- |
| INT-030 | Administrator: manage products/variants; SCR-027 | Review and maintain permitted catalog/variant information; preserve existing variant references and accepted purchases. Draft/active/archived lifecycle and reversible archive/restoration are selected under DEC-156; permanent deletion is excluded. | [BW-003](../workflows/journeys/bw-003.md), [WF-CAT-002](../domains/catalog-and-inventory.md#initial-journey-catalog) | Partial; dedicated task flows and exact actions are GAP-EXP-001. |
| INT-031 | Administrator: manage prices/catalog availability; SCR-028 | Review and change permitted current catalog information while retaining accepted purchase snapshots; shoppers review changed checkout prices. DEC-156 now defines lifecycle controls; exact screen/data validation remains. | [BW-003](../workflows/journeys/bw-003.md), FR-CAT-004, [catalog ownership](../domains/catalog-and-inventory.md#actors-and-ownership) | Partial; editing, availability and history behavior are GAP-EXP-001/004. |
| INT-032 | Administrator: manage stock; SCR-029 | Review variant balances and perform permitted stock management without bypassing reservations or changing accepted order money. DEC-157 permits administrators ordinary receipts/corrections with reason/audit; operations retains only its separate resale/restocking scope. | [BW-003](../workflows/journeys/bw-003.md), [inventory requirements](../domains/catalog-and-inventory.md#confirmed-requirements) | Partial; dedicated adjustment/receipt and audit flows are GAP-EXP-001/003. |
| INT-033 | Administrator: manage promotions; SCR-030 | Create/change/activate/disable item codes and supported eligibility rules with audit; preserve accepted allocations and consumed-use history. | [BW-003](../workflows/journeys/bw-003.md), FR-ACC-028, FR-CHK-021/022 | Partial; dedicated management flow and rule-edit/usage interactions are GAP-EXP-001/004. |
| INT-034 | Administrator: manage staff access; SCR-031 | Invite normal staff with a selected role and review staff-access work. Invitation activation is separate; DEC-158 now permits other-staff role changes and suspension/restoration with no self-change or last-admin removal; bootstrap/recovery detail remains. Real invitations stay disabled in demo mode. | [BW-003](../workflows/journeys/bw-003.md), FR-ACC-013/020 | Partial; full staff lifecycle and initial setup are GAP-EXP-002. |
| INT-035 | Deployment owner: resolve last-administrator lockout; no screen assigned | A separate controlled recovery procedure is required when no eligible administrator remains. No customer or dashboard role receives a bypass, and no recovery flow is invented here. | FR-ACC-024, [BW-003 remaining design](../workflows/journeys/bw-003.md#16-review-status-and-remaining-design) | Missing; procedure, authority and evidence are GAP-EXP-002. This is not a new application role. |

## Demonstration-mode interactions

| ID | Actor, goal and proposed entry | Action, system response and resulting outcome | Sources | Coverage and remaining detail |
| --- | --- | --- | --- | --- |
| INT-036 | Visitor: enter an isolated demonstration; SCR-001 | Choose clearly labeled sample access or guest browsing; start/resume the authorized visit and load labeled sample records. Sample credentials are not real staff credentials. | [BW-001](../workflows/journeys/bw-001.md), FR-ACC-004/013/033/047 | Partial; initialization, sample data and staff-factor presentation are GAP-EXP-005/007. |
| INT-037 | Visitor: explore permitted personas; SCR-032 | Switch among the visit's two customers, one operations persona and two administrators; show current identity and role while enforcing ownership and approval separation. | [BW-001](../workflows/journeys/bw-001.md), FR-ACC-030/034 | Documented; selector placement and visit linkage remain GAP-EXP-005/006/007. |
| INT-038 | Visitor: follow a guide or explore freely; SCR-032 | Open optional instructions and relevant permitted task pages; guide navigation does not place orders, approve refunds or bypass normal gates. | [BW-001](../workflows/journeys/bw-001.md), FR-ACC-031/032 | Partial; exact scenario sequence and progress behavior are GAP-EXP-007. |
| INT-039 | Demo persona: inspect synthetic messages; SCR-033 | Open only messages authorized for the current persona and visit; proof/recovery and commerce messages remain synthetic and cannot expose normal customer codes. Recipient/persona presentation must still be specified. | [BW-001](../workflows/journeys/bw-001.md), [BW-013](../workflows/journeys/bw-013.md), FR-ACC-019, FR-NTF-002/004 | Partial; precise inbox recipient/action visibility and sample content are GAP-EXP-005/007/009. |
| INT-040 | Visitor: reset or handle an expired visit; SCR-034 | Confirm Start fresh for the current visit; retire it safely and start new isolated data. At idle/absolute expiry, deny expired access rather than inherit it. | [BW-001](../workflows/journeys/bw-001.md), FR-ACC-015/025 | Partial; safe retirement and form/retry presentation are GAP-EXP-005/006/007. |
| INT-041 | Visitor: understand startup/unavailability; SCR-035 | Show factual initialization status, busy/retry without a queue, or backend-unavailable project links. A visible page is not a ready visit; do not replay commerce actions on retry. | [BW-001](../workflows/journeys/bw-001.md), FR-ACC-035 through FR-ACC-039 | Partial; readiness/retry contracts and exact copy are GAP-EXP-006/008. Performance remains unverified. |

## Release capability crosswalk

The [product release checklist](../business/product-specification.md) remains authoritative. This crosswalk accounts for its user-facing capabilities without converting system-wide acceptance requirements into extra screens or claiming them as passed.

| Release capability | Related interactions | Boundary |
| --- | --- | --- |
| CAP-001 | INT-006/036/038/041 | Login-first sample/guest/guide/project access; normal accounts stay separate. |
| CAP-002 | INT-005 through INT-009, INT-013/014, INT-020 through INT-022, INT-028/029/034/035 | Account/order ownership and staff authority; missing recovery/lifecycle work remains explicit. |
| CAP-003 | INT-001/003/004/010/030/031/032 | Catalog/variants/basket plus management context; actual sample data and adjustment rules remain unfinished. |
| CAP-004 | INT-011/012/033 | Checkout/payment and promotion management; UI coverage does not prove stock/payment concurrency or recovery. |
| CAP-005 | INT-011/014/023 | Delivery selection, fulfillment and tracking; only test/simulated carrier work. |
| CAP-006 | INT-015 through INT-018, INT-024 through INT-029 | Cancellation, returns, exchanges, non-delivery, restocking and refunds retain their separate gates. |
| CAP-007 | INT-002/003 | Search correctness, explanations and sorting; evaluation thresholds/results remain GAP-EXP-009. |
| CAP-008 | INT-019/039 | Normal authorized notifications/preferences and private synthetic messages; recipient/preference detail remains open. |
| CAP-009 | INT-036 through INT-040 | Personas, samples, guide, isolation, reset and expiry; no cross-customer or cross-visit grant. |
| CAP-010 | INT-041 | Startup/status/retry presentation only. Actual 60-second/three-visitor measurements remain deferred deployment evidence, not a screen outcome. |

## Remaining specification gaps

These are grouped work items, not new permissions or a request to answer every technical detail separately. Resolve a material policy choice only when it blocks the relevant workflow or prototype detail; otherwise document the engineering design under accepted behavior.

| Gap | Missing detail and existing source | Blocks |
| --- | --- | --- |
| GAP-EXP-001 | Dedicated product/variant, price/availability, general stock and promotion management task flows; DEC-156/157 now define catalog lifecycle/no deletion and ordinary stock authority; remaining fields/forms/history/assets and promotion-edit semantics need specification. OPEN-003/014 and WF-CAT-002. | INT-030 through INT-033; SCR-027 through SCR-030; PERM-030 through PERM-033. |
| GAP-EXP-002 | Full staff-access lifecycle, initial administrator setup, controlled factor recovery and last-administrator owner procedure. OPEN-001/012 and FR-ACC-020/022/024. | INT-020/022/034/035; SCR-019/020/031; PERM-020/022/034/035. No owner-recovery screen is approved. |
| GAP-EXP-003 | Exact staff cancellation/packing/dispatch/stock actions, evidence/corrections, inspection exceptions and late-arrival/remedy handling. OPEN-001/005/006/007. | INT-014 through INT-018 and INT-023 through INT-027; corresponding staff and case screens/permissions. |
| GAP-EXP-004 | Exact unit/discount/tax allocations, prior adjustments, exchange quotes and financial outcome/recovery details. OPEN-004/005/006/014. | Purchase/cancellation/exchange/refund forms and acceptance examples; do not invent rounding or override policy. |
| GAP-EXP-005 | Normal proof/session limits, basket/link recovery, demonstration persona/session linkage and factor presentation. OPEN-002/011/012/013. | Account/proof/staff-entry and demonstration interactions; exact recoverable and denied UI states. |
| GAP-EXP-006 | Screen-level forms, business-field validation, navigation detail, feedback copy, focus/accessibility behavior and grouped design review. Proposed screen inventory and the [screen catalog](screen-and-navigation-catalog.md). | Prototype readiness across all SCR families; current labels are not finished wireframes. |
| GAP-EXP-007 | Exact synthetic products/orders/cases, guide sequence/progress, reset retirement and safe demonstration of privileged actions. OPEN-002/003 and FR-ACC-030 through FR-ACC-034. | Repeatable role-based prototype walkthroughs and later demonstration implementation. |
| GAP-EXP-008 | Area/service ownership, shared dictionary/UBL mappings, API/event and failure/recovery contracts. OPEN-004/009/013/016 and [whole-system coverage](../delivery/documentation-coverage-assessment.md). | Applicable implementation specifications before application coding; this matrix does not choose technical interfaces. |
| GAP-EXP-009 | Search evaluation/judgments and exact notification event, recipient, preference and retention mappings, including guest scope and sample inbox presentation. OPEN-008/015. | Search and notification interactions, sample scenarios and verification coverage. |

## Review gate and next work

The [screen catalog](screen-and-navigation-catalog.md#prototype-review-checklist) supplies the planned prototype review checklist. Before prototype design, review the role coverage and finish the affected workflow gaps and screen details. Every screen/action must trace back to an accepted capability and permitted actor; no prototype control may decide an unresolved policy silently.

DEC-150 keeps application coding blocked until the required specifications are completed and reviewed, including the applicable shared technical specifications. Prototype findings must update the specifications before coding. Written coverage, prototype review, implemented behavior, executed tests and verified deployment are separate milestones. Hosting proof remains deferred and the $0/no-card constraints remain in force.
