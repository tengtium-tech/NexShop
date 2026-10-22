# Customer notifications

Version 0.1 | 22 October 2026 | Status: specification in progress, not implementation evidence.

References: DEC-006, DEC-009, DEC-020, DEC-034, DEC-111; PQA-013, PQA-014, PQA-022, PQA-036, PQA-114; OPEN-015 and VERIFY-010. Delivery task: [reliable asynchronous workflows](https://github.com/tengtium-tech/NexShop/issues/11).

## Confirmed direction

Keep authoritative order, delivery, and return/refund progress on the customer's authorized order/case page. Provide in-app and email notifications for key milestones. These are commerce updates; this decision does not introduce marketing messages or subscriptions.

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

## WF-NTF-001: publish a customer milestone update

1. Start from a recorded business milestone and its authorized order/case, customer, and workspace context. Exact milestone/event contracts still require design.
2. Make the actual current progress available on the authorized order/case page. Determine the correct recipient and channel under the existing ownership and demonstration scope; a caller cannot route another customer's content to an arbitrary supplied address.
3. Prepare a factual in-app update and normal email delivery, or the private synthetic inbox equivalent for a demonstration persona. Preserve test/simulated source labels where relevant.
4. Record actual notification outcomes. Retry/reconcile failed or uncertain sending under the eventual bounded delivery rules; do not rerun the payment, refund, or dispatch merely to recreate a message.
5. When following an update link, require the normal account or guest access checks and show current authoritative progress. A delayed message must not overwrite newer order/case state.

The exact event list, templates, recipient/contact-change rules, delivery timing, duplicate suppression, ordering, retry limits, failure visibility, retention, and customer notification controls remain open. In-app presentation and private sample-inbox presentation still require design. These requirements do not select an email provider or claim delivery has been implemented.

## Status accuracy

Keep order acceptance distinct from verified payment, label creation distinct from carrier handover/dispatch, and a refund proposal or approval distinct from verified refund completion. Notification wording follows those existing workflow rules; receiving a message is not proof that the next milestone occurred. A zero-total order must not invent a provider charge in its update.

These are examples of status fidelity, not a finalized list of events that must each generate an email. Detailed milestone selection remains under OPEN-015. Preserve the history of what was actually sent without presenting an old notification as the current business state.

## Verification catalog

These are planned cases, not executed tests:

- **TV-NTF-001:** Authorized order/case pages expose actual progress, and selected milestones produce the intended in-app/email updates once their event list is specified.
- **TV-NTF-002:** Demonstration messages remain in the current visit's private inbox without real email, normal-customer content, or cross-visitor disclosure.
- **TV-NTF-003:** Messages cannot misstate payment, dispatch, refund completion, or zero-total provider activity; delayed messages cannot regress authoritative state.
- **TV-NTF-004:** Notification failure or an uncertain send cannot hide recorded progress or cause another charge, refund, reservation, or shipment during retry.
- **TV-NTF-005:** Message links, order references, and changed recipient inputs cannot bypass account/guest ownership checks or expose another workspace's data.
- **TV-NTF-006:** Requested sending is not reported as verified delivery/read status; synthetic inbox operation is not claimed as evidence of normal email-provider delivery.

## Related specifications

See [access and identity](access-and-identity.md), [checkout and payments](checkout-and-payments.md), [shipping and fulfillment](shipping-and-fulfillment.md), [cancellation and refunds](cancellation-and-refunds.md), and [returns and exchanges](returns-and-exchanges.md). Verify normal delivery at $0 under [VERIFY-010](../discovery/decisions-and-open-questions.md#hosting-and-external-provider-verification) before claiming that capability is deployed.
