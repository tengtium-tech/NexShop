# Returns and exchanges

Version 0.1 | 21 October 2026 | Status: specification in progress, not implementation evidence.

References: DEC-013, DEC-023 through DEC-027, DEC-036, DEC-052, DEC-054, DEC-055; PQA-025 through PQA-029, PQA-038, PQA-055, PQA-057, PQA-058. Delivery tasks: [commerce rules](https://github.com/tengtium-tech/NexShop/issues/3) and [post-purchase implementation](https://github.com/tengtium-tech/NexShop/issues/13).

## Confirmed standard return policy

Accept standard return requests within thirty days after recorded delivery. This is the demonstration store's product policy. The selected limit applies to requesting a return, not an already selected deadline for receipt or inspection. Exact day-boundary inclusivity, timezone, delivery corrections, and any ship-back deadline remain open; preserve the recorded submission time for eligibility review.

Opened items may qualify after reasonable tryout if inspection finds the item undamaged and all required accessories included. Opening the packaging alone is not a rejection reason. Reasonable tryout does not automatically approve a refund or waive inspection. Detailed condition criteria, accessory lists, evidence, and disputed findings remain to be specified.

Defects, damage on arrival, and delivery problems need separate rules. Do not silently apply an unopened-only rule, assume every damaged item is a change-of-mind return, or invent an exception deadline. Exchanges remain in product scope; replacement selection, price differences, reservation, and fulfillment have not yet been decided.

## Requirements

| ID | Requirement |
| --- | --- |
| FR-RET-001 | Allow authorized standard return requests within thirty days after recorded delivery under the final time-boundary definition. |
| FR-RET-002 | Evaluate the request's submission time separately from later receipt/inspection; staff processing delay alone must not turn a timely request into a late submission. |
| FR-RET-003 | Permit opened items after reasonable tryout when inspection finds them undamaged with all required accessories; opening alone does not make them ineligible. |
| FR-RET-004 | Record inspection findings before an ordinary return refund is approved; operations prepares the proposal and a different administrator approves it. |
| FR-RET-005 | Enforce owning-account or unlinked-guest proof and demonstration-workspace isolation across requests, inspection, and refunds. |
| FR-RET-006 | Keep requests, receipt, inspection, refund authorization, provider completion, and stock disposition distinct; one does not prove the others occurred. |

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

## Next decisions

Define exact window boundaries, partial return scope, request review, return-shipping responsibility and instructions, receipt deadlines, detailed inspection criteria, defect/damage exceptions, refund components/methods, restocking, and exchange/replacement rules. Keep these unresolved details visible while preserving the full post-purchase scope.
