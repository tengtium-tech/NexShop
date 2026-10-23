# Money allocation and unresolved-payment cancellation

Version 0.1 | October 2026 | Status: discount distribution, illustrative tax rounding and protected cancellation confirmed under DEC-159 through DEC-161; remaining percentage-target/exchange/exception details are explicit review inputs.

## Accepted money and component history

Apply [checkout](../domains/checkout-and-payments.md), [cancellation/refund](../domains/cancellation-and-refunds.md) and [return/exchange](../domains/returns-and-exchanges.md) policies together. Use original accepted USD item/discount/tax/delivery allocations for later adjustments; do not reprice retained items, re-test promotion thresholds after partial cancellation or refund the same quantity/value twice.

Amounts allocated at acceptance must sum exactly to the accepted item, discount, tax and final totals. Record per-unit allocations alongside their accepted line/component association for quantity-level adjustments. Stable accepted line/unit order resolves equal fractional remainders; current catalogue sorting cannot change past allocations.

## Promotion discount distribution

Allocate an accepted order-level item discount proportionally to eligible units' pre-discount item values. Ineligible items and delivery receive no share. The fixed-code cap at eligible subtotal and the no-negative-item rule remain in force.

Calculate proportional shares, assign whole cents without exceeding the target, then distribute leftover cents to the largest fractional remainders. Break ties by stable accepted line/unit order. Preserve the resulting unit shares; do not recompute them when only part of a line is cancelled/returned. The same accepted discount must not be counted once at order level and again as a refund deduction.

For example, eligible item values $10.00 and $20.00 with an accepted $3.00 discount receive $1.00 and $2.00. Their original net paid values are $9.00 and $18.00. A later price or promotion edit cannot change those values.

This decision fixes distribution once the accepted discount target in cents is known. The exact conversion of a fractional-cent percentage-code result into that target still needs the shared calculation convention; it is not silently selected by the tax-rounding answer. Percentage eligibility/capping and zero-total behavior remain governed by existing rules.

## Illustrative tax rounding and unit allocation

Apply the confirmed illustrative 8% to each net item line and to customer-paid outbound delivery as separate taxable components. Round each component to the nearest cent, with an exact half cent rounded up. Sum the rounded components; do not round the combined order tax instead.

Allocate each line's accepted rounded tax among its units proportionally to their accepted net paid item values, using the same largest-remainder/stable-order method to preserve the line tax exactly. A zero net line has zero illustrative tax. Preserve delivery tax separately; retain or refund it with the associated delivery component under the established cancellation/return/fault rules.

| Example | Accepted calculation / later consequence |
| --- | --- |
| $10 and $20 items, $3 proportional discount, $5 customer-paid delivery | Net items $9/$18; item tax $0.72/$1.44 and delivery tax $0.40. Total paid $34.56. |
| Cancel only the original $10 line in that example | Eligible original item/tax refund $9.72; delivery/tax stays with the remaining purchase. Remaining paid value is $24.84. Ordinary refund approval still applies. |
| Two different variant lines at $0.06 each, no discount/delivery | Each line tax $0.0048 rounds to $0.00; total illustrative tax is $0.00. Regrouping an accepted purchase cannot change its tax history. |
| Three $10 units with an accepted $1 line discount | Unit discounts $0.34/$0.33/$0.33, net values $9.66/$9.67/$9.67; line tax $2.32, allocated $0.77/$0.78/$0.77 using fractional remainder and stable order. |

These are demonstration calculations, not actual US tax advice/compliance. Return/exchange credit must preserve original accepted tax; exact replacement-quote tax/credit and replacement-promotion policy still require review. No real transaction is created by these examples.

## Eligible cancellation while payment is unresolved

When a request passes the authoritative normal packing cutoff/required staff-decision check but payment remains pending or unknown, record and protect the cancellation request and pause conflicting fulfillment. Preserve its selected eligible quantities and identity; do not make the customer lose that accepted request merely because payment reconciliation takes time.

Reconcile the existing payment operation without initiating another charge. Then finalize eligible cancellation and the required financial route from known facts: unpaid value does not create a monetary refund, verified paid ordinary cancellation follows preparation/different-administrator approval, and unknown/conflicting value remains unresolved rather than guessed. Keep protected request, final cancellation, allocation cleanup and refund completion as separate progress meanings.

The protected request cannot race with packing or dispatch; the [Fulfillment change guard](../architecture/fulfillment-and-cancellation-collaboration.md#cancellation-versus-packing-protocol) preserves this boundary. Refresh/retry does not create another request or extend payment-stock deadlines. Owner-confirmed expiry/cleanup still follows current allocation state.

A later verified payment must honor the protected cancellation intent rather than automatically reacquire goods and fulfill through late-payment recovery. An ordinary cancellation does not become a technical-compensation exception merely because evidence arrived late. Confirm eligible paid value and route the established ordinary refund workflow; prior/pending refunds still limit the amount.

## Planned checks and remaining inputs

Check exact cent sums, fractional-remainder ties, per-unit partial adjustments, unchanged accepted history, separately retained delivery tax, zero-total orders and duplicate refund protection. Check that an eligible cancellation remains protected through unknown payment, does not allow packing, never starts another charge and does not trigger automatic technical compensation. All are planned outcomes, not executed application tests.

The [business review register](business-review-and-open-decisions.md) retains percentage discount-target rounding, replacement valuation/tax/promotion, promotion-edit effects and remaining case/security/notification policies. Exact fields/types and executable calculation contracts follow business review; no API or database structure is selected here.
