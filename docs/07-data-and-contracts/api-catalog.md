# API catalog

Version 1.0 | December 2026 | Status: first version.

Counts: 191 operations in OpenAPI, 8 internal operations without a public contract

Each operation is defined in its OpenAPI document and described in its [service specification](../06-architecture/services/README.md). Conventions are in [contract conventions](contract-conventions.md).

## SVC-001 Access and identity

Document: [access.json](openapi/access.json). Path prefix `/access/v1`.

| ID | Operation | Method and path | Kind | Callers | Permission | Command guards |
| --- | --- | --- | --- | --- | --- | --- |
| OP-ACC-001 | RegisterCustomer | `POST /registrations` | command | Public | `access.register_customer` | Operation-Id |
| OP-ACC-002 | SignInCustomer | `POST /customer-sessions` | command | Public | `access.sign_in_customer` | Operation-Id |
| OP-ACC-003 | RequestEmailProof | `POST /email-proofs` | command | Public, customer | `access.request_email_proof` | Operation-Id |
| OP-ACC-004 | SubmitEmailProof | `POST /email-proof-submissions` | command | Public, customer | `access.submit_email_proof` | Operation-Id |
| OP-ACC-005 | ResetPassword | `POST /password-resets` | command | Holder of a recovery grant | `access.reset_password` | Operation-Id |
| OP-ACC-006 | GetAuthorizationContext | `POST /authorization-lookups` | query | Service | `access.get_authorization_context` | none |
| OP-ACC-007 | ValidateGuestOrderGrant | `POST /guest-grant-checks` | query | Service (Ordering, Fulfillment, After-sales, Notifications) | `access.validate_guest_order_grant` | none |
| OP-ACC-008 | InviteStaff | `POST /staff-invitations` | command | Administrator | `access.invite_staff` | Operation-Id |
| OP-ACC-009 | ActivateStaff | `POST /staff-activations` | command | Invitee | `access.activate_staff` | Operation-Id |
| OP-ACC-010 | SignInStaff | `POST /staff-sessions` | command | Staff | `access.sign_in_staff` | Operation-Id |
| OP-ACC-011 | UseRecoveryCode | `POST /recovery-code-uses` | command | Staff | `access.use_recovery_code` | Operation-Id |
| OP-ACC-012 | AuthorizeFactorRecovery | `POST /staff/{staff_id}/factor-recoveries` | command | A different administrator | `access.authorize_factor_recovery` | Operation-Id |
| OP-ACC-013 | ChangeStaffRole | `POST /staff/{staff_id}/role-changes` | command | Administrator | `access.change_staff_role` | Operation-Id, If-Match |
| OP-ACC-014 | SuspendStaff | `POST /staff/{staff_id}/suspension` | command | Administrator | `access.suspend_staff` | Operation-Id, If-Match |
| OP-ACC-015 | RestoreStaff | `POST /staff/{staff_id}/restoration` | command | Administrator | `access.restore_staff` | Operation-Id, If-Match |
| OP-ACC-016 | ListStaff | `GET /staff` | query | Administrator | `access.list_staff` | none |
| OP-ACC-017 | ValidateStaffAction | `POST /staff-action-checks` | query | Service | `access.validate_staff_action` | none |
| OP-ACC-018 | BindVisitPersonas | `POST /visits/{visit_id}/personas` | command | Service (Demonstration) | `access.bind_visit_personas` | Operation-Id |
| OP-ACC-019 | RetireVisitPersonas | `POST /visits/{visit_id}/personas-retirement` | command | Service (Demonstration) | `access.retire_visit_personas` | Operation-Id |
| OP-ACC-020 | SignOut | `DELETE /sessions/current` | command | Any signed-in actor | `access.sign_out` | none |
| OP-ACC-021 | ChangePassword | `POST /password-changes` | command | Customer | `access.change_password` | Operation-Id |
| OP-ACC-022 | ListSavedAddresses | `GET /saved-addresses` | query | Customer | `access.list_saved_addresses` | none |
| OP-ACC-023 | SaveAddress | `POST /saved-addresses` | command | Customer | `access.save_address` | Operation-Id |
| OP-ACC-024 | RemoveSavedAddress | `DELETE /saved-addresses/{address_id}` | command | Customer | `access.remove_saved_address` | Operation-Id, If-Match |
| OP-ACC-025 | ListStaffAuditHistory | `GET /staff-audit-history` | query | Administrator | `access.list_staff_audit_history` | none |
| OP-ACC-026 | UpdateSavedAddress | `PATCH /saved-addresses/{address_id}` | command | Customer | `access.update_saved_address` | Operation-Id, If-Match |

## SVC-002 Demonstration

