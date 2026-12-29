# Provider-neutral integration ports

Version 1.0 | December 2026 | Status: first version.

This document defines adapter responsibilities for payment, shipping and email. The existing owner operations and JSON contracts remain unchanged. Port actions below are logical adapter capabilities, not new public operations, schemas or permissions. Providers, credentials and concrete protocols belong to implementation branches.

Use the [contract conventions](contract-conventions.md), [API catalog](api-catalog.md), [event catalog](event-catalog.md), [error catalog](error-catalog.md) and [service specifications](../06-architecture/services/README.md). An adapter normalizes evidence; only the owning service may decide its business consequence. Open contract or policy inputs remain in the [owner-decision queue](../13-delivery/owner-decisions-needed.md).

## Shared boundary

The owner records intent before an external effect, binds its stable operation identity to a source reference, and records actual acknowledgments. A retry or callback uses that binding. Unknown outcome never authorizes a new charge, refund, shipment or send. A provider-specific reference is not a customer authorization credential.

Authenticate callbacks against the original received representation before normalization. The adapter does that check and then hands the normalized result to the owner under its own authenticated workload identity, declared as adapterAuth on OP-PAY-004, OP-FUL-008 and OP-NTF-008 (DEC-187). Bind the normalized result to the same source, operation and expected owner. A caller cannot claim signature verification through a header or field. A rejected handoff returns the shared invalid-callback error (DEC-188), and payments keeps its payment-specific error for amount and currency checks.

Do not forward provider payloads wholesale. Project only the existing contract fields, validate types and allowed outcomes, keep confidential recipient/proof material out of commerce events and redacted diagnostics, and reject evidence for an unrelated reference. Keep original evidence only under the eventual privacy and access rules; this document creates no raw-payload retention period.

## Payment port

Authority: [Payments](../06-architecture/services/payments.md). Test mode only. Zero-total orders never request a payment or fabricate a provider record. Ordinary refunds retain their different-administrator approval and per-funding-payment limits.

| Logical capability | Existing owner operation | Input and normalized result |
| --- | --- | --- |
| Initiate or locate a test payment | OP-PAY-001, OP-PAY-005 | Recorded payment identity, accepted amount/currency and purpose. Return the same source reference and actual pending, declined or successful evidence; a transport timeout remains unknown. |
| Query an unresolved effect | OP-PAY-003, OP-PAY-011 | Existing payment/refund reference and operation identity. Return evidenced state; inability to query is not evidence that no effect occurred. |
| Submit the approved original-method refund | OP-PAY-010 | Approved unchanged proposal, funding payment, eligible amount and original reference. Preserve the same logical refund on retry. No live charge or cross-payment refund is permitted. |
| Receive normalized payment/refund evidence | OP-PAY-004 | Exactly the callback contract's event_id, type, reference, amount_cents, currency and occurred_at. Types are payment_succeeded, payment_declined, refund_succeeded or refund_failed. |

Payments checks the recorded reference, expected amount/currency, proposal approval and remaining capacity before publishing its existing EVT-PAY facts. A provider timestamp alone does not revive expired stock or promotion capacity. Late evidence resumes the existing checkout/exchange recovery policy. It never invents another compensation reason.

If the source cannot find an effect by an existing reference or cannot safely correlate an initiation timeout, leave the operation unresolved and block a fresh financial effect. Record the unsupported capability for branch verification. A simulator may exercise the owner protocol with labelled synthetic evidence, but it cannot establish external test-payment support or replace an unresolved provider effect.

### Choosing the payment provider

Each payment provider has its own adapter behind this port. An administrator chooses the one that takes new payments through OP-PAY-021 (DEC-232). Every payment records its provider, and later queries, refunds and incoming evidence always use that adapter, whatever is chosen now. Adding a provider needs no new operation or contract.

## Shipping port

Authority: [Fulfillment](../06-architecture/services/fulfillment.md). All quotes, shipments and tracking stay test or simulated. No live postage purchase or real delivery follows from a port action.

| Logical capability | Existing owner operation | Input and normalized result |
| --- | --- | --- |
| Obtain and recheck delivery choices | OP-FUL-001, OP-FUL-002 | Existing synthetic destination and exact variant quantities. Return the selected service, rate and test/simulated source without silently changing them. Each choice is valid for ten minutes or until its source expires, whichever is earlier (DEC-184). |
| Prepare or locate the same test shipment | OP-FUL-006 | Current eligible parcel and accepted terms. Preserve its operation/source reference if the response is lost. Preparation is not carrier handover. |
| Record actual authorized handover | OP-FUL-007 | Staff-authorized handover evidence for the correct current parcel. A quote, label or provider acknowledgment cannot substitute for this fact. |
| Receive normalized tracking | OP-FUL-008 | Exactly event_id, tracking_label, status, occurred_at and source. Status is in_transit, out_for_delivery, delivered or exception; source is test or simulated. |

Resolve a tracking label to the expected scoped parcel before applying evidence. Preserve duplicate, stale and correction handling. Only Fulfillment publishes EVT-FUL facts; an adapter cannot restock units, approve a refund or decide a non-receipt investigation. A delivery scan does not dismiss a customer's report.

