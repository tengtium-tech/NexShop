# Screen and navigation catalog

Version 0.1 | October 2026 | Status: proposed screen families for specification review; no prototype or application implemented.

## Confirmed structure and design boundary

The customer storefront is separate from staff work. Normal operations staff and administrators use a dedicated staff sign-in page with password-plus-authenticator protection or external staff sign-in (DEC-224), then one staff workspace with role-based sections and shared screens for common work (DEC-148/149). Demonstration access remains separately identified and isolated; it is not a shortcut into normal staff authentication.

The catalog describes screen families, their required business context and next actions. It does not prescribe one URL/component per row, final form schemas, final labels or visual layouts. Screen groupings are proposed except for the confirmed entry/workspace decisions. Refer to the [interaction coverage](role-and-interaction-coverage.md) and [permission matrix](../09-security/role-permission-matrix.md) for authoritative action restrictions and gaps.

## Navigation outline

```mermaid
flowchart TD
    Entry["Customer and clearly labeled demo entry"] --> Guest["Guest storefront"]
    Entry --> Customer["Normal customer sign-in / registration / recovery"]
    Entry --> Demo["Isolated sample visit and permitted personas"]
    Guest --> Shopping["Catalog / variant / basket / checkout"]
    Customer --> Shopping
    Shopping --> Order["Authorized order and post-purchase case"]
    Demo --> Shopping
    Demo --> DemoStaff["Permitted synthetic staff identity"]
    StaffEntry["Dedicated normal staff sign-in"] --> Proof["Required staff identity and factor proof"]
    Proof --> Staff["One staff workspace"]
    DemoStaff --> Staff
    Demo --> Courier["Sample courier parcels"]
    Staff --> Common["Permitted fulfillment and post-purchase work"]
    Staff --> Admin["Administrator-only management and refund approval"]
```

The diagram groups destinations, not automatic access grants. Customer purchase access still requires the correct account or guest proof. Administrator sections appear only for an eligible administrator; demo staff remain in their synthetic visit. Exact demo staff-factor presentation remains an open design item and is not settled by an arrow. Normal staff sign-in never uses public sample credentials.

## Common feedback and presentation requirements

Every applicable screen design must distinguish loading, empty results, invalid input, denied access, pending/uncertain work, confirmed success and confirmed failure. Use authoritative state rather than a successful button click as evidence. A timeout must not become a second purchase/refund attempt without reconciliation. Exact messages, field validation and keyboard/focus/accessibility behavior remain design work under GAP-EXP-006.

Use factual sample/test/simulated labels. Keep original purchase terms distinct from current catalog values, cancellation distinct from refund completion, inspection distinct from resale eligibility, and label creation distinct from carrier handover. Controls for unresolved permissions/lifecycles are not approved merely by listing a screen family.

## Customer and guest screens

