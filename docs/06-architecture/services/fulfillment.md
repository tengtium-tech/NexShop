# SVC-008 Fulfillment

Version 0.1 | October 2026 | Status: Drafted; operations and events are Proposed; parcel and origin rules, evidence validation and surplus-goods handling remain OPEN.

| Item | Value |
| --- | --- |
| Context | BC-010 Fulfillment and delivery |
| Code | FUL |
| Workflows | BW-007, BW-011, BW-008 (guard); WF-SHP-001 to WF-SHP-004 |
| Operations | 28 (OP-FUL-001 to OP-FUL-028) |
| Events published | 6 (EVT-FUL-001 to EVT-FUL-006) |
| Domain record | [Shipping and fulfillment](../../03-domains/shipping-and-fulfillment.md) |

## 1. Purpose and boundary

Fulfillment owns physical progress: test delivery quotes with their source label, the packing start, the one original-order parcel, test shipments, recorded handover (dispatch), tracking evidence, delivery investigations with their audited findings, and late-arrival review. It also serializes cancellation against packing and handover with a durable change guard.

It does not own accepted purchase terms (Ordering), stock (Inventory), refunds (Payments) or case decisions (After-sales). A label alone is not dispatch. A customer report is not a confirmed loss. A tracking event cannot restock goods, approve a refund or override an investigation. Everything stays in test or simulated operation, with no live label purchase and no real delivery.

## 2. Workflows served

| Workflow | Responsibility |
| --- | --- |
| BW-006 | Test or labeled-simulator quotes for review; destination validation |
| BW-007 | Pack all remaining items into one parcel; record handover; tracking |
| BW-008 | Grant, deny or hold the cancellation change guard by actual phase |
| BW-011 | Non-delivery reports, evidence, audited findings and late-arrival review |
| BW-009, BW-010 | Recorded delivery evidence for deadlines; replacement shipments as separate parcels |

## 3. Owned records

| Record family | Meaning | Lifecycle |
| --- | --- | --- |
| Delivery quote | Service, rate, source (test or labeled simulator) and validity | |
| Fulfillment order | Eligible purchase, remaining quantities with a revision, and phase (awaiting, packing, ready for handover, dispatched, delivered) | LC-007 |
| Change guard | A recorded hold on incompatible work while a cancellation decision is pending | LC-007 |
| Parcel and shipment | One original parcel, test shipment facts and handover evidence. Replacement parcels are separate | LC-007 |
| Tracking evidence | Events with provenance and association, with correction handling | LC-007 |
| Investigation | Report, evidence, audited finding (loss, non-receipt, missing units) and late-arrival review | LC-007 |
| Provider message | Listed safe fields of a message exchanged with a delivery company; evidence only (DEC-233) | None |

## 4. Operations

