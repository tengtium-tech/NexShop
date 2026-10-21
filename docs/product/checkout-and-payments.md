# Checkout and payments

Version 0.1 | 21 October 2026 | Status: specification in progress, not implementation evidence.

References: DEC-010, DEC-011, DEC-020, DEC-026, DEC-044 through DEC-049; PQA-047 through PQA-052. Delivery tasks: [commerce rules](https://github.com/tengtium-tech/NexShop/issues/3) and [reliable checkout](https://github.com/tengtium-tech/NexShop/issues/10).

## Confirmed checkout behavior

Customers can use guest checkout or sign in. Account-based checkout requires verified email; guest checkout follows its separate ownership/access rules. See [access and identity](access-and-identity.md).

Browsing, basket changes, and entering checkout do not reserve stock. Reserve only when the customer submits final Place order confirmation, after reviewing the purchase, and before completing payment. Each basket/order line identifies its selected variant. See [catalog and inventory](catalog-and-inventory.md).

Checkout uses current authoritative prices. Show any changed line prices and totals for review and confirmation; a browser's old basket amount is not authoritative. If the reviewed purchase changes before acceptance, return it for review rather than silently charging a different amount. No price-lock duration is selected. Once an order is accepted, its confirmed commercial snapshot is not rewritten by a later catalog-price edit.

Stock admission is all-or-nothing for the confirmed purchase. If any requested line lacks stock, reject the entire attempt, do not charge, release any provisional partial reservations, identify unavailable items, and preserve the basket for revision. Do not substitute variants, reduce quantities, or create a partial purchase automatically.

## Requirements

| ID | Requirement |
| --- | --- |
| FR-CHK-001 | Support guest and signed-in checkout; enforce the account-email verification gate on account checkout. |
| FR-CHK-002 | Present selected variants, quantities, current authoritative line prices, and the reviewed total before final confirmation. |
| FR-CHK-003 | Show changed prices/totals and require review before acceptance; do not silently charge revised amounts. |
| FR-CHK-004 | Reserve stock on final Place order confirmation, not when entering checkout. |
| FR-CHK-005 | Reject the whole attempt for any definitive stock shortage; no charge or retained partial reservation is permitted for that rejected attempt. |
| FR-CHK-006 | Preserve a rejected attempt's basket and explain which items need revision; do not create an automatic partial purchase. |
| FR-CHK-007 | Prevent retried confirmation from duplicating orders, reservations, or payment effects; reconcile unknown outcomes instead of treating a timeout as proof of failure. |
| FR-CHK-008 | Preserve the confirmed order's item/price/quantity/currency snapshot and use its accepted total for the associated payment. |
| FR-CHK-009 | The pending-payment reservation expires fifteen minutes from creation and cannot be extended by refresh. |
| FR-CHK-010 | After verified late payment and prior stock release, try to reacquire every original item/quantity for the same order at its accepted prices; do not charge again or silently substitute a partial purchase. |
| FR-CHK-011 | If complete late-payment stock recovery is impossible, cancel fulfillment and route the successful payment for refund; permit policy-qualified automatic compensation with duplicate protection and an audit record. |
| FR-CHK-012 | Ordinary requested refunds retain distinct-administrator approval. Ambiguous compensation, payment, or inventory outcomes require reconciliation/review rather than guessed fulfillment or duplicate refunds. |

## WF-CHK-001: review and confirm a purchase

Preconditions: a customer has a basket; checkout contact, shipping, and total components must satisfy their eventual product rules. Exact address, shipping, tax, and discount policies remain open.

1. Identify the customer or guest checkout context and applicable access rules.
2. Resolve the selected variants and quantities and validate current authoritative prices and availability.
3. Present the purchase for review. If prices or totals change, show the differences and require confirmation of the revised purchase.
4. On final Place order confirmation, revalidate the reviewed purchase and enforce all-or-nothing stock admission.
5. If a line has insufficient stock, reject the attempt, release provisional partial holds safely, preserve the basket, and identify what needs revision. Do not charge.
6. If the reviewed prices no longer match the accepted pricing decision, require another review rather than silently revising the charge.
7. After successful admission, retain the confirmed commercial snapshot and associated reservations, then proceed with test payment processing under the final payment lifecycle.

The business admission decision must remain coherent across retries and failures. This document does not select a distributed transaction, API payload, data schema, lock, or provider. Exactly how a price version and reservation outcome are coordinated belongs to technical design and its failure tests.

## Payment outcome boundaries

Use test payments. A browser success screen is not the sole authority for recording payment success. Verify provider outcomes and make state changes and repeated delivery safe. A timeout or missing callback is an unknown outcome requiring reconciliation, not permission to charge again or abandon reserved stock blindly.

The pending-payment stock window is fifteen minutes from reservation creation. Refresh does not renew it. At its deadline, the unpaid hold expires under the inventory rules; an unknown payment remains subject to reconciliation rather than being declared failed merely because time elapsed. Inventory committed to a verified paid order is not an unpaid hold and must not be released by a stale expiry job.

## WF-CHK-002: recover verified late payment

Trigger: payment is verified successful after the pending-payment stock hold has been released. A delayed event alone does not prove stock was released; first inspect the recorded payment and allocation outcome.

1. Match the verified payment to its existing order and attempt; reconcile amount/currency and previous outcomes.
2. If success and allocation were already committed, handle repeated notification without another stock change, charge, or refund.
3. If this is eligible reservation-expiry recovery, attempt all-or-nothing reacquisition of the original variants/quantities for that order. Preserve the confirmed commercial snapshot and do not create another charge.
4. If all stock is reacquired, commit the paid order's allocation and allow normal fulfillment.
5. If full recovery definitively fails, release provisional recovery holds, cancel fulfillment, and route the payment to technical compensation.
6. If payment, stock, or prior compensation is uncertain or conflicts with another recorded outcome, reconcile or require review before proceeding.

Reservation expiry is distinct from an explicit customer/staff cancellation. Do not use this recovery rule to revive an intentionally cancelled order, an already compensated order, or a purchase already committed to a conflicting terminal outcome. Enforce one coherent fulfillment/compensation outcome under concurrent callbacks and jobs. Exact states and cancellation interactions require the final lifecycle specification.

## Qualified automatic compensation

DEC-049 creates a narrow exception to human refund approval. The currently established qualifying scenario is verified late payment for an order whose original stock cannot be fully reacquired and whose fulfillment is cancelled. Additional technical-failure categories require explicit definition before automatic processing; do not interpret every exception or timeout as qualifying.

Determine eligibility from verified payment, order, inventory, and compensation records. A caller's label or reason alone cannot authorize the exception. Limit compensation to the eligible, captured and not-already-refunded payment amount. Preserve duplicate protection under retries and uncertainty, and record the system actor, policy/reason, related records, requested amount, provider outcome, and reconciliation status without secrets.

Customer-requested and staff-initiated refunds retain operations preparation and a different administrator's approval. Ambiguous or conflicting compensation cases require review. A refund request/approval is not evidence that the payment provider completed it; continue reconciliation without duplicate refunds. Staff cannot bypass their permission limits by marking a normal return or cancellation as a technical failure.

Failed-payment retries, detailed payment/order states, allocation timing, and any additional compensation categories remain to be specified.

## Verification catalog

The following are planned cases, not executed tests:

- **TV-CHK-001:** A visitor entering checkout does not hold stock; the final confirmation enforces the selected reservation boundary.
- **TV-CHK-002:** A multi-line shortage rejects the full attempt with no charge or retained partial holds and preserves the basket.
- **TV-CHK-003:** Price changes are shown for review; stale, manipulated, or silently revised amounts cannot be charged.
- **TV-CHK-004:** A catalog-price edit after order acceptance does not rewrite the confirmed order/payment amount.
- **TV-CHK-005:** Repeated or concurrent confirmation does not duplicate orders, reservations, or payment effects.
- **TV-CHK-006:** Unknown reservation/payment outcomes enter recovery rather than causing an independent second purchase.
- **TV-CHK-007:** An unverified account cannot bypass account checkout verification, and guest checkout does not acquire account-only privileges.
- **TV-CHK-008:** The unpaid reservation expires at fifteen minutes regardless of refresh, while recorded paid allocation survives stale expiry processing.
- **TV-CHK-009:** Verified late payment recovers the exact original order only when every item can be reacquired, preserving confirmed prices and creating no second charge.
- **TV-CHK-010:** Failed complete recovery cancels fulfillment and runs only qualified compensation; repeated events cannot duplicate a refund or leave partial stock held.
- **TV-CHK-011:** A staff-supplied technical-failure label cannot bypass ordinary refund approval; ambiguous eligibility is routed to review.
- **TV-CHK-012:** Concurrent recovery, compensation, and expiry processing cannot both fulfill and compensate the same payment or refund beyond the eligible unrefunded amount.

## Next decisions

Define failed-payment retries, payment/order states, cancellation interactions, and recovery/compensation races. Then specify shipping fees/options, total calculation, stock consumption, cancellation, returns, and exchanges. Additional automatic-compensation reasons require explicit rules. Concrete provider behavior belongs on implementation branches after validation.
