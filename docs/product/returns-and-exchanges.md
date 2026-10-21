# Returns and exchanges

Version 0.1 | 21 October 2026 | Status: specification in progress, not implementation evidence.

References: DEC-013, DEC-023 through DEC-027, DEC-036, DEC-052, DEC-054 through DEC-067; PQA-025 through PQA-029, PQA-038, PQA-055, PQA-057 through PQA-070. Delivery tasks: [commerce rules](https://github.com/tengtium-tech/NexShop/issues/3) and [post-purchase implementation](https://github.com/tengtium-tech/NexShop/issues/13).

## Confirmed standard return policy

Accept standard return requests within thirty days after recorded delivery. This is the demonstration store's product policy. The selected limit applies to requesting a return, not an already selected deadline for receipt or inspection. Exact day-boundary inclusivity, timezone, delivery corrections, and any ship-back deadline remain open; preserve the recorded submission time for eligibility review.

Opened items may qualify after reasonable tryout if inspection finds the item undamaged and all required accessories included. Opening the packaging alone is not a rejection reason. Reasonable tryout does not automatically approve a refund or waive inspection. Detailed condition criteria, accessory lists, evidence, and disputed findings remain to be specified.

Defects, damage on arrival, and delivery problems need separate rules. Do not silently apply an unopened-only rule, assume every damaged item is a change-of-mind return, or invent an exception deadline. Exchanges may select the same variant or another variant of the same product. Reservation follows passed inspection and accepted quote; item-price differences and dispatch gates are confirmed below, while tax/delivery and recovery details remain open.

## Requirements

| ID | Requirement |
| --- | --- |
| FR-RET-001 | Allow authorized standard return requests within thirty days after recorded delivery under the final time-boundary definition. |
| FR-RET-002 | Evaluate the request's submission time separately from later receipt/inspection; staff processing delay alone must not turn a timely request into a late submission. |
| FR-RET-003 | Permit opened items after reasonable tryout when inspection finds them undamaged with all required accessories; opening alone does not make them ineligible. |
| FR-RET-004 | Record inspection findings before an ordinary return refund is approved; operations prepares the proposal and a different administrator approves it. |
| FR-RET-005 | Enforce owning-account or unlinked-guest proof and demonstration-workspace isolation across requests, inspection, and refunds. |
| FR-RET-006 | Keep requests, receipt, inspection, refund authorization, provider completion, and stock disposition distinct; one does not prove the others occurred. |
| FR-RET-007 | Assign change-of-mind return postage to the customer; the store covers confirmed defective, damaged-on-arrival, or incorrect-item cases. |
| FR-RET-008 | Return approved refund amounts through the original test payment method; provide no store-credit balance. |
| FR-RET-009 | Accepted change-of-mind returns refund original net paid item amounts plus associated test tax without original outbound delivery, including when all items are returned. |
| FR-EXC-001 | Allow exchange selection of the same sellable variant or another variant belonging to the same product; do not accept another product as an exchange replacement. |
| FR-EXC-002 | Validate replacement product/variant identity authoritatively; selection alone does not guarantee stock, freeze its price, create a reservation, or authorize dispatch. |
| FR-EXC-003 | Reserve replacement stock after passed inspection and customer acceptance of the replacement quote, before collecting any extra payment. |
| FR-EXC-004 | An identical-variant replacement has zero item-price difference. For another variant, compare its accepted current item price with the original item's net paid amount; collect a positive difference or refund a negative difference. |
| FR-EXC-005 | Require passed inspection, committed replacement stock, verified extra payment when due, and required approval of a cheaper-variant refund before dispatch. |
| FR-EXC-006 | An approved difference refund may complete after replacement dispatch; retain an outstanding refund/reconciliation record until verified completion without duplicate execution. |
| FR-EXC-007 | Replacement holds awaiting extra payment expire fifteen minutes from creation without refresh extension; release unpaid replacement stock while preserving the open case. |
| FR-EXC-008 | At replacement shortage, offer another available same-product variant or an eligible refund; require customer choice and the applicable quote/return/approval checks. |
| FR-RET-010 | Operations staff or administrators may restock eligible received goods only after a separate resale check with audited condition, saleability, quantity, and staff identity. |

## WF-RET-001: request a standard return

1. Verify access to the purchase using the account or unlinked-guest rules in [access and identity](access-and-identity.md).
2. Inspect the recorded delivery context and the requested purchase/item references. An order number or a client-supplied delivery date is not authoritative proof.
3. Record the requested reason and submission time. Evaluate standard-window eligibility against recorded delivery under the final boundary rule.
4. Explain the standard condition requirements: reasonable tryout is permitted; the item must be undamaged with all required accessories, subject to inspection.
5. Create or resume the appropriate return case without duplicating its effects on retry. Request-review authority, item/quantity scope, return instructions, and approval-to-send rules remain open.
6. Route defect, damage, or delivery-problem reasons through separately specified policies rather than silently approving or rejecting them under change-of-mind rules.

Request submission is not evidence of return authorization, physical receipt, inspection acceptance, restocking, or refund completion. Prevent overlapping cancellation/return/refund work from claiming the same units or payment amount more than once. Detailed case states and concurrency rules belong to the final lifecycle specification.

## Inspection and refund boundary

Inspect the received item against the standard condition policy before refund approval. Preserve findings and reasons so an opened but eligible item is not rejected solely for opened packaging, and a missing accessory or disputed defect is not silently treated as passed inspection. Exception resolution and review/appeal authority remain open.

An ordinary refund requires operations preparation and approval by an administrator with a different staff identity. A successful inspection alone does not authorize payment execution or prove provider completion. See [cancellation and refunds](cancellation-and-refunds.md). Return acceptance/receipt alone does not make stock saleable. Operations staff or administrators may restock only after the separate resale check below.

### Separate resale check and restocking

An operations staff member or administrator assesses physically received goods for resale separately from deciding whether the customer qualifies for a return/refund. Record condition, saleability decision, eligible quantity, staff identity, and an audit record linked to the return and variant. Restock only eligible goods in the authorized inventory/workspace; prevent repeated or concurrent processing from crediting the same received units twice.

An opened item may qualify for a customer return without qualifying for sale as new. Detailed resale criteria, condition classification, permitted destination stock, and non-saleable disposition remain open. Receipt, refund approval, or a completed refund must not automatically increase saleable stock. This permission does not grant general catalog, pricing, or unrelated stock-adjustment authority to operations staff. See [catalog and inventory](catalog-and-inventory.md).

## Return postage and refund destination

The customer bears standard change-of-mind return postage. The store covers postage for confirmed defective, damaged-on-arrival, or incorrect-item cases. A reported fault alone is not a recorded confirmation; evidence, confirmation authority, disputed cases, and any provisional label authorization remain to be specified. This cost policy does not establish fault eligibility windows or automatically grant a refund.

Outbound delivery paid at checkout and postage to send an item back are separate components. Do not infer that customer-paid return postage must be deducted from the item refund, or that store-covered postage authorizes a particular reimbursement amount. Prepaid test labels versus customer-arranged return shipment, cost presentation, reimbursement/deduction mechanics, and failed-shipment handling remain open. All demonstration costs and shipments stay test/simulated; no live label purchase or real parcel movement is required.

Approved change-of-mind refunds use original net paid amounts for the accepted returned items plus associated test tax, through the original test payment method and without store credit. Do not refund original outbound delivery under this policy, even if all items are returned. The full-paid-amount rule for an entire order cancelled before dispatch is a different rule. Detailed unit-level discount/tax allocation, rounding, prior refund reconciliation, and fault-case refund components remain open.

## WF-EXC-001: select a same-product replacement

The customer may request the same variant or another variant of the same product, such as a different color or layout. Resolve the original purchase's product and the requested replacement variant using authoritative records. A matching display name or a changed client identifier is not proof that two variants belong to the same product. Recheck the authorized case and selection before committing exchange effects.

Cross-product replacement is outside the selected exchange scope. If the chosen replacement is unavailable at confirmation, offer another available same-product variant or an eligible refund. The customer chooses; do not silently substitute or automatically approve a refund. A new variant choice needs its own current quote acceptance and stock admission; a refund follows the applicable return eligibility and approval rules. The first release's no-backorder policy remains applicable. Detailed case eligibility/review, tax/shipping differences, non-top-up allocation limits, and settlement recovery remain open. Earlier selection does not hold stock; the reservation and dispatch gates below still apply.

Preserve the original purchase and the replacement/case relationship rather than overwriting the historical item with the new variant. Exact records and transitions require design. Exchanges must not duplicate a refund, replacement allocation, or shipment under replay/concurrent requests. Declining a replacement does not silently create an approved refund; any alternative return/refund follows its own eligibility and approval rules.

## Exchange valuation

An identical-variant exchange has no item-price difference, even if that variant's catalog price has changed. This is not a decision that all exchange tax and shipping adjustments are zero.

For another variant of the same product, use the original item's net paid amount as the item-value credit against the replacement's accepted current item price. A higher replacement price requires a test top-up; a lower price requires a difference refund; an equal price has no item-price settlement. Preserve the original purchase valuation and the accepted replacement quote. Do not silently charge a revised quote or apply the original credit to a second exchange/full return refund as well.

This credit is valuation within the exchange, not a spendable store-credit balance. Difference refunds follow the original-payment-method and distinct-administrator approval rules. Exact unit-level discount allocations, quantity handling, test-tax/delivery adjustments, rounding, multiple payment records, and later repeat-exchange valuation require specification.

## WF-EXC-002: confirm, reserve, settle, and dispatch

1. Verify authorized case access, passed inspection, and eligibility under the final exchange rules.
2. Present the selected same-product variant and replacement quote with the item-value credit, any item-price difference, and separately determined test-tax/delivery components. Obtain customer acceptance. If the quote changes before commitment, require review again.
3. Reserve the accepted replacement stock under authoritative inventory controls. Do not collect extra payment while stock admission is unknown or unsuccessful. At a definitive shortage, offer the customer's same-product alternative/refund choice above. Selection or return authorization before inspection does not hold stock.
4. If extra payment is due, collect and verify its test-payment outcome. A timeout or a browser success screen is not verified payment; reconcile uncertainty without another independent charge.
5. If a difference refund is due, operations prepares the proposal and a different administrator approves it under the existing rules. Approval must match the current proposal; a material change requires fresh approval.
6. Permit dispatch only when inspection has passed, replacement stock is committed, any required extra payment is verified, and any required difference refund is approved. Recheck the authoritative case, allocation, and settlement outcomes rather than trusting a stale page.
7. If the refund is approved but incomplete, track it as outstanding while allowing otherwise eligible dispatch. Provider failure or uncertainty must enter reconciliation/review; dispatch does not mark the refund complete or remove the customer's pending refund.

For replacement stock awaiting extra payment, DEC-065 sets a fixed deadline of hold creation plus fifteen minutes. Refresh does not extend it. At expiry, release unpaid replacement stock and keep the exchange case open, including its inspection and financial history. Enforce the deadline even if cleanup is delayed. Verified payment coordinated with the valid hold converts stock to committed allocation; a stale expiry operation must not release committed stock.

An unknown top-up remains subject to reconciliation; the hold deadline is not proof that payment failed. Late successful payment after release, definitive-decline retry, quote lifetime, and any stock limit while waiting for refund approval with no top-up remain open. Do not automatically revive an expired allocation, charge again, close the case, approve a refund, or apply ordinary checkout compensation to an exchange. Preserve one coherent case outcome across retries, callbacks, and concurrent stock/refund/dispatch work. Detailed states and recovery contracts remain design work.

All public demonstration purchases, returns, and shipping operations remain synthetic/test-only under the $0 constraint. These workflows are documented requirements, not implementation or integration evidence.

## Verification catalog

These are planned cases, not executed tests:

- **TV-RET-001:** Standard request eligibility uses recorded delivery and submission timestamps; a customer cannot supply a different delivery date to extend the window.
- **TV-RET-002:** Requests inside/outside the thirty-day boundary follow the final boundary rule; a timely request is not rejected merely because inspection occurs later.
- **TV-RET-003:** An opened item after reasonable tryout can pass when undamaged with required accessories; opening alone does not force rejection.
- **TV-RET-004:** Condition findings and exception reasons are recorded; defect/damage cases are not silently processed under an invented standard-policy exception.
- **TV-RET-005:** Another account, unverified guest reference, or different demonstration workspace cannot access the return case.
- **TV-RET-006:** Replayed/overlapping requests cannot duplicate claims, refunds, or stock credits; inspection acceptance does not bypass distinct-administrator refund approval.
- **TV-RET-007:** Receipt, inspection, saleable stock, and verified refund completion remain separate outcomes.
- **TV-RET-008:** Change-of-mind return postage is assigned to the customer; confirmed fault/arrival-damage/incorrect-item postage is assigned to the store without a live label purchase.
- **TV-RET-009:** Merely selecting a fault reason cannot assert confirmation, a free live label, or a completed refund; disputed cases follow the eventual review rules.
- **TV-RET-010:** Approved refunds use the original test payment method; neither postage responsibility nor pre-dispatch cancellation policy silently changes return-refund amounts or creates store credit.
- **TV-RET-011:** Accepted change-of-mind items use their original net paid amounts and associated test tax, without original outbound delivery even for an all-item return.
- **TV-EXC-001:** Same-variant and alternate-variant selections belonging to the original product are allowed; another product or a manipulated product/variant association is rejected.
- **TV-EXC-002:** Replacement selection does not silently reserve stock, authorize dispatch, create a backorder, or substitute an unavailable variant.
- **TV-EXC-003:** Replayed or competing exchange requests cannot duplicate replacement/refund effects or overwrite the original purchased-variant history.
- **TV-EXC-004:** No replacement stock is held before passed inspection and customer quote acceptance; any extra payment is blocked until replacement stock is reserved.
- **TV-EXC-005:** An identical-variant exchange has zero item-price difference after a catalog edit; an alternate same-product variant uses original net paid credit against the accepted current replacement item price.
- **TV-EXC-006:** A changed quote requires review; original credit cannot also fund another replacement or a duplicate full item refund.
- **TV-EXC-007:** Failed, unknown, or unverified extra payment blocks dispatch. Missing/self-approved/stale refund authorization also blocks dispatch when a difference refund is due.
- **TV-EXC-008:** Passed inspection and committed stock plus verified top-up/required refund approval permit dispatch while that approved refund is pending; its provider outcome is still reconciled to verified completion.
- **TV-EXC-009:** Repeated payment/refund callbacks or dispatch attempts cannot duplicate charges, difference refunds, stock commitments, or replacement shipments.
- **TV-EXC-010:** Unpaid top-up holds expire fifteen minutes from creation despite refresh or delayed cleanup; release stock once and preserve the open case/inspection/financial history.
- **TV-EXC-011:** A stale expiry action cannot release valid committed replacement stock. Unknown or late top-up outcomes require reconciliation without automatic new charges, guessed dispatch, or an unapproved refund.
- **TV-EXC-012:** Shortage offers a customer-selected available same-product variant with renewed quote/admission checks or an eligible refund with required approval; no silent substitution, automatic refund, or backorder.
- **TV-RET-012:** Only operations staff or administrators can restock eligible received goods after a separate documented resale check; return/refund acceptance alone does not credit saleable stock.
- **TV-RET-013:** Restocking records condition, saleability, quantity, staff identity, and audit linkage; duplicate/concurrent processing cannot exceed eligible received units or change another workspace's stock.

## Next decisions

Define exact window boundaries, partial return/exchange quantities, request review, postage/receipt rules, inspection/fault policies, detailed amount allocation, resale criteria/non-saleable disposition, exchange test-tax/delivery adjustments, quote lifetime, non-top-up allocation limits, and failed/late settlement recovery. Exchange scope, reservation trigger, item valuation, dispatch gates, fifteen-minute unpaid top-up holds, shortage choices, and audited restocking authority are confirmed. Keep unresolved details visible while preserving the full post-purchase scope.
