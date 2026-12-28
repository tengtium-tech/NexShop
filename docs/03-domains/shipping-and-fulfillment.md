# Shipping and fulfillment

Version 0.1 | October 2026 | Status: specification in progress, not implementation evidence.

References: DEC-009, DEC-012, DEC-042, DEC-051, DEC-052, DEC-072, DEC-073, DEC-075 through DEC-079, DEC-101 through DEC-111; PQA-044, PQA-054, PQA-055, PQA-075, PQA-076, PQA-078 through PQA-082, PQA-104 through PQA-114. Delivery tasks: [search and shipping workflows](https://github.com/tengtium-tech/NexShop/issues/4) and [shipping implementation](https://github.com/tengtium-tech/NexShop/issues/12).

## Confirmed direction

The public demonstration uses synthetic addresses and test shipping. Checkout offers available test delivery services and prices. When the test provider is unavailable, offer a clearly labeled simulator fallback. A simulated quote is not a live carrier quote or a promise of actual delivery. No live label purchase or real delivery is authorized by this specification.

Use one stock location in the first release. Provider selection, credentials, actual free access, supported test services, and integration evidence belong on implementation branches. Account signup alone does not verify any of these capabilities. The $0 constraint applies to quoting, test fulfillment, labels, tracking, and retry behavior.

First-release synthetic destinations are limited to the contiguous US and Washington, DC. Alaska, Hawaii, territories, and other countries are outside that boundary. Enforce destination eligibility before quote/order acceptance; a simulator fallback does not expand coverage. An eligible region is not proof of a valid address or an available test service. Detailed address, postal, service, origin, and parcel validation still require specification and provider verification.

## Requirements

| ID | Requirement |
| --- | --- |
| FR-SHP-001 | Present available test delivery services and prices for customer selection before final purchase confirmation. |
| FR-SHP-002 | When the test provider is unavailable, offer clearly labeled simulated services/rates without implying carrier verification. |
| FR-SHP-003 | Preserve the selected service, rate, and source with the reviewed purchase. Recalculate and require review if delivery changes before acceptance. |
| FR-SHP-004 | Keep quoting and fulfillment in test/simulated operation, without live label purchases or real delivery. |
| FR-SHP-005 | Preserve visitor-workspace isolation across quotes, test shipments, tracking, retries, and callbacks. |
| FR-SHP-006 | Treat packing start and dispatch as authoritative fulfillment milestones for cancellation checks; a stale page cannot authorize cancellation after the applicable boundary. |
| FR-SHP-007 | Show customer-paid change-of-mind replacement outbound delivery in the accepted exchange quote; the store covers confirmed faulty, arrival-damaged, or incorrect-item replacement delivery. Keep return postage and original outbound delivery separate. |
| FR-SHP-008 | Limit first-release synthetic shipping destinations to the contiguous US and Washington, DC, including when using simulator fallback; regional eligibility does not prove test-provider service coverage. |
| FR-SHP-009 | Pack and dispatch all remaining purchased items of an original order together in one parcel; do not split its items or quantities into separate shipments. Returns and replacement shipments are separate journeys. |
| FR-SHP-010 | Mark dispatch at recorded carrier handover, with test or simulated evidence in the demonstration; label creation alone does not establish dispatch. |
| FR-SHP-011 | After staff confirms loss or non-receipt, offer the same purchased items as a replacement when stock permits or an eligible refund following the established preparation and distinct-administrator approval rules. |
| FR-SHP-012 | An approved refund for an entire original parcel confirmed lost/not received includes the remaining affected item, original delivery, and associated illustrative-tax amounts actually paid, reconciled against previous/pending refunds. |
| FR-SHP-013 | The store covers same-purchased-variant/quantity replacement after confirmed loss or non-receipt; charge the customer no additional item or replacement delivery amount. |
| FR-SHP-014 | Accept delivered-but-not-received reports submitted at or before recorded delivery plus thirty elapsed days, independent of visitor timezone; keep investigation distinct from timely submission and do not invent a delivery timestamp for other cases. |
| FR-SHP-015 | With no delivery recorded, accept non-delivery reports at or before recorded carrier handover plus sixty elapsed days, independent of visitor timezone; timely reporting starts investigation rather than automatically confirming loss. |
| FR-SHP-016 | Permit operations staff or an administrator to confirm loss/non-receipt after evidence review, with an audit record of the finding, supporting evidence, and actor; confirmation does not authorize a refund. |
| FR-SHP-017 | Record late arrival after a refund/replacement has started and require staff review before further action; prevent further duplicate remedies where possible without automatically charging the customer. |
| FR-SHP-018 | Keep an accepted original order's delivery address fixed. A different address requires cancellation under existing cutoffs/refund rules and a new order with fresh delivery, price, and stock admission; staff or demonstration roles cannot bypass this through an in-place edit. |
| FR-SHP-019 | After staff confirms missing purchased units in a delivered parcel, offer store-funded exact-variant replacement when available or an ordinary approved original-net-item/associated-tax refund. Retain original delivery for a partial missing-content refund; guard affected quantities/value against overlapping remedies (DEC-170). |
| FR-SHP-020 | In the demonstration, a handed-over parcel waits for a courier of its delivery company to accept it. After accepting, the courier records out for delivery, a failed attempt with a reason (tried again, or returned to the warehouse for a new handover) or the delivery. A courier sees and works only their own company's parcels. Only the courier's record delivers the parcel; tracking updates are kept for reference. The customer sees each step (DEC-227). |

## WF-SHP-001: select delivery

1. Obtain the checkout's synthetic address and parcel inputs. Enforce contiguous-US/DC destination eligibility and the eventual detailed address/parcel validation rules.
2. Request eligible delivery options from the test adapter under the verified implementation's $0 limits.
3. If the provider is unavailable, explain that condition and offer clearly labeled simulated options. Do not silently present fabricated rates as provider quotes.
4. Show the service, delivery price, and source before selection and include the chosen charge in the reviewed total.
5. If the inputs, option, source, or price change before acceptance, show the revised purchase for review. Provider recovery does not silently replace a previously selected simulator option.
6. Preserve the accepted commercial snapshot. An expired quote or later provider outage does not authorize a silent increase to the paid order's total.

Do not assume test-provider and simulator identifiers are interchangeable. Their relationship to later fulfillment needs an explicit adapter contract. If neither source can produce an eligible option, do not invent one or silently omit delivery charges; present the unavailable condition. Retry limits and the exact recovery experience remain to be specified.

The reviewed customer-paid outbound delivery amount is subject to the illustrative eight-percent test tax and is not discounted by an item promotion code. Preserve accepted delivery and associated test-tax components for later refund rules. Test-provider or simulated rates are inputs to the shared review, not authority to override the illustrative tax policy or original accepted totals. See [checkout totals](checkout-and-payments.md#demonstration-totals-and-promotion-codes).

## Fulfillment boundaries

### Accepted delivery address

DEC-110 / PQA-113 fixes the accepted original order's delivery address. Before final acceptance, an address edit still requires destination validation, refreshed delivery options/totals, and review. After acceptance, changing an address in an account profile or submitting a staff edit must not rewrite the order's accepted address or silently reroute its parcel.

For a different address, cancel the old order under the existing packing cutoff, staff-review boundary, payment reconciliation, and refund rules, then place a separately reviewed new order. A request alone is not cancellation; an unknown payment outcome is not a verified refund. The new order must pass current address/service eligibility, prices, stock, and applicable promotion admission. It does not inherit the old order's stock hold or promise its previous price/discount. After dispatch, this rule does not reopen cancellation or authorize carrier redirection. Return and replacement destination rules still require separate design.

### Packing and dispatch

Operations staff handle fulfillment under the access specification. Packing start ends customer self-service cancellation. Requests after that point require staff review before dispatch. After dispatch, received items use the return process; missing or undelivered parcels use the delivery-problem process below. Cancellation, packing, and dispatch must not produce contradictory recorded outcomes when processed concurrently. See [cancellation and refunds](cancellation-and-refunds.md).

Dispatch means recorded carrier handover, using test or simulated evidence in the public demonstration. Label creation, a delivery quote, or packing alone cannot establish that milestone. Exact evidence validation, test-label creation/voiding, handover simulation, tracking transitions, delivery notifications, failed-delivery handling, and stock consumption timing remain open.

Exchange replacement delivery is customer-paid for change of mind and store-covered for confirmed defective, damaged-on-arrival, or incorrect-item cases, using test/simulated costs. Any customer-paid charge belongs in the accepted replacement quote; item-price difference and delivery are separate components. See [returns and exchanges](returns-and-exchanges.md).

Delivered-item fault reports have an inclusive deadline of recorded delivery plus thirty times twenty-four hours, independent of visitor timezone, with fault-specific review. Authorized returns require recorded carrier handover within fourteen days of authorization; later transit, receipt, or inspection does not make on-time handover late. Label creation alone is not carrier handover. Missing or undelivered parcels use the two separate reporting rules in WF-SHP-003. Investigation details remain open; do not invent a delivery record to apply a delivery-based window.

## WF-SHP-002: pack and hand over one original-order parcel

1. Inspect the authoritative remaining purchase, excluding quantities whose cancellation was committed. Prepare all remaining items and quantities together in one parcel. An entirely cancelled order has nothing to dispatch.
2. Apply the order's payment/admission and fulfillment gates. The one-parcel rule cannot authorize shipping unpaid, cancelled, or unallocated items, or bypass concurrent cancellation checks.
3. Keep label preparation separate from dispatch. Record the parcel's authorized test or simulated carrier handover before showing the order as dispatched, preserving the source of that evidence.
4. Reconcile repeated handover actions and callbacks against the same original shipment; replay must not create another parcel, consume stock twice, or commit contradictory cancellation/dispatch outcomes.
5. In the demonstration, the parcel then waits for its delivery company's courier (DEC-227). The courier accepts it before recording anything else. A failed attempt keeps the parcel with the courier or returns it to the warehouse, where staff hand it over again, to the same company or another. The courier's delivery record is the delivery evidence.

No initial split shipments are permitted, including splitting a line's quantity. Exact one-parcel weights/dimensions and service limits remain design work. If a purchase cannot satisfy the eventual one-parcel rules, do not silently split it or invent carrier eligibility; admission and recovery behavior require specification. Returns, exchange replacements, and approved non-delivery replacements are separate journeys rather than a split of original-order fulfillment.

## WF-SHP-003: report and resolve loss or non-receipt

1. Verify customer access to the order using the existing account or guest ownership flow. Record the report and available shipment evidence within the authorized workspace; an order reference alone is insufficient.
2. Apply the appropriate report deadline below and route timely reports for staff investigation; investigation or approval need not finish within that submission window. A customer report is not itself confirmed loss, and a carrier delivery scan does not by itself resolve non-receipt. Operations staff or an administrator may confirm loss/non-receipt after reviewing evidence, auditing the finding, supporting evidence, and actor. Evidence requirements, investigation timing, and corrected delivery/handover handling remain open.
3. After staff confirms loss or non-receipt, offer replacement of the same purchased variants/quantities when stock permits, or an eligible refund. The store covers the replacement without an extra item or replacement delivery charge to the customer; a current price change does not authorize such a charge. Do not substitute another product or variant silently, promise unavailable stock, or introduce backorders. Replacement stock admission and reservation timing still need design.
4. Route an ordinary refund through preparation by operations staff or an administrator and approval by an administrator distinct from its preparer, using the original test payment method and reconciling prior adjustments. For an entire original parcel confirmed lost/not received, refund the full remaining amount actually paid for affected items, original outbound delivery, and associated illustrative tax. Use accepted net paid amounts, deduct previous refunds, and reconcile pending/uncertain refunds so items, delivery, and tax cannot be paid twice. Staff confirmation of non-delivery is not refund approval and does not create a new automatic technical-compensation exception. See [refund amount rules](cancellation-and-refunds.md#refund-destination-and-amount-rules).
5. Record the chosen remedy and its actual progress. Repeated reports, conflicting callbacks, and competing actions must not duplicate a replacement or refund the same eligible value twice. Keep replacement and refund accounting coherent rather than both completing the same remedy entitlement independently.

No receipt/inspection of goods the customer did not receive is a prerequisite borrowed from the standard return workflow. DEC-170 now fixes the partial missing-content remedy below. The whole-original-parcel rule does not automatically decide replacement-parcel or mixed-remedy refund accounting. Investigation/decision deadlines, detailed late-arrival resolution, and cancellation/change of an accepted remedy remain open. An approved remedy is not proof of completed dispatch or provider refund. All shipping and monetary processing remain test-only/simulated under the $0 constraint. No captured funds means no invented monetary payout; any replacement entitlement still follows its separate eligibility and stock gates.

### Confirmed missing units in a delivered parcel

DEC-170 covers a delivered parcel with some purchased units missing while other purchased units were received. Apply the existing delivered-report ownership and inclusive reporting-window checks; record the affected original variants/quantities and customer report against the actual shipment evidence. A delivered scan does not prove every purchased unit was in the parcel. Operations staff or an administrator investigates and records the confirmed finding and supporting reason/evidence with audit; a report alone grants no remedy.

Offer the customer either store-funded replacement of the exact missing purchased variants/quantities when stock permits or an eligible refund. Do not charge extra item value, replacement delivery or its illustrative tax for the store-covered replacement. Recheck stock admission before promising fulfillment; if exact stock is unavailable, offer the eligible refund rather than an unapproved variant substitute or backorder. Detailed replacement admission/hold contracts remain separate design work.

For a partial missing-content refund, use the affected units' original net paid item amounts and associated accepted tax allocations. Retain original outbound delivery and its tax, preserve the received items' accepted prices/discounts, and use the original test payment method. Operations or an administrator prepares the ordinary refund; a different administrator approves. A finding, customer remedy choice or approval is not verified provider completion, and a missing-content claim is not a technical-compensation exception.

For example, a purchase has net keyboard value $40.00, net mouse value $20.00 and delivery $5.00. Accepted illustrative tax is $3.20 + $1.60 + $0.40, for total paid $70.20. If staff confirms only the mouse is missing and the customer chooses refund, the ordinary proposal is $21.60 before prior/pending-adjustment reconciliation. Retain the keyboard and original delivery/tax, totaling $48.60. A later catalog or promotion edit does not change these accepted values.

Guard the affected original units and remaining financial value against pending/completed cancellations, returns, refunds and replacement remedies. Do not both replace and refund the same entitlement, refund received/unaffected units as missing, or refund original delivery through the partial-content path. A missing unit does not require the customer to return/receive/inspect an item they never received, and the report does not itself credit physical stock. Existing stock-correction and return-resale authority remain separate.

Show the requested missing quantities, investigation/finding, customer choice and actual remedy progress on the authorized case page. Replacement-parcel remedies, mixed-case eligibility and any later remedy change still need their applicable lineage/policy review; this decision does not broaden the confirmed whole-original-parcel refund rule. Ordinary report deadlines, customer ownership, demonstration isolation and test-only shipping remain unchanged.

### Non-delivery report deadlines

| Evidence at report submission | Inclusive standard reporting deadline |
| --- | --- |
| Recorded delivery, but customer reports non-receipt | Recorded delivery plus thirty times twenty-four hours |
| Recorded carrier handover with no delivery recorded | Recorded carrier handover plus sixty times twenty-four hours |

Use elapsed time independent of visitor timezone and retain the submission time and evidence used. A timely report starts investigation; the reporting deadline is not an automatic declaration of loss, refund approval, or investigation completion deadline. Do not invent delivery evidence to apply the thirty-day rule, substitute label creation for handover, or move the handover deadline on repeated callbacks or page refresh. Missing/corrected evidence and later tracking changes need detailed reconciliation rules; do not silently erase an already timely report when evidence changes.

## WF-SHP-004: review late arrival after a remedy starts

1. Record the late-arrival report/evidence against the original parcel and existing case in its authorized workspace. A new tracking message is evidence to review rather than an automatic charge or proof that every earlier action was wrong.
2. Before further remedy action, route the case for staff review and reconcile current refund, replacement, and shipment outcomes. Prevent further duplicate remedies where possible; an operation already completed or in flight must not be represented as safely stopped without verified evidence.
3. Preserve the history of completed refunds, dispatches, and staff findings. Do not automatically recharge the customer, reverse a recorded refund, create another replacement, or silently treat goods as returned/restocked merely because the original parcel arrived.
4. Record the staff resolution and any authorized next steps. DEC-171 fixes staff review and the replacement-parcel reporting windows. A store-funded return of surplus goods, remedy cancellation feasibility, carrier interception, and handling when both parcels arrived remain open; the review decision does not bypass ordinary refund approval or resale checks.

## Verification catalog

These are planned cases, not executed tests:

- **TV-SHP-001:** Customer selection includes a delivery service, price, and visible test/simulator source in the reviewed total.
- **TV-SHP-002:** Provider unavailability exposes a labeled simulated fallback without claiming a live or provider-verified quote.
- **TV-SHP-003:** Changed address, service, source, or price requires review before acceptance; an accepted total is preserved.
- **TV-SHP-004:** Public demonstration paths cannot trigger a live label purchase or real delivery.
- **TV-SHP-005:** Quotes and callbacks from one visitor or retired workspace cannot alter another visitor's purchase.
- **TV-SHP-006:** Concurrent cancellation and packing/dispatch cannot both commit conflicting fulfillment actions.
- **TV-SHP-007:** Replacement delivery payer follows the confirmed exchange reason and appears in the accepted quote when customer-paid; no component is silently substituted for original delivery or return postage.
- **TV-SHP-008:** Missing/undelivered parcel reports remain distinct from delivered-item fault/return windows and cannot create false delivery evidence.
- **TV-SHP-009:** An authorized return's recorded handover within fourteen days remains timely despite later transit/receipt/inspection; label creation or replayed notices alone cannot prove carrier handover.
- **TV-SHP-010:** Outside-boundary destinations are rejected consistently by test-provider and simulator paths; an eligible region alone cannot establish address validity or service availability.
- **TV-SHP-011:** All remaining original-order items/quantities dispatch in one parcel, excluding committed cancellations; entirely cancelled purchases and unsupported parcel sizes cannot silently produce split shipments.
- **TV-SHP-012:** Label creation or packing alone cannot mark dispatch. Valid recorded test/simulated handover preserves its source, while replay/concurrent cancellation cannot create another shipment or consume stock twice.
- **TV-SHP-013:** Authorized customer reports require staff confirmation before a loss/non-receipt remedy; a delivery scan alone cannot dismiss non-receipt or force the standard return workflow.
- **TV-SHP-014:** Confirmed non-delivery offers same-item replacement subject to stock or an eligible original-method refund; no silent substitution, backorder, self-approved refund, or automatic compensation is inferred.
- **TV-SHP-015:** Repeated reports, competing remedies, and callbacks cannot duplicate the same replacement/refund entitlement or falsely report remedy completion; detailed recovery cases remain to be specified.
- **TV-SHP-016:** An approved whole-original-parcel non-delivery refund includes remaining original net paid items, delivery, and their accepted illustrative tax once; previous/pending refunds, current prices, and duplicate callbacks cannot inflate it.
- **TV-SHP-017:** A confirmed non-delivery replacement uses the same purchased variants/quantities with no extra customer item or replacement delivery charge; stock shortages cannot silently create substitutions or backorders.
- **TV-SHP-018:** Delivered-but-not-received submission at exactly recorded delivery plus thirty times twenty-four hours is timely; later submission is outside the standard window regardless of visitor timezone. Timely submission is not lost merely because investigation finishes later.
- **TV-SHP-019:** A parcel without recorded delivery cannot receive an invented delivery timestamp/deadline; a delivery scan alone cannot prove receipt or bypass investigation, ownership, refund approval, or duplicate-remedy checks.
- **TV-SHP-020:** With no delivery recorded, a report at exactly recorded handover plus sixty times twenty-four hours is timely; a later report is outside the standard window regardless of visitor timezone. Refresh, label creation, and repeated tracking callbacks cannot reset that deadline.
- **TV-SHP-021:** Only an authorized operations/admin identity in the case's workspace can record evidence-based loss/non-receipt confirmation; the audited finding cannot bypass distinct-administrator refund approval.
- **TV-SHP-022:** Late-arrival reports after a refund/replacement starts enter staff review, preserve actual prior/in-flight outcomes, prevent further duplicate remedies where possible, and never automatically charge the customer or invent a completed stop/reversal/restock.
- **TV-SHP-023:** An accepted original-order address cannot be changed by customer/profile edits, staff, or demonstration roles; a new destination uses eligible cancellation and fresh order admission without silently transferring holds, prices, or promotion entitlement.

- **TV-SHP-024:** Staff-confirmed missing units in a delivered parcel offer stock-dependent store-funded exact replacement or an ordinary original-net-item/tax refund, retaining delivery/tax for the partial-content refund. Reproduce the $21.60 refund/$48.60 retained-value example without repricing received goods.
- **TV-SHP-025:** Competing or repeated missing-unit claims cannot both replace/refund the same entitlement, refund received units or duplicate value from other cases. Stock shortage cannot cause a silent variant substitute/backorder; no return inspection of never-received units or automatic original-stock credit is fabricated.
- **TV-SHP-026:** A delivery choice older than ten minutes, or past its source's earlier expiry, needs renewed review before purchase acceptance, and an accepted order is never repriced (DEC-184).
- **TV-SHP-027:** A tracking update is accepted only through the authenticated adapter handoff. One that only claims verification, or is stale, replayed or for an unrelated parcel, changes no shipment fact and is rejected with the shared invalid-callback error (DEC-187, DEC-188).
- **TV-SHP-028:** Ordering may request delivery quotes for a visitor only as a scoped service caller. The quote keeps its test or simulated source label and cannot be used for another visitor's order (DEC-195).
- **TV-SHP-029:** An original order and each replacement case have separate fulfillment orders with their own identifiers. Packing and shipment creation act on exactly the selected one, and a repeated or concurrent replacement case never selects another (DEC-201).
- **TV-SHP-030:** A handed-over parcel waits for its delivery company's courier. Recording out for delivery, a failed attempt or the delivery is refused until the courier accepts it, and a second acceptance is refused. A courier of another company cannot see or work the parcel. A tracking update that says delivered leaves it undelivered (DEC-227).
- **TV-SHP-031:** After a failed attempt the courier can go out again. A parcel returned to the warehouse leaves the courier's list, can be handed over again and must be accepted again. The customer sees each recorded step and the reason for a failed attempt, and the courier's delivery record moves the order to delivered once (DEC-227).

## Next decisions

Specify origin, detailed address/service validation within the selected region, one-parcel weights/dimensions and admission limits, quote expiry, rate/rounding rules, provider-failure behavior, handover evidence validation, and tracking. Define investigation/evidence and corrected-delivery handling, detailed evidence validation and replacement-parcel/mixed-remedy cases (partial missing-unit remedies are confirmed under DEC-170), replacement admission/destinations, and detailed late-arrival resolution. Both inclusive reporting windows, operations/admin confirmation, staff review of late arrival, and fixed accepted original-order addresses are confirmed alongside refund amounts, replacement costs, parcel/dispatch and destination scope. Follow [customer notifications](customer-notifications.md) for the confirmed update channels and remaining notification design. Free integration access and actual service coverage still require evidence on each implementation branch.
