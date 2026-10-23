# Messaging, reliability and recovery

Version 0.1 | October 2026 | Status: shared logical interaction/recovery design draft; concrete contracts, transports and execution evidence pending.

## Shared protocol model

Use owner-controlled requests when a workflow needs an authoritative decision before progressing, and published facts for recorded outcomes that other owners may process later. A request expresses intent; an acknowledged transport delivery is not business completion. The same logical protocol can use different branch-selected transports. This document selects no broker, universal workflow engine or internal code pattern.

| Interaction family | Decision needed before progressing | Recorded facts / later work |
| --- | --- | --- |
| Identity/proof and demo validity | Current identity/action/resource/visit authority; scoped proof result. | Security audit and confidential delivery progress; secrets are not general commerce events. |
| Catalog/search/basket | Current catalog facts and conditional basket merge/edit outcome. | Projection refresh and review display; neither reserves stock. |
| Purchase admission | Exact Inventory allocation and local promotion admission. | Accepted terms, hold expiry, verified settlement and fulfillment readiness. |
| Cancellation/packing | Quantity claim and Fulfillment change-guard decision. | Committed cancellation, remaining packing terms, allocation cleanup and ordinary refund eligibility. |
| Return/exchange | Eligible-unit claim, inspection/quote acceptance and conditional replacement admission. | Case progress, saleability adjustment, extra-payment/refund outcomes and replacement eligibility. |
| Delivery remedy | Authorized recorded finding and non-overlapping remedy admission. | Store-funded replacement/refund progress, late-arrival review. |
| Ordinary refund | Current proposal revision, different approver and remaining refundable capacity. | Actual submission/result/reconciliation; approval is not completed refund. |
| Notifications | Authorized recipient/current applicable preference at delivery decision. | Actual channel attempt/result, synthetic inbox record and factual links. |

## Durable execution protocol

1. **Bind the action.** Validate authenticated caller/service, initiating identity, tenant/visit, resource, purpose, accepted terms/version and current authority. Assign or resolve a stable operation identity. Different terms cannot reuse an identity to obtain a new effect.
2. **Commit the local decision.** In the owner's local transaction, conditionally apply its invariant, record the operation outcome and record required outgoing work. For publication this is the transactional outbox responsibility: business change and publication intent succeed together. No cross-owner private storage is included.
3. **Deliver and consume safely.** Publication may repeat. The consumer validates provenance/scope/compatibility, conditionally records deduplication and its own effect/outgoing intent together. This is the inbox responsibility; an external payment/email call requires the extra step below. Duplicate receipt returns/reuses the recorded outcome.
4. **Protect external effects.** Record an execution intent before calling a provider. Use its verified duplicate-protection capabilities where available; if response is lost, reconcile the existing operation/reference rather than invent a fresh effect. Unsupported or unverifiable provider behavior remains a deployment/integration blocker, not an assumed guarantee.
5. **Reconcile incomplete work.** Query the authoritative owner's operation outcome and reconcile published/effect evidence. Resume the next recorded step, not the whole customer workflow. Close progress only when each required outcome/cleanup is known.

```mermaid
sequenceDiagram
    participant C as Coordinator
    participant O as Business owner
    participant D as Owner delivery worker
    participant R as Receiving owner
    C->>O: Same authorized operation and expected revision
    O->>O: Commit decision, duplicate outcome and outgoing intent locally
    O-->>C: Recorded outcome or recoverable uncertainty
    D->>R: Deliver recorded fact or requested next action
    R->>R: Validate and commit own effect plus receipt locally
    R-->>D: Recorded handling outcome
    Note over D,R: Delivery may repeat and receipts may be lost
    C->>O: Reconcile same operation after uncertainty
    O-->>C: Actual authoritative result
```

The protocol targets a single business effect through durable identity/conditional processing, not exactly-once network delivery. A worker, callback, scheduler and user retry must all resolve the same logical operation. No worker may bypass the owner's business handler by updating another service's tables.

## Ordering, deadlines and resolution guards

Record causal association and the relevant source/aggregate revision so a consumer can distinguish duplicate, newer, stale or missing-predecessor facts. Do not assume global message ordering or synchronized delivery. An earlier delivery/tracking fact cannot overwrite newer evidence simply because it arrived later; unresolved corrections require owner review under the relevant policy.

Fixed reservation/visit deadlines are evaluated by the owner against current lifecycle state. Delayed cleanup does not extend validity, and stale expiry cannot release committed stock/consumed promotion use. A coordinator's timeout records uncertainty rather than fabricating decline, compensation eligibility or approval.

Only one current coordinator resolution/generation may advance a purchase or remedy. Competing recovery work conditionally acquires the next recorded step; obsolete generations cannot both fulfill and compensate. A persistent cancellation/packing guard is reconciled from committed/aborted owner decisions, not cleared merely by elapsed time. See [cancellation](fulfillment-and-cancellation-collaboration.md).

## Retry, failed work and replay

Retry transient delivery/availability failures with bounded concurrency, configurable backoff and no tight loop; exact numerical limits are later configuration/security inputs. Invalid authorization, incompatible contracts, invalid state and changed terms are not blindly retried. Record the reason and route to the appropriate review/reconciliation path.

After an operational retry budget is exhausted, retain a failed-work record referencing the same operation and evidence. Exhaustion is not business cancellation and cannot discard unresolved money, stock or cleanup. Recovery control access is a separate operational permission; the staff dashboard receives no generic replay, refund or data-edit override. A permitted replay revalidates state/scope and preserves original operation identity and prior approval evidence. Expired/retired demo visits cannot become accessible again through replay.

| Failure | Recovery action | Prohibited shortcut |
| --- | --- | --- |
| Process stops after local commit | Resume outgoing intent/recorded next action. | Recreate the customer operation and charge again. |
| Receipt or provider response lost | Resolve authoritative prior result; reconcile external evidence. | Treat absence of response as absence of effect. |
| Partial cross-owner completion | Keep next step/cleanup pending and recover the same resolution. | Declare complete, release every allocation blindly or invent compensation reasons. |
| Duplicate or reordered fact | Validate revision/association and reuse or defer the recorded handling. | Apply quantity/money twice or overwrite a newer terminal decision. |
| Dependency suspended at free limit | Block unsafe new work, show truthful status and retain recovery intent. | Enable billing, silently weaken isolation or report financial failure from unavailability. |
| Contract incompatible / poison input | Quarantine with redacted evidence and alert for controlled correction. | Drop the financial obligation or force the payload into the current schema. |

## Contract and evidence requirements

The shared contract specification must supply concrete identifiers/correlation, semantic versions, operation/record revisions, scope/authentication, outcome/error meanings, timestamps/deadlines, financial/quantity units and compatibility rules. JSON and UBL semantic alignment remain selected; this architecture describes meaning and responsibility rather than supplying payload schemas.

Audit records associate initiator/system actor, policy/approval basis, resource/operation, revision, outcome and recovery linkage without secrets. Logs/traces are diagnostic views, not the financial ledger. Verification must inject duplicate, lost, reordered, stale-generation and restart conditions at every cross-owner handoff. See [operations and quality](operations-observability-and-quality.md) and the [architecture completion review](architecture-review-and-completion.md).
