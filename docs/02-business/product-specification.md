# NexShop product specification

Version 0.1 | October 2026 | Status: consolidated first draft for review; application not implemented.

## Purpose and authority

NexShop is designed to demonstrate a complete tech-accessories store: shopping, reliable checkout, staff fulfillment and post-purchase service. Recruiters should be able to explore customer and staff work without creating an account, while normal registration, sign-in and guest checkout remain part of the product.

This document brings the confirmed scope into one reading path. The linked domain specifications retain detailed requirements, workflow and planned-verification identifiers. Proposed screen groupings, guide steps and state labels below are drafts, rather than newly accepted business policies. Resolve disagreements against the [decision register](../01-project/decisions-and-open-questions.md) and update affected documents together.

The shared business reading path is [business rules](business-rules.md), [workflow catalog and diagrams](../04-workflows/workflow-catalog.md), then [acceptance scenarios](../10-testing/acceptance-scenarios.md). DEC-142 makes this the current phase for all implementation branches; detailed architecture, domain-model fields and contracts follow the business review.

The [individual workflow specifications](../04-workflows/journeys/README.md), [business lifecycles](../04-workflows/business-lifecycles.md) and [verification matrix](../12-traceability/workflow-verification-matrix.md) expand that reading path into a structured shared package. See the [workflow package review](../13-delivery/workflow-package-review.md) for documentation checks and remaining gates; none of these documents establishes passed application tests.

## Confirmed scope and constraints

| Area | Product baseline |
| --- | --- |
| Store | One retailer, US market and USD; fictional products and synthetic demonstration data |
| Catalog | 24 products across keyboards, mice, headsets, webcams, USB hubs and chargers; selectable variants with their own identifiers, prices and stock |
| Inventory | One stock location; no backorders; unavailable products remain visible |
| Customer work | Browse, search, basket, guest/account checkout, orders, tracking, cancellation, returns, exchanges and refunds |
| Staff work | Fulfillment, catalog/stock administration, post-purchase review, separate refund preparation and approval |
| Search | Natural-language search with visible hard filters and a labeled keyword fallback; no paid inference dependency |
| Architecture | Independently deployable microservices with explicit service-owned data; concrete implementation choices belong to implementation branches |
| Budget | Strict $0; hosting without adding a payment card; free-limit suspension accepted, with no automatic billable overages |
| Demonstration | Test payments, test/simulated shipping, no live label purchases or real deliveries; private sample messages for demonstration identities |
| Publication | Reviewed source, documentation and both boards become public with the first recruiter-ready working demo; current resources remain private |

Internal milestones may build smaller working slices. The complete recruiter release retains search, staff work and the full post-purchase scope. No hosting combination, startup performance or deployed capacity has been verified. Deployment-proof planning and execution remain deferred.

## Entry and navigation

**Confirmed entry: login first with suggested sample credentials** (DEC-139 / PQA-152). This replaces the preceding storefront-first preference. Show clearly labeled sample-account access alongside Browse as guest, Guided demo and About this project. Registration must not be required to explore.

Each isolated visit provides two customer personas, one operations persona and two distinct administrators. Displayed sample credentials must resolve only within that visit. Keep normal account sign-in, registration and recovery distinct from demonstration access. Public sample credentials are not real staff access credentials.

**Proposed layout:** a normal sign-in form beside a sample-account panel, with role descriptions and Copy or Fill credentials controls. Customer sample sign-in opens the storefront; staff sample sign-in opens the relevant work queue. A persistent demo banner offers permitted persona switching, the private sample inbox, guide access and Start fresh. Exact labels and layout are for design review; staff-factor presentation remains to be designed.

When the frontend is reachable but the backend is unavailable, retain the project overview, valid documentation/source links, truthful status and retry. That overview is not a usable demo and does not satisfy the startup target.

