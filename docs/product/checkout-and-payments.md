# Checkout and payments

Version 0.1 | 21 October 2026 | Status: specification in progress, not implementation evidence.

References: DEC-010, DEC-011, DEC-020, DEC-026, DEC-044 through DEC-046; PQA-047 through PQA-049. Delivery tasks: [commerce rules](https://github.com/tengtium-tech/NexShop/issues/3) and [reliable checkout](https://github.com/tengtium-tech/NexShop/issues/10).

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

Reservation duration, failed-payment retries, expiry, late-success handling, payment/order states, and compensation still require product decisions. Do not invent automatic refund exceptions: the currently accepted refund authority requires a proposal and a different authorized administrator's approval. If an exceptional automated compensation path is desired, it must be decided explicitly.

## Verification catalog

The following are planned cases, not executed tests:

- **TV-CHK-001:** A visitor entering checkout does not hold stock; the final confirmation enforces the selected reservation boundary.
- **TV-CHK-002:** A multi-line shortage rejects the full attempt with no charge or retained partial holds and preserves the basket.
- **TV-CHK-003:** Price changes are shown for review; stale, manipulated, or silently revised amounts cannot be charged.
- **TV-CHK-004:** A catalog-price edit after order acceptance does not rewrite the confirmed order/payment amount.
- **TV-CHK-005:** Repeated or concurrent confirmation does not duplicate orders, reservations, or payment effects.
- **TV-CHK-006:** Unknown reservation/payment outcomes enter recovery rather than causing an independent second purchase.
- **TV-CHK-007:** An unverified account cannot bypass account checkout verification, and guest checkout does not acquire account-only privileges.

## Next decisions

Choose reservation lifetime, retry behavior, expiry handling, and late payment success; define order/payment lifecycles and exceptional refund authority. Then specify shipping fees/options, total calculation, stock consumption, cancellation, returns, and exchanges. Concrete provider behavior belongs on implementation branches after validation.
