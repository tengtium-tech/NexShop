# Returns, exchanges and delivery remedies

Version 0.1 | October 2026 | Status: shared collaboration/recovery draft for BW-009/010/011; exceptional policies and concrete contracts remain inputs to later specification/review.

## Shared owners and guards

[Returns](../workflows/journeys/bw-009.md), [exchanges](../workflows/journeys/bw-010.md) and [delivery problems](../workflows/journeys/bw-011.md) retain their accepted business rules. After-sales owns case decisions and remedy coordination; Ordering guards purchase-unit claims; Fulfillment owns shipment evidence and loss/non-receipt findings; Inventory owns stock; Payments owns financial limits, approval and actual settlement. Every case refers to accepted purchase terms and prior/pending remedy lineage.

Customer/account or authorized guest proof and visit scope are checked by the resource owner. Selected lines/partial quantities are supported. A timely request is not an approved claim, an inspection pass is not a stock credit, and a case decision is not a completed refund.

## Return authorization, receipt and separate resale

```mermaid
sequenceDiagram
    actor Customer
    actor Staff
    participant C as After-sales
    participant O as Ordering
    participant F as Fulfillment
    participant I as Inventory
    Customer->>C: Request selected eligible units and reason
    C->>F: Obtain recorded delivery evidence
    C->>O: Conditionally claim eligible purchase quantities
    O-->>C: Claim result and accepted purchase references
    Staff->>C: Record permitted authorization decision
    C->>C: Track timely carrier handover, later receipt and inspection separately
    Staff->>C: Record inspection and applicable resolution evidence
    C-->>O: Finalize or release unit claim from recorded case outcome
    opt Separate resale check authorizes stock credit
        Staff->>C: Record condition, saleability and quantity
        C->>I: Apply eligible adjustment for this same resale decision
        I-->>C: Actual adjustment result or unresolved state
    end
```

Use the inclusive 30 elapsed days from recorded delivery for standard requests and delivered-item fault reports. Authorized return carrier handover is within 14 days of authorization; later transit does not make timely handover late. Preserve handover, receipt and inspection as distinct evidence. Deadline boundaries use authoritative recorded instants, not the visitor's timezone. DEC-165 requires structured reason/items/quantities/description and staff findings without file uploads; DEC-166 permits no discretionary deadline/condition exception. Controlled factual corrections and evidence validation remain OPEN-006/007.

Standard change-of-mind inspection permits reasonable tryout when undamaged with required accessories; confirmed faults use their own evidence/condition rules. Customer bears standard return postage; the store bears confirmed-fault return postage. Refund components and original delivery treatment follow the existing [return/refund policies](../domains/returns-and-exchanges.md), not current catalog prices. Accepted resolution routes to an ordinary refund or exchange; no live return-label purchase is introduced.

After-sales records the separate resale decision; Inventory conditionally credits eligible quantity once against that decision/reference. Repeated receipt/inspection/resale facts cannot each credit stock. DEC-169 keeps failed-resale units recorded/held as non-saleable with quantity/condition/reason and unavailable for purchase; disposal/repair are outside the first release and financial progress remains separate. Detailed resale criteria and evidence validation/correction remain inputs. DEC-165/166 fix structured evidence and no discretionary deadline/condition exceptions. A failed adjustment acknowledgement is reconciled with Inventory rather than reissued as a new receipt.

## Exchange admission, settlement and dispatch

```mermaid
sequenceDiagram
    actor Customer
    participant C as After-sales
    participant O as Ordering
    participant I as Inventory
    participant P as Payments
    participant F as Fulfillment
    C->>O: Confirm current purchase claim and original paid credit
    C-->>Customer: Same-product replacement quote after inspection
    Customer->>C: Accept the reviewed quote
    C->>I: Reserve exact replacement under applicable fixed hold
    I-->>C: Actual allocation and original deadline
    alt Extra payment is required
        C->>P: Resolve the same bound test extra-payment operation
        P-->>C: Verified result or unresolved payment
    else Difference refund needs authorization
        C->>P: Prepare ordinary difference-refund proposal
        P-->>C: Different-administrator approval result or pending state
    end
    C->>I: Conditionally commit valid replacement allocation
    I-->>C: Actual commitment or expiry or unresolved state
    C->>C: Check inspection, quote, stock and every applicable financial gate
    C-->>F: Eligible replacement only after all dispatch gates hold
    C-->>Customer: Actual replacement and separate refund progress
```