When test quotes are unavailable, offer the existing labelled simulator fallback for renewed review. Never switch the source or rate of an accepted purchase silently. If a source cannot reconcile a lost shipment response, leave it pending rather than create a second shipment. Voiding/interception capabilities are not selected by this document.

### Delivery companies in the demonstration

Each delivery company has its own adapter behind this port. It may be a shipping platform that covers several carriers, or one carrier connected directly. Staff choose among the companies that are set up at each handover, and an administrator sets the default. Adding a company needs no new operation or contract.

| Adapter behavior | Rule |
| --- | --- |
| The company creates its own test label at handover | Its tracking label replaces the prepared one. If it refuses the parcel, no handover is recorded and staff can try again or choose another company. The label alone is still not the handover. |
| The test environment answers every parcel with the same tracking label | Keep the label as test evidence, never identify a parcel by it alone, and show no public tracking link. |
| The company sends no tracking updates on a free plan | Refuse anything that claims to be an update from it. The courier's record delivers the parcel (DEC-227). |
| The company has no visible difference between test and live credentials | Fix the adapter to the company's test address, so live credentials cannot work. |
| The company's test environment ignores the recipient | Send sample contact details with only the real city, state and ZIP code. |

## Messages kept as evidence

The payment and shipping adapters keep each message they exchange (DEC-233, FR-CHK-041). Recording sits under the adapters, so an adapter cannot forget it, and it is separate from the work that made the call.

| Rule | Reason |
| --- | --- |
| Keep only fields on a fixed list; judge a field with a general name, such as value, by the field that contains it | A new or renamed field is left out until someone reviews it. |
| Keep the address without its query, and no headers except the company's request number | Queries and headers can carry credentials or personal data. |
| Keep a refused incoming message without its content | Anyone could have written it. |
| Never fail the payment or handover when keeping a message fails | The message is evidence, not part of the work. |

Read operations: OP-PAY-022 and OP-FUL-026 for an administrator, OP-PAY-023 and OP-FUL-027 for the order's buyer. The email port keeps no such messages.

## Email port

Authority: [Notifications](../06-architecture/services/notifications.md), with Access owning proof issuance/validation. Normal delivery and the private synthetic inbox are separate paths. Commerce mute cannot suppress a requested proof, recovery or invitation message.

| Logical capability | Existing owner operation | Input and normalized result |
| --- | --- | --- |
| Hand off an eligible commerce message | Recorded intent and OP-NTF-007 | Existing delivery identity, fixed authorized recipient and catalogue-selected content. Recheck preference before handoff and retry. Record acceptance as handoff, not inbox delivery or reading. |
| Carry confidential Access content | OP-NTF-006 | Purpose-bound recipient and proof/recovery/invitation content through the restricted path. Do not log or publish the content; do not send an expired secret merely to satisfy a latency target. |
| Query or reconcile a delivery attempt | OP-NTF-007 | The existing attempt/source reference. Keep an uncertain send uncertain if the channel cannot resolve it. A retry cannot replay commerce or revive a suppressed message. |
| Receive normalized channel evidence | OP-NTF-008 | Exactly delivery_id, provider_event_id, status and occurred_at. Status is delivered, bounced or deferred. Provider handoff alone does not produce a delivered result. |

Route synthetic personas only to their own visit's sample inbox, preserving the same preference and isolation policy. A synthetic inbox record is not external email evidence. Normal codes never appear there. Verify real test email separately under VERIFY-010.

## Failure and recovery matrix

| Observed situation | Adapter/owner behavior |
| --- | --- |
| Rejected before any external handoff with reliable evidence | Record a known rejection under the applicable existing contract; retain the same operation history. |
| Timeout or lost acknowledgment after possible handoff | Record unknown/unresolved and reconcile the existing reference. Do not call it a definitive decline or retry as a new effect. |
| Authenticated duplicate or older evidence | Return the recorded acknowledgment or retain history; never duplicate the effect or regress current business state. |
| Invalid authentication, association, amount or payload | Reject using the existing relevant error boundary. Do not publish a business event or expose unrelated private records. |
| Temporary dependency unavailability | Show truthful pending/unavailable state; preserve intent and original deadlines. Switching to a simulator cannot settle an unknown external effect. |
| Capability unavailable on a branch's free plan | Keep the affected integration Unverified and list its limitation. Do not enable billing, claim equivalent behavior or choose a provider here. |

## Planned verification and remaining detail

Use the [test strategy](../10-testing/test-strategy.md) for adapter doubles and later branch integration evidence. Exercise valid/invalid authentication, altered association, repeated initiation/callbacks, delayed success, lost response, source switch, retired visit and confidential-content exposure. Inspect authoritative owner effects, not only adapter return values.

Exact callback algorithms, raw-to-normalized handoff protection, query/retry capabilities and concrete timeout configuration need branch design and evidence. Input changes, rate limits and unsupported outcome mappings require contract review; do not append fields or enums through this narrative. No service, callback handler or integration test is implemented here.