**Confirmed staff structure (DEC-148/149):** keep customer work separate from one staff workspace with role-based sections and shared screens for common tasks. Normal operations staff and administrators use dedicated staff sign-in with password and authenticator proof, held by NexShop or an external provider (DEC-224). Demonstration personas remain isolated and do not turn public sample credentials into normal staff access. Exact demo factor presentation remains open.

The [role and interaction coverage](../05-experience/role-and-interaction-coverage.md), [permission matrix](../09-security/role-permission-matrix.md) and [screen catalog](../05-experience/screen-and-navigation-catalog.md) connect accepted capabilities to UI/UX preparation. DEC-150 requires completing affected workflow/screen details before prototype design, updating specifications from prototype findings, and completing/reviewing required specifications before application coding.

The [bounded-context and service-boundary baseline](../06-architecture/bounded-contexts-and-service-boundaries.md) records adopted responsibility/data ownership and coordination for all thirteen journeys under DEC-153 through DEC-155. It preserves accepted product rules and adds no permission or business policy. Detailed contracts, existing product/screen gaps and actual deployment feasibility remain open.

The [checkout/payment collaboration draft](../06-architecture/checkout-and-payment-collaboration.md) expands BW-006 into intended service interactions and recovery outcomes. It adds no business policy or application capability and does not establish whole-system readiness.

The [complete shared architecture draft](../06-architecture/README.md) now covers all principal journey handoffs, model/consistency boundaries, reliability, trust and operational qualities. Its [completion review](../06-architecture/architecture-review-and-completion.md) distinguishes adopted responsibilities from engineering drafts and remaining business/security/data/screen/evidence gates.

## Actors and access

| Actor | Confirmed access and boundaries |
| --- | --- |
| Guest | Browse/search/basket and guest checkout; unlinked order access requires a code delivered to the stored order email |
| Customer | Own purchases and cases; email/password sign-in; verified email before account checkout or explicit linking of matching guest orders |
| Operations | Fulfillment, return/exchange authorization and inspection, delivery-problem findings, refund proposals and eligible resale restocking |
| Administrator | Staff duties plus catalog, prices, stock, promotions and staff access; approve ordinary refunds only when another identity prepared them |
| Demo visitor | Explore the above through synthetic personas within one isolated visit; no real invitations, global settings or another visitor's data |

Normal staff use administrator invitations, password setup and authenticator enrollment; sign-in requires the authenticator. External staff sign-in may replace both (DEC-224). Recovery uses single-use recovery codes or controlled authorization by another administrator. Last-administrator recovery needs a separate owner procedure. A demonstration role switch never grants global operator authority or makes self-approval valid.

The [action-level permission matrix](../09-security/role-permission-matrix.md) now records confirmed authority and explicitly unresolved actions under OPEN-001 and related gates. It is not permission to invent operational overrides or treat every management lifecycle as fully specified.

## Main journeys and business rules

