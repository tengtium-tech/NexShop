# Checkout and payments

Version 0.1 | October 2026 | Status: specification in progress, not implementation evidence.

References: DEC-010, DEC-011, DEC-020, DEC-026, DEC-044 through DEC-053, DEC-056, DEC-057, DEC-059, DEC-060, DEC-068, DEC-074, DEC-077 through DEC-088, DEC-110, DEC-111; PQA-047 through PQA-056, PQA-059, PQA-060, PQA-062, PQA-063, PQA-071, PQA-077, PQA-080 through PQA-091, PQA-113, PQA-114. Delivery tasks: [commerce rules](https://github.com/tengtium-tech/NexShop/issues/3) and [reliable checkout](https://github.com/tengtium-tech/NexShop/issues/10).

## Purpose, areas and exclusions

This document specifies two [business areas](domain-catalog.md): **Ordering and checkout** and **Promotions**. Payment settlement outcomes are covered here; refund proposals, approval and execution belong to [cancellation and refunds](cancellation-and-refunds.md).

| Area | Responsible for | Does not control |
| --- | --- | --- |
| Ordering and checkout | The reviewed purchase snapshot, all-or-nothing admission, the fifteen-minute pending-payment deadline, payment outcome handling and zero-total acceptance (all other FR-CHK requirements, including FR-CHK-001 through FR-CHK-016 and FR-CHK-027 through FR-CHK-033) | Stock quantities (Inventory), shipment progress (Fulfillment) and refund approval. It coordinates their evidence rather than owning it |
| Promotions | Administrator-managed item-code rules, eligibility, limited-use holds and consumption, and admitted-term protection (FR-CHK-017, FR-CHK-021 through FR-CHK-026, FR-CHK-034; FR-CHK-027 and FR-CHK-028 share stock and promotion recovery with Ordering) | Restoring a consumed use after a paid cancellation or refund, which never happens |

Out of scope here: catalog prices and stock ([catalog and inventory](catalog-and-inventory.md)), delivery quotes and parcels ([shipping and fulfillment](shipping-and-fulfillment.md)), and real-payment or tax compliance (tax is illustrative).

## Confirmed checkout behavior

Customers can use guest checkout or sign in. Account-based checkout requires verified email; guest checkout follows its separate ownership/access rules. See [access and identity](access-and-identity.md).

Under DEC-138 / PQA-151, an unresolved sign-in basket merge keeps the customer signed in for browsing and retry but blocks account checkout until resolved. Do not silently use only the old saved basket as a fallback. Resolution still requires the ordinary basket review, verified-email gate, and current price/stock checks; it does not place an order.

Browsing, basket changes, and entering checkout do not reserve stock. Reserve only when the customer submits final Place order confirmation, after reviewing the purchase, and before completing payment. Each basket/order line identifies its selected variant. See [catalog and inventory](catalog-and-inventory.md).

Checkout uses current authoritative prices. Show any changed line prices and totals for review and confirmation; a browser's old basket amount is not authoritative. If the reviewed purchase changes before acceptance, return it for review rather than silently charging a different amount. No price-lock duration is selected. Once an order is accepted, its confirmed commercial snapshot is not rewritten by a later catalog-price edit.

DEC-110 / PQA-113 also fixes the accepted order's delivery address. Before acceptance, address changes require fresh delivery validation/quotes and review; afterwards, use eligible cancellation and a separately admitted new order rather than an in-place address edit. The new purchase rechecks current delivery, prices, stock, and applicable promotion rules without inheriting a reservation or guaranteed discount. See [accepted delivery address](shipping-and-fulfillment.md#accepted-delivery-address). Order and payment updates follow [customer notifications](customer-notifications.md); a message never establishes payment success by itself.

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
| FR-CHK-013 | After definitive decline, release the failed attempt's stock, preserve the basket, and require a fresh checkout review and new order; the declined order cannot accept another payment. |
| FR-CHK-014 | A newly confirmed purchase after decline revalidates current prices and stock and gets its own fifteen-minute reservation. It does not extend or revive the old order. |
| FR-CHK-015 | Include the selected test or clearly labeled simulated delivery service/rate in the reviewed total; changed delivery charges require review before acceptance. |
| FR-CHK-016 | Apply a clearly labeled illustrative eight-percent test tax to net item amounts and customer-paid outbound delivery; do not represent it as actual US sales tax. |
| FR-CHK-017 | Accept at most one percentage or fixed-amount item-discount code per order, without code stacking or delivery discounts. |
| FR-CHK-018 | Preserve accepted discount and item/delivery/test-tax component allocations for payment, cancellation, refund, and exchange accounting. |
| FR-CHK-019 | Enforce the first-release contiguous-US/DC synthetic destination boundary before accepting delivery options or a purchase; simulator fallback does not expand it. |
| FR-CHK-020 | Cap a fixed-amount discount at the eligible item subtotal; do not make item amounts negative or discount delivery. |
| FR-CHK-021 | Support optional promotion start/end times, minimum eligible item spend, eligible products, and a global redemption limit; enforce configured rules before acceptance under the final reservation/usage lifecycle. |
| FR-CHK-022 | Restrict promotion creation, changes, activation, and disabling to store administrators, with an audit record; preserve accepted order/discount history. |
| FR-CHK-023 | Reserve limited promotion capacity at final Place order admission before payment; browsing and entering checkout do not reserve a use. |
| FR-CHK-024 | Successful payment consumes the reserved use once; release failed/expired unpaid holds safely and reconcile unknown payment outcomes without duplicate consumption/release. |
| FR-CHK-025 | Keep a successfully paid order's use consumed after cancellation or refund; do not restore global promotion capacity. |
| FR-CHK-026 | Evaluate a configured minimum against current eligible item subtotal before the selected code's discount, excluding delivery, illustrative tax, and ineligible items. |
| FR-CHK-027 | Unpaid stock and promotion reservations share the original checkout deadline of fifteen minutes; refresh, replay, or staggered reservation work cannot extend it. |
| FR-CHK-028 | Late checkout payment must recover exact stock and original promotion capacity at accepted prices; failed promotion recovery cancels fulfillment and permits qualified captured-payment compensation without exceeding the limit. |
| FR-CHK-029 | Accept an authoritatively zero-total purchase after normal admission; consume applicable promotion use once, commit stock, and record no payment required without a provider charge or fabricated transaction. |
| FR-CHK-030 | Preserve the accepted original-order delivery address. A different address requires eligible cancellation and a separately reviewed/admitted new order, rather than modifying the accepted purchase or transferring its holds and terms. |
| FR-CHK-031 | Preserve proportional eligible-item discount allocations, largest-remainder leftover cents/deterministic order and accepted per-unit shares under DEC-159. |
| FR-CHK-032 | Apply illustrative 8% tax and round each net item line/customer-paid delivery separately to nearest cent with half cents up; preserve component/unit totals for refunds under DEC-160. |
| FR-CHK-033 | Round the percentage item-discount target to nearest cent with exact half cents up, cap at eligible subtotal and apply the preserved proportional allocation under DEC-162. |
| FR-CHK-034 | Promotion edits/disabling apply to new admission; valid holds keep original terms/deadlines. Eligible late recovery honors admitted eligibility only within current capacity. Reject limits below consumed plus active-held uses; failed late capacity follows qualifying compensation (DEC-164). An existing code changes only its minimum eligible spend, its dates and its global limit; any other rule change is a new code (DEC-223). |

## Demonstration totals and promotion codes

The public demonstration uses an illustrative eight-percent test tax, labeled as such in quote/review and order/refund presentation. It does not calculate or claim actual US sales tax. Apply the rate to net item amounts after the accepted item discount and to customer-paid outbound delivery. Store-covered shipping costs are not added as customer-paid delivery simply to calculate tax.

Support one percentage or fixed-amount promotion code per order. Discount items, not delivery, and do not stack codes. Preserve the accepted code/rule and its item allocations alongside original prices and quantities. A later promotion edit or expiry must not rewrite an accepted order or its net paid item values. Promotion validity is checked before acceptance; a code becoming invalid cannot silently alter the reviewed amount without explanation and renewed review.

Cap a fixed-amount discount at the eligible item subtotal. Eligible items can reach zero, but item amounts cannot become negative and delivery remains undiscounted. Tax still applies to any remaining net items and customer-paid outbound delivery under the illustrative policy. For example, a $25.00 fixed code against $20.00 of eligible items discounts $20.00; with no other items and $5.00 delivery, illustrative tax is $0.40 and the total is $5.40. A completely zero final total follows WF-CHK-004 below without a provider charge.

### Configurable promotion rules and authority

Support optional start/end times, minimum eligible item spend, eligible products, and a global redemption limit. An unset optional restriction does not itself make an otherwise valid code ineligible. The minimum compares the current eligible item subtotal before this code's discount with the configured amount. Exclude delivery, illustrative tax, and ineligible items. For example, $60.00 of eligible items and $40.00 of ineligible items do not meet a $75.00 eligible-item minimum. Seeded rule values, exact time boundaries, and product/variant mapping still need specification.

Store administrators alone create, change, activate, or disable codes and their rules. Audit the administrator, affected promotion, action, changes, and outcome without secrets. Operations may view applied discounts on authorized orders but cannot manage promotions, even by changing a role label or submitting a management request directly. Demonstration administration stays within the visitor's authorized synthetic workspace and cannot affect another visit or global settings. See [access and identity](access-and-identity.md).

Revalidate configured rules at authoritative purchase admission, including when concurrent purchases compete for a limited code. Promotion edits do not erase accepted order snapshots or recorded usage/audit history. DEC-164 preserves admitted eligibility for valid holds and eligible late recovery while new admissions use current rules. A limit change cannot fall below consumed uses plus active holds. See [promotion changes and admitted terms](../02-business/money-allocation-and-cancellation-policies.md#promotion-changes-and-admitted-terms).

### Limited redemption lifecycle

Reserve a limited promotion use at final Place order confirmation, together with purchase admission and before payment. Browsing, entering a code in the basket, and entering checkout do not reserve capacity. A configured global limit applies to the promotion in its authorized store/workspace; isolated demonstration visits do not share another visitor's mutable quota.

Admit a new use only when existing consumed uses and active reserved uses leave capacity under the applicable limit. Coordinate stock and promotion admission: a definitive stock shortage or promotion-capacity failure must not charge or leave a failed attempt holding provisional resources. Preserve the basket and explain any unavailable code; do not silently remove the discount and charge a higher total. Unknown admission outcomes need reconciliation rather than an independent duplicate purchase.

Verified successful payment consumes the reserved use once; an accepted zero-total order consumes its applicable use once without payment. Unpaid stock and promotion holds share the original fixed checkout deadline of fifteen minutes. Refresh, retries, or staggered reservation operations do not restart separate windows. Definitively failed unpaid attempts and expired unused holds release capacity safely. A timeout is not proof that payment failed; reconcile unknown outcomes. Valid committed stock/consumed usage is protected from stale expiry/release. Verified late payment follows the combined stock/promotion recovery below.

Once an order has successfully paid, its use stays consumed through later cancellation or refund, including a complete refund. Do not restore global capacity or rewrite usage history. Repeated payment/refund notifications must not consume another use or return a consumed use to the available pool. This differs from releasing an unused unpaid reservation. Administrator rule changes do not themselves authorize deleting historical uses.

For a normal purchase, the calculation order is:

1. Establish authoritative item prices and quantities.
2. Validate the single selected promotion and allocate its item discount under the final monetary rules.
3. Derive net item amounts and add the accepted customer-paid outbound delivery charge.
4. Calculate illustrative test tax on those components and present item subtotal, item discount, net items, delivery, test tax, and final USD total for review.
5. On acceptance, preserve component amounts and allocations for the matching test payment and later adjustments.

For example, $100.00 of items with a ten-percent item discount produces $90.00 net items. With $5.00 customer-paid delivery, illustrative test tax is $7.60 and the total is $102.60. DEC-159/160/162 specify proportional allocation and separate line/delivery tax rounding, including half-up percentage target rounding before distribution.

Do not produce negative item amounts or charge client-supplied totals. Exact code time boundaries/product mapping, concurrent edit/admission contracts, partial recovery and repeat-exchange lineage remain open. DEC-159/160/162 through DEC-164 now select rounding/allocation, first-exchange settlement and admitted promotion terms. Shared expiry, late-quota recovery/compensation, and zero-total acceptance are confirmed alongside the minimum and normal promotion lifecycle. Tax/discount rules are shared product behavior and do not select a paid service or provider.

### Refund and exchange implications

Use accepted original net item, discount, delivery, and associated test-tax amounts when refunding eligible components. Refund associated accepted tax when its component is refunded; retaining original delivery also retains its associated tax. Do not re-run current catalog prices, promotion thresholds, or edited rules to increase retained items' prices or invent an original refund amount. Prior refunds and per-unit allocations must prevent duplicate value/tax credits.

Replacement quotes use the illustrative policy and the confirmed customer/store delivery responsibility. Original-item credit is exchange valuation, not another promotion or a store-credit balance. DEC-163 credits original eligible net item value plus recorded tax, retains identical-variant item/tax values and uses current price/new illustrative tax for another same-product variant. No new code or repeated original discount applies. Original outbound delivery stays outside this item credit; replacement delivery/tax follows confirmed responsibility. See the [reviewed settlement examples](../02-business/money-allocation-and-cancellation-policies.md#exchange-quote-and-settlement). See [cancellation and refunds](cancellation-and-refunds.md) and [returns and exchanges](returns-and-exchanges.md).

## WF-CHK-001: review and confirm a purchase

Preconditions: a customer has a basket and a synthetic destination within the contiguous US or Washington, DC. Delivery uses test quotes or clearly labeled simulated fallback rates. Apply the confirmed single-code item discount and illustrative tax rules above. Detailed address/service validation, quote validity, promotion eligibility/usage, and monetary allocations remain open. See [shipping and fulfillment](shipping-and-fulfillment.md).

1. Identify the customer or guest checkout context and applicable access rules.
2. Resolve the selected variants and quantities and validate current authoritative prices and availability.
3. Present the purchase for review. If prices or totals change, show the differences and require confirmation of the revised purchase.
4. On final Place order confirmation, revalidate the reviewed purchase and enforce all-or-nothing stock admission together with any limited promotion reservation.
5. If a line has insufficient stock, reject the attempt, release provisional partial holds safely, preserve the basket, and identify what needs revision. Do not charge.
6. If the reviewed prices no longer match the accepted pricing decision, require another review rather than silently revising the charge.
7. After successful admission, retain the confirmed commercial snapshot and reservations. A positive total proceeds with test payment processing; an authoritatively zero total follows WF-CHK-004 without a provider charge.

If the promotion cannot be admitted, preserve shopping intent and require review of any changed purchase instead of silently dropping the code. Failed stock/promotion admission must release provisional resources safely without charging.

The business admission decision must remain coherent across retries and failures. This document does not select a distributed transaction, API payload, data schema, lock, or provider. Exactly how a price version and reservation outcome are coordinated belongs to technical design and its failure tests.

## Payment outcome boundaries

Use test payments. A browser success screen is not the sole authority for recording payment success. Verify provider outcomes and make state changes and repeated delivery safe. A timeout or missing callback is an unknown outcome requiring reconciliation, not permission to charge again or abandon reserved stock blindly.

The pending-payment stock and promotion window shares the original checkout reservation deadline of fifteen minutes. Refresh does not renew it. At the deadline, unused holds expire under their admission rules; an unknown payment remains subject to reconciliation rather than being declared failed merely because time elapsed. Stock/usage committed to a verified paid or accepted zero-total order is not an unused hold and must not be released by stale expiry work.

## WF-CHK-002: recover verified late payment

Trigger: payment is verified successful after pending-payment stock or promotion capacity was released. A delayed event alone does not prove release; first inspect recorded payment, allocation, and promotion outcomes.

1. Match the verified payment to its existing order and attempt; reconcile amount/currency and previous outcomes.
2. If success, stock, and applicable promotion usage were already committed, handle repeated notification without another stock/use change, charge, or refund. Reuse a valid already-recorded order use rather than consuming another one.
3. For eligible reservation-expiry recovery, recover the exact original variants/quantities and the original promotion use when applicable. Preserve the accepted snapshot; do not charge again, drop the discount, substitute items, or exceed the promotion limit.
4. Commit fulfillment only when all required stock and promotion recovery succeeds coherently. No promotion is required for an order that originally had none.
5. If stock or original promotion capacity definitively cannot be recovered, release provisional recovery resources safely, cancel fulfillment, and route captured funds to the qualifying compensation policy. Do not leave stock allocated for a purchase being compensated.
6. If payment, stock, or prior compensation is uncertain or conflicts with another recorded outcome, reconcile or require review before proceeding.

Reservation expiry is distinct from an explicit customer/staff cancellation or a definitive payment decline. Do not use this recovery rule to revive an intentionally cancelled or definitively declined order, an already compensated order, or a purchase already committed to a conflicting terminal outcome. Enforce one coherent fulfillment/compensation outcome under concurrent callbacks and jobs. Exact states and cancellation interactions require the final lifecycle specification.

## Qualified automatic compensation

DEC-049 creates a narrow exception to human refund approval. Checkout qualifying scenarios are verified late payment with failed exact stock recovery or, under DEC-087, failed original promotion-capacity recovery, with fulfillment cancelled. The eligible captured purchase amount is refunded without increasing its accepted price or bypassing the promotion limit. If a use was already consumed, compensation does not restore it; if no use could be recovered/consumed, do not invent a successful redemption or exceed the cap to record the refund.

DEC-068 separately permits compensation limited to late exchange extra payment when exact eligible replacement recovery cannot be performed; the original returned-item value is accounted for separately. See [late exchange extra-payment recovery](returns-and-exchanges.md#wf-exc-003-recover-late-exchange-extra-payment). Further technical-failure categories require explicit definition; do not interpret every exception or timeout as qualifying.

Determine eligibility from verified payment, order, inventory, and compensation records. A caller's label or reason alone cannot authorize the exception. Limit compensation to the eligible, captured and not-already-refunded payment amount. Preserve duplicate protection under retries and uncertainty, and record the system actor, policy/reason, related records, requested amount, provider outcome, and reconciliation status without secrets.

Customer-requested and staff-initiated refund proposals may be prepared by operations staff or an administrator and require a different administrator's approval. Ambiguous or conflicting compensation cases require review. A refund request/approval is not evidence that the payment provider completed it; continue reconciliation without duplicate refunds. Staff cannot bypass their permission limits by marking a normal return or cancellation as a technical failure.

Detailed payment/order states, allocation timing, and any additional compensation categories remain to be specified.

## WF-CHK-003: retry after definitive decline

1. Verify that the payment outcome is definitively declined. A timeout, missing event, or pending result does not meet this condition; reconcile it before another payment attempt.
2. Close payment admission for the declined order and release its failed-attempt stock safely. Preserve its order/payment history without allowing a fresh charge against that order.
3. Preserve shopping intent in the basket. Do not overwrite newer basket edits or silently submit it again.
4. Offer a fresh checkout review using current prices, stock, and delivery options. Previous prices or stock are not guaranteed for the new purchase.
5. Only after a new final confirmation, create the new order and its own fixed fifteen-minute reservation using normal admission rules.

Repeated delivery of a decline must not create another order. A repeated request belonging to the original purchase is not evidence of a new customer confirmation. If later verified evidence conflicts with the recorded decline, reconcile and require review rather than reopening the old order for payment or silently fulfilling both purchases. Exact provider outcome classification and attempt correlation belong to implementation design.

## WF-CHK-004: accept a zero-total purchase

1. Derive the final zero total from authoritative prices, the eligible single promotion, delivery, and illustrative tax. A client flag or altered amount cannot choose this path.
2. Apply normal customer/guest authorization, verified-account gate when applicable, region/delivery eligibility, current quote review, and complete stock/promotion admission.
3. On successful acceptance, preserve the zero-value commercial snapshot, consume applicable promotion use once, and commit stock without waiting for payment. Record no payment required; do not create a provider charge or fabricate a provider transaction/success callback.
4. Permit normal authorized fulfillment. Replays must resume the same accepted outcome rather than create another order, stock allocation, or promotion use. Partial/unknown admission must be reconciled or safely released without leaving an invented completed order.

Stale unpaid-hold cleanup cannot release an accepted zero-total order's committed stock or consumed use. Cancellation/return permissions and inspection rules remain applicable. With no captured funds, do not invent a monetary refund or provider payout; preserve nonfinancial case and stock outcomes separately. Exact state names, technical coordination, and any later exchange settlement require design.

## Cancellation boundary

Customer self-service cancellation ends when packing starts. Later requests require staff review before dispatch; dispatched purchases use the return process. Cancellation stops eligible fulfillment but does not prove that money has been refunded. Ordinary paid-order cancellation refunds require operations preparation and a different administrator's approval; the technical-compensation exception does not automatically apply. See [cancellation and refunds](cancellation-and-refunds.md).

Whole-order, selected-item, and partial-quantity cancellation are supported under the same cutoffs. Preserve uncancelled quantities and the purchase history. The original full-order late-payment recovery path must not restore explicitly cancelled quantities. Exact partial-cancellation payment adjustments and recovery eligibility remain open; reconcile conflicting outcomes rather than guessing a revised payment or fulfillment.

Approved refunds use the original test payment method, with no store credit. Approved whole-order cancellation before dispatch refunds the full actual paid amount, including original delivery and associated test tax, without a cancellation fee. Partial pre-dispatch cancellation refunds cancelled units at original net paid prices plus associated test tax, retaining delivery while items remain and preserving retained prices. Accepted change-of-mind returns refund original net paid item amounts and associated test tax without outbound delivery. Confirmed-fault refunds use affected original net item amounts and associated test tax, refunding original delivery only if all purchased items qualify. Reconcile prior refunds and preserve the ordinary approval workflow. Accepted allocation follows DEC-159/160/162/163; detailed execution and remaining case lineage still require design; see [cancellation and refunds](cancellation-and-refunds.md).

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
- **TV-CHK-013:** Definitive decline releases failed-attempt stock and preserves shopping intent; retries cannot charge the declined order again.
- **TV-CHK-014:** A fresh customer confirmation after decline rechecks prices, delivery, and stock and creates one new order/reservation; duplicate events or old confirmation retries cannot create it.
- **TV-CHK-015:** A timeout/pending outcome cannot trigger the decline retry path or an independent second payment; conflicting later evidence enters reconciliation.
- **TV-CHK-016:** Delivery quote changes and switching to simulated rates are visible for review; accepted order totals do not change silently afterward.
- **TV-CHK-017:** One percentage or fixed-amount code discounts items without stacking codes or discounting delivery; a changed/invalid code requires explanation and review rather than a silent total change.
- **TV-CHK-018:** Illustrative eight-percent tax uses net items and customer-paid outbound delivery; labels do not claim actual US tax calculation.
- **TV-CHK-019:** Accepted component/discount allocations survive later catalog/promotion edits and are used for eligible original item/delivery/tax refunds without duplicate credits.
- **TV-CHK-020:** An outside-scope destination cannot bypass admission through client-supplied rates or simulator fallback; an inside-scope address still needs a valid delivery option.
- **TV-CHK-021:** An oversized fixed code is capped at eligible item value; ineligible items, delivery, and its illustrative tax remain payable without negative item amounts.
- **TV-CHK-022:** Configured time, eligible-product, minimum-spend, and global-limit restrictions are checked under the final rule definitions; an unset optional restriction is not treated as an automatic failure.
- **TV-CHK-023:** Operations/customer identities cannot create, edit, activate, or disable promotions; authorized administrator changes are audited and stay within the permitted workspace.
- **TV-CHK-024:** Competing limited-code purchases and replayed/uncertain admission cannot exceed the global limit or duplicate usage; later rule edits preserve accepted allocations and usage history.
- **TV-CHK-025:** Basket/code entry and checkout entry hold no promotion use; final confirmation reserves capacity with purchase admission before payment.
- **TV-CHK-026:** Payment success consumes one use; unpaid failure/expiry releases a hold once. Duplicate/unknown outcomes cannot duplicate consumption or release a paid consumed use.
- **TV-CHK-027:** Partial/full cancellation and partial/full refunds after successful payment leave the promotion use consumed.
- **TV-CHK-028:** A minimum-spend check includes only eligible pre-code item amounts; ineligible lines, delivery, and illustrative tax cannot satisfy it. Later partial cancellation/refund does not reprice retained items.
- **TV-CHK-029:** A stock/promotion admission failure leaves no failed-attempt provisional holds or charge; limited capacity cannot leak across demonstration workspaces or be silently bypassed by late-payment stock recovery.
- **TV-CHK-030:** Stock/promotion expiry shares the original fixed fifteen-minute deadline despite refresh, replay, or staggered work; stale release cannot undo committed stock or consumed usage.
- **TV-CHK-031:** Verified late payment recovers both original stock and required promotion use without price increases or cap bypass; duplicate events reuse valid recorded usage.
- **TV-CHK-032:** Failed late promotion recovery cancels fulfillment, releases provisional resources, and compensates only eligible captured funds once; it cannot invent a redemption or both fulfill and compensate.
- **TV-CHK-033:** A server-derived zero total passes normal admission, commits stock, and consumes applicable promotion use once without any provider charge or fabricated transaction.
- **TV-CHK-034:** Client amount manipulation, retry, unknown admission, or stale expiry cannot bypass zero-total gates, duplicate acceptance, or release its committed resources; no captured funds means no fabricated monetary refund.
- **TV-CHK-035:** A changed address before acceptance refreshes delivery eligibility and totals for review; after acceptance, profile/staff edits cannot change that order, and cancel/reorder must pass existing cutoffs and new admission without duplicate payment or inherited holds.

- **TV-CHK-036:** Percentage target half-up rounding precedes cap/distribution: 10% of $0.05 accepts a $0.01 discount, preserving net/unit sums.
- **TV-CHK-037:** Editing/disabling preserves valid admitted holds and original deadlines; new admission uses changed rules, and late recovery honors admitted eligibility only with current capacity and no protected-cancellation conflict.
- **TV-CHK-038:** Reject a limit below consumed uses plus active holds, including competing changes; exhausted late capacity cannot increase the accepted price, exceed the limit or both fulfill and compensate.
- **TV-CHK-039:** A payment callback is accepted only through the authenticated adapter handoff. A request that merely claims signature verification, or whose association, amount, currency or replay check fails, creates no payment or refund fact (DEC-187).
- **TV-CHK-040:** An order receipt shows the accepted terms and component amounts with later cancellations and refunds listed apart. It is labeled a test purchase and not a tax invoice. Another customer's receipt is reported as not found, and a guest needs order proof (DEC-196).
- **TV-CHK-041:** Operations and administrators find an order by reference or exact customer email within their scope. Results mask the email, a customer is denied, and a search never reveals orders of another visit (DEC-196).
- **TV-CHK-042:** The order timeline shows accepted, payment confirmed, packing, handed to the carrier, out for delivery, delivered and received in order, and marks a step done only when its owner has recorded it. Payment confirmed is not applicable for a zero total, an order cancelled before packing shows the later steps as not applicable, an order closed after a decline or an expired payment window ends on a closed step, and a paused step shows as held. Events of a replacement parcel never move it (DEC-203, DEC-217).
- **TV-CHK-043:** A customer or proved guest can confirm receipt only after delivery is recorded. A repeat is harmless, another customer's order is reported as not found, and confirming changes no deadline, eligibility or evidence (DEC-204, DEC-205).
- **TV-CHK-044:** A receipt is refused before the purchase has reached readiness. Afterwards it lists only committed cancellations and completed refunds, and pending payments and proposed refunds do not appear on it (DEC-209).
- **TV-CHK-045:** An order lookup needs exactly one of an order reference or an exact customer email. A request with neither or both is refused, there is no status-only list, and results mask the email (DEC-210).
- **TV-CHK-046:** Out for delivery is done when the courier records it and keeps its time after delivery. After a failed attempt it is pending again. A parcel delivered without that record leaves the step out (DEC-228).
- **TV-CHK-047:** An express order handed over on a Friday shows an estimate from Monday to Tuesday, on the order page and in the order list alike. Before handover the range counts from the payment confirmation. An unpaid, delivered, cancelled or closed order shows no estimate (DEC-228).
- **TV-CHK-048:** Only an administrator reads or changes the payment provider. An unknown provider, one that is not set up, a missing reason and the provider already in use are refused. After a change the next order uses the new provider, while a payment started before it still completes with its own (DEC-232).
- **TV-CHK-049:** A buyer reads the provider messages of their own order; another customer's order is reported as not found, and no payment identifier appears (DEC-197). An administrator reads all of them, and operations staff are refused. A credential, name or address in a message is not kept, whatever the field that contains it is called. A forged incoming message is kept as refused, without its content (DEC-233).
- **TV-CHK-050:** Operations and administrators read the payment provider of a paid order. An unpaid order is left out, no payment identifier is returned, and a buyer, a courier and a request without a list are refused (DEC-234).
- **TV-CHK-051:** Operations find a customer by the complete email and see it masked in the list and on the page; an administrator sees it whole. Part of an email finds nobody. An unpaid order is listed but adds nothing to the totals, which agree with the paid orders. Someone who signed up but never ordered is listed once with zero totals and no last order, and their page opens. One paid order shows First-time and two show Repeat; a last order 91 days ago adds Inactive and one 89 days ago does not (DEC-238). An unknown customer is reported as not found, and a buyer and a courier are refused (DEC-235 to DEC-238).

The shared [checkout/payment collaboration draft](../06-architecture/checkout-and-payment-collaboration.md) maps BW-006 and these requirements to adopted service owners, three sequence views, recovery checkpoints and planned verification. It preserves the confirmed rules above; OPEN-004/014, detailed contracts and actual execution remain unfinished.

The [shared money/cancellation policy](../02-business/money-allocation-and-cancellation-policies.md) now fixes discount distribution, line/delivery tax rounding and protected pending-payment cancellation under DEC-159 through DEC-161. DEC-162 through DEC-164 now close percentage target rounding, first-exchange item/tax/no-new-code policy and admitted promotion terms; detailed contracts and remaining case exceptions stay explicit.

## Next decisions

Define detailed states, concurrent edit/admission and partial recovery contracts, quote validity, exact promotion time/product mapping, stock consumption, return evidence/exceptions and repeat-exchange/payment lineage. Shared fifteen-minute expiry, combined late stock/promotion recovery and qualified compensation, and zero-total acceptance are confirmed alongside existing rules. Further compensation reasons require explicit policy. Concrete provider behavior belongs on implementation branches after validation.

## Added capabilities (DEC-196)

These requirements were added at the owner's request after a review found actor features that were never defined. The capability is Confirmed under DEC-196. The details marked Proposed are design choices for review, not decisions.

| ID | Requirement |
| --- | --- |
| FR-CHK-035 | Let the owner of a purchase, or a guest with order proof, read a receipt once the purchase has reached readiness. It shows the accepted terms and component amounts, with committed cancellations and completed refunds listed apart. It is labeled a test purchase and not a tax invoice (DEC-209). |
| FR-CHK-036 | Let operations and administrators find an order by exactly one of an order reference or an exact customer email, within their scope. Results mask the email, and there is no unfiltered or status-only list (DEC-210). |

## Order timeline and receipt confirmation (DEC-203 to DEC-205)

These requirements were added at the owner's request so that a customer can follow an order from acceptance to receipt. The capability is Confirmed. The step names and states are Proposed.

| ID | Requirement |
| --- | --- |
| FR-CHK-037 | Show the customer one order timeline on the order page and in the order list: order accepted, payment confirmed, packing, handed to the carrier, out for delivery, delivered and received (DEC-228). Compose it from the owning services' recorded facts and mark a step done only when its fact is recorded. Payment confirmed does not apply to a zero total, and a cancelled order shows the later steps as not applicable. An order whose payment was declined or whose payment window expired ends on a closed step, and a paused step shows as held (DEC-217). Only the original parcel moves the shipping steps. |
| FR-CHK-038 | Let the owner of an order, or a guest with order proof, confirm receipt after the carrier's delivery is recorded. The confirmation is a status step only and never changes a deadline, eligibility or evidence. A repeat is harmless. |
| FR-CHK-039 | Show an estimated delivery range on the order page and in the order list for a paid order still on its way. Count the business days quoted for the chosen service from the recorded handover, or from the payment confirmation before handover, skipping Saturdays and Sundays. Label it as an estimate, and remove it once the order is delivered, cancelled or closed. It changes no deadline, charge or eligibility (DEC-228). |

## Payment provider choice, provider messages, provider names and customers (DEC-232 to DEC-238)

These requirements were added at the owner's request. The capability is Confirmed. The limits and wording are Proposed.

| ID | Requirement |
| --- | --- |
| FR-CHK-040 | Let an administrator choose which connected payment provider takes new payments, with a reason. Offer only providers that are set up. Apply a change to new payments only, finish and refund every earlier payment with its own provider, and keep a history of changes that also appears in the audit history (DEC-232). |
| FR-CHK-041 | Keep the messages exchanged with payment providers and delivery companies, limited to a fixed list of safe fields. Show all of them to an administrator and those of their own order to its buyer without payment identifiers (DEC-197), in plain words with the request and answer on demand. Never let keeping a message stop a payment or a handover (DEC-233). |
| FR-CHK-042 | Show operations and administrators the payment provider of each parcel in the fulfillment list, by name only, and let them filter by it. Show a parcel without a payment as such. When the names cannot be read, keep the list and its actions working (DEC-234). |
| FR-CHK-043 | Let operations and administrators list the customers, including people who signed up but never ordered (DEC-237), search by part of a name or one complete email, and open one customer with their paid totals, orders, cancellations, after-sales cases and delivery problems. Mask the email for operations and show it whole to administrators (DEC-235, DEC-236). Label each customer First-time, Repeat or Inactive and filter the list by group (DEC-238). Read-only. |
