# Money, promotion, exchange and cancellation policies

Version 0.1 | October 2026 | Status: discount/tax rounding, exchange valuation, admitted promotion terms and protected cancellation confirmed under DEC-159 through DEC-164; unit funding, per-payment refunds and repeat exchanges confirmed under DEC-177; remaining exception and contract work stays explicit.

## Accepted money and component history

Apply [checkout](../domains/checkout-and-payments.md), [cancellation/refund](../domains/cancellation-and-refunds.md) and [return/exchange](../domains/returns-and-exchanges.md) policies together. Use original accepted USD item/discount/tax/delivery allocations for later adjustments; do not reprice retained items, re-test promotion thresholds after partial cancellation or refund the same quantity/value twice.

Amounts allocated at acceptance must sum exactly to the accepted item, discount, tax and final totals. Record per-unit allocations alongside their accepted line/component association for quantity-level adjustments. Stable accepted line/unit order resolves equal fractional remainders; current catalogue sorting cannot change past allocations.

## Promotion discount distribution

Allocate an accepted order-level item discount proportionally to eligible units' pre-discount item values. Ineligible items and delivery receive no share. The fixed-code cap at eligible subtotal and the no-negative-item rule remain in force.

Calculate proportional shares, assign whole cents without exceeding the target, then distribute leftover cents to the largest fractional remainders. Break ties by stable accepted line/unit order. Preserve the resulting unit shares; do not recompute them when only part of a line is cancelled/returned. The same accepted discount must not be counted once at order level and again as a refund deduction.

For example, eligible item values $10.00 and $20.00 with an accepted $3.00 discount receive $1.00 and $2.00. Their original net paid values are $9.00 and $18.00. A later price or promotion edit cannot change those values.

For a percentage code, calculate its discount on the eligible pre-discount item subtotal and round the target to the nearest cent, with an exact half cent rounded up (DEC-162). Cap the target at the eligible subtotal, then distribute it by the method above. Round the order-level target before distribution rather than independently rounding each unit percentage. For example, 10% of $0.05 produces $0.005, accepted as a $0.01 discount; the net item amount is $0.04. The accepted discount cannot make eligible items negative. Zero-total admission remains governed by the existing rule.

## Illustrative tax rounding and unit allocation

Apply the confirmed illustrative 8% to each net item line and to customer-paid outbound delivery as separate taxable components. Round each component to the nearest cent, with an exact half cent rounded up. Sum the rounded components; do not round the combined order tax instead.

Allocate each line's accepted rounded tax among its units proportionally to their accepted net paid item values, using the same largest-remainder/stable-order method to preserve the line tax exactly. A zero net line has zero illustrative tax. Preserve delivery tax separately; retain or refund it with the associated delivery component under the established cancellation/return/fault rules.

| Example | Accepted calculation / later consequence |
| --- | --- |
| $10 and $20 items, $3 proportional discount, $5 customer-paid delivery | Net items $9/$18; item tax $0.72/$1.44 and delivery tax $0.40. Total paid $34.56. |
| Cancel only the original $10 line in that example | Eligible original item/tax refund $9.72; delivery/tax stays with the remaining purchase. Remaining paid value is $24.84. Ordinary refund approval still applies. |
| Two different variant lines at $0.06 each, no discount/delivery | Each line tax $0.0048 rounds to $0.00; total illustrative tax is $0.00. Regrouping an accepted purchase cannot change its tax history. |
| Three $10 units with an accepted $1 line discount | Unit discounts $0.34/$0.33/$0.33, net values $9.66/$9.67/$9.67; line tax $2.32, allocated $0.77/$0.78/$0.77 using fractional remainder and stable order. |

These are demonstration calculations, not actual US tax advice/compliance. No real transaction is created by these examples.

## Exchange quote and settlement