| Screen | Purpose, permitted actions and business information | Navigation and important feedback | Coverage references |
| --- | --- | --- | --- |
| SCR-001: customer/demo entry | Normal customer email/password sign-in, external customer sign-in, clearly labeled sample credentials, Browse as guest, Guided demo and About this project. Separate actual accounts from sample access. | Storefront/account, registration/recovery, permitted sample destination or project status. If the email already has an account, ask for its password once to connect. Show failed proof and initializing/busy/unavailable states truthfully. | INT-006/036; BW-001/002; FR-ACC-047. |
| SCR-002: registration | Capture the business information required for a normal customer account; explain the unverified-email state and permitted next steps. Exact fields/validation remain GAP-EXP-005/006. | Email verification or permitted browsing; no implied staff enrollment or automatic verified checkout. | INT-005; BW-002. |
| SCR-003: account-email verification | Request/enter purpose-specific proof for the account email; show the actual verification result without exposing codes. Timing/resend/attempt details remain open. | Return to the intended eligible checkout/linking/account task; show invalid, expired or still-unverified state without inventing limits. | INT-007; FR-ACC-011/023. |
| SCR-004: customer password recovery | Identify the account recovery request, enter emailed recovery proof and set a new password only after valid proof. It cannot remove a staff factor. | Customer sign-in or explicit recovery result; detailed session changes/messages remain GAP-EXP-005/006. | INT-008; BW-002. |
| SCR-005: catalog/search | Browse fictional products; enter/review query/filter interpretation, clarification and sorting; display matching variant facts and catalog-backed explanations. | Variant detail; show empty catalog versus no matches, unsupported/ambiguous interpretation and labeled keyword fallback appropriately. | INT-001/002; BW-004. |
| SCR-006: product/variant detail | Show consistent sample specifications, selected variant identity, current price and availability; select options and request basket addition. | Basket or continued discovery; preserve selected options and explain unavailable stock without substitution. | INT-003; BW-004. |
| SCR-007: basket and merge review | Show requested variants/quantities, current prices, shortage/unavailable lines and actual save/merge status; permit allowed editing/removal. | Revised basket or checkout after gates; preserve requested shortage quantities and show unresolved merge blocking checkout. No stock hold is implied. | INT-004/010; BW-005. |
| SCR-008: checkout review | Guest or verified-account path, eligible synthetic address, selected test/simulated delivery, one code, accepted quantities/prices/discount/tax and total; final confirmation. | Payment/order outcome or revision. Show changed prices/quotes, validation or rejected admission; reserve only at final confirmation. Apply DEC-159/160/162 rounding/allocation; exact form fields remain gated. | INT-011; BW-006. |
| SCR-009: payment/order outcome | Show accepted order reference and actual test-payment/admission result, reservation deadline where applicable and separate uncertainty/recovery status. A zero-total order has no fictional charge. | Authorized order or fresh checkout after definitive decline; pending/unknown cannot imply success/failure or authorize a second charge. | INT-012; BW-006. |
| SCR-010: guest-order proof | Order reference and proof sent to the stored order email; grant only that unlinked order after valid proof. | Authorized order/case; explain account access for a linked order without exposing another purchase. Detailed challenge copy remains open. | INT-013; BW-002. |
| SCR-011: order history/detail/tracking | Account history or specifically proved guest order; accepted lines/amounts, remaining eligible quantities, payment/refund, fulfillment and case facts with permitted next actions. The page shows one order timeline (accepted, payment confirmed, packing, handed to the carrier, out for delivery, delivered, received) built from the owners' recorded facts (DEC-203, DEC-228) and an estimated delivery range, also shown in the order list, and the received step comes from the customer's confirmation (DEC-204). A closed section holds the messages exchanged with the payment provider and delivery company for this order (DEC-233), without payment identifiers (DEC-197). | Eligible cancellation/return/exchange/delivery case; distinguish no purchases, denied access, pending finance and tracking correction states. | INT-014, INT-049; BW-007/013. |
| SCR-012: guest-order linking | Show eligible same-verified-email matches and explicit selection; show confirmed attachment and account-only access afterwards. Exact eligibility detail remains open. | Owning account's orders; do not expose matches before verified proof or attach by default. | INT-009; BW-002. |
| SCR-036: account settings | Change password with the current password; list, add, set a default and remove up to five saved delivery addresses. | Distinguish wrong current password, rejected new password, address limit reached and success. Accepted orders are not affected. | INT-043, INT-044; BW-002/006. |
| SCR-037: order receipt | Accepted terms, component amounts, delivery address and later cancellations or refunds listed apart; labeled a test purchase and not a tax invoice. | Guest proof required; another customer's order is not found. | INT-045; BW-006/013. |
| SCR-013: cancellation request/outcome | Show eligible units and actual packing/dispatch boundary; submit self-service cancellation or later pre-dispatch review request. | Order/staff-reviewed result; pending request, confirmed cancellation and outstanding refund remain different. | INT-015; BW-008. |
| SCR-014: return/fault request and case | Selected eligible units, standard/fault reason, recorded eligibility context, structured reason/description and no file uploads; authorization/handover, receipt, inspection and case result. DEC-165/166 prohibit file-upload requirements and discretionary deadline/condition exceptions; detailed evidence validation/correction remains open. | Once authorized, either the name and address of the chosen warehouse, the deadline and drop-off receipt number, or the courier pickup and its last day (DEC-229, DEC-230). While no address is set, the buyer is asked to wait. For a fault, what the buyer gets and the replacement's packing, carrier, out for delivery and delivered steps (DEC-231). Subsequent authorized case actions; display inclusive deadline and separate request/decision/financial outcome. | INT-016; BW-009. |
| SCR-015: exchange quote and case | Same-product replacement choice, applicable post-inspection quote, original net item/recorded tax credit, replacement item/tax, customer delivery/tax, reviewed settlement, stock/payment hold and required approval states. No new promotion under DEC-163; exact form fields/repeat lineage remain open. | Eligible extra-payment or case/order progress; show unavailable replacement, expired hold and approved-but-outstanding refund accurately. | INT-017; BW-010. |
| SCR-016: delivery-problem case | Authorized parcel/report, actual delivery/handover context, evidence, investigation finding and eligible replacement/refund choice. For partial missing contents, show affected original variants/quantities, store-funded exact replacement or original item/tax refund and retained delivery (DEC-170). | Order/case; report is not confirmed loss, and an approved remedy is not completed dispatch/refund. | INT-018; BW-011. |
| SCR-017: progress and commerce-email preferences | Authorized milestone/in-app updates and applicable commerce-email mute state. Display account-wide scope for customers or the proved order for guests, effective enabled/muted state and confirmed change. Requested proof/recovery stays separate; re-enable resumes future milestones without catch-up. | Authorized order/case or preference result; show loading, save validation/failure and confirmed preference separately. Sending failure does not hide progress; explain no recall of handed-off messages and no backlog on re-enable. | INT-019; BW-013. |