| ID | Operation | Kind | Caller and authority | Outcome and key rules | Source |
| --- | --- | --- | --- | --- | --- |
| OP-FUL-001 | GetDeliveryQuotes | Query | Guest or customer, or Ordering for a visitor (DEC-195) | Test services and rates, or clearly labeled simulated ones when the provider is unavailable. Contiguous US and DC only. The simulator does not widen the region. Each choice is valid for ten minutes or until its source expires, whichever is earlier (DEC-184) | FR-SHP-001, FR-SHP-002, FR-SHP-008 |
| OP-FUL-002 | ValidateDeliveryChoice | Query | Service (Ordering) | Confirms the selected service, rate and source are unchanged at confirmation. A changed charge, or an expired choice, needs renewed review. An accepted order is never repriced (DEC-184) | FR-SHP-003 |
| OP-FUL-003 | ListFulfillmentQueue | Query | Operations, administrator, service (Ordering) | Scoped orders with remaining quantities and phase. Each original or replacement fulfillment order has its own identifier, and a filter by order finds the instances of one order (DEC-201) | PERM-023 |
| OP-FUL-004 | GetFulfillmentOrder | Query | Staff, service | Phase and remaining quantities. Used for cancellation checks, so a stale page cannot authorize cancellation after the boundary. Addressed by the fulfillment order identifier (DEC-201) | FR-SHP-006 |
| OP-FUL-005 | StartPacking | Command | Operations, administrator | Serializes against active change guards. Reconciles remaining quantities with Ordering before recording. Packing cannot pass an incompatible guard. Addressed by the fulfillment order identifier (DEC-201) | FR-SHP-006; PERM-023 |
| OP-FUL-006 | CreateTestShipment | Command | Operations, administrator | Prepares one parcel for all remaining items, as a test or simulated shipment. A lost response is reconciled as the same operation. Label creation is not dispatch. Addressed by the fulfillment order identifier (DEC-201). The shipment carries its fulfillment order identifier (BR-082) | FR-SHP-004, FR-SHP-009 |
| OP-FUL-007 | RecordHandover | Command | Operations, administrator | Records carrier handover, which is dispatch. Guarded against conflicting change. Supplies deadlines for later windows | FR-SHP-010; BR-026 |
| OP-FUL-008 | ReceiveTrackingUpdate | Integration | Integration adapter for the test provider or simulator | Accepts only the adapter's authenticated handoff (DEC-187), then tracking with provenance, association and stale or correction handling. An earlier fact never overwrites newer evidence. In the demonstration, an update is kept for reference and never delivers a parcel (DEC-227) | FR-SHP-005 |
| OP-FUL-009 | RequestCancellationGuard | Command | Service (Ordering) | Returns granted, needs permitted staff review, too late, or unresolved, by the current phase. Packing and handover cannot pass an incompatible active guard | FR-CAN-004 |
| OP-FUL-010 | ResolveCancellationGuard | Command | Service (Ordering) | Resolves the guard only from Ordering's recorded commit or abort, then updates remaining quantities. A timeout is never a guessed abort. A persistent unknown guard blocks conflicting packing | FR-CAN-004 |
| OP-FUL-011 | GetDeliveryEvidence | Query | Service (After-sales, Ordering) | Recorded handover and delivery instants used for deadlines | FR-RET-001, FR-SHP-014 |
| OP-FUL-012 | ReportNonDelivery | Command | Order owner | Accepted within delivery plus 30 elapsed days, or handover plus 60 when no delivery is recorded, independent of timezone. A timely report starts investigation and confirms nothing | FR-SHP-014, FR-SHP-015; PERM-018 |
| OP-FUL-013 | RecordInvestigationFinding | Command | Operations, administrator | Audited finding with evidence and actor: loss, non-receipt or missing units. It authorizes no refund | FR-SHP-016, FR-SHP-019; PERM-027 |
| OP-FUL-014 | RecordLateArrivalReview | Command | Operations, administrator | Records late arrival after a remedy began and requires staff review before further action. No automatic charge, no reversal of a completed refund, no new replacement, and goods are not treated as returned or restocked | FR-SHP-017, BR-042 |
| OP-FUL-015 | GetInvestigation | Query | Order owner, staff | Report, evidence and finding | PERM-014 |
| OP-FUL-016 | AcceptReplacementShipment | Command | Service (After-sales) | Receives an eligible replacement only after every gate holds. Packed and handed over as a separate parcel by the same staff operations. Returns a separate fulfillment order with its own identifier (DEC-201) | FR-SHP-013 |
| OP-FUL-017 | InitializeVisitFulfillment | Command | Service (Demonstration) | Creates the visit's labeled sample shipments and investigations | FR-ACC-033 |
| OP-FUL-018 | RetireVisitFulfillment | Command | Service (Demonstration) | Retires the visit's scoped records | BR-011 |
| OP-FUL-019 | RequestEvidenceCorrection | Command | Operations, administrator | Requests correction of a recorded handover, delivery or tracking fact using independent evidence. The original fact and history are kept, and no reporting or return deadline is extended | DEC-171; PERM-027 |
| OP-FUL-020 | DecideEvidenceCorrection | Command | An administrator other than the requester | Approves or rejects the correction with a recorded reason. Approval changes the evidenced milestone used for later eligibility checks and never rewrites the original record | DEC-171; PERM-027 |
| OP-FUL-021 | ListCourierParcels | Query | Courier (demonstration) | Parcels handed to the courier's own delivery company, with the deliveries of the last day. Another company's parcel is never listed | FR-SHP-020; PERM-050 |
| OP-FUL-022 | AcceptCourierParcel | Command | Courier (demonstration) | Accepts the parcel, once per handover. Every other courier step is refused until then | FR-SHP-020; PERM-051 |
| OP-FUL-023 | RecordOutForDelivery | Command | Courier (demonstration) | Records that the accepted parcel left for the customer | FR-SHP-020; PERM-051 |
| OP-FUL-024 | RecordFailedAttempt | Command | Courier (demonstration) | Records the reason and whether the parcel stays with the courier for another try or returns to the warehouse, where staff hand it over again | FR-SHP-020; PERM-051 |
| OP-FUL-025 | RecordCourierDelivery | Command | Courier (demonstration) | Records the delivery, which is the delivery evidence for later deadlines. It is the only way a demonstration parcel is delivered | FR-SHP-020; PERM-052 |
| OP-FUL-026 | ListDeliveryCompanyMessages | Query | Administrator | Newest messages with delivery companies, listed safe fields only | FR-CHK-041; PERM-056 |
| OP-FUL-027 | ListOrderDeliveryMessages | Query | Order owner | Messages about the owner's order. Another customer's order answers as not found | FR-CHK-041; PERM-056 |
| OP-FUL-028 | CountParcelsByDeliveryCompany | Query | Operations, administrator | Parcels each delivery company received in the chosen period, and how many of those are delivered. Replacement parcels count; parcels not handed over do not (DEC-239) | FR-ACC-054; PERM-047 |

