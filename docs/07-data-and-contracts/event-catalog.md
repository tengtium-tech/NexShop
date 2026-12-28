# Event catalog

Version 0.1 | October 2026 | Status: Proposed; generated from the event schemas of the eight services that publish events. Basket and Notifications publish none.

Counts: 35 events

Every event uses the [common envelope](schemas/event-envelope.json) and carries facts only. Delivery is at least once, so consumers deduplicate on the event identity. A late or repeated event never makes an older status look current. Consumers are listed in each [service specification](../06-architecture/services/README.md).

| ID | Event | Publisher | Version | Payload fields | Trigger | Schema |
| --- | --- | --- | --- | --- | --- | --- |
| EVT-ACC-001 | CustomerEmailVerified | SVC-001 Access and identity | 1 | account_id, verified_at | A customer's email verification is recorded. | [CustomerEmailVerified](schemas/events-access.json) |
| EVT-ACC-002 | StaffAuthorityChanged | SVC-001 Access and identity | 1 | staff_id, change, role, state | A role change, suspension or restoration is recorded. | [StaffAuthorityChanged](schemas/events-access.json) |
| EVT-ACC-003 | GuestOrderGrantsRevoked | SVC-001 Access and identity | 1 | order_id, association_version | Guest grants for a linked order were removed. | [GuestOrderGrantsRevoked](schemas/events-access.json) |
| EVT-DEM-001 | VisitReady | SVC-002 Demonstration | 1 | visit_id, ready_at | Every required owner has reported its initialization. | [VisitReady](schemas/events-demonstration.json) |
| EVT-DEM-002 | VisitRetired | SVC-002 Demonstration | 1 | visit_id, reason, retired_at | A reset or expiry retired the visit. | [VisitRetired](schemas/events-demonstration.json) |
| EVT-CAT-001 | VariantCreated | SVC-003 Catalog and discovery | 1 | sku, product_id, price_cents | A variant is created. | [VariantCreated](schemas/events-catalog-and-discovery.json) |
| EVT-CAT-002 | VariantLifecycleChanged | SVC-003 Catalog and discovery | 1 | sku, product_id, lifecycle | A product or variant is activated, archived or restored. | [VariantLifecycleChanged](schemas/events-catalog-and-discovery.json) |
| EVT-CAT-003 | VariantPriceChanged | SVC-003 Catalog and discovery | 1 | sku, old_price_cents, new_price_cents | A current price changed. | [VariantPriceChanged](schemas/events-catalog-and-discovery.json) |
| EVT-INV-001 | AllocationCommitted | SVC-004 Inventory | 1 | allocation_id, owner, lines | A commit is recorded. | [AllocationCommitted](schemas/events-inventory.json) |
| EVT-INV-002 | AllocationReleased | SVC-004 Inventory | 1 | allocation_id, owner, lines, reason | A release or cleanup is recorded. | [AllocationReleased](schemas/events-inventory.json) |
| EVT-INV-003 | AllocationExpired | SVC-004 Inventory | 1 | allocation_id, owner, lines, deadline | An unused hold reached its fixed deadline. | [AllocationExpired](schemas/events-inventory.json) |
| EVT-INV-004 | StockAdjusted | SVC-004 Inventory | 1 | adjustment_id, sku, kind, quantity_delta | A receipt, correction or resale credit is recorded. | [StockAdjusted](schemas/events-inventory.json) |
| EVT-INV-005 | NonSaleableHoldRecorded | SVC-004 Inventory | 1 | hold_id, sku, quantity, decision_ref | Failed-resale units are held. | [NonSaleableHoldRecorded](schemas/events-inventory.json) |
| EVT-INV-006 | AvailabilityChanged | SVC-004 Inventory | 1 | sku, available_quantity, saleable | Saleable availability of a variant changed. | [AvailabilityChanged](schemas/events-inventory.json) |
| EVT-ORD-001 | PurchaseAccepted | SVC-006 Ordering and promotions | 1 | order_id, order_reference, owner, total_cents, payment_required, admission_deadline | Admission succeeded and the order awaits payment, or a zero-total order was accepted. | [PurchaseAccepted](schemas/events-ordering-and-promotions.json) |
| EVT-ORD-002 | PurchaseReady | SVC-006 Ordering and promotions | 1 | order_id, order_reference, lines, ready_at | Verified payment or zero total, committed stock and any promotion use are all confirmed. | [PurchaseReady](schemas/events-ordering-and-promotions.json) |
| EVT-ORD-003 | PurchaseClosedAfterDecline | SVC-006 Ordering and promotions | 1 | order_id, order_reference, payment_id | A definitive decline closed the order's payment admission. | [PurchaseClosedAfterDecline](schemas/events-ordering-and-promotions.json) |
| EVT-ORD-004 | PurchaseAdmissionExpired | SVC-006 Ordering and promotions | 1 | order_id, allocation_ids, expired_at | Unused holds reached the fixed deadline without verified payment. | [PurchaseAdmissionExpired](schemas/events-ordering-and-promotions.json) |
| EVT-ORD-005 | CancellationCommitted | SVC-006 Ordering and promotions | 1 | order_id, cancellation_id, units, remaining_revision, reason_kind | A cancellation is committed with its new remaining revision. | [CancellationCommitted](schemas/events-ordering-and-promotions.json) |
| EVT-ORD-006 | OrderLinkedToAccount | SVC-006 Ordering and promotions | 1 | order_id, account_id, association_version | A guest order was linked to a verified account. | [OrderLinkedToAccount](schemas/events-ordering-and-promotions.json) |
| EVT-PAY-001 | PaymentVerified | SVC-007 Payments | 1 | payment_id, purpose, owner, amount_cents | Verified payment evidence is recorded for an order or an exchange extra payment. | [PaymentVerified](schemas/events-payments.json) |
| EVT-PAY-002 | PaymentDeclined | SVC-007 Payments | 1 | payment_id, owner | A definitive decline is verified. | [PaymentDeclined](schemas/events-payments.json) |
| EVT-PAY-003 | RefundApproved | SVC-007 Payments | 1 | proposal_id, revision, eligibility, total_cents | A different administrator approved a proposal revision. This is approval, not completion. | [RefundApproved](schemas/events-payments.json) |
| EVT-PAY-004 | RefundCompleted | SVC-007 Payments | 1 | proposal_id, eligibility, total_cents, funding_lines | A verified refund completion. | [RefundCompleted](schemas/events-payments.json) |
| EVT-PAY-005 | RefundFailed | SVC-007 Payments | 1 | proposal_id, eligibility, failed_lines | A verified refund failure. | [RefundFailed](schemas/events-payments.json) |
| EVT-PAY-006 | RefundRejected | SVC-007 Payments | 1 | proposal_id, revision, reason_code | A proposal revision was rejected. | [RefundRejected](schemas/events-payments.json) |
| EVT-FUL-001 | PackingStarted | SVC-008 Shipping and fulfillment | 1 | order_id, fulfillment_id, kind, started_at | Packing was recorded. | [PackingStarted](schemas/events-fulfillment.json) |
| EVT-FUL-002 | ParcelHandedOver | SVC-008 Shipping and fulfillment | 1 | order_id, fulfillment_id, shipment_id, kind, handed_over_at, units | Carrier handover was recorded. | [ParcelHandedOver](schemas/events-fulfillment.json) |
| EVT-FUL-003 | DeliveryRecorded | SVC-008 Shipping and fulfillment | 1 | order_id, fulfillment_id, shipment_id, kind, delivered_at | Delivery evidence was recorded. | [DeliveryRecorded](schemas/events-fulfillment.json) |
| EVT-FUL-004 | InvestigationFindingRecorded | SVC-008 Shipping and fulfillment | 1 | investigation_id, order_id, kind, units | A staff finding was recorded. | [InvestigationFindingRecorded](schemas/events-fulfillment.json) |
| EVT-FUL-005 | LateArrivalRecorded | SVC-008 Shipping and fulfillment | 1 | investigation_id, order_id, shipment_id | Late arrival after a started remedy was recorded. | [LateArrivalRecorded](schemas/events-fulfillment.json) |
| EVT-FUL-006 | CourierProgressRecorded | SVC-008 Shipping and fulfillment | 1 | order_id, fulfillment_id, shipment_id, kind, step, reason, recorded_at | A courier accepted a parcel, went out for delivery or recorded a failed attempt. | [CourierProgressRecorded](schemas/events-fulfillment.json) |
| EVT-AFT-001 | CaseDecisionRecorded | SVC-009 After-sales | 1 | case_id, order_id, kind, decision, units | A return or exchange authorization, rejection, inspection result or resolution was recorded. | [CaseDecisionRecorded](schemas/events-after-sales.json) |
| EVT-AFT-002 | ReplacementDispatchEligible | SVC-009 After-sales | 1 | case_id, order_id, units | Every dispatch gate for a replacement holds. | [ReplacementDispatchEligible](schemas/events-after-sales.json) |
| EVT-AFT-003 | CaseResolved | SVC-009 After-sales | 1 | case_id, order_id, claim_id, outcome | A case reached a terminal outcome. | [CaseResolved](schemas/events-after-sales.json) |