| Journey | Confirmed behavior | Detailed source |
| --- | --- | --- |
| Explore and choose | Browse fictional products, compare variant options, and preserve the selected sellable variant. Search shows interpreted filters, catalog-backed match details and relevance/price sorting. Explicit filters win conflicts; ambiguous constraints require clarification; no matches never silently relax filters. | [Catalog](../03-domains/catalog-and-inventory.md), [search](../03-domains/search-and-discovery.md) |
| Prepare a basket | Baskets hold no stock. At sign-in, combine guest/account quantities once and review current prices/availability. Keep shortages and discontinued variants visibly unresolved; block checkout until corrected. Save the merge before retiring the guest basket; failed/uncertain merges retain signed-in browsing but block checkout until resolved. | [Access](../03-domains/access-and-identity.md) |
| Place an order | Guest or verified-account checkout reviews current prices, synthetic delivery address, delivery quote, item discount and illustrative tax. At final confirmation, admit all exact stock and limited promotion capacity together; shortage rejects the whole attempt without charge. Hold pending-payment stock and promotion capacity for a fixed 15 minutes. | [Checkout](../03-domains/checkout-and-payments.md), [inventory](../03-domains/catalog-and-inventory.md) |
| Resolve payment | Definitive decline releases holds; retry requires a fresh confirmed checkout/new order. Unknown outcomes are reconciled before another payment. Late verified success requires recovery of exact stock and promotion capacity at accepted prices, otherwise qualifying automatic technical compensation. A zero-total order uses no invented provider transaction. | [Checkout](../03-domains/checkout-and-payments.md) |
| Fulfill and track | Pack all remaining original-order items into one parcel. A label alone does not dispatch; record test/simulated carrier handover. Accepted delivery address stays fixed; changes require cancellation and a new order under existing rules. | [Shipping](../03-domains/shipping-and-fulfillment.md) |
| Cancel | Allow whole orders or selected quantities. Customer self-service ends when packing starts; later pre-dispatch requests require staff review. Whole pre-dispatch cancellation refunds the full paid amount; partial cancellation retains original delivery while items remain. | [Cancellation/refunds](../03-domains/cancellation-and-refunds.md) |
| Return | Request a standard return or report a delivered-item fault within 30 elapsed days of delivery, inclusive. Standard returns allow reasonable tryout subject to condition/accessory inspection. Handover must occur within 14 days of authorization; later transit does not invalidate timely handover. | [Returns/exchanges](../03-domains/returns-and-exchanges.md) |
| Exchange | Support eligible selected quantities and any variant of the same product. Inspect first, then accept a replacement quote and reserve stock. Identical variant has no item-price difference; other variants use original net paid credit against the accepted current price. Verify extra payment and obtain required difference-refund approval before dispatch. | [Returns/exchanges](../03-domains/returns-and-exchanges.md) |
| Resolve non-delivery | Staff investigate and record findings. Reports are due within 30 elapsed days of recorded delivery, or 60 days from handover when no delivery exists. Confirmed loss/non-receipt offers store-funded same-item replacement when available or an eligible remaining-paid refund. Late arrival goes to staff review without an automatic charge. | [Shipping](../03-domains/shipping-and-fulfillment.md) |
| Follow progress | Authoritative order/case pages plus in-app and key-milestone email updates. Commerce emails start enabled; customers mute account-wide and verified guests only for their proved order. Check before sending; skip unsent muted updates and resume future milestones without catch-up. Handed-off messages cannot be recalled; requested proof/recovery remains separate. Demo messages stay in the visit's private inbox. | [Notifications](../03-domains/customer-notifications.md) |

### Money and stock boundaries

Use USD and a clearly labeled illustrative 8% tax on net items and customer-paid outbound delivery. One percentage or fixed-amount item promotion may apply per order, without stacking or delivery discount. Cap a fixed discount at the eligible subtotal. A successfully consumed promotion use remains consumed after cancellation/refund. Preserve accepted prices, discounts and tax components for adjustments; retained items are not repriced after partial cancellation.

Ordinary refunds go to the original test payment method, with preparation and approval by different staff identities. Approval and completion are separate states. Technical compensation is restricted to the already accepted failure cases, with audit records and duplicate protection; ambiguous cases need review.

Standard change-of-mind returns retain original outbound delivery and customer-paid return postage. Confirmed faults have store-paid return postage and a replacement while the item is in stock, with a refund only when it is not (DEC-231); refund original outbound delivery only when all purchased items qualify for the fault refund. Replacement delivery is customer-paid for change of mind and store-paid for confirmed faults. Prior/pending remedies must prevent duplicate quantity claims or excessive refunds.

Exchange holds last 15 minutes when extra payment is due, or 24 hours when no extra payment is due but difference-refund approval is required. Expiry releases the uncommitted replacement stock and keeps the case open. An approved difference refund can complete separately after replacement dispatch gates are satisfied. Late extra-payment compensation covers only that extra payment when the exact replacement cannot be recovered. Returned goods enter saleable stock only after a separate audited resale check.