## Dedicated staff entry and shared work screens

The normal staff entry is dedicated, but it leads to one workspace rather than separate operations and administrator portals. Administrators use the same permitted operational screens. Queue labels and layout remain proposed; normal customer credentials are not sufficient staff proof.

| Screen | Purpose, permitted actions and business information | Navigation and important feedback | Coverage references |
| --- | --- | --- | --- |
| SCR-018: normal staff sign-in | Password and required authenticator proof, or external staff sign-in, for an eligible staff identity; expose no staff work before proof succeeds. | One staff workspace with role-based sections, or controlled recovery; show denied/incomplete/invalid factor state. | INT-021; BW-003; DEC-149, DEC-224. |
| SCR-019: invited staff activation | Invitation context, selected role, password setup and authenticator enrollment prerequisites, or external staff sign-in; no staff access until complete. Exact proof/expiry remains open. | Dedicated staff entry or activation result; no real invitation through public demo personas. | INT-020; BW-003. |
| SCR-020: staff-factor recovery | Recovery-code journey or controlled different-administrator verification/re-enrollment request; record authorized outcome and preserve factor boundaries. | Eligible staff sign-in/re-enrollment; lost-all-admin fallback is a separate missing procedure, not a dashboard override. | INT-022/035; GAP-EXP-002/005. |
| SCR-021: fulfillment queue/order work | Scoped order, remaining quantities, packing/dispatch context and permitted test shipment work. The list shows the payment provider of each parcel by name, with a filter (DEC-234). Include review context for late pre-dispatch cancellation, but exact decision controls remain gated. | Order/work result or related case; block stale conflicting actions, keep label/handover separate, distinguish request from decision. | INT-023/024; BW-007/008. |
| SCR-022: delivery investigation | Scoped report, missing-item quantities where relevant, parcel/tracking evidence, staff finding, late-arrival context and established remedy handoff under DEC-170. | Related replacement/refund task; findings require evidence/audit and do not grant automatic money movement. | INT-027; BW-011. |
| SCR-023: return/exchange authorization, receipt and inspection | Scoped claimed units, eligibility, authorization with the way back (buyer drop-off or courier pickup, DEC-229), the warehouse for a drop-off with the address the buyer will see (DEC-230), for a fault whether the item is in stock and so whether a replacement or a refund is authorized (DEC-231), the buyer's receipt number to confirm, carrier handover/physical receipt and inspection facts; record only permitted decisions. Record condition/accessory findings and decision reason under DEC-165; no discretionary deadline/condition override under DEC-166. DEC-169 fixes non-saleable hold without disposal/repair; evidence validation/corrections and detailed resale criteria remain open. | Customer case, exchange, refund proposal or separate resale check; these outcomes stay distinct. | INT-025; BW-009/010. |
| SCR-024: returned-goods resale check | Received goods, inspected condition, saleability decision, quantity, reason and staff identity; restock only eligible goods once. Record failed units as non-saleable/unavailable under DEC-169, separately from refund/exchange progress; no disposal/repair controls. | Case/stock result; not a general operations stock-adjustment screen. | INT-026; FR-INV-012. |
| SCR-025: refund proposal | Scoped eligible purchase/components, reason, proposed amount and prior/pending adjustments; submit by operations or administrator. Use DEC-159/160/162/163 allocations/settlement; exact case lineage and form fields remain open. | Another administrator's approval queue or actual proposal state; no self-approval or unsupported refund completion control. | INT-028; BW-012. |
| SCR-026: refund approval and outcome | Different administrator reviews preparer/terms and approves/rejects; show verified submission/completion/failure/uncertainty separately. | Related case/order; same identity cannot approve after switching views or roles. | INT-029; BW-012. |
| SCR-038: order lookup | Search by order reference or exact customer email; masked results with status, date and total, opening the permitted task view. | Distinguish no match, invalid input and denied access. | INT-046; BW-003. |
| SCR-045: customers | A list with name, email, group, paid orders, total spent, refunded and last order, with search; the page of one customer with totals, requests and problems linked to their case, and orders. | Administrators see the whole email, operations staff a masked one (DEC-236). People who signed up but never ordered show "No orders yet" (DEC-237) and no group. The groups are First-time, Repeat and Inactive, with a filter (DEC-238). Distinguish no match from no customers, and keep the page useful when delivery problems cannot be read. | INT-057; BW-003. |

