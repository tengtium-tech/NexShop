# Returns and exchanges

Version 0.1 | 21 October 2026 | Status: specification in progress, not implementation evidence.

References: DEC-013, DEC-023 through DEC-027, DEC-036, DEC-052, DEC-054 through DEC-061; PQA-025 through PQA-029, PQA-038, PQA-055, PQA-057 through PQA-064. Delivery tasks: [commerce rules](https://github.com/tengtium-tech/NexShop/issues/3) and [post-purchase implementation](https://github.com/tengtium-tech/NexShop/issues/13).

## Confirmed standard return policy

Accept standard return requests within thirty days after recorded delivery. This is the demonstration store's product policy. The selected limit applies to requesting a return, not an already selected deadline for receipt or inspection. Exact day-boundary inclusivity, timezone, delivery corrections, and any ship-back deadline remain open; preserve the recorded submission time for eligibility review.

Opened items may qualify after reasonable tryout if inspection finds the item undamaged and all required accessories included. Opening the packaging alone is not a rejection reason. Reasonable tryout does not automatically approve a refund or waive inspection. Detailed condition criteria, accessory lists, evidence, and disputed findings remain to be specified.

Defects, damage on arrival, and delivery problems need separate rules. Do not silently apply an unopened-only rule, assume every damaged item is a change-of-mind return, or invent an exception deadline. Exchanges may select the same variant or another variant of the same product; price differences, reservation, and replacement fulfillment remain open.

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

An ordinary refund requires operations preparation and approval by an administrator with a different staff identity. A successful inspection alone does not authorize payment execution or prove provider completion. See [cancellation and refunds](cancellation-and-refunds.md). Return receipt alone does not make stock saleable; inspection/disposition and restocking permissions require explicit rules.

## Return postage and refund destination

The customer bears standard change-of-mind return postage. The store covers postage for confirmed defective, damaged-on-arrival, or incorrect-item cases. A reported fault alone is not a recorded confirmation; evidence, confirmation authority, disputed cases, and any provisional label authorization remain to be specified. This cost policy does not establish fault eligibility windows or automatically grant a refund.

Outbound delivery paid at checkout and postage to send an item back are separate components. Do not infer that customer-paid return postage must be deducted from the item refund, or that store-covered postage authorizes a particular reimbursement amount. Prepaid test labels versus customer-arranged return shipment, cost presentation, reimbursement/deduction mechanics, and failed-shipment handling remain open. All demonstration costs and shipments stay test/simulated; no live label purchase or real parcel movement is required.

Approved change-of-mind refunds use original net paid amounts for the accepted returned items plus associated test tax, through the original test payment method and without store credit. Do not refund original outbound delivery under this policy, even if all items are returned. The full-paid-amount rule for an entire order cancelled before dispatch is a different rule. Detailed unit-level discount/tax allocation, rounding, prior refund reconciliation, and fault-case refund components remain open.

## WF-EXC-001: select a same-product replacement

The customer may request the same variant or another variant of the same product, such as a different color or layout. Resolve the original purchase's product and the requested replacement variant using authoritative records. A matching display name or a changed client identifier is not proof that two variants belong to the same product. Recheck the authorized case and selection before committing exchange effects.

Cross-product replacement is outside the selected exchange scope. Do not silently substitute another product or variant if the chosen replacement is unavailable. The first release's no-backorder policy remains applicable. Eligibility for an exchange, case review/inspection, when replacement stock is reserved, reservation lifetime, original-item valuation, replacement pricing, tax/shipping differences, settlement, and dispatch timing remain open. Selection alone does not hold stock or complete any of those steps.

Preserve the original purchase and the replacement/case relationship rather than overwriting the historical item with the new variant. Exact records and transitions require design. Exchanges must not duplicate a refund, replacement allocation, or shipment under replay/concurrent requests. Declining a replacement does not silently create an approved refund; any alternative return/refund follows its own eligibility and approval rules.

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

## Next decisions

Define exact window boundaries, partial return scope, request review, postage mechanisms/instructions, receipt deadlines, detailed inspection criteria, fault confirmation/eligibility/refund components, detailed amount allocation, restocking, and exchange stock/price/settlement/dispatch rules. Standard change-of-mind refund components, postage responsibility, original-method refunds, and same-product variant replacement scope are confirmed. Keep unresolved details visible while preserving the full post-purchase scope.
