# Notification message catalog

Version 0.1 | October 2026 | Status: Proposed; one entry for each selected milestone and each confidential message, drafted for review. Wording is not final copy.

This catalog turns the six milestone groups of DEC-112 and the confidential proof messages into concrete entries (DEC-173, OPEN-015). The service view is in [notifications](../06-architecture/services/notifications.md) and the policy is in [customer notifications](../03-domains/customer-notifications.md). A message reports a recorded fact. It never creates payment, dispatch, inspection, approval or refund completion, and a failed send never changes a business outcome.

## Rules for every entry

- **Recipient.** An account customer for the account's purchases, a verified guest for the proved order's stored email, or a demonstration persona's private sample inbox. Staff never receive a customer's message in their own name, and nobody can override a customer's preference.
- **Channels.** The authoritative order or case page and the in-app update always show the fact. Email follows the commerce preference and is checked before every send and retry. Muting never hides in-app progress. A demonstration visit receives only synthetic inbox messages.
- **Confidential messages** (MSG-013 to MSG-016) are requested by Access, are not affected by the commerce mute, carry a code or link only to their authorized recipient, and never appear in logs, events or a normal customer's sample inbox.
- **Content limits.** No passwords, full payment details, proof codes in commerce messages, other customers' data, marketing or subscriptions. Links go to pages that recheck sign-in or guest proof.
- **Footer.** Every email states: "NexShop is a demonstration store with fictional products and test payments. Nothing here is a real order."
- **Timing.** A message describes the milestone as recorded and states when it was recorded. A late or repeated delivery cannot make an older status look current.

## Commerce milestones

| ID | Milestone group | Source event | Required facts | May claim | Must not claim |
| --- | --- | --- | --- | --- | --- |
| MSG-001 | Order acceptance | EVT-ORD-001 | Order reference, lines, accepted total, delivery choice, payment deadline when payment is awaited | The order is recorded with these terms | That payment succeeded or that stock is held beyond the stated deadline |
| MSG-002 | Verified payment outcome | EVT-PAY-001 | Order reference, verified amount, the words "test payment" | A verified test payment of this amount was recorded | That the order has shipped or will ship by a date |
| MSG-003 | Verified payment outcome | EVT-PAY-002, EVT-ORD-003 | Order reference, that this order is closed | The payment was declined and this order cannot take another payment | That a charge occurred or that the same order can be retried |
| MSG-004 | Dispatch and delivery | EVT-FUL-002 | Order reference, parcel contents, handover date, tracking label marked test or simulated, whether it is the original or a replacement parcel | The parcel was handed to the carrier on the recorded date | That it has been delivered, or that a label alone means dispatch |
| MSG-005 | Dispatch and delivery | EVT-FUL-003 | Order reference, recorded delivery date, the return window stated in elapsed days | Delivery was recorded on this date | That delivery closes a later non-receipt report |
| MSG-006 | Confirmed cancellation | EVT-ORD-005 | Order reference, cancelled units, remaining units, reason kind (customer request or unfulfillable) | The cancellation is committed for these units | That a refund is approved or completed |
| MSG-007 | Return and exchange decisions | EVT-AFT-001 | Case reference, units, the 14-day handover deadline | The return or exchange is authorized | That a refund or replacement is guaranteed |
| MSG-008 | Return and exchange decisions | EVT-AFT-001 | Case reference, the recorded reason category | The request was not authorized for the stated reason | Anything about the customer's other orders or cases |
| MSG-009 | Return and exchange decisions | EVT-AFT-001 | Case reference, inspection result, next route (refund or exchange) | Inspection passed and the case moves to the named route | That stock was restored or that a refund completed |
| MSG-010 | Return and exchange decisions | EVT-AFT-001 | Case reference, finding summary | Inspection did not accept the return, with the recorded finding | Any discretionary exception |
| MSG-011 | Refund completion or failure | EVT-PAY-004 | Order or case reference, refunded amount, the original test payment as destination | A verified refund of this amount completed | That it went to store credit or another payment |
| MSG-012 | Refund completion or failure | EVT-PAY-005 | Order or case reference, that the refund did not complete | The refund failed and staff will review it | That it will be retried automatically or has been paid |

## Confidential messages

| ID | Purpose | Requested by | Required facts | Rules |
| --- | --- | --- | --- | --- |
| MSG-013 | Account email verification | OP-ACC-003 | Six-digit code, ten-minute validity | Single purpose; a guest or recovery code cannot be used here |
| MSG-014 | Password recovery | OP-ACC-003 | Six-digit code, ten-minute validity, a notice that all sessions end after a reset | Single purpose; never sent to a caller-chosen address |
| MSG-015 | Guest order access | OP-ACC-003 | Order reference, six-digit code, ten-minute validity | Sent only to the order's stored email; the reference alone grants nothing |
| MSG-016 | Staff invitation | OP-ACC-008 | Selected role, 24-hour validity, steps to set a password and enroll an authenticator, or to use external staff sign-in (DEC-224) | A demonstration persona can never send one |

## Draft wording

Placeholders are in braces. Each in-app update reuses the subject as its headline.

| ID | Subject | Body |
| --- | --- | --- |
| MSG-001 | We recorded order {order_reference} | We recorded your order for {line_summary}, total {total}. {payment_line} |
| MSG-002 | Test payment verified for {order_reference} | A test payment of {amount} was verified on {date}. We will tell you when your order ships. |
| MSG-003 | Payment declined for {order_reference} | The payment for this order was declined, so this order is closed and nothing was charged. You can start a new checkout from your basket. |
| MSG-004 | {parcel_kind} for {order_reference} was handed to the carrier | Your parcel with {parcel_contents} was handed over on {date}. Tracking {tracking_label} is a test label, not a real shipment. |
| MSG-005 | Delivery recorded for {order_reference} | Delivery was recorded on {date}. You can request a return within {return_days} days of that date. |
| MSG-006 | Cancellation confirmed for {order_reference} | We cancelled {cancelled_units}. {remaining_line} Any refund is shown separately and is not complete yet. |
| MSG-007 | Your {case_kind} for {case_reference} is authorized | Hand the items to the carrier by {handover_deadline}. A refund or replacement follows only after inspection. |
| MSG-008 | Your {case_kind} for {case_reference} was not authorized | The request was not authorized: {reason_category}. Your order and other cases are unchanged. |
| MSG-009 | Inspection passed for {case_reference} | Inspection passed. This case now moves to {route}. |
| MSG-010 | Inspection result for {case_reference} | Inspection did not accept the return. Finding: {finding_summary}. |
| MSG-011 | Refund completed for {reference} | A refund of {amount} was completed to your original test payment. |
| MSG-012 | Refund did not complete for {reference} | The refund did not complete. Staff will review it. This message does not mean any money was returned. |
| MSG-013 | Your verification code | Your NexShop verification code is {code}. It works for ten minutes and only for verifying your email. |
| MSG-014 | Your password recovery code | Your recovery code is {code}. It works for ten minutes. After you reset your password, all your sessions end. |
| MSG-015 | Your order access code | Your code for order {order_reference} is {code}. It works for ten minutes. |
| MSG-016 | You are invited to NexShop staff access | An administrator invited you as {role}. This invitation expires in 24 hours. Follow the steps on the activation page to continue. |

## Gaps this catalog does not close

- Exact event-to-message mapping for every state, deduplication keys and retry limits are contract work (OPEN-015).
- Delivery-problem findings and remedies reach customers through the dispatch, cancellation or refund messages above and through the case page; no extra milestone is added for them.
- Wording, language and presentation are drafts. Accessibility and layout belong to the screen specifications.
