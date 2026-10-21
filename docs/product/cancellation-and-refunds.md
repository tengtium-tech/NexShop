# Cancellation and refunds

Version 0.1 | 21 October 2026 | Status: specification in progress, not implementation evidence.

References: DEC-013, DEC-023 through DEC-027, DEC-036, DEC-049, DEC-052 through DEC-055; PQA-025 through PQA-029, PQA-038, PQA-052, PQA-055 through PQA-058. Delivery tasks: [commerce rules](https://github.com/tengtium-tech/NexShop/issues/3) and [post-purchase implementation](https://github.com/tengtium-tech/NexShop/issues/13).

## Confirmed cancellation boundary

Customers may cancel the whole order, individual items, or part of an item's quantity while preserving the remaining purchase. Self-service is available before operations starts packing. After packing starts and before dispatch, submit a request for staff review. After dispatch, use the return process. Selecting fewer items does not grant a later cancellation cutoff or permission to cancel dispatched quantities.

Standard return requests have a thirty-day window after recorded delivery. Opened items may qualify after reasonable tryout if inspection finds them undamaged and all required accessories included. Defect and delivery-damage cases are assessed separately. See [returns and exchanges](returns-and-exchanges.md). Refund amounts/methods, detailed exception handling, and exchanges still require specification.

Every action requires ownership and role authorization. Unlinked guest orders use the selected email-code access flow; linked orders require the owning account. An order reference alone cannot authorize cancellation or reveal protected data. See [access and identity](access-and-identity.md).

## Requirements

| ID | Requirement |
| --- | --- |
| FR-CAN-001 | Allow authorized customer self-service cancellation only while packing has not started. |
| FR-CAN-002 | After packing starts and before dispatch, route customer cancellation requests to staff review; a request alone does not establish cancellation. |
| FR-CAN-003 | After dispatch, direct the customer to the return workflow under its eventual eligibility rules. |
| FR-CAN-004 | Recheck authoritative fulfillment state when committing a cancellation; prevent contradictory cancellation, packing, or dispatch outcomes under retries/concurrency. |
| FR-CAN-005 | Keep cancellation and refund outcomes separate. A cancelled paid order can still have a pending refund. |
| FR-CAN-006 | Support whole-order, selected-item, and partial-quantity cancellation; preserve the uncancelled purchase and prevent cancellation beyond the remaining eligible quantities. |
| FR-CAN-007 | Repeated or competing quantity-level requests cannot release stock, cancel units, or refund value more than once; preserve original purchase history and recorded adjustments. |
| FR-RFD-001 | Ordinary cancellation/return refunds require operations preparation and a different administrator's approval; no self-approval. |
| FR-RFD-002 | Apply automatic technical compensation only under explicitly qualifying policy, with duplicate protection and an audit record; ordinary customer cancellation is not itself that exception. |
| FR-RFD-003 | Verify payment/refund outcomes and reconcile uncertainty without duplicate refunds or refunds beyond the eligible unrefunded amount. |

## WF-CAN-001: cancel before packing

1. Verify the customer's access to the purchase and inspect its recorded fulfillment/payment context.
2. Present the cancellation action only when eligible and let the customer select the whole order, items, or quantities. Validate selections against the remaining eligible quantities. A visible button is not authoritative permission.
3. On submission, recheck that packing has not started and commit an outcome coherent with competing packing/dispatch work.
4. If packing already started, explain the changed state and offer staff review while the order remains undispatched. After dispatch, use returns.
5. On confirmed cancellation, stop only the cancelled fulfillment work and arrange safe release of its applicable stock under the final inventory lifecycle. Preserve uncancelled items and quantities. Repeated requests must not release stock twice or recreate a refund case.
6. For a verified paid purchase, start the ordinary refund-proposal workflow. Show cancellation separately from refund pending/completed status. Refund calculation and timing remain open.

An unknown payment outcome requires reconciliation, not an assumption that no money was taken. Explicitly cancelled orders are not revived by the reservation-expiry late-payment recovery path. Conflicting payment evidence requires controlled recovery/review under the final state model. See [checkout and payments](checkout-and-payments.md).

Keep the original commercial snapshot and record quantity cancellations and subsequent refunds as adjustments. Partial cancellation does not silently reprice retained items or authorize another charge. Exact shipping/tax/discount allocation, payment adjustment before capture, and late-payment recovery after a partial cancellation remain open. Do not use the original full-order recovery rule to restore explicitly cancelled units.

## WF-CAN-002: request cancellation after packing starts

The authorized customer submits a request while the purchase is not yet dispatched. Staff review whether fulfillment can still be stopped. Submission does not automatically cancel the purchase, release stock, complete a refund, or guarantee approval.

An approval must recheck the authoritative fulfillment state and coordinate stopping work before dispatch can commit. If dispatch wins, apply the post-dispatch return path. Exact reviewer authority, review deadlines, dispatch holds during review, and rejection reasons remain open. Do not infer that a pending review automatically pauses dispatch.

## Refund authority and evidence

Operations prepares an ordinary refund proposal. An administrator with a different staff identity approves or rejects it. Approval and payment-provider completion are distinct; material changes to the approved proposal require fresh approval. Retried/uncertain execution must be reconciled without another independent refund.

DEC-049 permits narrowly defined system compensation. The currently confirmed scenario is verified late payment after stock release, failed full recovery of the original stock, and cancelled fulfillment. Customer-requested cancellation or a staff-entered technical-failure label does not by itself qualify. Additional categories need explicit policy. Ambiguous cases require review.

The public demonstration uses test payments. These rules specify product behavior and do not establish successful provider access, real-money processing, or executed integration tests.

## Verification catalog

These are planned cases, not executed tests:

- **TV-CAN-001:** An authorized customer can cancel before packing; an order reference or another visitor's session cannot grant access.
- **TV-CAN-002:** A stale pre-packing screen cannot bypass a newly committed packing start; the request follows staff review before dispatch.
- **TV-CAN-003:** After dispatch, cancellation is unavailable and the return path remains subject to its eligibility policy.
- **TV-CAN-004:** Concurrent cancellation, packing, and dispatch cannot produce contradictory commitments; replay cannot double-release stock or duplicate refund proposals.
- **TV-CAN-005:** Paid cancellation displays refund pending until the approved test refund is verified complete.
- **TV-CAN-006:** A customer cancellation cannot bypass distinct-administrator refund approval through the technical-compensation path.
- **TV-CAN-007:** An explicit cancellation is not silently undone by late-payment recovery; unknown/conflicting outcomes enter reconciliation/review.
- **TV-CAN-008:** Cancelling one item or part of its quantity preserves the remaining purchase and releases only applicable cancelled allocations.
- **TV-CAN-009:** Overlarge, stale, repeated, or concurrent quantity requests cannot cancel more than eligible units or duplicate stock releases/refund effects.
- **TV-CAN-010:** Partial cancellation cannot bypass the packing/dispatch cutoff, silently reprice retained items, or revive cancelled units through late-payment recovery.

## Next decisions

Specify refund components/methods, staff review authority and timing, inventory release, pending/unknown-payment and partial-cancellation transitions, return handling/inspection, exception policies, and exchanges. Whole/partial cancellation and standard return window/condition are confirmed. Preserve the full post-purchase scope while each workflow is completed.