### Workspace menu groups

The owner chose this menu in December 2026. The home page comes first without a group title: the dashboard for operations staff and administrators (SCR-039). The other sections follow the life of an order, and settings come last.

| Group | Operations staff | Added for administrators |
| --- | --- | --- |
| Orders | Fulfillment, order lookup, customers, cancellation requests | None |
| After delivery | Delivery cases, returns and exchanges | None |
| Payments | Refund preparation | Refund approvals on the same page, disputes, payment provider |
| Products and stock | Not shown | Catalog and variants, stock, warehouses |
| Administration | Not shown | Staff access, provider messages, audit history |

- A group without a permitted section is not shown. Grouping changes no permission.
- Groups stay open, so the counts of waiting work are always visible.
- When the menu is reduced to icons, the titles are hidden and every icon keeps its name as a tooltip.
- The courier has one page and no menu (see the courier screen).

## Administrator-only management sections

These are sections inside the shared staff workspace. Their presence does not approve unfinished management lifecycles. Business-field concepts below are information to specify, not final database or JSON fields.

| Screen | Purpose, permitted actions and business information | Navigation and important feedback | Coverage references |
| --- | --- | --- | --- |
| SCR-027: catalog/variant management | Catalog and variant identities/specifications plus permitted management actions. DEC-156 selects draft/activate/archive/restore and no permanent deletion; fields/assets/history presentation remain GAP-EXP-001/006. | Related variant/price/stock work; accepted purchase references must remain intact. Do not invent delete/publish controls. | INT-030; WF-CAT-002. |
| SCR-028: current prices/availability | Variant/current price and permitted catalog availability context; accepted purchase snapshots remain separate. Confirmed draft/active/archived lifecycle applies; exact form validation remains. | Catalog/basket impact review as specified later; no silent rewrite of accepted terms or guessed availability controls. | INT-031; FR-CAT-004. |
| SCR-029: stock management | Variant/location balance, holds/commitments and permitted adjustment information. DEC-157 permits administrator ordinary receipts/corrections with reason/audit; exception/form detail remains GAP-EXP-001/003. | Stock result or related case; operations gets no general stock authority from its resale permission. | INT-032; inventory requirements. |
| SCR-030: promotions | Supported item-code type/value, eligibility window/minimum/products/global limit and current availability/use context; audited create/change/activate/disable. | Promotion detail/result; accepted discounts and consumed uses remain immutable under their rules. DEC-164 preserves admitted eligibility, current capacity and the consumed-plus-held limit floor; exact form/concurrency validation remains gated. | INT-033; FR-CHK-021 through FR-CHK-026. |
| SCR-031: staff access | Normal staff invitation and selected role, invitation/activation state and staff-access context. DEC-158 selects other-staff role/suspension/restoration with self-change/last-admin guards; initial setup/owner recovery remain open. | Invitation/activation or explicit unresolved task; real invitations/global controls remain disabled for demo personas. | INT-034; BW-003. |
| SCR-039: store overview, shown as Dashboard | The home page for operations staff and administrators: order counts for a chosen period, parcels by delivery company (DEC-239), pending work with links to the queues and low-stock warnings at five units (DEC-226). | Each part states unavailable honestly. Informational; it holds nothing. | INT-047; BW-003. |
| SCR-040: audit history | Read-only staff-access audit, stock adjustment history and payment provider changes (DEC-232) with actor, action, target and time. | No secrets, codes or proof. No edit control. | INT-048; BW-003. |
| SCR-042: return warehouses | The list of warehouses with name and address, a form to add or change one, and remove with a confirmation. | Say that these are return addresses and that stock is counted in one place. A repeated name and removing the last warehouse are explained. Existing returns keep their address. | INT-054; BW-009. |
| SCR-043: payment provider | The provider that takes new payments, a choice of the providers with those not set up shown but not selectable, a required reason, and the history of changes. | Say that a change applies to the next new order and that earlier payments and refunds keep their provider. | INT-055; BW-006. |
| SCR-044: provider messages | A list of messages with purpose, direction, company, order, result and time; search and filters for company, direction and result; a detail view with the request and the answer. | Say that simulated companies send nothing outside and that private fields are never kept. Refused messages and calls without an answer stand out. No edit or resend control. | INT-056; BW-006, BW-007. |

