# Customer notifications

Version 0.1 | October 2026 | Status: specification in progress, not implementation evidence.

References: DEC-006, DEC-009, DEC-020, DEC-034, DEC-111 through DEC-113, DEC-117; PQA-013, PQA-014, PQA-022, PQA-036, PQA-114 through PQA-116, PQA-120; OPEN-015 and VERIFY-010. Delivery task: [reliable asynchronous workflows](https://github.com/tengtium-tech/NexShop/issues/11).

## Confirmed direction

I require authoritative order, delivery and return/refund progress on the customer's authorized order/case page. Provide in-app and email notifications for key milestones. These are commerce updates; this decision does not introduce marketing messages or subscriptions.

Commerce email updates start enabled, and customers may mute them. Muting leaves order/case progress and in-app updates available and does not suppress separately requested verification or recovery messages. Detailed guest/account preference scope remains open.

Normal customer email delivery remains subject to actual $0 verification. Optional demonstration personas receive synthetic messages only inside their visit's private sample inbox. The sample inbox does not establish external delivery or replace normal email capability. Concrete provider choices and deployment evidence belong on implementation branches.

## Requirements

| ID | Requirement |
| --- | --- |
| FR-NTF-001 | Show authoritative order/case progress and provide in-app and email updates for key order, delivery, and return/refund milestones. |
| FR-NTF-002 | Route demonstration-persona messages only into that visit's private synthetic inbox, without real email or access to another visit's messages. |
| FR-NTF-003 | Describe actual recorded business outcomes accurately; notification preparation, sending, or delivery cannot create payment, dispatch, inspection, approval, or refund completion. |
| FR-NTF-004 | Protect customer ownership and workspace scope for notification content and linked pages; a message or order reference alone does not replace account sign-in or guest-order proof. |
| FR-NTF-005 | Keep authoritative progress available when notification delivery fails; reconcile notification retries without replaying the associated order, payment, refund, or shipment action. |
| FR-NTF-006 | Keep attempted, successful, failed, and uncertain notification delivery distinct; do not claim an email was delivered or read merely because sending was requested. |
| FR-NTF-007 | Notify the selected key milestone groups: order acceptance, verified payment outcome, dispatch/delivery, confirmed cancellation, return/exchange decisions, and refund completion or failure. |
| FR-NTF-008 | Enable commerce email updates initially and permit authorized customer muting while retaining authoritative pages and in-app updates; requested verification/recovery messages remain separate. |
| FR-NTF-009 | Apply the commerce email preference to normal sending and its demonstration synthetic-email equivalent without hiding in-app progress; notification retry cannot bypass the preference or change business state. Exact queued/in-flight boundaries still need design. |

The two demonstration customer personas retain separate purchase ownership even within one visit (DEC-117 / PQA-120). Customer notification content and links must respect the active persona's ownership rather than treating a shared visit as permission to read the other customer's purchases. Staff views retain their separately authorized role scope; see [access and identity](access-and-identity.md#optional-demonstration-role-boundary-wf-acc-006).

## Selected milestone groups

| Milestone group | Required status fidelity |
| --- | --- |
| Order acceptance | Report the recorded accepted order without implying a provider payment succeeded. |
| Verified payment outcome | Report the verified outcome; a timeout/unknown result is not a decline or success. A zero-total order has no fabricated provider charge. |
| Dispatch and delivery | Dispatch follows recorded carrier handover; delivery follows recorded delivery evidence and does not by itself dismiss a non-receipt claim. |
| Confirmed cancellation | A request awaiting staff review is not a committed cancellation or completed refund. |
| Return/exchange decisions | Describe the recorded case decision without inventing receipt, inspection, stock commitment, or replacement dispatch. |
| Refund completion or failure | Distinguish verified completion/failure from a proposal, administrator approval, or an uncertain provider response. |

These groups are confirmed. Exact event names, case decision mappings, failure/reconciliation classifications, and whether related facts share one message remain design work. Packing, return receipt/inspection progress, and refund approval remain visible through authoritative progress where applicable, but are not additional standalone notification milestones selected by this decision.

## WF-NTF-001: publish a customer milestone update

1. Start from a recorded milestone in the selected groups and its authorized order/case, customer, and workspace context. Exact event contracts still require design.
2. Make the actual current progress available on the authorized order/case page. Determine the correct recipient and channel under the existing ownership and demonstration scope; a caller cannot route another customer's content to an arbitrary supplied address.
3. Prepare a factual in-app update and, when the effective commerce email preference permits it, normal email delivery or the private synthetic inbox equivalent for a demonstration persona. Preserve test/simulated source labels where relevant. Muting the email channel must not remove the in-app update or progress page.
4. Record actual notification outcomes. Retry/reconcile failed or uncertain sending under the eventual bounded delivery rules; do not rerun the payment, refund, or dispatch merely to recreate a message.
5. When following an update link, require the normal account or guest access checks and show current authoritative progress. A delayed message must not overwrite newer order/case state.

Exact event/state mapping, templates, recipient/contact-change rules, delivery timing, duplicate suppression, ordering, retry limits, failure visibility, retention, and detailed preference behavior remain open. In-app presentation and private sample-inbox presentation still require design. These requirements do not select an email provider or claim delivery has been implemented.

## WF-NTF-002: change commerce email preference

1. Require authorized customer access to the preference being changed. An arbitrary email address or order reference alone cannot change another customer's settings. Exact guest-order versus account-wide scope requires design.
2. Present commerce email updates as enabled initially and allow the customer to mute or re-enable that channel. Record the authorized change in its customer/workspace context.
3. Retain authoritative order/case pages and in-app updates. For demonstration personas, the preference governs synthetic commerce-email messages in that visit's private inbox; it cannot expose normal customer messages or affect another visit.
4. Keep requested verification/recovery messages separate so a commerce mute does not prevent the selected proof flows. This does not establish new security-message categories or controls.
5. Consult the effective preference when preparing delivery and retrying commerce messages. Already sent messages cannot be recalled by claiming a mute succeeded. Exact queued/in-flight cutoff, concurrent changes, retention, and whether unmuting sends any backlog remain open under OPEN-015.

## Status accuracy

Keep order acceptance distinct from verified payment, label creation distinct from carrier handover/dispatch, and a refund proposal or approval distinct from verified refund completion. Notification wording follows those existing workflow rules; receiving a message is not proof that the next milestone occurred. A zero-total order must not invent a provider charge in its update.

The selected groups above establish the notification scope; detailed event/state mappings remain under OPEN-015. Preserve the history of what was actually sent without presenting an old notification as the current business state. Muting commerce email changes channel delivery rather than the business outcome or recorded progress.

## Verification catalog

These are planned cases, not executed tests:

- **TV-NTF-001:** Authorized order/case pages expose actual progress, and the selected milestone groups produce intended in-app and permitted email/synthetic updates according to their eventual event contracts.
- **TV-NTF-002:** Demonstration messages remain in the current visit's private inbox without real email, normal-customer content, or cross-visitor disclosure.
- **TV-NTF-003:** Messages cannot misstate payment, dispatch, refund completion, or zero-total provider activity; delayed messages cannot regress authoritative state.
- **TV-NTF-004:** Notification failure or an uncertain send cannot hide recorded progress or cause another charge, refund, reservation, or shipment during retry.
- **TV-NTF-005:** Message links, order references, and changed recipient inputs cannot bypass account/guest ownership checks or expose another workspace's data.
- **TV-NTF-006:** Requested sending is not reported as verified delivery/read status; synthetic inbox operation is not claimed as evidence of normal email-provider delivery.
- **TV-NTF-007:** The selected groups are covered without turning packing, inspection progress, or refund approval into additional standalone notification milestones; unknown payment/refund outcomes cannot be mislabeled as verified success/failure.
- **TV-NTF-008:** Commerce emails begin enabled and can be muted by the authorized customer while in-app progress remains available; requested verification/recovery is unaffected and another customer/workspace cannot change the preference.
- **TV-NTF-009:** Normal and synthetic commerce-email delivery respect the effective preference on preparation/retry without replaying business effects or claiming previously sent messages were recalled; queued/in-flight and unmute-backlog cases await detailed design.

## Related specifications

See [access and identity](access-and-identity.md), [checkout and payments](checkout-and-payments.md), [shipping and fulfillment](shipping-and-fulfillment.md), [cancellation and refunds](cancellation-and-refunds.md), and [returns and exchanges](returns-and-exchanges.md). Verify normal delivery at $0 under [VERIFY-010](../discovery/decisions-and-open-questions.md#hosting-and-external-provider-verification) before claiming that capability is deployed.