Document: [demonstration.json](openapi/demonstration.json). Path prefix `/demonstration/v1`.

| ID | Operation | Method and path | Kind | Callers | Permission | Command guards |
| --- | --- | --- | --- | --- | --- | --- |
| OP-DEM-001 | StartVisit | `POST /visits` | command | Public | `demonstration.start_visit` | Operation-Id |
| OP-DEM-002 | ResumeVisit | `POST /visits/{visit_id}/resumption` | command | Visitor of an active visit | `demonstration.resume_visit` | Operation-Id |
| OP-DEM-003 | GetVisitStatus | `GET /visits/{visit_id}` | query | Visitor | `demonstration.get_visit_status` | none |
| OP-DEM-004 | ValidateVisitScope | `POST /visit-scope-checks` | query | Service | `demonstration.validate_visit_scope` | none |
| OP-DEM-005 | SwitchPersona | `POST /visits/{visit_id}/persona-selection` | command | Visitor | `demonstration.switch_persona` | Operation-Id |
| OP-DEM-006 | StartFresh | `POST /visits/{visit_id}/restart` | command | Visitor, confirmed | `demonstration.start_fresh` | Operation-Id |
| OP-DEM-007 | UpdateGuideProgress | `POST /visits/{visit_id}/guide-progress` | command | Visitor | `demonstration.update_guide_progress` | Operation-Id |
| OP-DEM-008 | GetGuide | `GET /visits/{visit_id}/guide` | query | Visitor | `demonstration.get_guide` | none |
| OP-DEM-010 | ListVisitPersonas | `GET /visits/{visit_id}/personas` | query | Visitor | `demonstration.list_visit_personas` | none |

Internal operations, not exposed:

| ID | Operation | Kind |
| --- | --- | --- |
| OP-DEM-009 | RecordVisitActivity | internal |

## SVC-003 Catalog and discovery

Document: [catalog-and-discovery.json](openapi/catalog-and-discovery.json). Path prefix `/catalog/v1`.

| ID | Operation | Method and path | Kind | Callers | Permission | Command guards |
| --- | --- | --- | --- | --- | --- | --- |
| OP-CAT-001 | GetProduct | `GET /products/{product_id}` | query | Public, visit-scoped once a visit exists | `catalog.get_product` | none |
| OP-CAT-002 | ListProducts | `GET /products` | query | Public, visit-scoped once a visit exists | `catalog.list_products` | none |
| OP-CAT-003 | GetVariantFacts | `POST /variant-facts` | query | Service (Basket, Ordering, After-sales) | `catalog.get_variant_facts` | none |
| OP-CAT-004 | SearchProducts | `POST /product-searches` | query | Public, visit-scoped once a visit exists | `catalog.search_products` | none |
| OP-CAT-005 | ListCatalogForManagement | `GET /management/products` | query | Administrator | `catalog.list_catalog_for_management` | none |
| OP-CAT-006 | CreateProductDraft | `POST /products` | command | Administrator | `catalog.create_product_draft` | Operation-Id |
| OP-CAT-007 | EditProduct | `PATCH /products/{product_id}` | command | Administrator | `catalog.edit_product` | Operation-Id, If-Match |
| OP-CAT-008 | CreateOrEditVariant | `PUT /products/{product_id}/variants/{sku}` | command | Administrator | `catalog.create_or_edit_variant` | Operation-Id |
| OP-CAT-009 | SetVariantPrice | `POST /variants/{sku}/price` | command | Administrator | `catalog.set_variant_price` | Operation-Id, If-Match |
| OP-CAT-010 | ActivateProductOrVariant | `POST /lifecycle-activations` | command | Administrator | `catalog.activate_product_or_variant` | Operation-Id |
| OP-CAT-011 | ArchiveProductOrVariant | `POST /lifecycle-archivals` | command | Administrator | `catalog.archive_product_or_variant` | Operation-Id |
| OP-CAT-012 | RestoreProductOrVariant | `POST /lifecycle-restorations` | command | Administrator | `catalog.restore_product_or_variant` | Operation-Id |
| OP-CAT-013 | InitializeVisitCatalog | `POST /visits/{visit_id}/initialization` | command | Service (Demonstration) | `catalog.initialize_visit_catalog` | Operation-Id |
| OP-CAT-014 | RetireVisitCatalog | `POST /visits/{visit_id}/retirement` | command | Service (Demonstration) | `catalog.retire_visit_catalog` | Operation-Id |

## SVC-004 Inventory

Document: [inventory.json](openapi/inventory.json). Path prefix `/inventory/v1`.