DEC-163 fixes first-exchange valuation after inspection passes and the customer reviews the quote. Credit the accepted eligible units' original net paid item amounts plus their recorded illustrative tax. Use preserved unit allocations, deduct prior or conflicting resolved value, and do not turn this credit into a reusable wallet balance. Original outbound delivery and its tax are outside this exchange item credit; return postage also remains a separate component under its confirmed responsibility.

For an identical variant, retain the original net item and recorded item-tax values even if catalog prices changed. For another variant of the same product, use its accepted current item price and newly calculate illustrative 8% item tax under the line-rounding policy above. No new exchange promotion is accepted: neither reapply the original discount to the replacement nor accept a new code. The original discount is already reflected in the original net paid credit; its consumed promotion use stays consumed.

Add accepted customer-paid replacement delivery and its separately rounded illustrative tax to the replacement quote. Change-of-mind customers pay that delivery; the store covers confirmed-fault replacement delivery, so no customer delivery charge/tax is invented for store-covered costs. Present original item credit, original tax credit, replacement item/tax, customer delivery/tax and the resulting settlement separately before confirmation.

Reviewed settlement = replacement item value + replacement item tax + customer-paid replacement delivery + its tax - original eligible net item value - original recorded item tax. A positive result requires verified extra test payment, a negative result creates an ordinary difference-refund proposal, and zero requires neither a charge nor an invented refund. Original-method, remaining-refundable-value and different-administrator approval checks still apply. Quote acceptance does not replace stock admission, the fixed hold deadlines or the established dispatch/refund gates.

| Single-item example | Reviewed outcome |
| --- | --- |
| Original net item $40.00 plus recorded tax $3.20; identical replacement; customer pays $5 delivery plus $0.40 tax | Item/tax credit and replacement item/tax both $43.20; extra payment $5.40. No new promotion. |
| Same original credit; different same-product variant $50.00 plus $4 tax; customer pays $5 delivery plus $0.40 tax | Replacement total $59.40 less $43.20 credit; extra payment $16.20. |
| Same original credit; different same-product variant $30.00 plus $2.40 tax; customer pays $5 delivery plus $0.40 tax | Replacement total $37.80 less $43.20 credit; ordinary difference-refund proposal $5.40. Approval and completion remain separate. |
| Same original credit; identical confirmed-fault replacement with store-covered delivery | Replacement item/tax equals the $43.20 credit; no extra payment or difference refund. Store delivery costs are not charged to the customer. |

These examples cover one first exchange. Repeat exchanges and refunds across several payments follow the next two sections (DEC-177). Never reuse the same original credit for another replacement or a full item refund. Late extra-payment compensation covers only that qualifying extra payment, leaving original returned-item credit separately accounted for.

## Unit funding and refund sources

DEC-177 gives every purchased unit a funding record. A unit's accepted value is its net item amount plus its recorded illustrative tax, held in whole cents. The record lists the payments that funded that value, and the amounts sum exactly to it. A unit from an original purchase is funded by the order's payment, or by no payment when the order total was zero. A replacement unit is funded by the exchange credit and any extra payment, as below. Delivery components are recorded separately against the payment that paid them.

**Credit.** An exchange credit equals the returned unit's accepted value (DEC-163) and carries that unit's funding sources in the same proportions. It is a valuation inside the exchange, never a balance.

**Applying credit.** Apply the credit in this order: the replacement item and its tax, then customer-paid replacement delivery and its tax, then any remainder becomes the difference refund. Extra payment funds whatever the credit does not cover, in the same order. Each portion funded by credit is split across the credit's sources pro rata.

**Refunds.** Any refund of a unit's value, whole or partial, is split pro rata across that unit's funding sources, and each portion returns to its own payment's original test method. A delivery refund goes to the payment that paid that delivery. Each portion is limited by that payment's remaining refundable capacity. Never move value to another payment, a caller-chosen destination or store credit. If one source's refund fails definitively, its portion stays unresolved for staff review.

**Rounding.** Split a cent amount in proportion to the funded amounts, assign whole cents, then give leftover cents to the largest fractional remainders. Ties go to the oldest payment. The portions always sum exactly to the amount.