Discount/tax cent allocation and percentage-target rounding follow DEC-159/160/162; first-exchange settlement follows DEC-163 and admitted promotion terms follow DEC-164. Connected execution/recovery contracts remain design tasks.

## EDI conformance requirement

DEC-140 / PQA-153 adds EDI conformance to the product baseline. DEC-143 / PQA-156 clarifies its scope: JSON is the service exchange format, while common business properties and meanings in the shared domain model must align with EDI. DEC-144 / PQA-157 selects **UBL 2.4 as the semantic reference for NexShop's shared commerce profile**. The requirement is stated below as FR-DAT-001. No conformance is established today.

**FR-DAT-001 (clarified):** Map applicable commerce domain concepts to UBL 2.4 definitions and preserve those semantics across service exchanges. Standard selection is resolved; detailed mappings and constraints remain under OPEN-016.

The later shared data dictionary must identify applicable commerce fields and their UBL 2.4 mappings: business and line references, party/product identifiers, quantities and units, prices/currency, dates, shipment references and monetary components. Exact field names, required/optional constraints and validation follow the accepted domain design and applicable UBL definitions. A familiar database column name alone does not establish semantic conformance. This does not require storing records in EDI syntax.

This clarification does not add an external trading-partner connection, EDI file import/export, document envelopes or acknowledgment workflow. Such an integration would need its own agreed scope. Finish shared business rules/workflows first; serialization details, payload schemas and database columns belong to the later design phase.

**TV-DAT-001 (clarified, planned):** Once the detailed UBL 2.4-based shared domain mapping is defined, verify applicable required fields, identifiers, units, quantities and monetary meanings against authoritative commerce records and the profile constraints. Check that service exchanges preserve the agreed meanings. Publish evidence before claiming conformance; a format choice, sample file or mapping table alone is insufficient. JSON payloads are not claimed to be conformant UBL documents.

