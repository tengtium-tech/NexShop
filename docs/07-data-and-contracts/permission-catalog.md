# Permission catalog

Version 0.1 | October 2026 | Status: Proposed; generated from the OpenAPI files. It restates the [role-permission matrix](../09-security/role-permission-matrix.md) at operation level and adds no authority.

Counts: 191 permissions

A permission code is `<service>.<operation>`. The caller column says who may call it. The service still checks the resource owner, the current state and, for demonstration data, the live visit on every call. A role label or menu entry grants nothing.

| Permission | Operation | Callers | Matrix records | Source |
| --- | --- | --- | --- | --- |
| `access.register_customer` | OP-ACC-001 RegisterCustomer | Public | PERM-005 | FR-ACC-003, FR-ACC-011 |
| `access.sign_in_customer` | OP-ACC-002 SignInCustomer | Public | PERM-006 | FR-ACC-014, FR-ACC-055 |
| `access.request_email_proof` | OP-ACC-003 RequestEmailProof | Public, customer | PERM-007, PERM-013 | FR-ACC-008, FR-ACC-017, FR-ACC-023 |
| `access.submit_email_proof` | OP-ACC-004 SubmitEmailProof | Public, customer | PERM-007, PERM-008, PERM-013 | FR-ACC-008, FR-ACC-023 |
| `access.reset_password` | OP-ACC-005 ResetPassword | Holder of a recovery grant | PERM-008 | FR-ACC-017 |
| `access.get_authorization_context` | OP-ACC-006 GetAuthorizationContext | Service | PERM-006 | FR-ACC-007 |
| `access.validate_guest_order_grant` | OP-ACC-007 ValidateGuestOrderGrant | Service (Ordering, Fulfillment, After-sales, Notifications) | PERM-013 | FR-ACC-007, FR-ACC-021 |
| `access.invite_staff` | OP-ACC-008 InviteStaff | Administrator | PERM-034 | FR-ACC-020, FR-ACC-048 |
| `access.activate_staff` | OP-ACC-009 ActivateStaff | Invitee | PERM-020 | FR-ACC-020, FR-ACC-022, FR-ACC-056 |
| `access.sign_in_staff` | OP-ACC-010 SignInStaff | Staff | PERM-021 | FR-ACC-018, FR-ACC-056 |
| `access.use_recovery_code` | OP-ACC-011 UseRecoveryCode | Staff | PERM-022 | FR-ACC-022 |
| `access.authorize_factor_recovery` | OP-ACC-012 AuthorizeFactorRecovery | A different administrator | PERM-022 | FR-ACC-024 |
| `access.change_staff_role` | OP-ACC-013 ChangeStaffRole | Administrator | PERM-034 | FR-ACC-048 |
| `access.suspend_staff` | OP-ACC-014 SuspendStaff | Administrator | PERM-034 | FR-ACC-048, FR-ACC-049 |
| `access.restore_staff` | OP-ACC-015 RestoreStaff | Administrator | PERM-034 | FR-ACC-049 |
| `access.list_staff` | OP-ACC-016 ListStaff | Administrator | PERM-034 | PERM-034 |
| `access.validate_staff_action` | OP-ACC-017 ValidateStaffAction | Service | PERM-021 | FR-ACC-005, FR-ACC-012 |
| `access.bind_visit_personas` | OP-ACC-018 BindVisitPersonas | Service (Demonstration) | PERM-036 | FR-ACC-030, FR-ACC-034 |
| `access.retire_visit_personas` | OP-ACC-019 RetireVisitPersonas | Service (Demonstration) | PERM-040 | FR-ACC-025 |
| `access.sign_out` | OP-ACC-020 SignOut | Any signed-in actor | PERM-042 | FR-ACC-050 |
| `access.change_password` | OP-ACC-021 ChangePassword | Customer | PERM-043 | FR-ACC-051 |
| `access.list_saved_addresses` | OP-ACC-022 ListSavedAddresses | Customer | PERM-044 | FR-ACC-052 |
| `access.save_address` | OP-ACC-023 SaveAddress | Customer | PERM-044 | FR-ACC-052 |
| `access.remove_saved_address` | OP-ACC-024 RemoveSavedAddress | Customer | PERM-044 | FR-ACC-052 |
| `access.list_staff_audit_history` | OP-ACC-025 ListStaffAuditHistory | Administrator | PERM-048 | FR-ACC-053 |
| `access.update_saved_address` | OP-ACC-026 UpdateSavedAddress | Customer | PERM-044 | FR-ACC-052 |
| `demonstration.start_visit` | OP-DEM-001 StartVisit | Public | PERM-036 | FR-ACC-035, FR-ACC-038 |
| `demonstration.resume_visit` | OP-DEM-002 ResumeVisit | Visitor of an active visit | PERM-036 | FR-ACC-015 |
| `demonstration.get_visit_status` | OP-DEM-003 GetVisitStatus | Visitor | PERM-041 | FR-ACC-035, FR-ACC-036 |
| `demonstration.validate_visit_scope` | OP-DEM-004 ValidateVisitScope | Service | PERM-036 | FR-ACC-006, FR-ACC-015 |
| `demonstration.switch_persona` | OP-DEM-005 SwitchPersona | Visitor | PERM-037 | FR-ACC-030 |
| `demonstration.start_fresh` | OP-DEM-006 StartFresh | Visitor, confirmed | PERM-040 | FR-ACC-025 |
| `demonstration.update_guide_progress` | OP-DEM-007 UpdateGuideProgress | Visitor | PERM-038 | FR-ACC-031, FR-ACC-032 |
| `demonstration.get_guide` | OP-DEM-008 GetGuide | Visitor | PERM-038 | FR-ACC-031 |
| `demonstration.list_visit_personas` | OP-DEM-010 ListVisitPersonas | Visitor | PERM-037 | FR-ACC-013, FR-ACC-034 |
| `catalog.get_product` | OP-CAT-001 GetProduct | Public, visit-scoped once a visit exists | PERM-001, PERM-003 | FR-CAT-001, FR-INV-004 |
| `catalog.list_products` | OP-CAT-002 ListProducts | Public, visit-scoped once a visit exists | PERM-001 | PERM-001 |
| `catalog.get_variant_facts` | OP-CAT-003 GetVariantFacts | Service (Basket, Ordering, After-sales) | PERM-003 | FR-CAT-004 |
| `catalog.search_products` | OP-CAT-004 SearchProducts | Public, visit-scoped once a visit exists | PERM-002 | FR-SRC-001 to FR-SRC-015 |
| `catalog.list_catalog_for_management` | OP-CAT-005 ListCatalogForManagement | Administrator | PERM-030 | PERM-030 |
| `catalog.create_product_draft` | OP-CAT-006 CreateProductDraft | Administrator | PERM-030 | FR-CAT-007 |
| `catalog.edit_product` | OP-CAT-007 EditProduct | Administrator | PERM-030 | FR-CAT-007 |
| `catalog.create_or_edit_variant` | OP-CAT-008 CreateOrEditVariant | Administrator | PERM-030 | FR-CAT-002 |
| `catalog.set_variant_price` | OP-CAT-009 SetVariantPrice | Administrator | PERM-031 | FR-CAT-004 |
| `catalog.activate_product_or_variant` | OP-CAT-010 ActivateProductOrVariant | Administrator | PERM-030 | FR-CAT-007 |
| `catalog.archive_product_or_variant` | OP-CAT-011 ArchiveProductOrVariant | Administrator | PERM-030 | FR-CAT-007 |
| `catalog.restore_product_or_variant` | OP-CAT-012 RestoreProductOrVariant | Administrator | PERM-030 | FR-CAT-007 |
| `catalog.initialize_visit_catalog` | OP-CAT-013 InitializeVisitCatalog | Service (Demonstration) | PERM-036 | BR-011 |
| `catalog.retire_visit_catalog` | OP-CAT-014 RetireVisitCatalog | Service (Demonstration) | PERM-040 | BR-011 |
| `inventory.get_availability` | OP-INV-001 GetAvailability | Guest or customer visitor, or service (Catalog, Basket, Ordering) | PERM-001 | FR-INV-004, FR-INV-005 |
| `inventory.admit_allocation` | OP-INV-002 AdmitAllocation | Service (Ordering, After-sales) | PERM-011 | FR-INV-002, FR-INV-007 to FR-INV-009, FR-INV-011, FR-INV-013 |
| `inventory.commit_allocation` | OP-INV-003 CommitAllocation | Service | PERM-011 | FR-INV-003, FR-INV-014 |
| `inventory.release_allocation` | OP-INV-004 ReleaseAllocation | Service | PERM-011 | FR-INV-003, FR-INV-010 |
| `inventory.release_committed_allocation` | OP-INV-005 ReleaseCommittedAllocation | Service (Ordering) | PERM-015 | FR-CAN-007 |
| `inventory.record_allocation_progression` | OP-INV-006 RecordAllocationProgression | Service (Fulfillment) | PERM-023 | FR-SHP-010 |
| `inventory.receive_stock` | OP-INV-007 ReceiveStock | Administrator | PERM-032 | FR-INV-015 |
| `inventory.correct_stock` | OP-INV-008 CorrectStock | Administrator | PERM-032 | FR-INV-015 |
| `inventory.record_stock_discrepancy` | OP-INV-009 RecordStockDiscrepancy | Administrator | PERM-032 | DEC-175 |
| `inventory.apply_resale_credit` | OP-INV-010 ApplyResaleCredit | Service (After-sales) | PERM-026 | FR-INV-012 |
| `inventory.record_non_saleable_hold` | OP-INV-011 RecordNonSaleableHold | Service (After-sales) | PERM-026 | FR-INV-016 |
| `inventory.get_stock_for_management` | OP-INV-012 GetStockForManagement | Administrator, operations | PERM-032 | PERM-032 |
| `inventory.initialize_visit_stock` | OP-INV-014 InitializeVisitStock | Service (Demonstration) | PERM-036 | BR-003 |
| `inventory.retire_visit_stock` | OP-INV-015 RetireVisitStock | Service (Demonstration) | PERM-040 | BR-011 |
| `inventory.list_low_stock` | OP-INV-016 ListLowStock | Operations, administrator | PERM-047 | FR-INV-017 |
| `inventory.list_stock_adjustments` | OP-INV-017 ListStockAdjustments | Administrator | PERM-048 | FR-INV-018 |
| `basket.get_basket` | OP-BSK-001 GetBasket | Guest (own basket), customer | PERM-004 | FR-ACC-041, FR-ACC-042 |
| `basket.set_line_quantity` | OP-BSK-002 SetLineQuantity | Guest, customer | PERM-003, PERM-004 | PERM-004 |
| `basket.remove_line` | OP-BSK-003 RemoveLine | Guest, customer | PERM-004 | FR-ACC-042 |
| `basket.merge_guest_basket` | OP-BSK-004 MergeGuestBasket | Customer at sign-in | PERM-010 | FR-ACC-040, FR-ACC-043, FR-ACC-045 |
| `basket.get_merge_status` | OP-BSK-005 GetMergeStatus | Customer | PERM-010 | FR-ACC-046 |
| `basket.retry_merge` | OP-BSK-006 RetryMerge | Customer | PERM-010 | FR-ACC-044 |
| `basket.get_checkout_input` | OP-BSK-007 GetCheckoutInput | Service (Ordering) | PERM-011 | BR-015 |
| `basket.release_basket_after_order` | OP-BSK-008 ReleaseBasketAfterOrder | Service (Ordering) | PERM-011 | FR-CHK-006 |
| `basket.initialize_visit_baskets` | OP-BSK-009 InitializeVisitBaskets | Service (Demonstration) | PERM-036 | BR-011 |
| `basket.retire_visit_baskets` | OP-BSK-010 RetireVisitBaskets | Service (Demonstration) | PERM-040 | BR-011 |
| `ordering.prepare_checkout_review` | OP-ORD-001 PrepareCheckoutReview | Guest, verified customer | PERM-011 | FR-CHK-001 to FR-CHK-003 |
| `ordering.evaluate_promotion_code` | OP-ORD-002 EvaluatePromotionCode | Guest, customer | PERM-033 | FR-CHK-017 |
| `ordering.confirm_purchase` | OP-ORD-003 ConfirmPurchase | Guest, verified customer | PERM-011 | FR-CHK-004 to FR-CHK-009, FR-CHK-029 |
| `ordering.get_order` | OP-ORD-004 GetOrder | Order owner, guest with grant, staff | PERM-012, PERM-014 | FR-ACC-007 |
| `ordering.list_orders` | OP-ORD-005 ListOrders | Customer | PERM-014 | PERM-014 |
| `ordering.lookup_guest_order_association` | OP-ORD-007 LookupGuestOrderAssociation | Service (Access) | PERM-013 | FR-ACC-008 |
| `ordering.list_linkable_guest_orders` | OP-ORD-008 ListLinkableGuestOrders | Verified customer | PERM-009 | FR-ACC-009 |
| `ordering.link_guest_orders` | OP-ORD-009 LinkGuestOrders | Verified customer | PERM-009 | FR-ACC-021 |
| `ordering.validate_order_access` | OP-ORD-010 ValidateOrderAccess | Service | PERM-013, PERM-014 | FR-ACC-021 |
| `ordering.claim_purchase_units` | OP-ORD-011 ClaimPurchaseUnits | Service (Ordering, After-sales) | PERM-015, PERM-016 | FR-RET-012, FR-CAN-007 |
| `ordering.finalize_purchase_unit_claim` | OP-ORD-012 FinalizePurchaseUnitClaim | Service | PERM-025 | BR-028 |
| `ordering.release_purchase_unit_claim` | OP-ORD-013 ReleasePurchaseUnitClaim | Service | PERM-025 | BR-028 |
| `ordering.get_purchase_eligibility` | OP-ORD-014 GetPurchaseEligibility | Service | PERM-014 | BR-016 |
| `ordering.request_cancellation` | OP-ORD-015 RequestCancellation | Order owner | PERM-015 | FR-CAN-001 to FR-CAN-007 |
| `ordering.decide_cancellation_review` | OP-ORD-016 DecideCancellationReview | Operations, administrator | PERM-024 | FR-CAN-002 |
| `ordering.get_cancellation` | OP-ORD-017 GetCancellation | Order owner, staff | PERM-014 | FR-CAN-005 |
| `ordering.create_promotion` | OP-ORD-018 CreatePromotion | Administrator | PERM-033 | FR-CHK-022 |
| `ordering.update_promotion` | OP-ORD-019 UpdatePromotion | Administrator | PERM-033 | FR-CHK-034 |
| `ordering.set_promotion_status` | OP-ORD-020 SetPromotionStatus | Administrator | PERM-033 | FR-CHK-022, FR-CHK-034 |
| `ordering.list_promotions` | OP-ORD-021 ListPromotions | Administrator | PERM-033 | PERM-033 |
| `ordering.initialize_visit_orders` | OP-ORD-022 InitializeVisitOrders | Service (Demonstration) | PERM-036 | FR-ACC-033 |
| `ordering.retire_visit_orders` | OP-ORD-023 RetireVisitOrders | Service (Demonstration) | PERM-040 | BR-011 |
| `ordering.initiate_staff_cancellation` | OP-ORD-024 InitiateStaffCancellation | Operations, administrator | PERM-024 | DEC-175 |
| `ordering.get_order_receipt` | OP-ORD-025 GetOrderReceipt | Order owner, guest with grant | PERM-045 | FR-CHK-035 |
| `ordering.search_orders` | OP-ORD-026 SearchOrders | Operations, administrator | PERM-046 | FR-CHK-036 |
| `ordering.get_order_activity_summary` | OP-ORD-027 GetOrderActivitySummary | Operations, administrator | PERM-047 | FR-ACC-054 |
| `ordering.confirm_receipt` | OP-ORD-028 ConfirmReceipt | Order owner, guest with grant | PERM-049 | FR-CHK-038 |
| `ordering.list_customers` | OP-ORD-029 ListCustomers | Operations, administrator | PERM-057 | FR-CHK-043 |
| `ordering.get_customer` | OP-ORD-030 GetCustomer | Operations, administrator | PERM-057 | FR-CHK-043 |
| `payments.initiate_payment` | OP-PAY-001 InitiatePayment | Service (Ordering) | PERM-012 | FR-CHK-008, FR-CHK-029 |
| `payments.get_payment_status` | OP-PAY-002 GetPaymentStatus | Service, staff | PERM-012 | FR-CHK-007 |
| `payments.receive_provider_callback` | OP-PAY-004 ReceiveProviderCallback | Integration adapter for the external test environment | PERM-012 | FR-CHK-007 |
| `payments.initiate_extra_payment` | OP-PAY-005 InitiateExtraPayment | Service (After-sales) | PERM-017 | FR-EXC-004 |
| `payments.prepare_refund_proposal` | OP-PAY-006 PrepareRefundProposal | Operations, administrator | PERM-028 | FR-ACC-010, FR-RFD-001 |
| `payments.revise_refund_proposal` | OP-PAY-007 ReviseRefundProposal | Preparer | PERM-028 | FR-ACC-010 |
| `payments.approve_refund_proposal` | OP-PAY-008 ApproveRefundProposal | A different administrator | PERM-029 | FR-ACC-012, FR-RFD-001 |
| `payments.reject_refund_proposal` | OP-PAY-009 RejectRefundProposal | A different administrator | PERM-029 | PERM-029 |
| `payments.get_refund_proposal` | OP-PAY-012 GetRefundProposal | Operations, administrator | PERM-028, PERM-029 | PERM-029 |
| `payments.list_refund_proposals` | OP-PAY-013 ListRefundProposals | Operations, administrator | PERM-028, PERM-029 | PERM-028 |
| `payments.request_qualified_compensation` | OP-PAY-014 RequestQualifiedCompensation | Service (Ordering, After-sales) | PERM-029 | FR-RFD-002 |
| `payments.get_refundable_capacity` | OP-PAY-015 GetRefundableCapacity | Service | PERM-028 | FR-RFD-003 |
| `payments.get_refund_progress` | OP-PAY-016 GetRefundProgress | Service | PERM-014 | LC-010 |
| `payments.initialize_visit_payments` | OP-PAY-017 InitializeVisitPayments | Service (Demonstration) | PERM-036 | BR-011 |
| `payments.retire_visit_payments` | OP-PAY-018 RetireVisitPayments | Service (Demonstration) | PERM-040 | BR-011 |
| `payments.get_refund_outcome` | OP-PAY-019 GetRefundOutcome | Order owner (own outcome only) | PERM-014 | DEC-193 |
| `payments.get_payment_providers` | OP-PAY-020 GetPaymentProviders | Administrator | PERM-055 | FR-CHK-040 |
| `payments.change_payment_provider` | OP-PAY-021 ChangePaymentProvider | Administrator | PERM-055 | FR-CHK-040 |
| `payments.list_payment_provider_messages` | OP-PAY-022 ListPaymentProviderMessages | Administrator | PERM-056 | FR-CHK-041 |
| `payments.list_order_payment_messages` | OP-PAY-023 ListOrderPaymentMessages | Order owner | PERM-056 | FR-CHK-041 |
| `payments.get_order_payment_providers` | OP-PAY-024 GetOrderPaymentProviders | Operations, administrator | PERM-023 | FR-CHK-042 |
| `fulfillment.get_delivery_quotes` | OP-FUL-001 GetDeliveryQuotes | Guest, customer, service (Ordering, for a visitor) | PERM-011 | FR-SHP-001, FR-SHP-002, FR-SHP-008 |
| `fulfillment.validate_delivery_choice` | OP-FUL-002 ValidateDeliveryChoice | Service (Ordering) | PERM-011 | FR-SHP-003 |
| `fulfillment.list_fulfillment_queue` | OP-FUL-003 ListFulfillmentQueue | Operations, administrator, service (Ordering) | PERM-023 | PERM-023 |
| `fulfillment.get_fulfillment_order` | OP-FUL-004 GetFulfillmentOrder | Staff, service | PERM-023, PERM-014 | FR-SHP-006 |
| `fulfillment.start_packing` | OP-FUL-005 StartPacking | Operations, administrator | PERM-023 | FR-SHP-006 |
| `fulfillment.create_test_shipment` | OP-FUL-006 CreateTestShipment | Operations, administrator | PERM-023 | FR-SHP-004, FR-SHP-009 |
| `fulfillment.record_handover` | OP-FUL-007 RecordHandover | Operations, administrator | PERM-023 | FR-SHP-010 |
| `fulfillment.receive_tracking_update` | OP-FUL-008 ReceiveTrackingUpdate | Integration adapter for the test provider or simulator | PERM-023 | FR-SHP-005 |
| `fulfillment.request_cancellation_guard` | OP-FUL-009 RequestCancellationGuard | Service (Ordering) | PERM-015 | FR-CAN-004 |
| `fulfillment.resolve_cancellation_guard` | OP-FUL-010 ResolveCancellationGuard | Service (Ordering) | PERM-015 | FR-CAN-004 |
| `fulfillment.get_delivery_evidence` | OP-FUL-011 GetDeliveryEvidence | Service (After-sales, Ordering) | PERM-014 | FR-RET-001, FR-SHP-014 |
| `fulfillment.report_non_delivery` | OP-FUL-012 ReportNonDelivery | Order owner | PERM-018 | FR-SHP-014, FR-SHP-015 |
| `fulfillment.record_investigation_finding` | OP-FUL-013 RecordInvestigationFinding | Operations, administrator | PERM-027 | FR-SHP-016, FR-SHP-019 |
| `fulfillment.record_late_arrival_review` | OP-FUL-014 RecordLateArrivalReview | Operations, administrator | PERM-027 | FR-SHP-017 |
| `fulfillment.get_investigation` | OP-FUL-015 GetInvestigation | Order owner, staff | PERM-014 | PERM-014 |
| `fulfillment.accept_replacement_shipment` | OP-FUL-016 AcceptReplacementShipment | Service (After-sales) | PERM-017 | FR-SHP-013 |
| `fulfillment.initialize_visit_fulfillment` | OP-FUL-017 InitializeVisitFulfillment | Service (Demonstration) | PERM-036 | BR-011 |
| `fulfillment.retire_visit_fulfillment` | OP-FUL-018 RetireVisitFulfillment | Service (Demonstration) | PERM-040 | BR-011 |
| `fulfillment.request_evidence_correction` | OP-FUL-019 RequestEvidenceCorrection | Operations, administrator | PERM-027 | DEC-171 |
| `fulfillment.decide_evidence_correction` | OP-FUL-020 DecideEvidenceCorrection | An administrator other than the requester | PERM-027 | DEC-171 |
| `fulfillment.list_courier_parcels` | OP-FUL-021 ListCourierParcels | Courier (demonstration) | PERM-050 | FR-SHP-020 |
| `fulfillment.accept_courier_parcel` | OP-FUL-022 AcceptCourierParcel | Courier (demonstration) | PERM-051 | FR-SHP-020 |
| `fulfillment.record_out_for_delivery` | OP-FUL-023 RecordOutForDelivery | Courier (demonstration) | PERM-051 | FR-SHP-020 |
| `fulfillment.record_failed_attempt` | OP-FUL-024 RecordFailedAttempt | Courier (demonstration) | PERM-051 | FR-SHP-020 |
| `fulfillment.record_courier_delivery` | OP-FUL-025 RecordCourierDelivery | Courier (demonstration) | PERM-052 | FR-SHP-020 |
| `fulfillment.list_delivery_company_messages` | OP-FUL-026 ListDeliveryCompanyMessages | Administrator | PERM-056 | FR-CHK-041 |
| `fulfillment.list_order_delivery_messages` | OP-FUL-027 ListOrderDeliveryMessages | Order owner | PERM-056 | FR-CHK-041 |
| `fulfillment.count_parcels_by_delivery_company` | OP-FUL-028 CountParcelsByDeliveryCompany | Operations, administrator | PERM-047 | FR-ACC-054 |
| `after_sales.get_eligible_units` | OP-AFT-001 GetEligibleUnits | Order owner | PERM-016 | FR-RET-012 |
| `after_sales.submit_return_request` | OP-AFT-002 SubmitReturnRequest | Order owner | PERM-016 | FR-RET-001, FR-RET-002, FR-RET-013, FR-RET-016 |
| `after_sales.decide_return_authorization` | OP-AFT-003 DecideReturnAuthorization | Operations, administrator | PERM-025 | FR-RET-011, FR-RET-017 |
| `after_sales.record_return_handover` | OP-AFT-004 RecordReturnHandover | Operations, administrator | PERM-025 | FR-RET-014 |
| `after_sales.record_return_receipt` | OP-AFT-005 RecordReturnReceipt | Operations, administrator | PERM-025 | FR-RET-006 |
| `after_sales.record_inspection` | OP-AFT-006 RecordInspection | Operations, administrator | PERM-025 | FR-RET-003, FR-RET-004 |
| `after_sales.record_resale_decision` | OP-AFT-007 RecordResaleDecision | Operations, administrator | PERM-026 | FR-RET-010, FR-RET-018 |
| `after_sales.get_refund_eligibility` | OP-AFT-008 GetRefundEligibility | Service (Payments) | PERM-028 | FR-RET-007, FR-RET-009, FR-RET-015 |
| `after_sales.request_exchange` | OP-AFT-009 RequestExchange | Order owner | PERM-017 | FR-EXC-001, FR-EXC-002 |
| `after_sales.get_exchange_quote` | OP-AFT-010 GetExchangeQuote | Order owner | PERM-017 | FR-EXC-004, FR-EXC-011, FR-EXC-012 |
| `after_sales.accept_exchange_quote` | OP-AFT-011 AcceptExchangeQuote | Order owner | PERM-017 | FR-EXC-003, FR-EXC-007, FR-EXC-010 |
| `after_sales.select_replacement_alternative` | OP-AFT-012 SelectReplacementAlternative | Order owner | PERM-017 | FR-EXC-008 |
| `after_sales.get_delivery_remedy_options` | OP-AFT-013 GetDeliveryRemedyOptions | Order owner | PERM-018 | FR-SHP-011, FR-SHP-019 |
| `after_sales.select_delivery_remedy` | OP-AFT-014 SelectDeliveryRemedy | Order owner | PERM-018 | FR-SHP-013, DEC-170 |
| `after_sales.get_case` | OP-AFT-015 GetCase | Order owner, staff | PERM-014 | PERM-014 |
| `after_sales.list_cases` | OP-AFT-016 ListCases | Order owner, staff | PERM-014, PERM-025 | PERM-014, PERM-025 |
| `after_sales.initialize_visit_cases` | OP-AFT-018 InitializeVisitCases | Service (Demonstration) | PERM-036 | BR-011 |
| `after_sales.retire_visit_cases` | OP-AFT-019 RetireVisitCases | Service (Demonstration) | PERM-040 | BR-011 |
| `after_sales.request_case_correction` | OP-AFT-020 RequestCaseCorrection | Operations, administrator | PERM-025 | DEC-171 |
| `after_sales.decide_case_correction` | OP-AFT-021 DecideCaseCorrection | An administrator other than the requester | PERM-025 | DEC-171 |
| `after_sales.record_return_drop_off` | OP-AFT-022 RecordReturnDropOff | Order owner | PERM-016 | FR-RET-020 |
| `after_sales.set_return_warehouse` | OP-AFT-023 SetReturnWarehouse | Operations, administrator | PERM-025 | FR-RET-020, FR-RET-021 |
| `after_sales.list_return_pickups` | OP-AFT-024 ListReturnPickups | Courier (demonstration) | PERM-053 | FR-RET-020 |
| `after_sales.record_return_collection` | OP-AFT-025 RecordReturnCollection | Courier (demonstration) | PERM-053 | FR-RET-020 |
| `after_sales.list_return_warehouses` | OP-AFT-026 ListReturnWarehouses | Operations, administrator | PERM-025, PERM-054 | FR-RET-021 |
| `after_sales.add_return_warehouse` | OP-AFT-027 AddReturnWarehouse | Administrator | PERM-054 | FR-RET-021 |
| `after_sales.change_return_warehouse` | OP-AFT-028 ChangeReturnWarehouse | Administrator | PERM-054 | FR-RET-021 |
| `after_sales.remove_return_warehouse` | OP-AFT-029 RemoveReturnWarehouse | Administrator | PERM-054 | FR-RET-021 |
| `after_sales.send_fault_replacement` | OP-AFT-030 SendFaultReplacement | Operations, administrator | PERM-025 | FR-RET-022 |
| `notifications.list_in_app_updates` | OP-NTF-001 ListInAppUpdates | Account customer, guest with grant | PERM-019 | FR-NTF-001, FR-NTF-008 |
| `notifications.get_commerce_preference` | OP-NTF-002 GetCommercePreference | Account customer, guest for the proved order | PERM-019 | FR-NTF-010 |
| `notifications.set_commerce_preference` | OP-NTF-003 SetCommercePreference | Account customer, guest with order proof | PERM-019 | FR-NTF-008, FR-NTF-010 |
| `notifications.list_sample_inbox` | OP-NTF-004 ListSampleInbox | Persona of the visit | PERM-039 | FR-NTF-002, FR-ACC-019 |
| `notifications.get_sample_message` | OP-NTF-005 GetSampleMessage | Persona of the visit | PERM-039 | FR-ACC-019 |
| `notifications.deliver_confidential_message` | OP-NTF-006 DeliverConfidentialMessage | Service (Access) | PERM-007, PERM-013 | FR-NTF-008, FR-ACC-019 |
| `notifications.receive_channel_result` | OP-NTF-008 ReceiveChannelResult | Integration adapter for the email provider | PERM-019 | FR-NTF-006 |
| `notifications.initialize_visit_inbox` | OP-NTF-009 InitializeVisitInbox | Service (Demonstration) | PERM-036 | BR-011 |
| `notifications.retire_visit_inbox` | OP-NTF-010 RetireVisitInbox | Service (Demonstration) | PERM-040 | BR-011 |