**Delivery.** A delivery component, original or replacement, is retained or refunded under the existing delivery rules for the case, judged against the units that parcel delivered, and only once. A later claim on another unit never reopens a delivery component that was already retained or refunded.

## Repeat exchanges

A replacement unit is an ordinary purchased unit with its own accepted value, funding record, recorded delivery and reporting windows. It may be returned, exchanged again or reported as faulty under the same rules, windows and staff authority as an original unit, measured from the delivery of its own replacement parcel. There is no cap on how many times a unit lineage is exchanged. Each exchange needs its own eligible claim, passed inspection, accepted quote and stock admission, and a unit is never in two exchanges at once.

The credit for a repeat exchange is the replacement unit's accepted value as recorded in its quote, not the first purchase's value. Identical variants retain that recorded value (DEC-163). No new or repeated promotion applies at any step. Return postage, fault policy, delivery responsibility, hold deadlines, late extra-payment recovery and narrow compensation work as for a first exchange, and compensation covers only the late extra payment concerned.

## Worked examples for repeat exchanges and several payments

Original purchase: variant A with a net item $40.00 and tax $3.20 (unit value $43.20), delivery $5.00 plus $0.40 tax, all paid by payment P0 ($48.60). Replacement variants are B ($50.00 plus $4.00 tax, $54.00) and C ($30.00 plus $2.40 tax, $32.40). Replacement delivery is $5.00 plus $0.40 tax, customer-paid for change of mind.

| Step | Calculation | Result |
| --- | --- | --- |
| 1. Exchange A for B, change of mind | $54.00 + $5.40 delivery - $43.20 credit | Extra payment P1 of $16.20. Unit B ($54.00) is funded P0 $43.20 and P1 $10.80. B's delivery $5.40 is paid by P1 |
| 2. Return B for a change-of-mind refund | Refund the unit value $54.00; delivery is retained | P0 $43.20 and P1 $10.80 return to their own payments. P0 keeps $5.40 and P1 keeps $5.40 as retained delivery |
| 2 alternative. Exchange B for cheaper C | $32.40 + $5.40 delivery - $54.00 credit = -$16.20 | Difference refund proposal $16.20. The $54.00 credit is 80% P0 and 20% P1, so C ($32.40) is funded P0 $25.92 and P1 $6.48, C's delivery $5.40 is funded P0 $4.32 and P1 $1.08, and the refund is P0 $12.96 and P1 $3.24 |
| 3. Return B for a confirmed fault | Unit value $54.00; store pays postage; B's parcel delivery is refunded only if every unit in that parcel qualifies | P0 $43.20 and P1 $10.80 for the unit, plus $5.40 delivery to P1. The original delivery was retained at step 1 and stays so |
| 4. Fault replacement of A with identical A', store-covered delivery | Credit $43.20 equals replacement value $43.20; no delivery charge | No extra payment and no refund. A' is funded P0 $43.20. A later change-of-mind return of A' refunds $43.20 to P0 and retains the original delivery |
| 5. Zero-total original (unit value $0.00), identical exchange | Credit $0.00 + customer delivery $5.40 | Extra payment $5.40 only. The replacement unit is still worth $0.00 with no funding source. Returning it creates no refund proposal and retains its delivery |
| 6. Zero-total original, exchange to a $25.00 + $2.00 tax variant | $27.00 + $5.40 - $0.00 | Extra payment $32.40. The replacement unit ($27.00) is funded entirely by that payment, and returning it later refunds $27.00 to that payment |
| 7. Rounding | A $4.00 difference refund on a $10.01 unit funded $6.67 and $3.34 | Exact shares $2.6653 and $1.3347 become $2.66 and $1.33, leaving one cent for the larger remainder: $2.67 and $1.33 |

These are demonstration calculations, not tax advice. Planned checks cover exact sums, per-source capacity, no movement of value between payments, chained credits using the replacement unit's recorded value, and no invented refund for a zero-value unit.

## Promotion changes and admitted terms