| ID | Operation | Method and path | Kind | Callers | Permission | Command guards |
| --- | --- | --- | --- | --- | --- | --- |
| OP-INV-001 | GetAvailability | `GET /availability` | query | Guest or customer visitor, or service (Catalog, Basket, Ordering) | `inventory.get_availability` | none |
| OP-INV-002 | AdmitAllocation | `POST /allocations` | command | Service (Ordering, After-sales) | `inventory.admit_allocation` | Operation-Id |
| OP-INV-003 | CommitAllocation | `POST /allocations/{allocation_id}/commitment` | command | Service | `inventory.commit_allocation` | Operation-Id, If-Match |
| OP-INV-004 | ReleaseAllocation | `POST /allocations/{allocation_id}/release` | command | Service | `inventory.release_allocation` | Operation-Id, If-Match |
| OP-INV-005 | ReleaseCommittedAllocation | `POST /allocations/{allocation_id}/committed-release` | command | Service (Ordering) | `inventory.release_committed_allocation` | Operation-Id, If-Match |
| OP-INV-006 | RecordAllocationProgression | `POST /allocations/{allocation_id}/progression` | command | Service (Fulfillment) | `inventory.record_allocation_progression` | Operation-Id, If-Match |
| OP-INV-007 | ReceiveStock | `POST /stock-receipts` | command | Administrator | `inventory.receive_stock` | Operation-Id |
| OP-INV-008 | CorrectStock | `POST /stock-corrections` | command | Administrator | `inventory.correct_stock` | Operation-Id |
| OP-INV-009 | RecordStockDiscrepancy | `POST /stock-discrepancies` | command | Administrator | `inventory.record_stock_discrepancy` | Operation-Id |
| OP-INV-010 | ApplyResaleCredit | `POST /resale-credits` | command | Service (After-sales) | `inventory.apply_resale_credit` | Operation-Id |
| OP-INV-011 | RecordNonSaleableHold | `POST /non-saleable-holds` | command | Service (After-sales) | `inventory.record_non_saleable_hold` | Operation-Id |
| OP-INV-012 | GetStockForManagement | `GET /stock` | query | Administrator, operations | `inventory.get_stock_for_management` | none |
| OP-INV-014 | InitializeVisitStock | `POST /visits/{visit_id}/initialization` | command | Service (Demonstration) | `inventory.initialize_visit_stock` | Operation-Id |
| OP-INV-015 | RetireVisitStock | `POST /visits/{visit_id}/retirement` | command | Service (Demonstration) | `inventory.retire_visit_stock` | Operation-Id |
| OP-INV-016 | ListLowStock | `GET /management/low-stock` | query | Administrator | `inventory.list_low_stock` | none |
| OP-INV-017 | ListStockAdjustments | `GET /management/stock-adjustments` | query | Administrator | `inventory.list_stock_adjustments` | none |

Internal operations, not exposed:

| ID | Operation | Kind |
| --- | --- | --- |
| OP-INV-013 | ExpireHolds | internal |

## SVC-005 Basket

Document: [basket.json](openapi/basket.json). Path prefix `/basket/v1`.

| ID | Operation | Method and path | Kind | Callers | Permission | Command guards |
| --- | --- | --- | --- | --- | --- | --- |
| OP-BSK-001 | GetBasket | `GET /baskets/{basket_id}` | query | Guest (own basket), customer | `basket.get_basket` | none |
| OP-BSK-002 | SetLineQuantity | `PUT /baskets/{basket_id}/lines/{sku}` | command | Guest, customer | `basket.set_line_quantity` | Operation-Id, If-Match |
| OP-BSK-003 | RemoveLine | `DELETE /baskets/{basket_id}/lines/{sku}` | command | Guest, customer | `basket.remove_line` | Operation-Id, If-Match |
| OP-BSK-004 | MergeGuestBasket | `POST /basket-merges` | command | Customer at sign-in | `basket.merge_guest_basket` | Operation-Id |
| OP-BSK-005 | GetMergeStatus | `GET /basket-merges/{merge_id}` | query | Customer | `basket.get_merge_status` | none |
| OP-BSK-006 | RetryMerge | `POST /basket-merges/{merge_id}/retry` | command | Customer | `basket.retry_merge` | Operation-Id |
| OP-BSK-007 | GetCheckoutInput | `GET /baskets/{basket_id}/checkout-input` | query | Service (Ordering) | `basket.get_checkout_input` | none |
| OP-BSK-008 | ReleaseBasketAfterOrder | `POST /baskets/{basket_id}/release` | command | Service (Ordering) | `basket.release_basket_after_order` | Operation-Id |
| OP-BSK-009 | InitializeVisitBaskets | `POST /visits/{visit_id}/initialization` | command | Service (Demonstration) | `basket.initialize_visit_baskets` | Operation-Id |
| OP-BSK-010 | RetireVisitBaskets | `POST /visits/{visit_id}/retirement` | command | Service (Demonstration) | `basket.retire_visit_baskets` | Operation-Id |

