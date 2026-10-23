# Refund and notification collaboration

Version 0.1 | October 2026 | Status: shared collaboration/recovery draft for BW-012/013; amount/recipient policy details and provider verification remain pending.

## Ordinary refund authority and execution

[BW-012](../workflows/journeys/bw-012.md), [cancellation/refund requirements](../domains/cancellation-and-refunds.md) and the [permission matrix](../security/role-permission-matrix.md) are authoritative. Ordering or After-sales supplies the recorded eligible reason, affected purchase/case components and prior remedy lineage. Payments owns proposal revision, preparer/approver, remaining financial capacity, execution intent and actual financial outcome.

```mermaid
sequenceDiagram
    actor Preparer
    actor OtherAdmin as Different administrator
    participant E as Eligibility owner
    participant P as Payments
    participant T as Payment test environment
    participant N as Notifications
    Preparer->>E: Establish eligible purchase or case reason and components
    E-->>P: Authoritative terms and current eligibility reference
    Preparer->>P: Prepare ordinary refund proposal
    P->>P: Bind current proposal revision and financial capacity
    OtherAdmin->>P: Approve this exact proposal revision
    P->>P: Recheck role, different identity, eligibility and remaining value
    P->>P: Record authorized execution and outgoing intent
    P->>T: Resolve or submit same bound original-method test refund
    T-->>P: Verified outcome or unresolved evidence
    P->>P: Record actual result and retain unresolved work
    P-->>E: Actual refund progress for authoritative purchase or case
    P-->>N: Recorded completion or failure milestone when known
```

Operations or an administrator can prepare; only a different administrator can authorize an ordinary proposal. Demo role switching cannot erase the original preparer identity. Approval binds the current material terms/revision; a changed amount/reason requires approval of the current proposal. Recheck live action/resource/visit scope and eligible value at execution admission. Policy for revocation after already admitted execution remains an explicit staff/security contract input, not a new cancellation authority.

Payments serializes refundable-capacity claims across approved, executing, unresolved and completed operations. Known completed value and unresolved potential effects prevent another request from spending the same refundable amount. A definitively failed/never-executed claim can release capacity only from verified evidence; a timeout cannot prove release. Unit/component rounding follows DEC-159/160/162/163; pending-adjustment execution lineage remains OPEN-004/005/006/014.

Return funds through the original test payment only, without store credit or a fabricated zero-value provider transaction. Keep requested, authorized, submitted, unresolved, failed and completed meanings distinct. Retry/replay resolves the same logical refund, never a second operation merely because the response was lost. A completed refund does not itself cancel quantities, restock, dispatch or close another owner's case.

## Qualified system compensation

The already accepted exceptions are checkout late success with failed exact stock/original promotion recovery, and eligible late exchange extra payment whose exact replacement cannot be recovered. [Checkout collaboration](checkout-and-payment-collaboration.md) and [exchange collaboration](returns-exchanges-and-delivery-collaboration.md) define their different financial scopes.

Payments independently validates verified captured funds, reason/owner evidence, blocked conflicting fulfillment, prior resolution and remaining unrefunded value. Staff input saying “technical failure” is insufficient. Original exchange-item credit is not part of automatic extra-payment compensation. Ambiguous or new failure categories require review and an explicit policy; ordinary customer cancellations/returns do not inherit this exception. Consumed paid promotion use remains consumed after compensation.

## Customer milestone delivery

```mermaid
sequenceDiagram
    participant O as Authoritative business owner
    participant D as Owner publication worker
    participant N as Notifications
    participant R as Recipient and preference authority
    participant C as Normal email or private sample inbox
    O->>O: Record business outcome and publication intent locally
    D-->>N: Deliver recorded milestone with scope and revision
    N->>N: Validate provenance and deduplicate notification intent
    N->>R: Resolve permitted recipient, ownership and applicable preference
    R-->>N: Authorized current delivery context or unresolved result
    N->>N: Record channel decision without changing commerce outcome
    N->>C: Deliver permitted factual update
    C-->>N: Actual channel outcome or uncertainty
    N->>N: Record delivery progress and reconcile retries
```

Sources are [BW-013](../workflows/journeys/bw-013.md) and [notification requirements](../domains/customer-notifications.md). The recipient authority may be Notifications' preference records plus authorized Access/Ordering/case associations; it is a logical role in this diagram, not an extra service. Normal verification/recovery delivery is a confidential purpose-bound Access request, separate from public commerce facts.

| Milestone family | Authoritative source | Meaning the message may claim |
| --- | --- | --- |
| Purchase acceptance / cancellation | Ordering | The recorded accepted terms or committed cancellation; no inferred refund completion. |
| Verified payment / refund outcome | Payments | Actual verified financial result; approval/request is not completed money movement. |
| Dispatch / delivery | Fulfillment | Recorded handover or delivery evidence; a label is not dispatch. |
| Return / exchange decision | After-sales | Recorded authorization, inspection or resolution decision, distinguishing separate stock/financial/shipment progress. |

Commerce emails start enabled and can be muted; authoritative order/case progress and in-app updates remain available. Requested proof/recovery messages follow their separate purpose and cannot be silenced by a commerce preference. Demo messages go only to the authorized private synthetic inbox; they do not verify normal email delivery. Two customers in one visit retain separate recipient visibility.

Notification content must use known recorded facts/revisions and safe links that recheck normal account/guest access. Delayed events cannot imply that an older status is the current final outcome; retain historical event meaning and obtain current owner progress when needed. Missing recipient/permission facts leave delivery pending or denied, not broadcast to a guessed address.

DEC-167 fixes account-wide customer and per-order verified-guest preferences. DEC-168 requires a pre-send/retry eligibility check, suppression of unsent muted updates and future-only resumption without backlog or catch-up; handed-off messages cannot be recalled. Apply the same policy to the private synthetic-email channel while preserving in-app progress and requested proof/recovery. See [preference scope and sending boundary](../domains/customer-notifications.md#preference-scope-and-sending-boundary). Exact event/template mapping, contact changes, concurrent preference/handoff contracts, retries and retention remain OPEN-015. Email provider response/acceptance is not proof of inbox delivery; an uncertain send may produce duplicate informational email during reconciliation unless provider capabilities prevent it. This cannot duplicate commerce effects.

## Recovery and verification

Verify BW-012/013's existing VC/TV scenarios with concurrent refund proposals, self-approval attempts, changed proposal revisions, lost external acknowledgements, partial prior refunds, consumed-use preservation, recipient changes, muted commerce versus requested recovery and sample-inbox isolation. Channel failure never rolls back the business ledger. Manual replay requires controlled operational authority, same operation identity and fresh scope/state checks under [reliability](messaging-reliability-and-recovery.md). These are planned application checks, not executed results.