No owner-recovery screen is assigned to INT-035 until the controlled procedure is specified. Deployment ownership is not an application role.

## Courier screen

A sample courier signs in through the staff entry and sees only this page (DEC-227).

| Screen | Purpose, permitted actions and business information | Navigation and important feedback | Coverage references |
| --- | --- | --- | --- |
| SCR-041: courier parcels | Parcels handed to the courier's delivery company: order reference, recipient, address, delivery service, contents, tracking label and current step. Accept is the only action until the parcel is accepted; then out for delivery, failed attempt with a reason and a try-again or return choice, and delivered. Return pickups are listed separately with the buyer, address, contents and last day, and one action: collected (DEC-229). | Show clearly which parcels wait for acceptance. A returned parcel leaves the list; one delivered in the last day stays listed as finished. A collected return stays listed until the warehouse receipt. A stale action shows the current state. | INT-050/051/052/053; BW-007/009. |

## Demonstration and project presentation

| Screen | Purpose, permitted actions and business information | Navigation and important feedback | Coverage references |
| --- | --- | --- | --- |
| SCR-032: guide and persona controls | Current visit/identity/role, optional guide and two customer/one operations/two administrator/sample courier choices; use existing authorized screens. Exact guide scenarios/progress remain open. | Relevant permitted task; switching or skipping guidance does not execute commerce work or change ownership. | INT-037/038; BW-001. |
| SCR-033: private sample inbox | Authorized synthetic proof/recovery/milestone messages for the correct recipient/persona and visit; never normal customer codes or actual delivery claims. Exact recipient visibility remains open. | Authorized proof/task page; a notification never grants purchase ownership or marks finance complete. | INT-039; BW-001/013. |
| SCR-034: reset/expired-visit feedback | Own-visit Start fresh confirmation, retirement and expired-access context. Explain when a new isolated workspace is being prepared. | Fresh sample entry when ready; retry/reset must not revive expired grants or affect another visit. | INT-040; BW-001. |
| SCR-035: project/startup/availability status | About/source/documentation links, factual initialization progress, busy/retry or backend-unavailable state. Distinguish unavailable live work from a reachable overview. | Retry authorized initialization or read actual project links; no queue, false readiness or purchase/refund replay. | INT-041; FR-ACC-035 through FR-ACC-039. |