## SVC-006 Ordering and promotions

Document: [ordering-and-promotions.json](openapi/ordering-and-promotions.json). Path prefix `/ordering/v1`.

| ID | Operation | Method and path | Kind | Callers | Permission | Command guards |
| --- | --- | --- | --- | --- | --- | --- |
| OP-ORD-001 | PrepareCheckoutReview | `POST /checkout-reviews` | query | Guest, verified customer | `ordering.prepare_checkout_review` | none |
| OP-ORD-002 | EvaluatePromotionCode | `POST /promotion-evaluations` | query | Guest, customer | `ordering.evaluate_promotion_code` | none |
| OP-ORD-003 | ConfirmPurchase | `POST /purchases` | command | Guest, verified customer | `ordering.confirm_purchase` | Operation-Id |
| OP-ORD-004 | GetOrder | `GET /orders/{order_id}` | query | Order owner, guest with grant, staff | `ordering.get_order` | none |
| OP-ORD-005 | ListOrders | `GET /orders` | query | Customer | `ordering.list_orders` | none |
| OP-ORD-007 | LookupGuestOrderAssociation | `POST /guest-order-lookups` | query | Service (Access) | `ordering.lookup_guest_order_association` | none |
| OP-ORD-008 | ListLinkableGuestOrders | `GET /linkable-guest-orders` | query | Verified customer | `ordering.list_linkable_guest_orders` | none |
| OP-ORD-009 | LinkGuestOrders | `POST /order-links` | command | Verified customer | `ordering.link_guest_orders` | Operation-Id |
| OP-ORD-010 | ValidateOrderAccess | `POST /order-access-checks` | query | Service | `ordering.validate_order_access` | none |
| OP-ORD-011 | ClaimPurchaseUnits | `POST /unit-claims` | command | Service (Ordering, After-sales) | `ordering.claim_purchase_units` | Operation-Id |
| OP-ORD-012 | FinalizePurchaseUnitClaim | `POST /unit-claims/{claim_id}/finalization` | command | Service | `ordering.finalize_purchase_unit_claim` | Operation-Id |
| OP-ORD-013 | ReleasePurchaseUnitClaim | `POST /unit-claims/{claim_id}/release` | command | Service | `ordering.release_purchase_unit_claim` | Operation-Id |
| OP-ORD-014 | GetPurchaseEligibility | `GET /orders/{order_id}/eligibility` | query | Service | `ordering.get_purchase_eligibility` | none |
| OP-ORD-015 | RequestCancellation | `POST /orders/{order_id}/cancellations` | command | Order owner | `ordering.request_cancellation` | Operation-Id |
| OP-ORD-016 | DecideCancellationReview | `POST /cancellations/{cancellation_id}/decision` | command | Operations, administrator | `ordering.decide_cancellation_review` | Operation-Id, If-Match |
| OP-ORD-017 | GetCancellation | `GET /cancellations/{cancellation_id}` | query | Order owner, staff | `ordering.get_cancellation` | none |
| OP-ORD-018 | CreatePromotion | `POST /promotions` | command | Administrator | `ordering.create_promotion` | Operation-Id |
| OP-ORD-019 | UpdatePromotion | `PATCH /promotions/{code}` | command | Administrator | `ordering.update_promotion` | Operation-Id, If-Match |
| OP-ORD-020 | SetPromotionStatus | `POST /promotions/{code}/status` | command | Administrator | `ordering.set_promotion_status` | Operation-Id, If-Match |
| OP-ORD-021 | ListPromotions | `GET /promotions` | query | Administrator | `ordering.list_promotions` | none |
| OP-ORD-022 | InitializeVisitOrders | `POST /visits/{visit_id}/initialization` | command | Service (Demonstration) | `ordering.initialize_visit_orders` | Operation-Id |
| OP-ORD-023 | RetireVisitOrders | `POST /visits/{visit_id}/retirement` | command | Service (Demonstration) | `ordering.retire_visit_orders` | Operation-Id |
| OP-ORD-024 | InitiateStaffCancellation | `POST /orders/{order_id}/staff-cancellations` | command | Operations, administrator | `ordering.initiate_staff_cancellation` | Operation-Id |
| OP-ORD-025 | GetOrderReceipt | `GET /orders/{order_id}/receipt` | query | Order owner, guest with grant | `ordering.get_order_receipt` | none |
| OP-ORD-026 | SearchOrders | `GET /management/orders` | query | Operations, administrator | `ordering.search_orders` | none |
| OP-ORD-027 | GetOrderActivitySummary | `GET /management/order-activity` | query | Administrator | `ordering.get_order_activity_summary` | none |
| OP-ORD-028 | ConfirmReceipt | `POST /orders/{order_id}/receipt-confirmation` | command | Order owner, guest with grant | `ordering.confirm_receipt` | Operation-Id |
| OP-ORD-029 | ListCustomers | `GET /management/customers` | query | Operations, administrator | `ordering.list_customers` | none |
| OP-ORD-030 | GetCustomer | `GET /management/customers/{customer_id}` | query | Operations, administrator | `ordering.get_customer` | none |

