# SVC-010 Notifications

Version 0.1 | October 2026 | Status: Drafted; operations are Proposed; event-to-message mapping and concurrent preference handoff remain OPEN; DEC-181 sets the protected-history clocks.

| Item | Value |
| --- | --- |
| Context | BC-012 Customer notifications |
| Code | NTF |
| Workflows | BW-013; WF-NTF-001, WF-NTF-002 |
| Operations | 10 (OP-NTF-001 to OP-NTF-010) |
| Events published | 0 |
| Domain record | [Customer notifications](../../03-domains/customer-notifications.md) |

## 1. Purpose and boundary

Notifications owns the recipient-scoped milestone updates, the in-app progress feed, the commerce-email preference, delivery attempts and results, and the private synthetic inbox for demonstration personas. It also delivers confidential proof and recovery messages that Access requests.

It creates no commerce fact. Sending a message can never create payment, dispatch, inspection, approval or refund completion, and a failed send never rewrites a business outcome. Access issues and validates proof codes; Notifications only carries them to the right recipient and never shows a normal code in a sample inbox. An email handoff is not proof of inbox delivery.

## 2. Workflows served

| Workflow | Responsibility |
| --- | --- |
| BW-013 | Turn recorded milestones into in-app updates and permitted commerce email; apply the preference; reconcile delivery attempts |
| BW-002, BW-003 | Deliver proof, recovery and invitation messages on Access's request, separate from the commerce mute |
| BW-001 | Private synthetic sample inbox for each visit |

## 3. Owned records

| Record family | Meaning | Lifecycle |
| --- | --- | --- |
| Notification intent | A recorded milestone, its recipient scope and its source revision | LC-011 |
| In-app update | Progress shown to the authorized customer | LC-011 |
| Commerce preference | Account-wide for a registered customer, per order for a verified guest. Starts enabled | LC-011 |
| Delivery attempt | Attempted, handed off, failed or uncertain, as separate states, with suppression recorded distinctly | LC-011 |
| Sample message | A synthetic message in one visit's private inbox | LC-011 |

## 4. Operations

| ID | Operation | Kind | Caller and authority | Outcome and key rules | Source |
| --- | --- | --- | --- | --- | --- |
| OP-NTF-001 | ListInAppUpdates | Query | Account customer or guest with grant | Authorized milestone updates. Remains available when email is muted or fails | FR-NTF-001, FR-NTF-008; PERM-019 |
| OP-NTF-002 | GetCommercePreference | Query | Account customer or guest for the proved order | Effective state, and whether it applies to the account or the current guest order | FR-NTF-010 |
| OP-NTF-003 | SetCommercePreference | Command | Account customer, or guest with order proof | Mutes or enables commerce email. Account-wide for accounts; per order for guests. No staff or other-persona override. Arbitrary email or order reference is insufficient. Once an order is linked, the account setting governs | FR-NTF-008, FR-NTF-010; DEC-167; PERM-019 |
| OP-NTF-004 | ListSampleInbox | Query | Persona of the visit | The visit's synthetic messages for that persona only | FR-NTF-002, FR-ACC-019; PERM-039 |
| OP-NTF-005 | GetSampleMessage | Query | Persona of the visit | One synthetic message. Never shows a normal customer code | FR-ACC-019 |
| OP-NTF-006 | DeliverConfidentialMessage | Command | Service (Access) | Carries a purpose-bound proof, recovery or invitation message to the authorized recipient: normal email, or the sample inbox for a synthetic persona. Not subject to the commerce mute. Content is not logged or published | FR-NTF-008, FR-ACC-019 |
| OP-NTF-007 | ReconcileDelivery | Internal | Internal | Retries or reconciles an attempt. Checks the effective preference before every handoff and retry. A suppressed update stays suppressed after re-enabling. A retry cannot replay the commerce action | FR-NTF-005, FR-NTF-009, FR-NTF-011; DEC-168 |
| OP-NTF-008 | ReceiveChannelResult | Integration | Integration adapter for the email provider | Accepts only the adapter's authenticated handoff (DEC-187). Records the actual channel outcome or uncertainty. Provider acceptance is not delivery, and an uncertain send may produce a duplicate informational email during reconciliation | FR-NTF-006 |
| OP-NTF-009 | InitializeVisitInbox | Command | Service (Demonstration) | Creates the visit's scoped inbox and sample messages. Safe to repeat | FR-NTF-002 |
| OP-NTF-010 | RetireVisitInbox | Command | Service (Demonstration) | Retires the inbox with the visit | BR-011 |

