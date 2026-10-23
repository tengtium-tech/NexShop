# Checkout and payment collaboration

Version 0.1 | October 2026 | Status: shared collaboration/recovery design draft derived from accepted business rules and service ownership; detailed contracts and implementation verification remain unfinished.

## Scope and authority

This document describes how the adopted service owners collaborate for [BW-006: confirm a purchase and resolve payment](../workflows/journeys/bw-006.md). It covers ordinary positive-total and zero-total admission, definitive decline, unknown payment, unused-hold expiry and eligible late-payment recovery. Companion cancellation, exchange and delivery-remedy sequences are maintained in the architecture package rather than duplicated here.

Sources are the [adopted boundary baseline](bounded-contexts-and-service-boundaries.md), [checkout/payment requirements](../domains/checkout-and-payments.md), [inventory requirements](../domains/catalog-and-inventory.md), [business rules BR-016 through BR-025](../business/business-rules.md) and [LC-004/005/006](../workflows/business-lifecycles.md#lc-004). DEC-153 through DEC-155 fix the participants and ownership; existing business decisions fix the outcomes. The interaction order and recovery checkpoints below are a reviewable engineering design, not new product decisions or API/event schemas.

Arrows in the sequence diagrams show logical interactions and required evidence, not selected network transports, endpoint names, queue topology, source-code dependencies or guaranteed timing. JSON exchange remains selected; exact payloads, UBL mappings, authentication and compatibility belong to later contracts. Internal component patterns remain branch-owned under DEC-152.

## Participants and evidence

| Participant | Authority and contribution |
| --- | --- |
| Customer interface | Presents reviewed terms and progress; submits a final confirmation. A refresh, success page or client total cannot establish payment or admission. |
| Access / Demonstration | Supply valid identity, verified-email/guest scope and, where applicable, visit/persona scope. Every business owner enforces its own resource/action boundaries. Trusted payment reconciliation continues without requiring the shopper to keep a browser session open. |
| Basket, SVC-005 | Supplies the reviewed shopping intent and merge outcome. Unresolved merge blocks account checkout. Rejection preserves intent without overwriting newer basket edits. Exact post-success basket clearing remains separate contract work. |
| Catalog and discovery, SVC-003 | Supplies current variant identity/prices and relevant facts. Search/availability projections are not admission authorities. |
| Ordering and promotions, SVC-006 | Coordinates checkout, owns accepted purchase terms and order outcome, and protects local promotion admission/usage. Tracks incomplete work rather than writing other owners' records. |
| Inventory, SVC-004 | Admits every exact variant/quantity without overselling; owns hold creation/deadline, conditional commit, release and authoritative allocation result. |
| Payments, SVC-007 | Owns test-payment initiation/evidence, amount/currency/order association, financial duplicate protection and qualifying compensation execution/reconciliation. |
| Fulfillment, SVC-008 | Supplies validated test/labeled simulated delivery facts for review. Receives an eligible purchase only after all required commitments are confirmed; physical packing/handover belongs to BW-007. |
| Notifications, SVC-010 | Receives recorded acceptance/verified financial milestones and applies recipient/preference rules. Delivery attempts cannot complete or undo the purchase. |
| External payment test environment | Supplies outcomes that Payments must verify and associate with the existing purchase. No live charge or stored raw card data is introduced. |

## Admission and settlement checkpoints

1. **Review and authorize.** Resolve basket/merge issues, guest or verified-account scope, visit isolation, current prices, selected variants/quantities, delivery eligibility/source, promotion rules and accepted total. If the purchase differs from what the shopper reviewed, return it for confirmation; do not silently change the charge or remove a discount. Money allocation/rounding follows DEC-159/160/162; quote validity and exact contracts remain open. DEC-164 preserves admitted promotion terms for valid holds and eligible late recovery within current capacity.
2. **Identify one confirmation.** Ordering records a recoverable operation associated with the same shopper/visit and reviewed purchase. Repeated delivery resumes that operation and its prior outcome; reusing its identity with different terms cannot create another order. Exact operation identifiers, lifetime and retry contracts remain to be specified.
3. **Admit resources before payment.** Proposed sequence: Inventory admits the exact lines first; Ordering then reserves any limited promotion use with the same deadline. Establish the original deadline once from first reservation creation: creation plus fifteen minutes. The later promotion step, retries and refresh must not reset it. Inventory's returned creation/deadline evidence and Ordering's recorded deadline must agree; clock/version/error representation is later contract work. If a required hold has expired, do not start a new payment from that expired admission.
4. **Record successful admission.** Only confirmed stock and applicable promotion admission allow the purchase to await payment. Retain accepted price/discount/tax/delivery/currency/address terms. Co-located order/promotion records do not create a distributed transaction with Inventory. Unknown admission stays unresolved with no payment initiation; definitive rejection requires safe cleanup of provisional resources.
5. **Resolve the amount through its owner.** For a positive total, Payments resolves or initiates the existing associated test-payment operation for the accepted amount/currency. If initiation times out, reconcile that same operation; do not assume it never reached the provider. A server-derived zero total skips Payments/provider charging entirely.
6. **Commit and establish readiness.** Inventory conditionally commits a valid allocation; Ordering consumes applicable promotion use once and records readiness only after both authoritative results are known, plus verified payment or accepted zero total. Reconciliation handles a partial/unknown commit; there is no cross-service all-or-nothing transaction. A recorded payment alone is not permission to dispatch.
7. **Publish actual facts.** Once ready, Ordering makes the eligible-purchase handoff available to Fulfillment and the recorded milestone available to Notifications. Payments supplies its verified financial milestones separately. Lost/duplicate delivery must be recoverable without replaying the commercial effect. Exact reliable-publication and consumer protocols remain foundation/contract work.

Committed allocation means stock earmarked for this purchase, not a selected physical stock-consumption timestamp. That later fulfillment/inventory detail remains open. Promotion consumption is distinct from a temporary hold: a successfully consumed paid use stays consumed after cancellation, refund or compensation.

## SEQ-CHK-001: admitted purchase and verified settlement

This is the successful path. Any rejected, expired, partial or uncertain result exits to reconciliation/recovery before the readiness handoff; diagram position alone is not evidence that an operation succeeded.

```mermaid
sequenceDiagram
    autonumber
    actor Shopper
    participant O as Ordering / promotions
    participant I as Inventory
    participant P as Payments
    participant T as Payment test environment
    participant F as Fulfillment
    participant N as Notifications
    Shopper->>O: Confirm the reviewed purchase
    O->>O: Check authority, current terms and prior operation
    O->>I: Admit every exact variant and quantity
    I-->>O: Confirm allocation and original fixed deadline
    O->>O: Admit applicable promotion using that deadline
    Note over O,I: Proceed only with confirmed valid admission
    alt Authoritative total is zero
        O->>I: Commit admitted stock for zero-total purchase
        I-->>O: Confirm actual stock commitment
        O->>O: Consume applicable use once and record no payment required
    else Accepted total is positive
        O->>P: Resolve or initiate the associated test payment
        P->>T: Perform the same logical payment operation
        T-->>P: Successful test outcome
        P->>P: Verify purchase, amount, currency and prior effects
        P-->>O: Verified payment evidence
        O->>I: Commit valid allocation or resolve actual state
        I-->>O: Confirm actual stock commitment
        O->>O: Consume applicable use once
    end
    O->>O: Record readiness only when every required result is confirmed
    O-->>F: Make eligible purchase available for fulfillment
    O-->>N: Make recorded acceptance milestone available
    O-->>Shopper: Show the authoritative purchase outcome
```

Stock and promotion finalization must each be conditional on the current operation/allocation state. A stale expiry/release cannot undo a valid commitment; a delayed success cannot silently revive released resources. If stock commits but promotion finalization is unresolved, keep fulfillment blocked and reconcile the same purchase rather than declare it ready or immediately invent a refund reason.

## SEQ-CHK-002: decline, uncertainty and unused-hold expiry

Definitive decline closes payment admission for that order. A new attempt requires a fresh review, new final confirmation and a new order; this is distinct from retrying delivery of an existing operation. Expiry releases unused resources but does not classify the payment as declined.

```mermaid
sequenceDiagram
    autonumber
    actor Shopper
    participant O as Ordering / promotions
    participant I as Inventory
    participant P as Payments
    alt Verified definitive decline
        P-->>O: Verified decline for the existing payment
        O->>O: Close payment admission for this order
        O->>I: Release only this attempt's unused allocation
        I-->>O: Actual release result or unresolved cleanup
        O->>O: Release only unconsumed promotion hold
        O-->>Shopper: Show decline and preserve basket for fresh checkout
    else Missing response, timeout or pending outcome
        P-->>O: Payment outcome unresolved
        O->>P: Reconcile the same associated operation
        Note over O,P: Do not create another charge from uncertainty
        O-->>Shopper: Show pending resolution and recoverable progress
    end
    opt Original deadline reached for unused holds
        I->>I: Expire unused hold conditionally at fixed deadline
        O->>O: Expire unused promotion hold conditionally
        I-->>O: Make actual allocation status available
        Note over O,P: Payment evidence still needs reconciliation
    end
```

Each resource owner enforces expiry even when a cleanup job or notification is delayed. Owners check current state before release; they must not treat committed allocations/consumed uses as unused. Expiry and payment success may race: inspect actual resource results, then either complete valid commitments or enter eligible late recovery. A provider event's timestamp alone cannot prove that a hold is still usable.

If a provisional release acknowledgement is lost, record cleanup as unresolved and reconcile it; do not claim all failed-attempt holds have been cleared. The rejected purchase cannot be charged while cleanup is pending. Provider lookup, callback verification, retry limits and escalation mechanics are not yet specified; lack of a verified outcome remains unresolved rather than guessed failure.

## SEQ-CHK-003: verified late success and qualifying compensation

Use this path only for eligible reservation-expiry recovery. First reconcile the existing payment, stock, promotion and prior resolution. A purchase with a protected cancellation request, intentional cancellation, definitive decline, prior compensation or conflicting-terminal outcome is not revived automatically. Delayed duplicate evidence for an already fulfilled-ready purchase reuses its recorded outcome.

```mermaid
sequenceDiagram
    autonumber
    participant P as Payments
    participant O as Ordering / promotions
    participant I as Inventory
    participant T as Payment test environment
    participant F as Fulfillment
    P-->>O: Verified late success for the existing purchase
    O->>P: Reconcile payment binding and prior financial effects
    P-->>O: Verified evidence or unresolved conflict
    O->>I: Obtain the actual allocation outcome
    I-->>O: Held, committed, released or unresolved
    O->>O: Inspect promotion use and existing resolution
    alt Already ready with valid recorded commitments
        O->>O: Reuse the accepted outcome without new effects
    else Eligible expiry recovery with verified evidence
        O->>O: Guard one recovery or compensation resolution
        O->>I: Reacquire every original variant and quantity if needed
        I-->>O: Authoritative recovery result
        opt Exact stock recovery admitted
            O->>O: Recover original promotion capacity or reuse valid use
        end
        alt All required recovery succeeds
            O->>I: Finalize the protected allocation
            I-->>O: Confirm actual commitment
            O->>O: Consume use once and ready only after both confirmations
            O-->>F: Make the same purchase eligible for fulfillment
        else Exact stock or original promotion recovery definitively fails
            O->>O: Block fulfillment and select qualified compensation reason
            O->>I: Safely release unneeded recovery resources
            I-->>O: Actual cleanup result or unresolved cleanup
            O->>O: Release unconsumed holds and retain any consumed use
            O->>P: Request qualifying refund against the existing captured payment
            P->>P: Verify exception evidence and remaining refundable value
            P->>T: Resolve or submit the same logical test refund
            T-->>P: Refund outcome or unresolved result
            P-->>O: Record actual refund progress without assuming completion
        else Any required outcome is uncertain or conflicting
            O->>O: Keep fulfillment blocked and reconcile existing work
        end
    else Ineligible terminal state or conflicting evidence
        O->>O: Reconcile or require review without reviving purchase
    end
```

Ordering guards a single coherent resolution; Payments independently guards financial effects and Inventory independently guards allocation changes. The durable/versioned transition mechanism remains contract/implementation design. If a prior resolution already selected compensation, retries reconcile that compensation rather than reacquire resources and fulfill concurrently.

Recovery keeps the original order, variants, quantities, accepted prices and original promotion capacity requirement. No second charge, substituted item, reduced quantity, increased price, dropped discount or promotion-limit bypass is allowed. A valid already-recorded use is reused rather than consumed twice. Recovery allocation lifetimes, claim/version handling and partial finalization require explicit contracts; no second customer payment window is invented here.

Automatic compensation is limited to the accepted checkout cases: verified late payment with definitively failed exact stock recovery or original promotion-capacity recovery, with fulfillment cancelled. Payments validates the policy evidence and refunds only eligible captured value not already refunded. A refund submission is not completion; an unknown refund is reconciled against the same operation. Any consumed promotion use stays consumed. Track allocation cleanup to a known result even if financial processing finishes first; do not declare the whole recovery complete while cleanup remains unknown. Other exceptions or ambiguous outcomes require review, not a new automatic-refund category. Ordinary customer/staff refund proposals still require a different administrator's approval.

DEC-159/160 now define the accepted discount/unit allocation and line/delivery tax rounding in the [shared money policy](../business/money-allocation-and-cancellation-policies.md). Under DEC-161, inspect any protected cancellation request before advancing purchase readiness or late recovery: pause conflicting fulfillment, reconcile the same payment and resume ordinary cancellation/refund handling rather than reacquiring goods or inventing technical compensation.

## Recovery and observable outcomes

| Situation | Coordinator action and authoritative evidence | Customer/staff outcome boundary |
| --- | --- | --- |
| Repeated confirmation or callback | Resolve the same purchase/operation and current owner results. Changed terms cannot be rebound to an old confirmation. | Return existing progress/outcome; no duplicate order, charge, allocation or promotion consumption. |
| Definitive stock/promotion admission failure | No payment initiation; release provisional resources through their owners and reconcile unknown cleanup. | Preserve basket, identify the shortage/unavailable code and require review; do not claim cleanup complete without evidence. |
| Positive payment initiation uncertain | Payments reconciles its existing operation/provider evidence before another financial action. | Show unresolved payment; a timeout is not decline and does not justify another charge. |
| Definitive decline | Close that order's payment admission; release unused resources conditionally. | Fresh checkout/new order only after new reviewed confirmation; do not overwrite newer basket edits. |
| Unused deadline expires or commit acknowledgement is lost | Inspect actual allocation/use state. Expire unused holds, protect committed results, reconcile missing acknowledgements. | Expiry is not proof of payment failure. Do not mark fulfillment ready from partial evidence. |
| Verified late success | Inspect prior resolution, recover exact stock and original promotion capacity or reuse valid existing commitments. | Same accepted terms and order; fulfill only when all conditions are confirmed. |
| Definitive qualifying late-recovery failure | Block fulfillment, clean up unneeded resources, validate the narrow exception in Payments and reconcile one refund. | Compensation pending/succeeded/failed remain distinct from purchase fulfillment and cleanup completion. |
| Zero-total admission interrupted | Reconcile the same stock/use/order results without provider activity. | Accept once only after valid commitments; no invented payment or monetary refund. |
| Conflicting terminal evidence or coordinator restart | Reload the recorded decision and owner facts; resume incomplete work or route controlled review. | Never both fulfill and compensate; do not reopen a declined/cancelled purchase or repeat side effects. |

These are outcome meanings, not final UI labels or selected database state names. Exact screen feedback remains in the [screen catalog](../experience/screen-and-navigation-catalog.md); exact order/payment/allocation lifecycle guards remain OPEN-004/014. Authoritative pages retain progress if email fails, and notifications follow [BW-013](../workflows/journeys/bw-013.md).

## Verification plan and remaining contracts

All scenarios below are **planned, not executed**. They refine existing coverage rather than claim new completed workflow tests.

| Existing verification source | Additional collaboration evidence to obtain later |
| --- | --- |
| VC-BW-006-01; TV-CHK-001 through TV-CHK-007 and TV-CHK-029 | Positive admission, competing last-unit/limited-code attempts and rejection cleanup preserve exact terms, no charge before full admission and no leaked provisional capacity. |
| VC-BW-006-01; TV-CHK-033/034 | Server-derived zero total, duplicate confirmation and restart commit stock/use once without provider transaction or fabricated refund. |
| VC-BW-006-03; TV-CHK-005/006 and TV-CHK-013 through TV-CHK-015 | Lost initiation/result, duplicate callbacks and definitive decline reconcile the same operation; fresh checkout requires a new confirmation/order. |
| VC-BW-006-03; TV-CHK-008/030 | Shared original deadline survives staggered work/refresh; delayed expiry cannot release committed resources and delayed commit cannot revive expired holds. |
| VC-BW-006-02; TV-CHK-009 through TV-CHK-012 and TV-CHK-031/032 | Late success recovers exact stock/promotion or compensates eligible captured value once; consumed use remains consumed and no fulfillment occurs during compensation. |
| VC-BW-006-02/03; TV-CHK-005/006/012/015/029/030/034 | Coordinator restart, partial commitment, missing cleanup/refund acknowledgement and conflicting evidence remain recoverable without duplicate money/stock effects. |

Before implementation, complete: operation/attempt correlation and duplicate/conflict rules; accepted-quote/version and money allocation constraints; conditional admission/commit/release and clock/deadline contracts; local versus cross-service transaction/publication boundaries; recovery fencing/lifetime and compensation evidence; verified provider initiation/query/callback/refund capabilities; service authorization and visit scope; retry/escalation/audit/observability details. Cross-check the cited TV requirements with concrete test inputs and expected owner states when executable tests are designed.

This draft advances BND-002/003 and GAP-EXP-008 without closing OPEN-004/014 or the [boundary review checklist](bounded-contexts-and-service-boundaries.md#review-checklist-and-next-documents). Cancellation, exchange and delivery/refund collaboration drafts are now linked by the architecture completion review; their policy/contract review and execution remain separate work. Required specifications/review remain the gate before application coding under DEC-150; the strict $0/no-card hosting proof is still deferred. No application source, API schema, database structure, executed application test or deployment is produced here.