Operations used from other services: [OP-ORD-014](ordering-and-promotions.md) for remaining eligible quantities; [OP-ACC-017](access.md); [OP-DEM-004](demonstration.md).

## 5. Events

Published:

| ID | Event | Published when | Consumers |
| --- | --- | --- | --- |
| EVT-FUL-001 | PackingStarted | Packing is recorded; the payload names the parcel kind | Ordering (cancellation cutoff and order timeline) |
| EVT-FUL-002 | ParcelHandedOver | Carrier handover is recorded | Ordering, Inventory (progression), After-sales, Notifications |
| EVT-FUL-003 | DeliveryRecorded | Delivery evidence is recorded; the payload names the parcel kind | Ordering, After-sales, Notifications |
| EVT-FUL-004 | InvestigationFindingRecorded | A staff finding of loss, non-receipt or missing units is recorded | After-sales |
| EVT-FUL-005 | LateArrivalRecorded | Late arrival after a started remedy is recorded | After-sales |
| EVT-FUL-006 | CourierProgressRecorded | A courier accepted a parcel, went out for delivery or recorded a failed attempt; the payload names the parcel kind | Ordering (the courier step on the order) |

Consumed: EVT-ORD-002 PurchaseReady (creates the fulfillment order), EVT-ORD-005 CancellationCommitted (updates remaining quantities), EVT-AFT-002 ReplacementDispatchEligible, EVT-DEM-002 VisitRetired.

## 6. Permissions and scope

Operations or administrator: OP-FUL-003, 005, 006, 007, 013, 014, 019, 028. A different administrator decides 020. Order owner: 012, 015, 027. Administrator: 026 (DEC-233). Public or customer: 001, which Ordering may also call for a visitor (DEC-195). Services: 002, 003 (to find an order's fulfillment orders), 004, 009 to 011, 016. Integration: 008. Courier, in the demonstration and only for their own delivery company's parcels: 021 to 025 (DEC-227). Loss or non-receipt confirmation is by operations or an administrator after evidence review, and it does not bypass distinct-administrator refund approval (DEC-108). Under DEC-175, operations or an administrator decides post-packing cancellation (PERM-024).

## 7. Rules enforced here

| Rule | Enforcement |
| --- | --- |
| BR-025 | Contiguous US and DC only; test quotes or labeled simulator |
| BR-026 | One parcel for all remaining original items; handover is dispatch; label alone is not |
| BR-027 | Phase boundaries the cancellation route depends on |
| BR-041 | Reporting windows and audited findings |
| BR-042 | Store-funded same-item replacement or refund after confirmed loss; late arrival needs staff review and no automatic charge |
| BR-061 | Confirmed missing-unit findings feed exact-unit replacement or ordinary refund |

## 8. Concurrency, failure and recovery

- The change guard is a recorded workflow state, not a lock that silently expires. After a restart the service reconciles active guards before packing resumes.
- Dispatch is recorded once per handover. Duplicate or out-of-order tracking cannot create a second one.
- A provider limitation selects the labeled simulator. It never claims real postage.
- Timeliness uses authoritative recorded instants and elapsed time, not the visitor's timezone.

## 9. Verification links

AS-016, AS-017, AS-027; VC-BW-007-01 to 04, VC-BW-008-01 to 05, VC-BW-011-01 to 04; the TV-SHP family. All are Planned. No real shipment is claimed.

## 10. Open items

| Item | Status |
| --- | --- |
| Origin, parcel limits, rounding, provider failure behavior | OPEN-007. DEC-184 fixes delivery-choice validity |
| Store-funded return of surplus goods after late arrival | OPEN-006, OPEN-007. DEC-171 fixes correction authority, replacement-parcel windows and staff review |
| Test shipping provider at $0 | VERIFY-006 |
