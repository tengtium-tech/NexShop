# Shipping and fulfillment

Version 0.1 | Baseline: 21 October 2026 | Updated: 22 October 2026 | Status: specification in progress, not implementation evidence.

References: DEC-009, DEC-012, DEC-042, DEC-051, DEC-052, DEC-072, DEC-073, DEC-075 through DEC-079, DEC-101 through DEC-106; PQA-044, PQA-054, PQA-055, PQA-075, PQA-076, PQA-078 through PQA-082, PQA-104 through PQA-109. Delivery tasks: [search and shipping workflows](https://github.com/tengtium-tech/NexShop/issues/4) and [shipping implementation](https://github.com/tengtium-tech/NexShop/issues/12).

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

Operations staff handle fulfillment under the access specification. Packing start ends customer self-service cancellation. Requests after that point require staff review before dispatch. After dispatch, received items use the return process; missing or undelivered parcels use the delivery-problem process below. Cancellation, packing, and dispatch must not produce contradictory recorded outcomes when processed concurrently. See [cancellation and refunds](cancellation-and-refunds.md).

Dispatch means recorded carrier handover, using test or simulated evidence in the public demonstration. Label creation, a delivery quote, or packing alone cannot establish that milestone. Exact evidence validation, test-label creation/voiding, handover simulation, tracking transitions, delivery notifications, failed-delivery handling, and stock consumption timing remain open.

Exchange replacement delivery is customer-paid for change of mind and store-covered for confirmed defective, damaged-on-arrival, or incorrect-item cases, using test/simulated costs. Any customer-paid charge belongs in the accepted replacement quote; item-price difference and delivery are separate components. See [returns and exchanges](returns-and-exchanges.md).

Delivered-item fault reports have an inclusive deadline of recorded delivery plus thirty times twenty-four hours, independent of visitor timezone, with fault-specific review. Authorized returns require recorded carrier handover within fourteen days of authorization; later transit, receipt, or inspection does not make on-time handover late. Label creation alone is not carrier handover. Missing or undelivered parcels use WF-SHP-003. Delivered-but-not-received reports have the separate confirmed reporting rule below; timing for parcels without a delivery record and investigation details remain open. Do not invent a delivery record to apply a delivery-based window.

## WF-SHP-002: pack and hand over one original-order parcel

1. Inspect the authoritative remaining purchase, excluding quantities whose cancellation was committed. Prepare all remaining items and quantities together in one parcel. An entirely cancelled order has nothing to dispatch.
2. Apply the order's payment/admission and fulfillment gates. The one-parcel rule cannot authorize shipping unpaid, cancelled, or unallocated items, or bypass concurrent cancellation checks.
3. Keep label preparation separate from dispatch. Record the parcel's authorized test or simulated carrier handover before showing the order as dispatched, preserving the source of that evidence.
4. Reconcile repeated handover actions and callbacks against the same original shipment; replay must not create another parcel, consume stock twice, or commit contradictory cancellation/dispatch outcomes.

No initial split shipments are permitted, including splitting a line's quantity. Exact one-parcel weights/dimensions and service limits remain design work. If a purchase cannot satisfy the eventual one-parcel rules, do not silently split it or invent carrier eligibility; admission and recovery behavior require specification. Returns, exchange replacements, and approved non-delivery replacements are separate journeys rather than a split of original-order fulfillment.

## WF-SHP-003: report and resolve loss or non-receipt

1. Verify customer access to the order using the existing account or guest ownership flow. Record the report and available shipment evidence within the authorized workspace; an order reference alone is insufficient.
2. For delivered-but-not-received claims, accept submission at or before the recorded delivery timestamp plus thirty times twenty-four hours, independent of visitor timezone. Route timely reports for staff investigation; investigation or approval need not finish within that submission window. A customer report is not itself confirmed loss. A carrier delivery scan does not by itself resolve non-receipt. Timing without a delivery record, corrected delivery evidence, evidence requirements, investigation timing, and detailed staff authority remain open.
3. After staff confirms loss or non-receipt, offer replacement of the same purchased variants/quantities when stock permits, or an eligible refund. The store covers the replacement without an extra item or replacement delivery charge to the customer; a current price change does not authorize such a charge. Do not substitute another product or variant silently, promise unavailable stock, or introduce backorders. Replacement stock admission and reservation timing still need design.
4. Route an ordinary refund through operations preparation and approval by an administrator distinct from its preparer, using the original test payment method and reconciling prior adjustments. For an entire original parcel confirmed lost/not received, refund the full remaining amount actually paid for affected items, original outbound delivery, and associated illustrative tax. Use accepted net paid amounts, deduct previous refunds, and reconcile pending/uncertain refunds so items, delivery, and tax cannot be paid twice. Staff confirmation of non-delivery is not refund approval and does not create a new automatic technical-compensation exception. See [refund amount rules](cancellation-and-refunds.md#refund-destination-and-amount-rules).
5. Record the chosen remedy and its actual progress. Repeated reports, conflicting callbacks, and competing actions must not duplicate a replacement or refund the same eligible value twice. Keep replacement and refund accounting coherent rather than both completing the same remedy entitlement independently.

No receipt/inspection of goods the customer did not receive is a prerequisite borrowed from the standard return workflow. The whole-original-parcel refund rule does not decide partial missing-content or replacement-parcel refund accounting. Timing without recorded delivery, decision deadlines, later recovery/delivery after a remedy, and cancellation/change of an accepted remedy remain open. An approved remedy is not proof of completed dispatch or provider refund. All shipping and monetary processing remain test-only/simulated under the $0 constraint. No captured funds means no invented monetary payout; any replacement entitlement still follows its separate eligibility and stock gates.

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

## Next decisions

Specify origin, detailed address/service validation within the selected region, one-parcel weights/dimensions and admission limits, quote expiry, rate/rounding rules, provider-failure behavior, handover evidence validation, tracking, and notifications. Define no-delivery-record timing, investigation/evidence and corrected-delivery handling, partial-content/replacement-parcel cases, replacement admission, and later-delivery recovery. Whole-original-parcel refund components, store-covered same-item replacement, and the inclusive thirty-elapsed-day delivered-but-not-received reporting window are confirmed alongside parcel/dispatch, remedy choices, and destination scope. Free integration access and actual service coverage still require evidence on each implementation branch.