These success-path arrows are conditional: no dispatch from an unknown or expired allocation, unverified extra payment or unapproved required refund. Same variant has no item-price difference; another variant of the same product credits original net paid item value against the accepted replacement price. Customer-paid replacement delivery for change of mind and store-covered confirmed-fault delivery remain separate accepted quote components. DEC-163 adds recorded original item tax to the credit, retains identical-variant item/tax values and applies new illustrative tax to another variant, with no new promotion. See the [settlement policy](../business/money-allocation-and-cancellation-policies.md#exchange-quote-and-settlement). Quote validity, repeat lineage and concrete contracts remain OPEN-006/014.

| Settlement path | Hold / gate | Recovery boundary |
| --- | --- | --- |
| Extra payment due | Fixed 15-minute replacement hold from creation, no refresh extension; verified extra payment before dispatch. | Expiry releases unpaid stock but leaves the case open; unknown payment is reconciled before another financial attempt. |
| No extra payment, refund approval required | Fixed 24-hour reservation while waiting for the different administrator's approval. | Expiry releases stock and leaves the case open; approval alone cannot revive released allocation. |
| No extra payment/refund approval needed | Commit admitted replacement through the same owner-conditional protocol. | No invented 24-hour approval wait or external zero-value payment. |
| Verified extra payment arrives after released hold | If the case remains eligible, recover the exact accepted replacement/quote; otherwise narrowly compensate only the late extra payment. | Preserve original returned-item credit separately. No new charge, substitution or automatic refund of original purchase value. |
| Replacement unavailable | Offer another available variant of the same product or an eligible ordinary refund. | No backorder, silent replacement or guaranteed future stock. |
| Required refund approved but not completed | Dispatch may proceed once other gates hold, while Payments tracks that refund separately. | Failed/unknown refund does not invent another replacement, completion or an automatic reversal policy. |

The coordinator uses one current case/quote/resolution generation, obtains current owner results after expiry/restart and guards competing dispatch/compensation. Physical replacement eligibility and already approved refundable capacity are not reused twice. An original-item credit is valuation, not a separately spendable store-credit balance. Shipment/refund lineage prevents repeating the original remedy while still allowing later eligible journeys whose rules are specified.

## Delivery finding and store-funded remedy

```mermaid
sequenceDiagram
    actor Customer
    actor Staff
    participant F as Fulfillment
    participant C as After-sales
    participant O as Ordering
    participant I as Inventory
    participant P as Payments
    Customer->>F: Report non-delivery within applicable window
    F->>F: Record evidence without declaring loss from report alone
    Staff->>F: Record permitted audited investigation finding
    F-->>C: Confirmed finding for remedy coordination
    C->>O: Guard eligible units against prior and pending remedies
    O-->>C: Claim and original terms or unresolved conflict
    alt Customer selects available same-item replacement
        C->>I: Admit exact purchased variants and quantities
        I-->>C: Actual commitment result
        C-->>F: Store-funded replacement eligibility when all guards hold
    else Customer selects eligible refund
        C->>P: Prepare ordinary refund using remaining eligible paid value
        P-->>C: Approval and actual financial progress separately
    end
    Note over F,C: Late original arrival requires staff review before further action
```

With a recorded delivery, the non-receipt report deadline is delivery plus 30 elapsed days; without delivery it is handover plus 60 elapsed days. A timely report starts investigation, not automatic compensation. Operations/admin records the finding with evidence; ordinary refund approval remains a separate different-administrator action.

For an entire lost original parcel, the eligible refund includes remaining paid affected items, original delivery and associated illustrative tax, deducting prior/pending refunds. Same-purchased-item replacement is store-funded, including delivery, with no extra item charge. Inventory shortage leads to the eligible refund route rather than a backorder. DEC-170 now offers store-funded exact-unit replacement when available or ordinary original-net-item/tax refund for confirmed partial missing contents, retaining original delivery/tax and guarding against overlapping remedies. See [missing-unit policy](../domains/shipping-and-fulfillment.md#confirmed-missing-units-in-a-delivered-parcel). Replacement-parcel/mixed-remedy lineage and exact contracts remain OPEN-007; no new refund allocation or independent entitlement is invented for them.

If the original arrives late, record it and stop additional duplicate remedy work where safely possible. Reconcile actual replacement/refund progress and obtain the permitted staff decision; do not automatically charge the customer or undo a completed external effect. Proposals/claims that never committed can be withdrawn only from owner evidence, not a timeout.

## Verification and dependencies

Use the existing BW-009/010/011 VC cases, domain TV requirements and LC-006 through LC-009/011 mappings in the [verification matrix](../traceability/workflow-verification-matrix.md). Required fault-injection scenarios include overlapping partial claims, duplicate receipt/restock, changed quote, expired/partially committed replacement, late extra payment, distinct refund approver, lost dispatch/refund acknowledgement and late original arrival. These are planned checks, not executed tests.

First-exchange monetary policy follows DEC-163. DEC-165/166 fix structured evidence without uploads and no discretionary deadline/condition exceptions. Concrete evidence validation/correction, quote fields, exact exceptional lineage and permitted staff corrections remain GAP-EXP-003/004 and OPEN-006/007/014. [Reliability](messaging-reliability-and-recovery.md), [refund collaboration](refund-and-notification-collaboration.md) and [consistency boundaries](domain-model-and-consistency-boundaries.md) specify the common protocol without inventing those policies.