Internal operations, not exposed:

| ID | Operation | Kind |
| --- | --- | --- |
| OP-ORD-006 | ReconcilePurchase | internal |

## SVC-007 Payments

Document: [payments.json](openapi/payments.json). Path prefix `/payments/v1`.

| ID | Operation | Method and path | Kind | Callers | Permission | Command guards |
| --- | --- | --- | --- | --- | --- | --- |
| OP-PAY-001 | InitiatePayment | `POST /payments` | command | Service (Ordering) | `payments.initiate_payment` | Operation-Id |
| OP-PAY-002 | GetPaymentStatus | `GET /payments/{payment_id}` | query | Service, staff | `payments.get_payment_status` | none |
| OP-PAY-004 | ReceiveProviderCallback | `POST /provider-callbacks` | integration | Integration adapter for the external test environment | `payments.receive_provider_callback` | none |
| OP-PAY-005 | InitiateExtraPayment | `POST /extra-payments` | command | Service (After-sales) | `payments.initiate_extra_payment` | Operation-Id |
| OP-PAY-006 | PrepareRefundProposal | `POST /refund-proposals` | command | Operations, administrator | `payments.prepare_refund_proposal` | Operation-Id |
| OP-PAY-007 | ReviseRefundProposal | `PATCH /refund-proposals/{proposal_id}` | command | Preparer | `payments.revise_refund_proposal` | Operation-Id, If-Match |
| OP-PAY-008 | ApproveRefundProposal | `POST /refund-proposals/{proposal_id}/approval` | command | A different administrator | `payments.approve_refund_proposal` | Operation-Id |
| OP-PAY-009 | RejectRefundProposal | `POST /refund-proposals/{proposal_id}/rejection` | command | A different administrator | `payments.reject_refund_proposal` | Operation-Id |
| OP-PAY-012 | GetRefundProposal | `GET /refund-proposals/{proposal_id}` | query | Operations, administrator | `payments.get_refund_proposal` | none |
| OP-PAY-013 | ListRefundProposals | `GET /refund-proposals` | query | Operations, administrator | `payments.list_refund_proposals` | none |
| OP-PAY-014 | RequestQualifiedCompensation | `POST /compensations` | command | Service (Ordering, After-sales) | `payments.request_qualified_compensation` | Operation-Id |
| OP-PAY-015 | GetRefundableCapacity | `GET /refundable-capacity` | query | Service | `payments.get_refundable_capacity` | none |
| OP-PAY-016 | GetRefundProgress | `GET /refund-progress` | query | Service | `payments.get_refund_progress` | none |
| OP-PAY-017 | InitializeVisitPayments | `POST /visits/{visit_id}/initialization` | command | Service (Demonstration) | `payments.initialize_visit_payments` | Operation-Id |
| OP-PAY-018 | RetireVisitPayments | `POST /visits/{visit_id}/retirement` | command | Service (Demonstration) | `payments.retire_visit_payments` | Operation-Id |
| OP-PAY-019 | GetRefundOutcome | `GET /refund-outcomes/{proposal_id}` | query | Order owner (own outcome only) | `payments.get_refund_outcome` | none |
| OP-PAY-020 | GetPaymentProviders | `GET /payment-providers` | query | Administrator | `payments.get_payment_providers` | none |
| OP-PAY-021 | ChangePaymentProvider | `POST /payment-providers/changes` | command | Administrator | `payments.change_payment_provider` | Operation-Id |
| OP-PAY-022 | ListPaymentProviderMessages | `GET /provider-messages` | query | Administrator | `payments.list_payment_provider_messages` | none |
| OP-PAY-023 | ListOrderPaymentMessages | `GET /orders/{order_id}/provider-messages` | query | Order owner | `payments.list_order_payment_messages` | none |
| OP-PAY-024 | GetOrderPaymentProviders | `POST /order-payment-providers` | query | Operations, administrator | `payments.get_order_payment_providers` | none |

Internal operations, not exposed:

| ID | Operation | Kind |
| --- | --- | --- |
| OP-PAY-003 | ReconcilePayment | internal |
| OP-PAY-010 | SubmitRefundExecution | internal |
| OP-PAY-011 | ReconcileRefund | internal |

## SVC-008 Shipping and fulfillment

Document: [fulfillment.json](openapi/fulfillment.json). Path prefix `/fulfillment/v1`.

| ID | Operation | Method and path | Kind | Callers | Permission | Command guards |
| --- | --- | --- | --- | --- | --- | --- |
| OP-FUL-001 | GetDeliveryQuotes | `POST /delivery-quotes` | query | Guest, customer, service (Ordering, for a visitor) | `fulfillment.get_delivery_quotes` | none |
| OP-FUL-002 | ValidateDeliveryChoice | `POST /delivery-choice-validations` | query | Service (Ordering) | `fulfillment.validate_delivery_choice` | none |
| OP-FUL-003 | ListFulfillmentQueue | `GET /fulfillment-orders` | query | Operations, administrator, service (Ordering) | `fulfillment.list_fulfillment_queue` | none |
| OP-FUL-004 | GetFulfillmentOrder | `GET /fulfillment-orders/{fulfillment_id}` | query | Staff, service | `fulfillment.get_fulfillment_order` | none |
| OP-FUL-005 | StartPacking | `POST /fulfillment-orders/{fulfillment_id}/packing` | command | Operations, administrator | `fulfillment.start_packing` | Operation-Id, If-Match |
| OP-FUL-006 | CreateTestShipment | `POST /fulfillment-orders/{fulfillment_id}/shipments` | command | Operations, administrator | `fulfillment.create_test_shipment` | Operation-Id |
| OP-FUL-007 | RecordHandover | `POST /shipments/{shipment_id}/handover` | command | Operations, administrator | `fulfillment.record_handover` | Operation-Id, If-Match |
| OP-FUL-008 | ReceiveTrackingUpdate | `POST /tracking-updates` | integration | Integration adapter for the test provider or simulator | `fulfillment.receive_tracking_update` | none |
| OP-FUL-009 | RequestCancellationGuard | `POST /cancellation-guards` | command | Service (Ordering) | `fulfillment.request_cancellation_guard` | Operation-Id |
| OP-FUL-010 | ResolveCancellationGuard | `POST /cancellation-guards/{guard_id}/resolution` | command | Service (Ordering) | `fulfillment.resolve_cancellation_guard` | Operation-Id, If-Match |
| OP-FUL-011 | GetDeliveryEvidence | `GET /orders/{order_id}/delivery-evidence` | query | Service (After-sales, Ordering) | `fulfillment.get_delivery_evidence` | none |
| OP-FUL-012 | ReportNonDelivery | `POST /orders/{order_id}/non-delivery-reports` | command | Order owner | `fulfillment.report_non_delivery` | Operation-Id |
| OP-FUL-013 | RecordInvestigationFinding | `POST /investigations/{investigation_id}/finding` | command | Operations, administrator | `fulfillment.record_investigation_finding` | Operation-Id, If-Match |
| OP-FUL-014 | RecordLateArrivalReview | `POST /investigations/{investigation_id}/late-arrival` | command | Operations, administrator | `fulfillment.record_late_arrival_review` | Operation-Id, If-Match |
| OP-FUL-015 | GetInvestigation | `GET /investigations/{investigation_id}` | query | Order owner, staff | `fulfillment.get_investigation` | none |
| OP-FUL-016 | AcceptReplacementShipment | `POST /replacement-shipments` | command | Service (After-sales) | `fulfillment.accept_replacement_shipment` | Operation-Id |
| OP-FUL-017 | InitializeVisitFulfillment | `POST /visits/{visit_id}/initialization` | command | Service (Demonstration) | `fulfillment.initialize_visit_fulfillment` | Operation-Id |
| OP-FUL-018 | RetireVisitFulfillment | `POST /visits/{visit_id}/retirement` | command | Service (Demonstration) | `fulfillment.retire_visit_fulfillment` | Operation-Id |
| OP-FUL-019 | RequestEvidenceCorrection | `POST /evidence-corrections` | command | Operations, administrator | `fulfillment.request_evidence_correction` | Operation-Id |
| OP-FUL-020 | DecideEvidenceCorrection | `POST /evidence-corrections/{correction_id}/decision` | command | An administrator other than the requester | `fulfillment.decide_evidence_correction` | Operation-Id, If-Match |
| OP-FUL-021 | ListCourierParcels | `GET /courier/parcels` | query | Courier (demonstration) | `fulfillment.list_courier_parcels` | none |
| OP-FUL-022 | AcceptCourierParcel | `POST /courier/parcels/{shipment_id}/acceptance` | command | Courier (demonstration) | `fulfillment.accept_courier_parcel` | Operation-Id, If-Match |
| OP-FUL-023 | RecordOutForDelivery | `POST /courier/parcels/{shipment_id}/out-for-delivery` | command | Courier (demonstration) | `fulfillment.record_out_for_delivery` | Operation-Id, If-Match |
| OP-FUL-024 | RecordFailedAttempt | `POST /courier/parcels/{shipment_id}/failed-attempts` | command | Courier (demonstration) | `fulfillment.record_failed_attempt` | Operation-Id, If-Match |
| OP-FUL-025 | RecordCourierDelivery | `POST /courier/parcels/{shipment_id}/delivery` | command | Courier (demonstration) | `fulfillment.record_courier_delivery` | Operation-Id, If-Match |
| OP-FUL-026 | ListDeliveryCompanyMessages | `GET /provider-messages` | query | Administrator | `fulfillment.list_delivery_company_messages` | none |
| OP-FUL-027 | ListOrderDeliveryMessages | `GET /orders/{order_id}/provider-messages` | query | Order owner | `fulfillment.list_order_delivery_messages` | none |
| OP-FUL-028 | CountParcelsByDeliveryCompany | `GET /delivery-company-counts` | query | Operations, administrator | `fulfillment.count_parcels_by_delivery_company` | none |

