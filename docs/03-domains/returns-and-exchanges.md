# Returns and exchanges

Version 0.1 | October 2026 | Status: specification in progress, not implementation evidence.

References: DEC-013, DEC-023 through DEC-027, DEC-036, DEC-052, DEC-054 through DEC-076, DEC-103 through DEC-109, DEC-229 through DEC-231; PQA-025 through PQA-029, PQA-038, PQA-055, PQA-057 through PQA-079, PQA-106 through PQA-112, PQA-242 through PQA-244. Delivery tasks: [commerce rules](https://github.com/tengtium-tech/NexShop/issues/3) and [post-purchase implementation](https://github.com/tengtium-tech/NexShop/issues/13).

## Confirmed standard return policy

Accept standard return requests at or before the fixed deadline of recorded delivery plus thirty times twenty-four hours. This is the demonstration store's product policy, measured as elapsed time independently of visitor timezone. Preserve the authoritative delivery and submission timestamps; a client-edited clock or a draft created earlier is not proof of timely submission. The limit applies to requesting a return, separately from the fourteen-day authorized-return carrier-handover rule below and later receipt/inspection. Delivery corrections and their audit/eligibility consequences still require design.

Opened items may qualify after reasonable tryout if inspection finds the item undamaged and all required accessories included. Opening the packaging alone is not a rejection reason. Reasonable tryout does not automatically approve a refund or waive inspection. DEC-165/166 select structured details without file uploads and no discretionary condition/deadline exceptions. Detailed accessory/condition criteria, evidence validation and disputed findings still need specification. See [return evidence and eligibility](../02-business/return-evidence-and-eligibility-policy.md).

Defective, damaged-on-arrival, and incorrect-item reports have a thirty-day window after recorded delivery under the separate fault policy below. Apply fault-specific evidence and review, rather than requiring a faulty item to meet the change-of-mind undamaged condition. Missing or undelivered parcels need a separate delivery-problem process. Exchanges may select the same variant or another variant of the same product. Reservation follows passed inspection and accepted quote; item-price and delivery responsibility are confirmed below, with first-exchange item/tax/no-new-code settlement now confirmed under DEC-163; detailed contracts, repeat-exchange lineage and recovery transitions remain open.

## Requirements

| ID | Requirement |
| --- | --- |
| FR-RET-001 | Accept authorized standard return requests submitted at or before recorded delivery plus thirty times twenty-four hours, independently of visitor timezone. |
| FR-RET-002 | Evaluate the request's submission time separately from later receipt/inspection; staff processing delay alone must not turn a timely request into a late submission. |
| FR-RET-003 | Permit opened items after reasonable tryout when inspection finds them undamaged with all required accessories; opening alone does not make them ineligible. |
| FR-RET-004 | Record inspection findings before an ordinary return refund is approved; operations staff or an administrator prepares the proposal and a different administrator approves it. |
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
| FR-EXC-008 | At replacement shortage of an exchange, offer another available same-product variant or an eligible refund; require customer choice and the applicable quote/return/approval checks. |
| FR-RET-010 | Operations staff or administrators may restock eligible received goods only after a separate resale check with audited condition, saleability, quantity, and staff identity. |
| FR-RET-011 | Operations staff or administrators may authorize return/exchange requests and record inspection results with an audit record; this does not grant refund execution or policy-override authority. |
| FR-EXC-009 | After verified extra payment and prior stock release, recover the exact accepted replacement only if the case remains eligible; otherwise apply audited, duplicate-protected compensation only to the eligible late extra payment. |
| FR-EXC-010 | When no extra payment is due, stock awaiting required difference-refund approval expires twenty-four hours from reservation without refresh extension; release stock and preserve the case without approving or completing a refund. |
| FR-RET-012 | Allow whole eligible purchases, selected items, and partial line quantities for returns/exchanges; prevent overlapping active or resolved claims on the same eligible units. |
| FR-RET-013 | Accept defective, damaged-on-arrival, or incorrect-item reports at or before recorded delivery plus thirty times twenty-four hours, with fault-specific evidence/review. |
| FR-EXC-011 | Show customer-paid change-of-mind replacement delivery in the accepted quote; the store covers replacement outbound delivery for confirmed defective, arrival-damaged, or incorrect-item cases. |
| FR-EXC-012 | Under DEC-163, credit original eligible net paid item amounts plus recorded tax; retain identical-variant item/tax values, use current accepted price/new illustrative tax for another same-product variant and apply confirmed replacement-delivery responsibility. No new promotion or second original discount applies. |
| FR-RET-014 | Require recorded return-carrier handover within fourteen days of staff authorization; do not reject timely handover solely because transit, warehouse receipt, or inspection happens later. |
| FR-RET-015 | Approved confirmed-fault refunds use affected original net paid item amounts plus associated test tax; refund original outbound delivery only when all purchased items qualify for that fault refund. |
| FR-RET-016 | Collect reason, affected items/quantities and description for standard returns and received-item faults; staff records inspection findings. No file uploads/photo requirement in the first release; review still establishes any confirmed fault (DEC-165). |
| FR-RET-017 | Enforce confirmed request/report and authorized-return handover deadlines and change-of-mind conditions without discretionary staff/administrator exceptions. Preserve separate fault review and refund approval; factual correction requires its own controlled procedure (DEC-166). |
| FR-RET-018 | Record and hold failed-resale returned goods as non-saleable with quantity, condition, reason and existing staff/audit context. Exclude them from purchase availability; disposal/repair are outside the first release and financial resolution remains separate (DEC-169). |

## WF-RET-001: request a standard return

1. Verify access to the purchase using the account or unlinked-guest rules in [access and identity](access-and-identity.md).
2. Inspect the recorded delivery context and the requested purchase/item references. An order number or a client-supplied delivery date is not authoritative proof.
3. Record the requested reason and submission time. Evaluate standard-window eligibility against the inclusive recorded-delivery-plus-thirty-elapsed-days deadline.
4. Explain the standard condition requirements: reasonable tryout is permitted; the item must be undamaged with all required accessories, subject to inspection.
5. Let the customer select the whole eligible purchase, items, or partial line quantities. Recheck eligible unclaimed/unresolved quantities when creating or updating the case, without duplicating effects on retry. Operations staff or administrators may authorize the request and record inspection with an audit record. Collect the reason and customer description with the affected items/quantities; no file upload is required or offered initially. Staff records inspection findings under DEC-165. Instructions and detailed authorization/evidence validation remain open; no discretionary deadline/condition exception is permitted under DEC-166.
6. Route defect, damage, or delivery-problem reasons through separately specified policies rather than silently approving or rejecting them under change-of-mind rules.

Request submission is not evidence of return authorization, physical receipt, inspection acceptance, restocking, or refund completion. Prevent overlapping cancellation/return/refund work from claiming the same units or payment amount more than once. Detailed case states and concurrency rules belong to the final lifecycle specification.

### Quantity scope and claim ownership

Whole-purchase selection covers only currently eligible units, not previously cancelled, already claimed, or resolved quantities. Each exchanged line selects a replacement variant of its own original product; selecting multiple products does not permit cross-product exchanges. A screen that selects several products sends one ordinary request per product line, and every case then has its own quote, hold, inspection and refund (DEC-222). Preserve unaffected lines and quantities.

Authoritatively coordinate claim ownership across active return/exchange work and recorded resolutions. A stale page, concurrent request, or replay cannot consume the same units twice. Recording a return claim is not an inventory reservation for a replacement. Exact unit/quantity records, claim release after withdrawal/rejection, mixed case handling, and repeat-exchange lineage require the final state model.

## Fault-reporting policy

Accept defective, damaged-on-arrival, or incorrect-item reports at or before recorded delivery plus thirty times twenty-four hours, using the same elapsed-time, inclusive cutoff as standard return requests. Visitor timezone does not change eligibility. Preserve the report's submission time; later staff review/inspection does not turn an on-time report into a late submission. Delivery corrections and disputed delivery records still require controlled handling.

Record the fault reason and assess it under fault-specific evidence and review. A selected reason alone is not confirmation, refund approval, a passed resale check, or permission for a live shipping operation. The change-of-mind requirement that an item be undamaged cannot be used as the sole reason to reject an arrival-damage report. Fault refund components are confirmed below; structured evidence/no uploads and no discretionary deadline/condition overrides follow DEC-165/166; detailed confirmation criteria, evidence validation and disputed findings remain open.

Missing or undelivered parcels use the [delivery-problem workflow](shipping-and-fulfillment.md#wf-shp-003-report-and-resolve-loss-or-non-receipt). A delivery scan alone does not resolve non-receipt. Operations staff or an administrator may confirm loss/non-receipt after evidence review with an audit record. Confirmed cases offer stock-dependent same-item replacement at no extra item/delivery charge to the customer or an eligible approved refund. Whole-original-parcel refunds include remaining paid items, original delivery, and associated illustrative tax after prior/pending-refund reconciliation. Report at or before recorded delivery plus thirty elapsed days for delivered-but-not-received cases, or recorded handover plus sixty elapsed days with no delivery recorded (DEC-103 through DEC-109 / PQA-106 through PQA-112). Do not invent delivery evidence or require receipt/inspection of goods never received. [Late arrival after a remedy starts](shipping-and-fulfillment.md#wf-shp-004-review-late-arrival-after-a-remedy-starts) requires staff review without automatic customer charges. DEC-170 now offers stock-dependent store-funded exact missing-unit replacement or an ordinary refund of original net item/tax value, retaining original delivery for a partial missing-content refund. Evidence/corrections, investigation timing, replacement-parcel/mixed-remedy accounting and detailed late-arrival resolution remain open.

## Authorized-return carrier handover

After staff authorizes a return, the customer has fourteen days to hand the goods to the return carrier, using recorded carrier handover as the relevant event. This applies to authorized return shipment for refund or exchange and is separate from timely request/report submission. A label or set of instructions being generated is not proof of carrier handover. Staff choose at authorization whether the buyer drops the items off or a courier picks them up (DEC-229, [how a return comes back](../02-business/contract-and-lifecycle-decisions.md#how-a-return-comes-back)).

Later carrier transit, warehouse receipt, or inspection does not make an on-time handover late. Preserve the recorded authorization, handover, and subsequent receipt/inspection evidence distinctly. Replayed notices or resending the same instructions do not create a new authorization timestamp. Carrier/test-adapter or labeled simulator evidence, delayed/missing events, exact handover-cutoff validation, extensions/re-authorization, and late/no-handover outcomes still require explicit rules. No immediate automatic refund, destruction, case closure, or live label purchase is selected by this deadline.

## Inspection and refund boundary

Inspect the received item against the standard condition policy before refund approval. Preserve findings and reasons so an opened but eligible item is not rejected solely for opened packaging, and a missing accessory or disputed defect is not silently treated as passed inspection. Exception resolution and review/appeal authority remain open.

Operations staff or administrators may authorize requests and record inspection outcomes. Audit the case, staff identity, action, decision/findings, and outcome. These permissions remain subject to ownership/workspace scope and the selected product policies; they do not establish unrestricted exception overrides, automatic refund approval, or automatic restocking.

An ordinary refund may be prepared by operations staff or an administrator and requires approval by an administrator with a different staff identity. A successful inspection alone does not authorize payment execution or prove provider completion. See [cancellation and refunds](cancellation-and-refunds.md). Return acceptance/receipt alone does not make stock saleable. Operations staff or administrators may restock only after the separate resale check below.

### Separate resale check and restocking

An operations staff member or administrator assesses physically received goods for resale separately from deciding whether the customer qualifies for a return/refund. Record condition, saleability decision, eligible quantity, staff identity, and an audit record linked to the return and variant. Restock only eligible goods in the authorized inventory/workspace; prevent repeated or concurrent processing from crediting the same received units twice.

An opened item may qualify for a customer return without qualifying for sale as new. DEC-169 records failed-resale goods as a non-saleable hold with quantity, condition, reason and audit, unavailable for purchase; disposal/repair are outside the first release. Detailed resale criteria, condition classification and permitted saleable-restock validation remain open. See [failed-resale goods policy](../02-business/return-evidence-and-eligibility-policy.md#goods-that-fail-the-resale-check). Receipt, refund approval, or a completed refund must not automatically increase saleable stock. This permission does not grant general catalog, pricing, or unrelated stock-adjustment authority to operations staff. See [catalog and inventory](catalog-and-inventory.md).

## Return postage and refund destination

The customer bears standard change-of-mind return postage. The store covers postage for confirmed defective, damaged-on-arrival, or incorrect-item cases. A reported fault alone is not a recorded confirmation; detailed evidence, confirmation criteria, disputed cases, and any provisional label authorization remain to be specified. The thirty-day fault-reporting window is confirmed above; postage coverage does not automatically grant a refund.

Outbound delivery paid at checkout and postage to send an item back are separate components. Do not infer that customer-paid return postage must be deducted from the item refund, or that store-covered postage authorizes a particular reimbursement amount. Prepaid test labels versus customer-arranged return shipment, cost presentation, reimbursement/deduction mechanics, and failed-shipment handling remain open. All demonstration costs and shipments stay test/simulated; no live label purchase or real parcel movement is required.

Approved change-of-mind refunds use original net paid amounts for the accepted returned items plus associated test tax, through the original test payment method and without store credit. Do not refund original outbound delivery under this policy, even if all items are returned. The full-paid-amount rule for an entire order cancelled before dispatch is a different rule.

Approved confirmed-fault refunds also use affected items' original net paid amounts plus associated test tax. Retain original outbound delivery for partial fault refunds; refund it in full only if all purchased items qualify for the fault refund. Selecting all lines in one case is not proof that the entire purchased order qualifies. Account for earlier refunds and case outcomes so item value and delivery cannot be refunded twice, including when fault claims occur in stages. Mixed fault/change-of-mind cases do not automatically qualify for a full delivery refund. Detailed unit-level discount and component-tax allocation, rounding, mixed/prior-adjustment reconciliation, and payment records remain design work.

The illustrative eight-percent tax uses accepted net items and customer-paid outbound delivery. Refund the associated accepted tax only with its eligible refunded component; retained delivery keeps its associated tax. Preserve the original item-discount allocations rather than re-evaluating current promotions. See [checkout totals](checkout-and-payments.md#demonstration-totals-and-promotion-codes) for the shared calculation and confirmed DEC-163 exchange settlement.

For outbound delivery of the exchange replacement, the customer pays in change-of-mind cases and the store covers confirmed faulty, arrival-damaged, or incorrect-item cases. Show any customer-paid replacement delivery in the accepted quote before committing to it or collecting extra payment. Keep original outbound delivery, return postage, and replacement outbound delivery distinct; coverage of one does not silently refund or pay another. Test quotes and labeled simulated fallback still apply. DEC-163 applies separate illustrative tax to customer-paid replacement delivery. Detailed rate/service selection, mixed-case allocation and cost-recovery mechanics remain open. See [shipping and fulfillment](shipping-and-fulfillment.md).

## WF-EXC-001: select a same-product replacement

The customer may request the same variant or another variant of the same product, such as a different color or layout. Resolve the original purchase's product and the requested replacement variant using authoritative records. A matching display name or a changed client identifier is not proof that two variants belong to the same product. Recheck the authorized case and selection before committing exchange effects.

Cross-product replacement is outside the selected exchange scope. If the chosen replacement is unavailable at confirmation, offer another available same-product variant or an eligible refund. The customer chooses; do not silently substitute or automatically approve a refund. A new variant choice needs its own current quote acceptance and stock admission; a refund follows the applicable return eligibility and approval rules. The first release's no-backorder policy remains applicable. DEC-163 fixes first-exchange item/tax and no-new-promotion policy; detailed case eligibility/review, repeat lineage and recovery contracts remain open. Earlier selection does not hold stock; the reservation and dispatch gates below still apply.

Preserve the original purchase and the replacement/case relationship rather than overwriting the historical item with the new variant. Exact records and transitions require design. Exchanges must not duplicate a refund, replacement allocation, or shipment under replay/concurrent requests. Declining a replacement does not silently create an approved refund; any alternative return/refund follows its own eligibility and approval rules.

## Exchange valuation

An identical-variant exchange has no item-price difference, even if that variant's catalog price has changed. DEC-163 also retains the original recorded item-tax value. Customer-paid replacement delivery and its tax can still create extra payment.

For another variant of the same product, use the original item's net paid amount as the item-value credit against the replacement's accepted current item price. A higher replacement price requires a test top-up; a lower price requires a difference refund; an equal price has no item-price settlement. Preserve the original purchase valuation and the accepted replacement quote. Do not silently charge a revised quote or apply the original credit to a second exchange/full return refund as well.

This credit is valuation within the exchange, not a spendable store-credit balance. Difference refunds follow the original-payment-method and distinct-administrator approval rules. Replacement delivery responsibility is defined above and does not change the item-price comparison. DEC-159/160/162 preserve unit allocations and rounding. DEC-163 adds original recorded item tax to the exchange credit; an identical replacement retains original net item/tax values and another variant uses accepted current price plus newly calculated illustrative 8% tax. Do not apply a new code or repeat the original discount. Include customer-paid replacement delivery and its separately rounded tax when computing reviewed extra payment or difference refund. Original outbound delivery/tax and return postage remain outside this item credit. Follow the [canonical settlement examples](../02-business/money-allocation-and-cancellation-policies.md#exchange-quote-and-settlement). Multiple payment-source execution and later repeat-exchange valuation/lineage still require specification.

DEC-177 specifies repeat exchanges, unit funding records and per-payment refund splits in the [money policy](../02-business/money-allocation-and-cancellation-policies.md#unit-funding-and-refund-sources). A replacement unit may be exchanged or returned again under the same rules, measured from its own delivery.

## WF-EXC-002: confirm, reserve, settle, and dispatch

1. Verify authorized case access, passed inspection, and eligibility under the final exchange rules.
2. Present the selected same-product variant and replacement quote with the item-value credit, any item-price difference, and separately determined test-tax/delivery components. Obtain customer acceptance. If the quote changes before commitment, require review again.
3. Reserve the accepted replacement stock under authoritative inventory controls. Do not collect extra payment while stock admission is unknown or unsuccessful. At a definitive shortage, offer the customer's same-product alternative/refund choice above. Selection or return authorization before inspection does not hold stock.
4. If extra payment is due, collect and verify its test-payment outcome. A timeout or a browser success screen is not verified payment; reconcile uncertainty without another independent charge.
5. If a difference refund is due, operations staff or an administrator prepares the proposal and a different administrator approves it under the existing rules. Approval must match the current proposal; a material change requires fresh approval.
6. Permit dispatch only when inspection has passed, replacement stock is committed, any required extra payment is verified, and any required difference refund is approved. Recheck the authoritative case, allocation, and settlement outcomes rather than trusting a stale page.
7. If the refund is approved but incomplete, track it as outstanding while allowing otherwise eligible dispatch. Provider failure or uncertainty must enter reconciliation/review; dispatch does not mark the refund complete or remove the customer's pending refund.

For replacement stock awaiting extra payment, DEC-065 sets a fixed deadline of hold creation plus fifteen minutes. Refresh does not extend it. At expiry, release unpaid replacement stock and keep the exchange case open, including its inspection and financial history. Enforce the deadline even if cleanup is delayed. Verified payment coordinated with the valid hold converts stock to committed allocation; a stale expiry operation must not release committed stock.

When no extra payment is due and required difference-refund approval is outstanding, DEC-069 sets a fixed stock limit of replacement reservation plus twenty-four hours. Refresh does not extend it. Expiry releases stock and preserves the case without approving or completing a refund. Coordinate timely approval and stock commitment with expiry; stale cleanup cannot undo a valid commitment. Approval recorded after release cannot by itself revive the old allocation or authorize dispatch without valid replacement stock. Exact re-confirmation/reacquisition transitions remain design work. This limit does not select a general packing/dispatch deadline for every exchange.

An unknown top-up remains subject to reconciliation; the hold deadline is not proof that payment failed. Verified late successful payment follows WF-EXC-003 below. Definitive-decline retry, quote lifetime, and detailed expiry/recovery transitions remain open. Preserve one coherent case outcome across retries, callbacks, and concurrent stock/refund/dispatch work.

## WF-EXC-003: recover late exchange extra payment

1. Verify that the extra payment belongs to the existing exchange and accepted quote, that stock was released, and that the recorded outcome is not merely a duplicate notification of an already handled payment/allocation/refund.
2. Recheck case eligibility, the accepted replacement variant/quantity/quote, original-item accounting, and previous terminal or financial outcomes. Do not revive cancelled work, restore an already consumed item credit, or silently replace a customer's later confirmed choice.
3. If eligible, try to reacquire the exact confirmed replacement at its accepted quote without overselling, substituting variants, or charging again. On success, commit valid replacement stock and retain all normal inspection/settlement/dispatch gates.
4. If recovery cannot be performed, DEC-068 permits automatic compensation of only the eligible captured, not-already-refunded late extra payment through that payment's original test method. Apply duplicate protection and an audit record. Unknown/conflicting outcomes require reconciliation/review rather than a guessed second refund.
5. Preserve the case for resolution and account for the original returned-item value separately. Refunding the late extra payment is not a full original-item refund, store-credit issuance, completion of the exchange, or permission to reopen a terminal case automatically.

This is an explicitly qualified technical-compensation category in addition to the original checkout scenario. Audit the policy reason, payment/case/allocation references, amount, outcome, and reconciliation status without secrets. Prevent racing recovery and compensation from both consuming the same extra payment. Detailed decline, cancellation, expired-approval, and repeat-exchange accounting transitions still require the final state model.

All public demonstration purchases, returns, and shipping operations remain synthetic/test-only under the $0 constraint. These workflows are documented requirements, not implementation or integration evidence.

## Verification catalog

These are planned cases, not executed tests:

- **TV-RET-001:** Standard request eligibility uses recorded delivery and submission timestamps; a customer cannot supply a different delivery date to extend the window.
- **TV-RET-002:** Requests immediately before and exactly at recorded delivery plus thirty times twenty-four hours qualify; requests after it do not qualify under the ordinary window. Timezone changes cannot alter the cutoff, and later inspection cannot make a timely submission late.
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
- **TV-EXC-011:** A stale expiry action cannot release valid committed replacement stock. Unknown or late top-up outcomes follow reconciliation and the qualified recovery policy without duplicate charges, guessed dispatch, or an unqualified refund.
- **TV-EXC-012:** Shortage offers a customer-selected available same-product variant with renewed quote/admission checks or an eligible refund with required approval; no silent substitution, automatic refund, or backorder.
- **TV-RET-012:** Only operations staff or administrators can restock eligible received goods after a separate documented resale check; return/refund acceptance alone does not credit saleable stock.
- **TV-RET-013:** Restocking records condition, saleability, quantity, staff identity, and audit linkage; duplicate/concurrent processing cannot exceed eligible received units or change another workspace's stock.
- **TV-EXC-013:** Verified late top-up recovers only the exact accepted replacement for a still-eligible case, with no second charge and all normal dispatch gates retained.
- **TV-EXC-014:** Failed/ineligible late-top-up recovery compensates only eligible extra-payment funds through their original method, without also refunding the original item value or duplicating an earlier refund.
- **TV-EXC-015:** With no top-up due, stock awaiting required refund approval expires at twenty-four hours despite refresh/delayed cleanup; late approval cannot dispatch against a released allocation.
- **TV-EXC-016:** Concurrent recovery, compensation, approval, and expiry cannot both spend/refund the same funds or release valid committed stock.
- **TV-RET-014:** Only authorized operations/admin identities can authorize requests or record inspection; audited decisions cannot bypass ordinary distinct-administrator refunds, resale checks, or policy boundaries.
- **TV-RET-015:** Whole-purchase, selected-line, and partial-quantity requests preserve unaffected units; stale/replayed/concurrent claims cannot consume already claimed or resolved quantities.
- **TV-RET-016:** Multi-product exchange requests keep each replacement within its original product; claiming units alone does not reserve replacement stock.
- **TV-RET-017:** Delivered-item fault reports use the thirty-day reporting window and preserve on-time submission through later review; arrival damage is not rejected merely for failing change-of-mind condition rules.
- **TV-RET-018:** Missing/undelivered parcels cannot acquire a fabricated delivery date or be silently subjected to the delivered-item return window.
- **TV-EXC-017:** Change-of-mind replacement delivery is presented in the accepted quote for customer payment; confirmed fault/arrival-damage/incorrect-item replacement delivery is store-covered without a live purchase.
- **TV-EXC-018:** Original outbound delivery, return postage, and replacement delivery remain distinct; coverage changes require appropriate quote/review and cannot silently alter item-price credit.
- **TV-RET-019:** Fault reports use the same inclusive thirty-elapsed-day cutoff as standard requests, independently of visitor timezone and later review.
- **TV-RET-020:** Recorded carrier handover within fourteen days of authorization remains timely despite later transit/receipt/inspection; a label alone, replayed instruction notice, or customer-edited date cannot establish timely handover.
- **TV-RET-021:** Partial confirmed-fault refunds retain original delivery; a fully qualifying purchased order refunds it once, without confusing all-selected or mixed-reason cases with whole-order fault eligibility.

- **TV-EXC-019:** Reproduce the DEC-163 original item/tax credit, identical/alternate variant and delivery examples, reject a new promotion, preserve distinct-administrator difference-refund approval and prevent duplicate original credit. Written scenario only; no application test executed.
- **TV-EXC-020:** An exchange quote older than fifteen minutes is refused and a new quote is reviewed. Refreshing a quote never extends or revives a stock hold (DEC-183).
- **TV-EXC-021:** A customer's exchange quote and case results show credits, prices and the settlement amount but no payment identifier and no per-payment funding line (DEC-197).

- **TV-RET-022:** Required structured reason/items/quantities/description are validated; no photo or file upload is required, and staff inspection findings remain separate from claim submission.
- **TV-RET-023:** Deny discretionary deadline/condition overrides for operations and administrators; preserve inclusive deadlines, timely handover through late transit, separate fault review and distinct refund approval.

- **TV-RET-024:** Failed-resale received units retain quantity/condition/reason and remain unavailable for purchase even after refund/exchange progress. Mixed passed/failed quantities and repeated processing cannot create duplicate or saleable stock; no disposal/repair control is provided.
- **TV-RET-025:** Confirming receipt never changes the return or fault window. The thirty elapsed days still count from the carrier's recorded delivery, and a customer cannot supply a different delivery date (DEC-204).
- **TV-RET-026:** A case timeline shows requested, authorized, handed over, received, inspected and resolved and marks a step done only when its fact is recorded. It shows the inspection result once recorded, shows handover, receipt and inspection as not applicable for a delivery remedy and later steps as not applicable after a rejection, and never changes a deadline or eligibility (DEC-215).
- **TV-RET-027:** An authorization without a chosen way back is a drop-off. The buyer sees the return address and gives a receipt number; the case stays authorized until staff record the handover, and the number cannot change afterwards. An empty number and another customer are refused. A number given in time and confirmed after the 14 days is still a timely handover (DEC-229).
- **TV-RET-028:** A pickup goes to the delivery company that delivered the order, without anyone selecting it, and is refused when none is on record. A courier of another company neither sees nor collects it, and staff cannot record its handover. The courier's collection records the handover once, and the pickup stays listed until the warehouse receipt. Staff can turn an uncollected pickup into a drop-off without changing the deadline (DEC-229).
- **TV-RET-029:** Only an administrator adds, changes or removes a warehouse; operations can read the list. A second warehouse with the same name and removing the last one are refused. Authorizing a drop-off without a warehouse, or with an unknown one, is refused and the case stays requested. The buyer sees the chosen name and address, and changing or removing that warehouse later leaves the case unchanged. Staff can choose another warehouse until the buyer gives a receipt number, and not afterwards (DEC-230).
- **TV-RET-030:** For a fault report whose item is in stock, authorizing a refund is refused; when it is out of stock, authorizing a replacement is refused. A passed inspection creates one replacement parcel, or a refund entitlement if the stock has run out. The buyer sees the replacement being packed, with the carrier, out for delivery and delivered. A case with a replacement has nothing to refund. A replacement is refused while a refund is prepared, allowed after that refund is declined and stock is back, and repeating the request creates no second parcel (DEC-231).

## Next decisions

Apply the controlled factual-correction procedure of DEC-171 and define handover evidence validation and dispute handling, quantity-level claim/valuation transitions, instructions/receipt and late/no-handover outcomes, fault confirmation evidence and dispute handling (without discretionary deadline/condition overrides), missing-delivery handling, mixed-case/payment lineage and concrete allocation contracts, detailed resale criteria and controlled corrections (DEC-169 fixes the non-saleable hold), quote lifetime, and recovery transitions. Inclusive thirty-elapsed-day request/report deadlines, fourteen-day authorized-return handover, and fault refund item/delivery components are confirmed. Keep unresolved details visible while preserving the full post-purchase scope.

## Added case timeline (DEC-215)

This requirement was added at the owner's request so that a customer can follow a return, exchange or delivery remedy from request to resolution. The capability is Confirmed. The step names are Proposed.

| ID | Requirement |
| --- | --- |
| FR-RET-019 | Show the customer a timeline on every return, exchange and delivery-remedy case: requested, authorized, handed over, received, inspected and resolved, each done only when its fact is recorded, with the inspection result once recorded. Steps that do not apply, or that follow a rejection, show as not applicable. The timeline never changes a deadline or eligibility. |

## Added way back (DEC-229)

This requirement was added at the owner's request. The capability is Confirmed. The wording of the choices is Proposed.

| ID | Requirement |
| --- | --- |
| FR-RET-020 | Let staff choose at authorization how the items come back: the buyer drops them off, or, in the demonstration, a courier picks them up. For a drop-off, show the buyer the return address and deadline and take their receipt number, which staff confirm before the handover is recorded. A pickup goes only to the delivery company that delivered the order, and its courier's collection is the handover. Staff can turn an uncollected pickup into a drop-off. The choice changes no deadline, postage responsibility or refund amount. |

## Added return warehouses (DEC-230)

This requirement was added at the owner's request. The capability is Confirmed. The limits and wording are Proposed.

| ID | Requirement |
| --- | --- |
| FR-RET-021 | Let an administrator add, change and remove the warehouses that returns go to, each with a unique name and an address, and always keep at least one. Require staff to choose one when they authorize a buyer drop-off or turn a pickup into one, and show the buyer its name and address. Keep a copy on the case so later changes to the list do not affect it, and let staff choose another until the buyer gives a receipt number. These warehouses carry no stock (DEC-042). |

## Added remedy for a confirmed fault (DEC-231)

This requirement was added at the owner's request. The capability is Confirmed. The wording and the handling of several units in one case are Proposed.

| ID | Requirement |
| --- | --- |
| FR-RET-022 | For a fault report, authorize a store-paid replacement while the reported units are in stock and a refund only when they are not. Check the stock again when the inspection passes, then create the replacement parcel or, if the stock has run out, the refund entitlement. Let staff send a replacement later when stock is back and no refund is prepared. Never both replace and refund a case. Show the buyer what to expect and each delivery step of the replacement. |