The [EDI standards evaluation](../14-reference/edi-standards-evaluation.md) records the comparison leading to DEC-144. The selected reference is the [OASIS UBL 2.4 Standard](https://docs.oasis-open.org/ubl/os-UBL-2.4/UBL-2.4.html). Earlier external document-exchange proposals remain outside active scope under DEC-143. Continue the shared business review before detailed profile mappings and preserve the $0 budget.

## Proposed screen inventory

These groupings describe the first design draft. Dedicated normal staff entry and the shared role-based staff workspace are confirmed, while exact screen grouping/layout remains proposed. The [screen and navigation catalog](../05-experience/screen-and-navigation-catalog.md) provides the proposed SCR families, business information, actions, feedback and review checklist. These are not approved wireframes or new capabilities.

| Area | Screens or views | Primary next action |
| --- | --- | --- |
| Entry | Login and sample accounts; registration; email verification; password recovery | Choose sample access, sign in normally, or browse as guest |
| Store | Catalog/search and filters; product/variant detail; basket; checkout review and payment outcome | Find and purchase an available variant |
| Customer | Order history/detail and tracking; guest-order verification/linking; cancellation; return/exchange request and case detail; notification preferences | Follow or resolve the customer's own purchase |
| Staff entry | Dedicated normal staff sign-in, invited activation and controlled factor recovery | Establish eligible staff identity and factors before workspace access |
| Shared staff workspace: common work | Fulfillment queue/order detail; delivery investigation; return receipt/inspection; exchange handling; refund proposal; resale check | Progress an authorized operational task using shared role-scoped screens |
| Shared staff workspace: administrator sections | Catalog/variant/price/stock tools; promotion management; refund approval queue; staff access tools | Manage permitted store data or review another identity's refund proposal |
| Demo and project | Guided walkthrough; private sample inbox; persona selector; confirmed Start fresh; About this project and availability status | Explore prepared scenarios and understand actual project status |

Real invitations and global settings remain disabled for demonstration personas even if a normal staff-management journey is documented.

## Proposed connected state outline

Keep purchase, payment, fulfillment and case progress separate so the interface can describe actual outcomes. The labels below are a draft vocabulary; they do not define final API values or replace domain guards.

| Record | Suggested progression | Required distinctions |
| --- | --- | --- |
| Purchase | Awaiting payment → accepted → fulfillment → resolved, with cancellation/recovery branches | Failed admission is not a paid purchase; partial adjustments preserve remaining quantities |
| Payment | Pending → verified success or definitive failure; uncertain → reconciliation | Timeout does not prove failure; zero-total acceptance has no charge |
| Shipment | Preparing → packing → ready → handed over → delivered, with investigation branches | Label creation is not handover; reporting a problem does not confirm loss |
| Return/exchange | Requested → authorized → received → inspected → resolution pending → resolved | Timely handover, inspection and saleability are separate findings |
| Refund | Proposed → approved → submitted → completed or failed, with uncertain reconciliation | Distinct approver required for ordinary refunds; approval is not returned money |

Detailed transitions, error contracts, locking, retries and persistence belong to the next technical-design pass. They must preserve the confirmed cutoffs, deadlines, ownership and compensation policies.

## Acceptance catalog for the complete demonstration

These scenarios are planned, not executed. Existing domain FR/WF/TV identifiers remain the detailed traceability source. CAP identifiers provide a consolidated release-level checklist.

| ID | Observable acceptance | Requirement/workflow source | Delivery tracking |
| --- | --- | --- | --- |
| CAP-001 | Login-first entry displays sample credentials and guest/guide/project links; sample personas remain visit-scoped | [FR-ACC-047, TV-ACC-051](../03-domains/access-and-identity.md#login-first-recruiter-entry) | [#2](https://github.com/tengtium-tech/NexShop/issues/2), [#15](https://github.com/tengtium-tech/NexShop/issues/15) |
| CAP-002 | Normal accounts and guest ownership proof work; customers cannot access another customer's orders; ordinary refund self-approval is denied | [Access requirements and workflows](../03-domains/access-and-identity.md) | [#2](https://github.com/tengtium-tech/NexShop/issues/2) |
| CAP-003 | The 24-product/six-category catalog preserves variant choice; unavailable quantities cannot be purchased; sign-in merge is reviewed once | [Catalog/inventory](../03-domains/catalog-and-inventory.md), [WF-ACC-001](../03-domains/access-and-identity.md#basket-continuity-at-sign-in-wf-acc-001) | [#9](https://github.com/tengtium-tech/NexShop/issues/9) |
| CAP-004 | Checkout reviews changed totals, admits all stock/promotion capacity, enforces fixed holds and handles failed/uncertain/late payment without duplicate charge or oversell | [Checkout workflows and verification](../03-domains/checkout-and-payments.md) | [#10](https://github.com/tengtium-tech/NexShop/issues/10) |
| CAP-005 | Staff fulfill one original-order parcel; handover drives dispatch; test/simulated tracking and quotes are accurately labeled | [Shipping workflows and verification](../03-domains/shipping-and-fulfillment.md) | [#12](https://github.com/tengtium-tech/NexShop/issues/12) |
| CAP-006 | Whole/partial cancellation, standard/fault returns, exchanges and non-delivery remedies follow eligibility, inspection and approval; refunded money and quantities cannot be claimed twice | [Cancellation/refunds](../03-domains/cancellation-and-refunds.md), [returns/exchanges](../03-domains/returns-and-exchanges.md), [shipping](../03-domains/shipping-and-fulfillment.md) | [#13](https://github.com/tengtium-tech/NexShop/issues/13) |
| CAP-007 | Search preserves hard filters through interpretation/fallback, asks about ambiguity, shows a qualifying variant and catalog-backed explanations, and sorts consistently | [Search workflows and verification](../03-domains/search-and-discovery.md) | [#14](https://github.com/tengtium-tech/NexShop/issues/14) |
| CAP-008 | Notifications reflect recorded milestones; muting commerce email preserves order/case progress; demonstration messages never leave the private sample inbox | [Notification requirements and verification](../03-domains/customer-notifications.md) | [#5](https://github.com/tengtium-tech/NexShop/issues/5), [#15](https://github.com/tengtium-tech/NexShop/issues/15) |
| CAP-009 | Two customer/one operations/two administrator personas, labeled seed cases, guide/free exploration, own-visit reset and expiry preserve ownership and isolation | [WF-ACC-006](../03-domains/access-and-identity.md#optional-demonstration-role-boundary-wf-acc-006) | [#15](https://github.com/tengtium-tech/NexShop/issues/15) |
| CAP-010 | Deployment measurements verify startup within 60 seconds and three simultaneous isolated visitors; overload shows busy/retry; frontend fallback truthfully explains backend unavailability | [Startup acceptance](../13-delivery/documentation-and-github-plan.md#startup-acceptance-target) | [#7](https://github.com/tengtium-tech/NexShop/issues/7), [#15](https://github.com/tengtium-tech/NexShop/issues/15) |

CAP-010 is a future verification target. Three visitors is not a hard admission cap or proven capacity. All release evidence must identify the tested revision and actual environment; documents and provider account observations alone do not pass these scenarios.

## Proposed defaults for one design review

Review these related presentation choices together rather than opening an individual discovery question for each detail:

- Use the role/account selector with Fill credentials, while leaving the sample values visible for manual entry.
- Send customer personas to shopping and staff personas to their work queues after sample sign-in.
- Offer a short guide through sample access, product search, checkout, staff fulfillment and one post-purchase resolution; keep the other seeded cases available for free exploration.
- Use the screen groupings and separate progress labels above as the basis for wireframes and contracts.

These proposals do not alter the confirmed product scope or authorize bypassing normal account/staff controls. Exact sample credentials, assets, record contents and guide progress can be drafted during design.

DEC-156 through DEC-161 now select catalog lifecycle, administrator ordinary stock authority, controlled other-staff management, proportional discount distribution, per-line/delivery tax rounding and protected unresolved-payment cancellation. Follow the [business completion review](business-review-and-open-decisions.md), [management policies](administration-and-stock-policies.md) and [money/cancellation policies](money-allocation-and-cancellation-policies.md). DEC-162 through DEC-164 additionally fix percentage discount-target rounding, original item/tax exchange credit without new promotions, and admitted promotion eligibility during edits/late recovery within current capacity. DEC-165/166 add [structured return evidence without file uploads and no discretionary deadline/condition exceptions](return-evidence-and-eligibility-policy.md). DEC-169 keeps failed-resale goods recorded/held as non-saleable without first-release disposal/repair; DEC-170 offers exact-unit store-funded replacement or ordinary original-net-item/tax refund for confirmed partial missing contents, retaining original delivery. Remaining policy choices are explicit; the business phase is not yet complete.

## Next documentation step

Current work is the shared [business rules](business-rules.md), [workflow catalog](../04-workflows/workflow-catalog.md) and [acceptance scenarios](../10-testing/acceptance-scenarios.md) under DEC-142. Review those before detailed architecture, data dictionaries, EDI semantic mappings and service contracts. Keep shared requirements and accepted contracts on main; put implementation-specific architecture/tools on their branch. Resolve blocking policy choices in grouped reviews and keep exact financial allocations explicit before implementing adjustments.

Use the [role-to-screen coverage and gap register](../05-experience/role-and-interaction-coverage.md) to check each accepted capability before treating the business phase as complete. Close affected workflow and screen-detail gaps before prototype design; complete/review required specifications before application coding under DEC-150.

The [completeness review](../13-delivery/specification-completeness-review.md) tracks remaining detail. [Issue #5](https://github.com/tengtium-tech/NexShop/issues/5) stays open until the baseline and acceptance traceability are reviewed. Deployment proof remains deferred; no code, passed acceptance test or live demo is claimed by this draft.