Operations used from other services: [OP-ACC-006](access.md) and OP-ACC-007 for recipient and grant scope; [OP-ORD-010](ordering-and-promotions.md) for current order ownership; [OP-DEM-004](demonstration.md).

## 5. Events

Published: none that another service needs.

The [message catalog](../../02-business/notification-message-catalog.md) drafts one entry for each milestone and confidential message (MSG-001 to MSG-016).

Consumed (proposed mapping of the selected milestone groups; exact mapping is OPEN-015):

| Milestone group (DEC-112) | Source event | Meaning the message may claim |
| --- | --- | --- |
| Order acceptance | EVT-ORD-001 PurchaseAccepted | The recorded accepted order, with no implied payment success |
| Verified payment outcome | EVT-PAY-001 PaymentVerified, EVT-PAY-002 PaymentDeclined | The verified outcome only. A timeout is not a decline or success. A zero-total order has no fabricated provider charge |
| Dispatch and delivery | EVT-FUL-002 ParcelHandedOver, EVT-FUL-003 DeliveryRecorded | Recorded handover or delivery. A label is not dispatch, and delivery does not dismiss a non-receipt claim |
| Confirmed cancellation | EVT-ORD-005 CancellationCommitted | A committed cancellation. A request awaiting review is not one |
| Return and exchange decisions | EVT-AFT-001 CaseDecisionRecorded | The recorded case decision, without inventing receipt, inspection, stock commitment or dispatch |
| Refund completion or failure | EVT-PAY-004 RefundCompleted, EVT-PAY-005 RefundFailed | Verified completion or failure. Approval is not completion |

Also consumed: EVT-ORD-003 PurchaseClosedAfterDecline, EVT-ORD-006 OrderLinkedToAccount (recipient authority), EVT-DEM-001 VisitReady, EVT-DEM-002 VisitRetired. Packing, return receipt, inspection progress and refund approval stay visible through authoritative progress but are not separate notification milestones.

## 6. Permissions and scope

Customer or proved guest: OP-NTF-001 to 003. Persona of the visit: 004, 005. Service: 006, 009, 010. Internal: 007. Integration: 008. A message link rechecks account or guest access. Two customers in one visit see only their own messages.

## 7. Rules enforced here

| Rule | Enforcement |
| --- | --- |
| BR-043 | Authoritative progress on authorized pages, plus in-app and permitted email for key milestones; failed or uncertain sending cannot replay commerce; demo messages stay in the private inbox |
| BR-058 | Account-wide customer control and per-order guest control; no staff override |
| BR-059 | Check preference before sending and retrying; suppress unsent updates while muted; resume future milestones only, with no backlog or catch-up; no recall after handoff |

## 8. Concurrency, failure and recovery

- Duplicate or reordered milestones are deduplicated by their source event and revision. A delayed event does not make an older status look current.
- Missing recipient or permission facts leave delivery pending or denied. A message is never broadcast to a guessed address.
- The order of a concurrent preference change and a handoff is OPEN-015 contract work. A message already handed off may still arrive after muting, and the service does not claim otherwise.
- Channel failure leaves authoritative pages and in-app updates untouched.

## 9. Verification links

AS-028; VC-BW-013-01 to VC-BW-013-03; the TV-NTF family. All are Planned. Real email delivery at $0 is unverified (VERIFY-010).

## 10. Open items

| Item | Status |
| --- | --- |
| Event-to-message mapping, templates, deduplication and retries | OPEN-015, GAP-EXP-009; DEC-173 supplies fixed-recipient and account-contact scope |
| Branch scheduling of the protected-history clocks | OPEN-015. DEC-173 fixes message, metadata and log periods and DEC-181 fixes the protected-history clocks |
| Concurrent preference and handoff contract | OPEN-015 |
| Normal email delivery at $0 | VERIFY-010 |