## SVC-009 After-sales

Document: [after-sales.json](openapi/after-sales.json). Path prefix `/after-sales/v1`.

| ID | Operation | Method and path | Kind | Callers | Permission | Command guards |
| --- | --- | --- | --- | --- | --- | --- |
| OP-AFT-001 | GetEligibleUnits | `GET /orders/{order_id}/eligible-units` | query | Order owner | `after_sales.get_eligible_units` | none |
| OP-AFT-002 | SubmitReturnRequest | `POST /return-requests` | command | Order owner | `after_sales.submit_return_request` | Operation-Id |
| OP-AFT-003 | DecideReturnAuthorization | `POST /cases/{case_id}/authorization-decision` | command | Operations, administrator | `after_sales.decide_return_authorization` | Operation-Id, If-Match |
| OP-AFT-004 | RecordReturnHandover | `POST /cases/{case_id}/handover` | command | Operations, administrator | `after_sales.record_return_handover` | Operation-Id, If-Match |
| OP-AFT-005 | RecordReturnReceipt | `POST /cases/{case_id}/receipt` | command | Operations, administrator | `after_sales.record_return_receipt` | Operation-Id, If-Match |
| OP-AFT-006 | RecordInspection | `POST /cases/{case_id}/inspection` | command | Operations, administrator | `after_sales.record_inspection` | Operation-Id, If-Match |
| OP-AFT-007 | RecordResaleDecision | `POST /cases/{case_id}/resale-decision` | command | Operations, administrator | `after_sales.record_resale_decision` | Operation-Id |
| OP-AFT-008 | GetRefundEligibility | `GET /cases/{case_id}/refund-eligibility` | query | Service (Payments) | `after_sales.get_refund_eligibility` | none |
| OP-AFT-009 | RequestExchange | `POST /exchange-requests` | command | Order owner | `after_sales.request_exchange` | Operation-Id |
| OP-AFT-010 | GetExchangeQuote | `GET /cases/{case_id}/exchange-quote` | query | Order owner | `after_sales.get_exchange_quote` | none |
| OP-AFT-011 | AcceptExchangeQuote | `POST /cases/{case_id}/quote-acceptance` | command | Order owner | `after_sales.accept_exchange_quote` | Operation-Id, If-Match |
| OP-AFT-012 | SelectReplacementAlternative | `POST /cases/{case_id}/replacement-alternative` | command | Order owner | `after_sales.select_replacement_alternative` | Operation-Id, If-Match |
| OP-AFT-013 | GetDeliveryRemedyOptions | `GET /cases/{case_id}/delivery-remedy-options` | query | Order owner | `after_sales.get_delivery_remedy_options` | none |
| OP-AFT-014 | SelectDeliveryRemedy | `POST /cases/{case_id}/delivery-remedy-selection` | command | Order owner | `after_sales.select_delivery_remedy` | Operation-Id, If-Match |
| OP-AFT-015 | GetCase | `GET /cases/{case_id}` | query | Order owner, staff | `after_sales.get_case` | none |
| OP-AFT-016 | ListCases | `GET /cases` | query | Order owner, staff | `after_sales.list_cases` | none |
| OP-AFT-018 | InitializeVisitCases | `POST /visits/{visit_id}/initialization` | command | Service (Demonstration) | `after_sales.initialize_visit_cases` | Operation-Id |
| OP-AFT-019 | RetireVisitCases | `POST /visits/{visit_id}/retirement` | command | Service (Demonstration) | `after_sales.retire_visit_cases` | Operation-Id |
| OP-AFT-020 | RequestCaseCorrection | `POST /cases/{case_id}/corrections` | command | Operations, administrator | `after_sales.request_case_correction` | Operation-Id |
| OP-AFT-021 | DecideCaseCorrection | `POST /case-corrections/{correction_id}/decision` | command | An administrator other than the requester | `after_sales.decide_case_correction` | Operation-Id, If-Match |
| OP-AFT-022 | RecordReturnDropOff | `POST /cases/{case_id}/drop-off` | command | Order owner | `after_sales.record_return_drop_off` | Operation-Id, If-Match |
| OP-AFT-023 | SetReturnWarehouse | `POST /cases/{case_id}/warehouse` | command | Operations, administrator | `after_sales.set_return_warehouse` | Operation-Id, If-Match |
| OP-AFT-024 | ListReturnPickups | `GET /courier/return-pickups` | query | Courier (demonstration) | `after_sales.list_return_pickups` | none |
| OP-AFT-025 | RecordReturnCollection | `POST /courier/return-pickups/{case_id}/collection` | command | Courier (demonstration) | `after_sales.record_return_collection` | Operation-Id, If-Match |
| OP-AFT-026 | ListReturnWarehouses | `GET /warehouses` | query | Operations, administrator | `after_sales.list_return_warehouses` | none |
| OP-AFT-027 | AddReturnWarehouse | `POST /warehouses` | command | Administrator | `after_sales.add_return_warehouse` | Operation-Id |
| OP-AFT-028 | ChangeReturnWarehouse | `PUT /warehouses/{warehouse_id}` | command | Administrator | `after_sales.change_return_warehouse` | Operation-Id, If-Match |
| OP-AFT-029 | RemoveReturnWarehouse | `DELETE /warehouses/{warehouse_id}` | command | Administrator | `after_sales.remove_return_warehouse` | Operation-Id, If-Match |
| OP-AFT-030 | SendFaultReplacement | `POST /cases/{case_id}/replacement` | command | Operations, administrator | `after_sales.send_fault_replacement` | Operation-Id, If-Match |

