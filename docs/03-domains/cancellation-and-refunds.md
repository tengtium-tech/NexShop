# Cancellation and refunds

Version 0.1 | October 2026 | Status: specification in progress, not implementation evidence.

References: DEC-013, DEC-023 through DEC-027, DEC-036, DEC-049, DEC-052 through DEC-060, DEC-063, DEC-064, DEC-068, DEC-074 through DEC-078, DEC-084, DEC-087, DEC-088, DEC-102 through DEC-104, DEC-110, DEC-111; PQA-025 through PQA-029, PQA-038, PQA-052, PQA-055 through PQA-063, PQA-066, PQA-067, PQA-071, PQA-077 through PQA-081, PQA-087, PQA-090, PQA-091, PQA-105 through PQA-107, PQA-113, PQA-114. Delivery tasks: [commerce rules](https://github.com/tengtium-tech/NexShop/issues/3) and [post-purchase implementation](https://github.com/tengtium-tech/NexShop/issues/13).

## Purpose and exclusions

This document specifies order cancellation and the **Payments and refunds** responsibilities for ordinary refunds: eligibility routes, refund components and destination, and the separation of proposal, approval and execution.

Out of scope here: purchase admission and payment settlement ([checkout and payments](checkout-and-payments.md)), packing and dispatch progress ([shipping and fulfillment](shipping-and-fulfillment.md)), and return or exchange case decisions ([returns and exchanges](returns-and-exchanges.md)). A refund never by itself cancels units, dispatches goods or restocks them, and an ordinary refund is never approved by the identity that prepared it.

## Confirmed cancellation boundary

Customers may cancel the whole order, individual items, or part of an item's quantity while preserving the remaining purchase. Self-service is available before operations starts packing. After packing starts and before dispatch, submit a request for staff review. Dispatch occurs at recorded test/simulated carrier handover, not label creation. After dispatch, received items use the return process; loss or non-receipt uses the [delivery-problem workflow](shipping-and-fulfillment.md#wf-shp-003-report-and-resolve-loss-or-non-receipt). Selecting fewer items does not grant a later cancellation cutoff or permission to cancel dispatched quantities.

Standard return requests have a fixed inclusive deadline of recorded delivery plus thirty times twenty-four hours, independent of visitor timezone. Opened items may qualify after reasonable tryout if inspection finds them undamaged with required accessories. Defect and delivery-damage cases use separate evidence/review under the same report cutoff. Authorized return shipments require recorded carrier handover within fourteen days of authorization. See [returns and exchanges](returns-and-exchanges.md). Item/delivery refund components are confirmed below; detailed allocations and exchange settlement still require specification.

Every action requires ownership and role authorization. Unlinked guest orders use the selected email-code access flow; linked orders require the owning account. An order reference alone cannot authorize cancellation or reveal protected data. See [access and identity](access-and-identity.md).

An accepted original order's address remains fixed (DEC-110 / PQA-113). A customer needing a different address uses eligible cancellation and a new reviewed purchase; this does not extend the packing/dispatch cutoff, make a pending refund complete, or transfer the old purchase's stock/price/promotion entitlement. See [accepted delivery address](shipping-and-fulfillment.md#accepted-delivery-address). Communicate actual cancellation and refund progress through [customer notifications](customer-notifications.md), keeping approval and verified refund completion distinct.

## Requirements

| ID | Requirement |
| --- | --- |
| FR-CAN-001 | Allow authorized customer self-service cancellation only while packing has not started. |
| FR-CAN-002 | After packing starts and before dispatch, route customer cancellation requests to staff review; a request alone does not establish cancellation. |
| FR-CAN-003 | After dispatch, direct received-item cases to the return workflow and missing/undelivered parcels to the delivery-problem workflow; do not treat non-receipt as a standard return. |
| FR-CAN-004 | Recheck authoritative fulfillment state when committing a cancellation; prevent contradictory cancellation, packing, or dispatch outcomes under retries/concurrency. |
| FR-CAN-005 | Keep cancellation and refund outcomes separate. A cancelled paid order can still have a pending refund. |
| FR-CAN-006 | Support whole-order, selected-item, and partial-quantity cancellation; preserve the uncancelled purchase and prevent cancellation beyond the remaining eligible quantities. |
| FR-CAN-007 | Repeated or competing quantity-level requests cannot release stock, cancel units, or refund value more than once; preserve original purchase history and recorded adjustments. |
| FR-CAN-008 | If a cancellation request passes the authoritative normal cutoff/staff gate while payment is unresolved, protect it and pause conflicting fulfillment. Reconcile the existing payment without another charge, then finalize cancellation and any ordinary approved refund; do not route it to late-recovery fulfillment or automatic technical compensation (DEC-161). |
| FR-RFD-001 | Ordinary cancellation/return refunds may be prepared by operations staff or an administrator and require a different administrator's approval; no self-approval. |
| FR-RFD-002 | Apply automatic technical compensation only under explicitly qualifying policy, with duplicate protection and an audit record; ordinary customer cancellation is not itself that exception. |
| FR-RFD-003 | Verify payment/refund outcomes and reconcile uncertainty without duplicate refunds or refunds beyond the eligible unrefunded amount. |
| FR-RFD-004 | Refund approved amounts through the original test payment to its original payment method; do not issue store credit or redirect refunds to a caller-supplied destination. |
| FR-RFD-005 | Approved whole-order cancellation before dispatch refunds the full amount paid, including original delivery and associated test tax, with no cancellation fee; account for previous refunds to prevent over-refunding. |
| FR-RFD-006 | Partial pre-dispatch cancellation refunds cancelled units at original net paid prices plus associated test tax. Retain original delivery while items remain and do not reprice retained items. |
| FR-RFD-007 | Accepted change-of-mind returns refund the accepted items at original net paid amounts plus associated test tax; retain original outbound delivery, even if all items are returned under that policy. |
| FR-RFD-008 | Approved confirmed-fault refunds use affected original net paid item amounts plus associated test tax; retain original outbound delivery for partial fault refunds and refund it in full only if all purchased items qualify, reconciling prior refunds. |
| FR-RFD-009 | For an approved whole-original-parcel loss/non-receipt refund, include remaining affected item, original outbound delivery, and associated illustrative-tax amounts actually paid; reconcile prior/pending refunds and retain ordinary distinct-administrator approval. |

The [money/cancellation policy](../02-business/money-allocation-and-cancellation-policies.md) specifies accepted unit/line tax allocations and protected unresolved-payment cancellation. Original component history and remaining refundable value still govern all amounts.

## WF-CAN-001: cancel before packing

1. Verify the customer's access to the purchase and inspect its recorded fulfillment/payment context.
2. Present the cancellation action only when eligible and let the customer select the whole order, items, or quantities. Validate selections against the remaining eligible quantities. A visible button is not authoritative permission.
3. On submission, recheck that packing has not started and commit an outcome coherent with competing packing/dispatch work.
4. If packing already started, explain the changed state and offer staff review while the order remains undispatched. After dispatch, use returns for received items or the delivery-problem workflow for loss/non-receipt.
5. On confirmed cancellation, stop only the cancelled fulfillment work and arrange safe release of its applicable stock under the final inventory lifecycle. Preserve uncancelled items and quantities. Repeated requests must not release stock twice or recreate a refund case.
6. For a verified paid purchase, start the ordinary refund-proposal workflow. Show cancellation separately from refund pending/completed status. Apply the whole/partial amount rules below; detailed allocation and timing remain open.

An unknown payment outcome requires reconciliation, not an assumption that no money was taken. Explicitly cancelled orders are not revived by the reservation-expiry late-payment recovery path. Conflicting payment evidence requires controlled recovery/review under the final state model. See [checkout and payments](checkout-and-payments.md).

Keep the original commercial snapshot and record quantity cancellations and subsequent refunds as adjustments. Partial cancellation does not reprice retained items or authorize another charge. Item/delivery refund components are confirmed below; exact tax/discount allocation and rounding, payment adjustment before capture, and late-payment recovery after a partial cancellation remain open. Do not use the original full-order recovery rule to restore explicitly cancelled units.

## WF-CAN-002: request cancellation after packing starts

The authorized customer submits a request while the purchase is not yet dispatched. Staff review whether fulfillment can still be stopped. Submission does not automatically cancel the purchase, release stock, complete a refund, or guarantee approval.

An approval must recheck the authoritative fulfillment state and coordinate stopping work before dispatch can commit. If dispatch wins, apply the post-dispatch return path. Under DEC-175, operations staff or an administrator decides an eligible request after packing starts and before handover, rechecking the authoritative packing and handover state; this grants no financial approval. Either may also initiate cancellation of the affected units of a paid purchase that cannot be fulfilled, followed by an ordinary refund (BR-066). Review deadlines, dispatch holds during review, and rejection reasons remain open. Do not infer that a pending review automatically pauses dispatch.

## Refund authority and evidence

Operations staff or an administrator may prepare an ordinary refund proposal. An administrator with a different staff identity approves or rejects it. Approval and payment-provider completion are distinct; material changes to the approved proposal require fresh approval. Retried/uncertain execution must be reconciled without another independent refund.

DEC-049 permits narrowly defined system compensation. Checkout scenarios are verified late payment with failed exact stock recovery or failed original promotion-capacity recovery under DEC-087, with fulfillment cancelled. Refund eligible captured funds without increasing the accepted price or bypassing the cap. DEC-068 separately covers only late exchange extra payment when exact eligible replacement recovery cannot be performed; it does not automatically refund the original returned-item value. These categories require duplicate protection, verified records, and an audit trail. Customer cancellation or a staff-entered technical-failure label does not by itself qualify. Further categories need explicit policy; ambiguous cases require review. See [checkout compensation](checkout-and-payments.md#qualified-automatic-compensation) and [exchange recovery](returns-and-exchanges.md#wf-exc-003-recover-late-exchange-extra-payment).

The public demonstration uses test payments. These rules specify product behavior and do not establish successful provider access, real-money processing, or executed integration tests.

## Refund destination and amount rules

DEC-056 requires approved refunds through the original test payment to its original payment method. There is no store-credit balance or customer-specified alternative refund destination. A failed or unknown provider refund does not authorize redirecting the money or recording a completed refund; reconcile or require review without duplicate execution.

For approved cancellation of the entire order before dispatch, DEC-057 refunds the full amount actually paid: purchased items, original outbound delivery charge, and associated test tax. Charge no cancellation fee. Use the accepted purchase/payment records rather than current catalog prices or an undiscounted list total. Previous completed or pending refunds must be reconciled so cumulative refund effects cannot exceed the eligible amount paid.

For partial pre-dispatch cancellation, DEC-059 refunds cancelled units at their original net paid prices plus associated test tax. Preserve retained items' prices and keep the original delivery charge while items remain. Do not recalculate a retained item's price because cancellation would change a promotion threshold. If the whole order is ultimately cancelled before dispatch, apply DEC-057 to the full paid amount and reconcile prior refunds so delivery and previously refunded units are not refunded twice.

For an accepted post-delivery change-of-mind return, DEC-060 refunds accepted returned items at original net paid amounts plus associated test tax. Keep original outbound delivery, including when all items are returned under this policy. This is distinct from cancelling an entire order before dispatch.

For an approved confirmed-fault refund, DEC-074 uses affected items' original net paid amounts plus associated test tax. Retain original outbound delivery for partial fault refunds and refund it in full only if all purchased items qualify. All-selected case lines, all remaining lines, or mixed fault/change-of-mind reasons do not by themselves establish that condition. Reconcile earlier item/delivery refunds so staged cases cannot refund the same component twice. Store-covered return postage remains a separate component; detailed tax/rounding and mixed/prior-adjustment allocation still require design.

For an approved whole-original-parcel loss/non-receipt refund, DEC-104 / PQA-107 includes the full remaining amount actually paid for affected items, original outbound delivery, and associated illustrative tax. Use accepted net paid component amounts and reconcile previous, pending, and uncertain refunds; neither earlier item refunds nor a later whole-parcel case can duplicate delivery or tax reimbursement. This rule does not establish refund amounts for partial missing contents or loss of a replacement parcel. Staff confirmation of non-delivery is separate from refund preparation/approval. See the [delivery-problem workflow](shipping-and-fulfillment.md#wf-shp-003-report-and-resolve-loss-or-non-receipt).

These calculations do not waive preparation by authorized staff, required inspection for ordinary returns, or distinct-administrator approval. Non-receipt does not require returning goods never received. Detailed unit-level discount/test-tax allocations, rounding, prior-adjustment reconciliation, and multiple payment records still need explicit design. Never substitute current catalog prices or an undiscounted list total for original net paid amounts. Unpaid or uncaptured amounts are not refundable captured funds; cancellation/payment adjustment before capture remains separate lifecycle work.

Accepted amounts use the illustrative eight-percent tax on net items after the order's single item-discount code and on customer-paid outbound delivery. Preserve original discount and component-tax allocations. Refund associated accepted tax with the eligible refunded component; retaining original delivery retains its associated tax. Do not recalculate a promotion threshold or a later edited rule to reprice retained items. DEC-159/160/162 fix accepted unit rounding/allocation and DEC-163 fixes first-exchange credit/tax/no-new-code policy; concrete execution lineage remains open. See [checkout totals](checkout-and-payments.md#demonstration-totals-and-promotion-codes).

A successfully paid order's promotion use remains consumed after partial/full cancellation or refund, including a complete refund. Do not restore global code capacity or erase usage history. This is distinct from releasing a temporary unused hold after an unpaid failed/expired attempt; unknown outcomes require reconciliation. See [limited redemption lifecycle](checkout-and-payments.md#limited-redemption-lifecycle).

Zero-total orders are accepted without captured payment funds or fabricated provider transactions. Cancellation/return permissions still apply, but do not create a monetary refund or provider payout for uncaptured value; record the nonfinancial case/stock outcome separately. A consumed zero-total acceptance is not an unused pending-payment hold that stale expiry may release. See [zero-total checkout](checkout-and-payments.md#wf-chk-004-accept-a-zero-total-purchase).

Return postage is distinct from the original outbound delivery charge. Customers bear change-of-mind return postage, while the store covers confirmed defective, arrival-damaged, or incorrect-item cases. This responsibility does not yet choose a deduction from the item refund, a prepaid-label mechanism, or a reimbursement amount. See [returns and exchanges](returns-and-exchanges.md).

For a cheaper-variant exchange, the difference refund follows the same original-method and distinct-administrator approval rules. Once the other exchange dispatch gates are met, refund approval permits replacement dispatch while provider completion is still pending. Keep the refund outstanding and reconcile failures/uncertainty without duplicate refunds; dispatch itself does not complete it. An exchange's internal original-item credit is not a store-credit balance or authorization for an additional full item refund. See [exchange valuation and workflow](returns-and-exchanges.md#exchange-valuation).

## Verification catalog

These are planned cases, not executed tests:

- **TV-CAN-001:** An authorized customer can cancel before packing; an order reference or another visitor's session cannot grant access.
- **TV-CAN-002:** A stale pre-packing screen cannot bypass a newly committed packing start; the request follows staff review before dispatch.
- **TV-CAN-003:** After recorded carrier handover establishes dispatch, cancellation is unavailable; received-item returns retain their eligibility policy and non-receipt follows the delivery-problem workflow rather than requiring returned goods.
- **TV-CAN-004:** Concurrent cancellation, packing, and dispatch cannot produce contradictory commitments; replay cannot double-release stock or duplicate refund proposals.
- **TV-CAN-005:** Paid cancellation displays refund pending until the approved test refund is verified complete.
- **TV-CAN-006:** A customer cancellation cannot bypass distinct-administrator refund approval through the technical-compensation path.
- **TV-CAN-007:** An explicit cancellation is not silently undone by late-payment recovery; unknown/conflicting outcomes enter reconciliation/review.
- **TV-CAN-008:** Cancelling one item or part of its quantity preserves the remaining purchase and releases only applicable cancelled allocations.
- **TV-CAN-009:** Overlarge, stale, repeated, or concurrent quantity requests cannot cancel more than eligible units or duplicate stock releases/refund effects.
- **TV-CAN-010:** Partial cancellation cannot bypass the packing/dispatch cutoff, silently reprice retained items, or revive cancelled units through late-payment recovery.
- **TV-RFD-001:** An approved test refund targets the original payment method; caller-supplied destinations and store-credit requests cannot redirect it.
- **TV-RFD-002:** Approved whole-order pre-dispatch cancellation refunds the actual paid item, outbound delivery, and associated test-tax amounts with no cancellation fee.
- **TV-RFD-003:** Current catalog prices, undiscounted list totals, prior refunds, repeated callbacks, and uncertain provider responses cannot cause over-refunding or premature completion.
- **TV-RFD-004:** A full-amount entitlement does not bypass distinct-administrator approval; partial and post-delivery cases are not silently assigned the whole-order cancellation calculation.
- **TV-RFD-005:** Partial pre-dispatch cancellation refunds only cancelled units' original net paid amounts and associated test tax; original delivery and retained item prices remain unchanged while items remain.
- **TV-RFD-006:** A sequence ending in complete pre-dispatch cancellation applies the full-paid-amount rule without double-refunding earlier cancelled units or delivery.
- **TV-RFD-007:** Accepted change-of-mind returns refund original net item amounts and associated test tax without outbound delivery, even when every item is returned; fault cases are not silently assigned this policy.
- **TV-RFD-008:** Approved partial fault refunds retain original delivery; if all purchased items qualify for fault refund, refund original delivery in full once alongside eligible original item amounts and associated test tax.
- **TV-RFD-009:** Mixed reasons, staged claims, or prior cancellations/refunds cannot falsely establish whole-order fault eligibility, duplicate delivery refunds, or exceed eligible paid amounts.
- **TV-RFD-010:** An approved whole-original-parcel non-delivery refund includes the remaining actual paid item, original delivery, and associated illustrative-tax amounts, retaining distinct-administrator approval and reconciling prior/pending refunds without requiring receipt of missing goods or fabricating uncaptured funds.
- **TV-RFD-011:** A customer reading a refund on their own order or case sees only its status and total. Preparer, approver and per-payment funding detail are visible to staff only, and another customer's refund is reported as not found (DEC-193).

## Next decisions

Specify detailed allocation/rounding and prior-adjustment handling, staff review authority/timing, inventory release, pending/unknown-payment transitions, return evidence/inspection and handover exceptions, and exchange tax/rate and recovery transitions. Standard/fault item/delivery refund components, exchange item-price differences, and separately completed approved refunds are confirmed. Preserve the full post-purchase scope while each workflow is completed.