DEC-164 separates current promotion management from accepted purchase history. Only administrators may create/edit/activate/disable codes; operations retains scoped viewing of accepted discounts. Require role/workspace checks, show the proposed rule changes and current consumed/active-held usage, validate the configured rules and capacity floor, then record the authorized outcome and audit history. Reject a limit below consumed uses plus active holds; explain the conflict without silently dropping holds or changing accepted totals. Concurrent admission/edit serialization must enforce the same floor.

Edits and disabling govern new purchase admission. An existing valid hold keeps the original admitted eligibility, accepted discount and original fifteen-minute deadline; a change cannot extend it, invalidate it early or rewrite its order. Expired unpaid holds release capacity normally. Eligible late-payment recovery reuses admitted eligibility rather than testing the purchase against newly edited dates, products, minimum spend or active status. It must still reacquire the original promotion use within current capacity together with every required original stock allocation, and satisfy cancellation/terminal-state guards.

For example, an admitted discounted purchase keeps its valid hold after the administrator disables its code. After expiry, a verified late success may recover that original use if capacity remains, although new purchases cannot use the disabled code. If consumed uses plus other active holds leave no capacity, do not increase the accepted price or bypass the limit: cancel fulfillment and apply the confirmed qualifying captured-payment compensation once. A protected ordinary cancellation instead follows its existing reconciliation/refund policy below.

If a limit is 10 with six consumed uses and three active holds, an administrator may not reduce it below nine. An expired hold does not guarantee future capacity, and a paid use remains consumed after cancellation/refund. Code edits preserve accepted rule snapshots, allocations, usage and audit history. Exact management fields, time-boundary validation and concurrency mechanisms follow shared contract design; no new privileged override is granted.

## Eligible cancellation while payment is unresolved

When a request passes the authoritative normal packing cutoff/required staff-decision check but payment remains pending or unknown, record and protect the cancellation request and pause conflicting fulfillment. Preserve its selected eligible quantities and identity; do not make the customer lose that accepted request merely because payment reconciliation takes time.

Reconcile the existing payment operation without initiating another charge. Then finalize eligible cancellation and the required financial route from known facts: unpaid value does not create a monetary refund, verified paid ordinary cancellation follows preparation/different-administrator approval, and unknown/conflicting value remains unresolved rather than guessed. Keep protected request, final cancellation, allocation cleanup and refund completion as separate progress meanings.

The protected request cannot race with packing or dispatch; the [Fulfillment change guard](../architecture/fulfillment-and-cancellation-collaboration.md#cancellation-versus-packing-protocol) preserves this boundary. Refresh/retry does not create another request or extend payment-stock deadlines. Owner-confirmed expiry/cleanup still follows current allocation state.

A later verified payment must honor the protected cancellation intent rather than automatically reacquire goods and fulfill through late-payment recovery. An ordinary cancellation does not become a technical-compensation exception merely because evidence arrived late. Confirm eligible paid value and route the established ordinary refund workflow; prior/pending refunds still limit the amount.

## Planned checks and remaining inputs

Check exact cent sums, percentage half-cent rounding before distribution, fractional-remainder ties, per-unit partial adjustments, unchanged accepted history, separately retained delivery tax, zero-total orders and duplicate refund protection. Check the exchange examples, no new exchange code, distinct difference-refund approval, edit/disable during a valid hold, admitted-eligibility late recovery, exhausted current capacity and rejection of an invalid limit reduction. Check that pro-rata splits sum exactly, that a refund never moves to another payment and that chained exchanges use the replacement unit's recorded value. Check that an eligible cancellation remains protected through unknown payment, does not allow packing, never starts another charge and does not trigger automatic technical compensation. All are planned outcomes, not executed application tests.

The [business review register](business-review-and-open-decisions.md) now records the closed percentage-rounding, exchange-valuation and promotion-edit choices alongside remaining case/security/notification policies. Exact fields/types and executable calculation contracts follow business review; no API or database structure is selected here.