## Demo-path detail

The [bounded demo-path specification](demo-path-screen-details.md) and [wireframe notes](demo-path-wireframes.md) describe only the existing scenario-pack tasks across BW-001 through BW-013. They are Proposed, preserve current SCR/PERM meanings and keep owner-decision inputs OPEN. They do not close all screen families or the grouped GAP-EXP register.

## Prototype review checklist

The following are planned design reviews, not executed tests or an approval to begin application coding:

1. **Capability coverage:** every INT-001 through INT-057 has its screen family or an explicit missing-procedure gap, a permitted actor and a business source. No unrelated screen or new capability is introduced.
2. **Guest shopping:** follow browse/search/variant/basket, reviewed checkout, payment outcome and proved order access. Include no matches, out-of-stock/shortage, changed prices and an unknown payment result without replay.
3. **Customer access:** follow registration, unverified browsing, email verification, sign-in basket review, optional guest-order linking and password recovery. Keep proof purpose and account ownership distinct.
4. **Post-purchase:** follow authorized cancellation, return/fault, exchange and non-delivery cases; distinguish requests, findings, approvals, stock outcomes and actual financial completion. Use recorded deadline/quantity context and known policy gaps.
5. **Staff entry and work:** use dedicated normal staff proof, then the same scoped order/case screens for operations and administrators. Operations cannot reach administrator-only management or approve refunds.
6. **Refund separation:** walk through an operations-prepared proposal approved by an administrator, and an administrator-prepared proposal approved by the other administrator. Same-identity approval remains denied after navigation/persona switching.
7. **Administrative gaps:** review proposed catalog, price, stock, promotion and staff-access tasks against their documented authority. Resolve or retain explicit gates instead of inventing delete, suspension, publication or override behavior.
8. **Demonstration scope:** switch between the two customer personas without exposing the other's purchases; keep all personas inside the same visit. Demonstrate private messages, own-visit reset/expiry, guide/free exploration and disabled real invitations/global settings.
9. **Feedback and accessibility:** specify relevant loading/empty/invalid/denied/pending/success/failure presentation, recovery navigation, keyboard/focus behavior and clear synthetic/test/fallback labels. Exact forms, copy, visual hierarchy and accessibility details require review before prototype design.
10. **Traceability and evidence:** review against existing BW/FR/AS/domain-TV records and the [gap register](role-and-interaction-coverage.md#remaining-specification-gaps). Record prototype findings and update the written specifications. Prototype review does not prove implemented authorization, external delivery, hosting capacity or executed acceptance tests.

## Readiness boundary

This catalog completes the screen-coverage draft, not the finished UI/UX specification. Complete the affected workflow gaps and screen details, review them together, then design the prototype from that baseline. Required shared and applicable technical specifications must be completed and reviewed before application coding under DEC-150. Hosting-proof execution remains deferred; no deployment or measured performance is established here.