Internal operations, not exposed:

| ID | Operation | Kind |
| --- | --- | --- |
| OP-AFT-017 | ReconcileCase | internal |

## SVC-010 Notifications

Document: [notifications.json](openapi/notifications.json). Path prefix `/notifications/v1`.

| ID | Operation | Method and path | Kind | Callers | Permission | Command guards |
| --- | --- | --- | --- | --- | --- | --- |
| OP-NTF-001 | ListInAppUpdates | `GET /in-app-updates` | query | Account customer, guest with grant | `notifications.list_in_app_updates` | none |
| OP-NTF-002 | GetCommercePreference | `GET /commerce-preference` | query | Account customer, guest for the proved order | `notifications.get_commerce_preference` | none |
| OP-NTF-003 | SetCommercePreference | `PUT /commerce-preference` | command | Account customer, guest with order proof | `notifications.set_commerce_preference` | Operation-Id |
| OP-NTF-004 | ListSampleInbox | `GET /sample-inbox` | query | Persona of the visit | `notifications.list_sample_inbox` | none |
| OP-NTF-005 | GetSampleMessage | `GET /sample-inbox/{message_id}` | query | Persona of the visit | `notifications.get_sample_message` | none |
| OP-NTF-006 | DeliverConfidentialMessage | `POST /confidential-deliveries` | command | Service (Access) | `notifications.deliver_confidential_message` | Operation-Id |
| OP-NTF-008 | ReceiveChannelResult | `POST /channel-results` | integration | Integration adapter for the email provider | `notifications.receive_channel_result` | none |
| OP-NTF-009 | InitializeVisitInbox | `POST /visits/{visit_id}/initialization` | command | Service (Demonstration) | `notifications.initialize_visit_inbox` | Operation-Id |
| OP-NTF-010 | RetireVisitInbox | `POST /visits/{visit_id}/retirement` | command | Service (Demonstration) | `notifications.retire_visit_inbox` | Operation-Id |

Internal operations, not exposed:

| ID | Operation | Kind |
| --- | --- | --- |
| OP-NTF-007 | ReconcileDelivery | internal |

## Static review disposition

The [contract findings](../13-delivery/contract-review-findings.md) cover all ten documents. The owner's answers to the open questions (DEC-179 to DEC-195) changed some fields, error references, security entries and one operation (OP-PAY-019); see the [changelog](../01-project/08-documentation-changelog.md). Counts are 191 contract operations and 8 internal operations.
