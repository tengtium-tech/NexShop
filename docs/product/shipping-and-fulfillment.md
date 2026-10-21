# Shipping and fulfillment

Version 0.1 | 21 October 2026 | Status: specification in progress, not implementation evidence.

References: DEC-009, DEC-012, DEC-042, DEC-051, DEC-052, DEC-072, DEC-073, DEC-075 through DEC-079; PQA-044, PQA-054, PQA-055, PQA-075, PQA-076, PQA-078 through PQA-082. Delivery tasks: [search and shipping workflows](https://github.com/tengtium-tech/NexShop/issues/4) and [shipping implementation](https://github.com/tengtium-tech/NexShop/issues/12).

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

Operations staff handle fulfillment under the access specification. Packing start ends customer self-service cancellation. Requests after that point require staff review before dispatch. Once dispatched, the customer follows the return process. Cancellation, packing, and dispatch must not produce contradictory recorded outcomes when processed concurrently. See [cancellation and refunds](cancellation-and-refunds.md).

Exact dispatch evidence, test-label creation/voiding, carrier handoff simulation, tracking transitions, delivery notifications, failed-delivery handling, and stock consumption timing remain open. A label being created is not yet a selected definition of dispatch.

Exchange replacement delivery is customer-paid for change of mind and store-covered for confirmed defective, damaged-on-arrival, or incorrect-item cases, using test/simulated costs. Any customer-paid charge belongs in the accepted replacement quote; item-price difference and delivery are separate components. See [returns and exchanges](returns-and-exchanges.md).

Delivered-item fault reports have an inclusive deadline of recorded delivery plus thirty times twenty-four hours, independent of visitor timezone, with fault-specific review. Authorized returns require recorded carrier handover within fourteen days of authorization; later transit, receipt, or inspection does not make on-time handover late. Label creation alone is not carrier handover. Missing or undelivered parcels require a separate delivery-problem workflow with its own still-open investigation, reporting, and remedy rules. Do not invent a delivery record to apply the delivered-item window.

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

## Next decisions

Specify origin, detailed address/service validation within the selected region, parcel weights/dimensions, quote expiry, rate/rounding rules, provider-failure behavior, label/dispatch evidence, tracking, and notifications. Destination scope is confirmed; free integration access and actual service coverage still require evidence on each implementation branch.
