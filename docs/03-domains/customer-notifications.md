# Customer notifications

Version 0.1 | October 2026 | Status: specification in progress, not implementation evidence.

References: DEC-006, DEC-009, DEC-020, DEC-034, DEC-111 through DEC-113, DEC-117, DEC-167, DEC-168; PQA-013, PQA-014, PQA-022, PQA-036, PQA-114 through PQA-116, PQA-120, PQA-180, PQA-181; OPEN-015 and VERIFY-010. Delivery task: [reliable asynchronous workflows](https://github.com/tengtium-tech/NexShop/issues/11).

## Purpose and exclusions

This document specifies the **Customer notifications** area: authorized factual milestone updates, commerce-email preferences and the private synthetic sample inbox.

Out of scope here: creating business facts. Sending a message can never create payment, refund, dispatch or inspection completion, and a notification failure never rewrites the business outcome. Marketing messages and subscriptions are excluded. Verification and recovery messages belong to [access and identity](access-and-identity.md), and concrete email providers belong to implementation branches.

## Confirmed direction

Keep authoritative order, delivery, and return/refund progress on the customer's authorized order/case page. Provide in-app and email notifications for key milestones. These are commerce updates; this decision does not introduce marketing messages or subscriptions.

Commerce email updates start enabled, and customers may mute them. Muting leaves order/case progress and in-app updates available and does not suppress separately requested verification or recovery messages. DEC-167 makes the setting account-wide for registered customers and per-order for verified guests. DEC-168 checks before sending, suppresses unsent muted updates and resumes only future milestones after re-enabling, without a backlog or catch-up summary.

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
| FR-NTF-009 | Apply the commerce email preference to normal sending and its demonstration synthetic-email equivalent without hiding in-app progress; notification retry cannot bypass the preference or change business state. DEC-168 checks before sending/retrying, skips unsent commerce updates while muted and resumes future milestones only; already handed-off messages cannot be recalled. Exact concurrent handoff contracts remain design work. |
| FR-NTF-010 | Require authenticated customer authority for account-wide commerce-email preferences, or existing guest-order proof for that order only. Deny arbitrary-address/order-reference changes, staff overrides and cross-persona/workspace changes (DEC-167). |
| FR-NTF-011 | Check preference at delivery eligibility before handoff and on retries; suppress pending unsent commerce updates and milestones arising while muted. Re-enabling permits future milestones only, without reviving suppressed backlog or sending a catch-up summary. Already handed-off messages cannot be recalled (DEC-168). |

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

## Preference scope and sending boundary

The account-wide customer setting governs commerce updates for that account's purchases; it is not a different setting on each order. A guest first proves access through the existing order-email verification journey and may change only that unlinked guest order's setting. Knowing an email address or order reference is insufficient. Once an order is linked and becomes account-only, use the account authority and account-wide setting; do not retain a guest route that can override it. The explicit linking/ownership transition remains governed by [access and identity](access-and-identity.md).

Show whether the control applies to the account or the current guest order, the effective enabled/muted state and the confirmed result. Commerce email starts enabled. An account preference change affects that account across its purchases; it cannot change another customer's orders or preferences. Operations and administrators have no customer-preference override. Each demonstration customer has its own account scope within the visit, and a guest preference remains order-scoped there too.

Before handing off an eligible commerce message for delivery, check the effective authorized preference. Muting suppresses pending unsent commerce updates and updates arising during the muted period. Preserve authoritative progress and in-app updates; record the suppression distinctly from a failed send or a delivered email. Re-enabling permits future milestones only. A previously suppressed update cannot become eligible merely because the setting is now enabled; send neither individual backlog messages nor an automatic catch-up summary.

For example, a customer mutes their account before dispatch of two owned orders. Their pages and in-app updates still show dispatch, but no dispatch commerce emails are sent. Re-enabling before a later delivery milestone permits that future delivery email; it does not send the two skipped dispatch emails. A verified guest who mutes one order leaves unrelated guest orders unchanged. A requested password-recovery or order-verification message is outside the commerce mute.

A message already handed off may still arrive after muting; do not claim that it was recalled or that the preference change failed for that reason. Reconcile unknown handoff outcomes against the existing notification attempt rather than blindly starting another send. Retrying an unsent message cannot bypass mute or revive suppressed backlog. Exact ordering of concurrent preference changes and handoff, event identities, retry limits and retained audit fields belong to shared contract/security/operational design; the observable policy above is fixed.

The demonstration's private sample inbox is the synthetic email-channel equivalent: apply the same suppression/resumption policy, while in-app progress remains available. Already delivered synthetic messages are history, not recalled by mute. No normal email, other persona's content or proof secret becomes visible through preference controls.

## Recipient and retention (DEC-173)

Each accepted order's notification recipient stays fixed, and the first release has no account-email change, so a profile edit cannot reroute order messages. A message catalog covers the six selected milestone groups, naming each entry's recorded trigger, recipient authority, required facts and forbidden claims. Message content is kept thirty days, redacted delivery metadata ninety days and diagnostic logs seven days; consumed or expired proof secrets leave active use immediately; a retired visit's synthetic inbox is purged within twenty-four hours. These are demonstration choices (BR-064). See [notification routing and retention](../02-business/remaining-business-policy-decision-batch.md#notification-routing-templates-and-retention). Retention of financial, approval, ownership and reconciliation records remains OPEN for the privacy and data specification. The [message catalog](../02-business/notification-message-catalog.md) drafts the entries.

## WF-NTF-001: publish a customer milestone update

1. Start from a recorded milestone in the selected groups and its authorized order/case, customer, and workspace context. Exact event contracts still require design.
2. Make the actual current progress available on the authorized order/case page. Determine the correct recipient and channel under the existing ownership and demonstration scope; a caller cannot route another customer's content to an arbitrary supplied address.
3. Prepare a factual in-app update. Before email handoff, check the effective account-wide customer or per-order guest preference and whether this update was already suppressed while muted. Send only eligible normal email or the private synthetic inbox equivalent for a demonstration persona. Preserve test/simulated source labels where relevant. Muting the email channel must not remove the in-app update or progress page.
4. Record actual notification outcomes. Retry/reconcile failed or uncertain sending under the eventual bounded delivery rules; do not rerun the payment, refund, or dispatch merely to recreate a message.
5. When following an update link, require the normal account or guest access checks and show current authoritative progress. A delayed message must not overwrite newer order/case state.

Exact event/state mapping, templates, recipient/contact-change rules, delivery timing, duplicate suppression, ordering, retry limits, failure visibility, retention and concrete concurrent preference/handoff contracts remain open. DEC-167/168 fix preference scope and no-backlog resumption. In-app presentation and private sample-inbox presentation still require design. These requirements do not select an email provider or claim delivery has been implemented.

## WF-NTF-002: change commerce email preference

1. Require authorized customer access to the preference being changed. An arbitrary email address or order reference alone cannot change another customer's settings. Use authenticated account authority for the account-wide customer setting, or existing guest-order proof for that guest order only (DEC-167).
2. Present commerce email updates as enabled initially and allow the customer to mute or re-enable that channel. Record the authorized change in its customer/workspace context.
3. Retain authoritative order/case pages and in-app updates. For demonstration personas, the preference governs synthetic commerce-email messages in that visit's private inbox; it cannot expose normal customer messages or affect another visit.
4. Keep requested verification/recovery messages separate so a commerce mute does not prevent the selected proof flows. This does not establish new security-message categories or controls.
5. Check the effective preference before delivery handoff and retries. Suppress pending unsent commerce updates and milestones arising while muted; keep these skipped after re-enabling. Resume future milestones without backlog or a catch-up summary (DEC-168). Already handed-off messages cannot be recalled. Exact concurrent handoff contracts and retention remain under OPEN-015.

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
- **TV-NTF-009:** Normal and synthetic commerce-email delivery respect the effective preference on preparation/retry without replaying business effects or claiming previously sent messages were recalled; DEC-167/168 fix preference scope, the pre-send check, no recall after handoff and no-backlog future-only resumption; concurrent implementation contracts still require verification.

- **TV-NTF-010:** An authenticated customer mutes commerce email across two owned purchases; a verified guest changes only their proved order. Another customer, arbitrary email/reference, staff role or demonstration persona cannot change that setting.
- **TV-NTF-011:** Mute before queued message handoff suppresses the unsent update; a new milestone while muted is also skipped. Re-enable sends neither backlog nor catch-up summary, but permits future eligible milestones. Progress/in-app updates and requested proof/recovery remain available.
- **TV-NTF-012:** A handed-off message may arrive after mute without a false recall claim. Unknown outcomes are reconciled; retries cannot bypass preference or revive suppressed messages. Normal and private synthetic-email paths preserve the same policy.
- **TV-NTF-013:** A channel result reaches Notifications only through the authenticated adapter handoff. An unauthenticated or replayed result is rejected with the shared invalid-callback error and changes no delivery status (DEC-187, DEC-188).

## Related specifications

See [access and identity](access-and-identity.md), [checkout and payments](checkout-and-payments.md), [shipping and fulfillment](shipping-and-fulfillment.md), [cancellation and refunds](cancellation-and-refunds.md), and [returns and exchanges](returns-and-exchanges.md). Verify normal delivery at $0 under [VERIFY-010](../01-project/decisions-and-open-questions.md#hosting-and-external-provider-verification) before claiming that capability is deployed.
