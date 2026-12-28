# Operation coverage matrix

Version 0.1 | October 2026 | Status: Partial; a derived trace of Planned cases, not execution evidence.

Counts: 191 operations, 191 with journey and TV cases, 0 with journey cases only, 0 not yet mapped

This matrix connects every public operation in the [API catalog](../07-data-and-contracts/api-catalog.md) to the verification cases that exercise it. It is a Planned trace: no case has been executed and no operation exists as running software. It supports the contract-test approach in the [test strategy](../10-testing/test-strategy.md) and the [workflow verification matrix](workflow-verification-matrix.md).

How it was derived. The domain TV cases do not name operations, so each operation was assigned to the journey that uses it (from the service specification and the [demonstration path details](../05-experience/demo-path-screen-details.md)) and to the TV cases whose text describes behavior that operation performs. The assignment is a reviewable judgment, not an automatic result. A reviewer who disagrees should change the row and say why. Journey coverage means the VC-BW cases and AS scenarios listed for that journey below apply to the operation.

Coverage classes: Journey and TV (at least one TV case describes the behavior); Journey only (the journey cases cover it but no TV case describes the operation's own behavior, listed in the gaps section); Not yet mapped (no case found, none today). The levels are the ones in the test strategy: Owner rules, Persistence and concurrency, Collaboration and Integration. Every operation also needs a provider and consumer contract check. Milestones follow the test strategy exits (DEC-176).

## Journey coverage

| Journey | Title | VC-BW cases | AS scenarios that cite it |
| --- | --- | --- | --- |
| BW-001 | enter and explore a demonstration | VC-BW-001-01 to VC-BW-001-03 | AS-001, AS-003, AS-004, AS-005, AS-029 |
| BW-002 | register, recover access and prove order ownership | VC-BW-002-01 to VC-BW-002-03 | AS-006 |
| BW-003 | access staff work and administer the store | VC-BW-003-01 to VC-BW-003-03 | AS-007, AS-015 |
| BW-004 | discover a product and choose a variant | VC-BW-004-01 to VC-BW-004-03 | AS-002, AS-008 |
| BW-005 | prepare a basket and continue after sign-in | VC-BW-005-01 to VC-BW-005-03 | AS-009 |
| BW-006 | confirm a purchase and resolve payment | VC-BW-006-01 to VC-BW-006-03 | AS-010, AS-011, AS-012, AS-013, AS-014 |
| BW-007 | fulfill and track an original order | VC-BW-007-01 to VC-BW-007-03 | AS-016 |
| BW-008 | cancel all or part of a purchase | VC-BW-008-01 to VC-BW-008-04 | AS-017, AS-018 |
| BW-009 | return received items and inspect condition | VC-BW-009-01 to VC-BW-009-03 | AS-019, AS-020, AS-021, AS-022 |
| BW-010 | exchange inspected goods for a same-product variant | VC-BW-010-01 to VC-BW-010-04 | AS-023, AS-024, AS-025 |
| BW-011 | investigate non-delivery and resolve confirmed loss | VC-BW-011-01 to VC-BW-011-03 | AS-027 |
| BW-012 | prepare, approve and complete a refund | VC-BW-012-01 to VC-BW-012-03 | AS-026 |
| BW-013 | communicate actual business progress | VC-BW-013-01 to VC-BW-013-03 | AS-028 |

## SVC-001 Access

| OP | Operation | Journeys | TV cases | Coverage | Primary level | Milestone |
| --- | --- | --- | --- | --- | --- | --- |
| OP-ACC-001 | RegisterCustomer | BW-002 | TV-ACC-003, TV-ACC-013, TV-ACC-016 | Journey and TV | Owner rules | M2 |
| OP-ACC-002 | SignInCustomer | BW-002 | TV-ACC-003, TV-ACC-016, TV-ACC-017, TV-ACC-056, TV-ACC-070, TV-ACC-071, TV-ACC-072 | Journey and TV | Owner rules | M2 |
| OP-ACC-003 | RequestEmailProof | BW-002 | TV-ACC-007, TV-ACC-008, TV-ACC-009, TV-ACC-019, TV-ACC-025, TV-ACC-056 | Journey and TV | Owner rules | M4 |
| OP-ACC-004 | SubmitEmailProof | BW-002 | TV-ACC-009, TV-ACC-013, TV-ACC-019, TV-ACC-025, TV-ACC-056 | Journey and TV | Owner rules | M4 |
| OP-ACC-005 | ResetPassword | BW-002 | TV-ACC-019 | Journey and TV | Owner rules | M4 |
| OP-ACC-006 | GetAuthorizationContext | BW-001, BW-002, BW-003 | TV-ACC-004, TV-ACC-005, TV-ACC-012, TV-ACC-014, TV-ACC-017, TV-ACC-053 | Journey and TV | Owner rules | M2 |
| OP-ACC-007 | ValidateGuestOrderGrant | BW-002 | TV-ACC-007, TV-ACC-023 | Journey and TV | Owner rules | M4 |
| OP-ACC-008 | InviteStaff | BW-003 | TV-ACC-022 | Journey and TV | Owner rules | M2 |
| OP-ACC-009 | ActivateStaff | BW-003 | TV-ACC-020, TV-ACC-022, TV-ACC-064, TV-ACC-073 | Journey and TV | Owner rules | M2 |
| OP-ACC-010 | SignInStaff | BW-003 | TV-ACC-020, TV-ACC-052, TV-ACC-056, TV-ACC-072, TV-ACC-073 | Journey and TV | Owner rules | M2 |
| OP-ACC-011 | UseRecoveryCode | BW-003 | TV-ACC-024, TV-ACC-056 | Journey and TV | Persistence and concurrency | M2 |
| OP-ACC-012 | AuthorizeFactorRecovery | BW-003 | TV-ACC-026 | Journey and TV | Owner rules | M2 |
| OP-ACC-013 | ChangeStaffRole | BW-003 | TV-ACC-004, TV-ACC-053 | Journey and TV | Owner rules | M2 |
| OP-ACC-014 | SuspendStaff | BW-003 | TV-ACC-014, TV-ACC-053 | Journey and TV | Owner rules | M2 |
| OP-ACC-015 | RestoreStaff | BW-003 | TV-ACC-053 | Journey and TV | Owner rules | M2 |
| OP-ACC-016 | ListStaff | BW-003 | TV-ACC-004, TV-ACC-053 | Journey and TV | Owner rules | M2 |
| OP-ACC-017 | ValidateStaffAction | BW-003, BW-012 | TV-ACC-004, TV-ACC-012, TV-ACC-014, TV-ACC-028, TV-ACC-053 | Journey and TV | Owner rules | M2 |
| OP-ACC-018 | BindVisitPersonas | BW-001 | TV-ACC-005, TV-ACC-015, TV-ACC-029, TV-ACC-033 | Journey and TV | Collaboration | M2 |
| OP-ACC-019 | RetireVisitPersonas | BW-001 | TV-ACC-027, TV-ACC-057 | Journey and TV | Collaboration | M2 |
| OP-ACC-020 | SignOut | BW-002, BW-003 | TV-ACC-059, TV-ACC-066 | Journey and TV | Owner rules | M2 |
| OP-ACC-021 | ChangePassword | BW-002 | TV-ACC-060 | Journey and TV | Owner rules | M2 |
| OP-ACC-022 | ListSavedAddresses | BW-006 | TV-ACC-061 | Journey and TV | Owner rules | M4 |
| OP-ACC-023 | SaveAddress | BW-006 | TV-ACC-061, TV-ACC-069 | Journey and TV | Owner rules | M4 |
| OP-ACC-024 | RemoveSavedAddress | BW-006 | TV-ACC-061, TV-ACC-067 | Journey and TV | Owner rules | M4 |
| OP-ACC-025 | ListStaffAuditHistory | BW-003 | TV-ACC-062 | Journey and TV | Owner rules | M2 |
| OP-ACC-026 | UpdateSavedAddress | BW-006 | TV-ACC-061, TV-ACC-067, TV-ACC-069 | Journey and TV | Owner rules | M4 |

## SVC-009 After-sales

| OP | Operation | Journeys | TV cases | Coverage | Primary level | Milestone |
| --- | --- | --- | --- | --- | --- | --- |
| OP-AFT-001 | GetEligibleUnits | BW-009, BW-010 | TV-RET-001, TV-RET-002, TV-RET-015, TV-RET-019 | Journey and TV | Owner rules | M7 |
| OP-AFT-002 | SubmitReturnRequest | BW-009 | TV-RET-001, TV-RET-002, TV-RET-005, TV-RET-006, TV-RET-015, TV-RET-017, TV-RET-019, TV-RET-022 | Journey and TV | Owner rules | M7 |
| OP-AFT-003 | DecideReturnAuthorization | BW-009 | TV-RET-014, TV-RET-023, TV-RET-027, TV-RET-028, TV-RET-029, TV-RET-030, TV-ACC-004 | Journey and TV | Owner rules | M7 |
| OP-AFT-004 | RecordReturnHandover | BW-009 | TV-RET-020, TV-RET-027, TV-SHP-009 | Journey and TV | Owner rules | M7 |
| OP-AFT-005 | RecordReturnReceipt | BW-009 | TV-RET-007 | Journey and TV | Owner rules | M7 |
| OP-AFT-006 | RecordInspection | BW-009 | TV-RET-003, TV-RET-004, TV-RET-007, TV-RET-009, TV-RET-014 | Journey and TV | Owner rules | M7 |
| OP-AFT-007 | RecordResaleDecision | BW-009 | TV-RET-007, TV-RET-012, TV-RET-013, TV-RET-024, TV-INV-012 | Journey and TV | Collaboration | M7 |
| OP-AFT-008 | GetRefundEligibility | BW-009, BW-012 | TV-RET-008, TV-RET-010, TV-RET-011, TV-RET-021, TV-RFD-007, TV-RFD-008, TV-RFD-009 | Journey and TV | Collaboration | M7 |
| OP-AFT-009 | RequestExchange | BW-010 | TV-EXC-001, TV-EXC-002, TV-EXC-003, TV-RET-016 | Journey and TV | Owner rules | M7 |
| OP-AFT-010 | GetExchangeQuote | BW-010 | TV-EXC-004, TV-EXC-005, TV-EXC-006, TV-EXC-017, TV-EXC-018, TV-EXC-019, TV-EXC-020, TV-EXC-021 | Journey and TV | Collaboration | M7 |
| OP-AFT-011 | AcceptExchangeQuote | BW-010 | TV-EXC-004, TV-EXC-006, TV-EXC-007, TV-EXC-008, TV-EXC-010, TV-EXC-015, TV-EXC-020 | Journey and TV | Persistence and concurrency | M7 |
| OP-AFT-012 | SelectReplacementAlternative | BW-010 | TV-EXC-012 | Journey and TV | Owner rules | M7 |
| OP-AFT-013 | GetDeliveryRemedyOptions | BW-011 | TV-SHP-014, TV-SHP-017, TV-SHP-024 | Journey and TV | Collaboration | M7 |
| OP-AFT-014 | SelectDeliveryRemedy | BW-011 | TV-SHP-014, TV-SHP-015, TV-SHP-017, TV-SHP-024, TV-SHP-025 | Journey and TV | Persistence and concurrency | M7 |
| OP-AFT-015 | GetCase | BW-009, BW-010, BW-011, BW-013 | TV-RET-005, TV-RET-007, TV-EXC-021, TV-RET-026 | Journey and TV | Owner rules | M7 |
| OP-AFT-016 | ListCases | BW-009 | TV-RET-005, TV-RET-014, TV-EXC-021, TV-RET-026 | Journey and TV | Owner rules | M7 |
| OP-AFT-018 | InitializeVisitCases | BW-001 | TV-ACC-032 | Journey and TV | Collaboration | M2 |
| OP-AFT-019 | RetireVisitCases | BW-001 | TV-ACC-027 | Journey and TV | Collaboration | M2 |
| OP-AFT-020 | RequestCaseCorrection | BW-009 | TV-RET-023 | Journey and TV | Owner rules | M7 |
| OP-AFT-021 | DecideCaseCorrection | BW-009 | TV-RET-023 | Journey and TV | Owner rules | M7 |
| OP-AFT-022 | RecordReturnDropOff | BW-009 | TV-RET-027 | Journey and TV | Owner rules | M7 |
| OP-AFT-023 | SetReturnWarehouse | BW-009 | TV-RET-028, TV-RET-029 | Journey and TV | Owner rules | M7 |
| OP-AFT-024 | ListReturnPickups | BW-009 | TV-RET-028 | Journey and TV | Owner rules | M7 |
| OP-AFT-025 | RecordReturnCollection | BW-009 | TV-RET-028 | Journey and TV | Owner rules | M7 |
| OP-AFT-026 | ListReturnWarehouses | BW-009 | TV-RET-029 | Journey and TV | Owner rules | M7 |
| OP-AFT-027 | AddReturnWarehouse | BW-009 | TV-RET-029 | Journey and TV | Owner rules | M7 |
| OP-AFT-028 | ChangeReturnWarehouse | BW-009 | TV-RET-029 | Journey and TV | Owner rules | M7 |
| OP-AFT-029 | RemoveReturnWarehouse | BW-009 | TV-RET-029 | Journey and TV | Owner rules | M7 |
| OP-AFT-030 | SendFaultReplacement | BW-009 | TV-RET-030 | Journey and TV | Owner rules | M7 |

## SVC-005 Basket

| OP | Operation | Journeys | TV cases | Coverage | Primary level | Milestone |
| --- | --- | --- | --- | --- | --- | --- |
| OP-BSK-001 | GetBasket | BW-005 | TV-ACC-018, TV-ACC-045, TV-ACC-046 | Journey and TV | Owner rules | M3 |
| OP-BSK-002 | SetLineQuantity | BW-005 | TV-ACC-045, TV-ACC-046, TV-ACC-054, TV-ACC-065 | Journey and TV | Owner rules | M3 |
| OP-BSK-003 | RemoveLine | BW-005 | TV-ACC-045, TV-ACC-046 | Journey and TV | Owner rules | M3 |
| OP-BSK-004 | MergeGuestBasket | BW-005 | TV-ACC-018, TV-ACC-044, TV-ACC-045, TV-ACC-046, TV-ACC-047, TV-ACC-048, TV-ACC-049 | Journey and TV | Persistence and concurrency | M3 |
| OP-BSK-005 | GetMergeStatus | BW-005 | TV-ACC-047, TV-ACC-048, TV-ACC-050 | Journey and TV | Owner rules | M3 |
| OP-BSK-006 | RetryMerge | BW-005 | TV-ACC-048, TV-ACC-050 | Journey and TV | Persistence and concurrency | M3 |
| OP-BSK-007 | GetCheckoutInput | BW-005, BW-006 | TV-ACC-018, TV-ACC-046, TV-ACC-050, TV-CHK-001 | Journey and TV | Collaboration | M4 |
| OP-BSK-008 | ReleaseBasketAfterOrder | BW-006 | TV-ACC-055 | Journey and TV | Collaboration | M4 |
| OP-BSK-009 | InitializeVisitBaskets | BW-001 | TV-ACC-034 | Journey and TV | Collaboration | M2 |
| OP-BSK-010 | RetireVisitBaskets | BW-001 | TV-ACC-027 | Journey and TV | Collaboration | M2 |

## SVC-003 Catalog and discovery

| OP | Operation | Journeys | TV cases | Coverage | Primary level | Milestone |
| --- | --- | --- | --- | --- | --- | --- |
| OP-CAT-001 | GetProduct | BW-004 | TV-CAT-001, TV-CAT-005, TV-SRC-013, TV-SRC-019, TV-SRC-027 | Journey and TV | Owner rules | M3 |
| OP-CAT-002 | ListProducts | BW-004 | TV-CAT-004, TV-CAT-005, TV-SRC-001, TV-SRC-025, TV-SRC-027 | Journey and TV | Owner rules | M3 |
| OP-CAT-003 | GetVariantFacts | BW-004, BW-005, BW-006 | TV-CAT-001, TV-CAT-002, TV-CAT-003 | Journey and TV | Owner rules | M3 |
| OP-CAT-004 | SearchProducts | BW-004 | TV-SRC-001 to TV-SRC-026, TV-SRC-027 | Journey and TV | Owner rules | M3, M8 |
| OP-CAT-005 | ListCatalogForManagement | BW-003 | TV-CAT-006 | Journey and TV | Owner rules | M3 |
| OP-CAT-006 | CreateProductDraft | BW-003 | TV-CAT-006 | Journey and TV | Owner rules | M3 |
| OP-CAT-007 | EditProduct | BW-003 | TV-CAT-006 | Journey and TV | Owner rules | M3 |
| OP-CAT-008 | CreateOrEditVariant | BW-003 | TV-CAT-001, TV-CAT-004 | Journey and TV | Owner rules | M3 |
| OP-CAT-009 | SetVariantPrice | BW-003 | TV-CAT-003, TV-CHK-003, TV-CHK-004, TV-CHK-019 | Journey and TV | Owner rules | M3 |
| OP-CAT-010 | ActivateProductOrVariant | BW-003 | TV-CAT-006 | Journey and TV | Owner rules | M3 |
| OP-CAT-011 | ArchiveProductOrVariant | BW-003 | TV-CAT-006 | Journey and TV | Owner rules | M3 |
| OP-CAT-012 | RestoreProductOrVariant | BW-003 | TV-CAT-006 | Journey and TV | Owner rules | M3 |
| OP-CAT-013 | InitializeVisitCatalog | BW-001 | TV-ACC-032, TV-ACC-034 | Journey and TV | Collaboration | M2 |
| OP-CAT-014 | RetireVisitCatalog | BW-001 | TV-ACC-027 | Journey and TV | Collaboration | M2 |

## SVC-002 Demonstration

| OP | Operation | Journeys | TV cases | Coverage | Primary level | Milestone |
| --- | --- | --- | --- | --- | --- | --- |
| OP-DEM-001 | StartVisit | BW-001 | TV-ACC-035, TV-ACC-036, TV-ACC-038, TV-ACC-039, TV-ACC-040, TV-ACC-041 | Journey and TV | Collaboration | M2 |
| OP-DEM-002 | ResumeVisit | BW-001 | TV-ACC-017, TV-ACC-030, TV-ACC-037 | Journey and TV | Collaboration | M2 |
| OP-DEM-003 | GetVisitStatus | BW-001 | TV-ACC-035, TV-ACC-036 | Journey and TV | Collaboration | M2 |
| OP-DEM-004 | ValidateVisitScope | BW-001 | TV-ACC-005, TV-ACC-027, TV-ACC-034 | Journey and TV | Collaboration | M2 |
| OP-DEM-005 | SwitchPersona | BW-001 | TV-ACC-015, TV-ACC-033, TV-ACC-066 | Journey and TV | Collaboration | M2 |
| OP-DEM-006 | StartFresh | BW-001 | TV-ACC-027, TV-ACC-034 | Journey and TV | Collaboration | M2 |
| OP-DEM-007 | UpdateGuideProgress | BW-001 | TV-ACC-030, TV-ACC-031 | Journey and TV | Collaboration | M2 |
| OP-DEM-008 | GetGuide | BW-001 | TV-ACC-030, TV-ACC-031, TV-ACC-051 | Journey and TV | Collaboration | M2 |
| OP-DEM-010 | ListVisitPersonas | BW-001 | TV-ACC-015, TV-ACC-029, TV-ACC-032, TV-ACC-051 | Journey and TV | Collaboration | M2 |

## SVC-008 Fulfillment

| OP | Operation | Journeys | TV cases | Coverage | Primary level | Milestone |
| --- | --- | --- | --- | --- | --- | --- |
| OP-FUL-001 | GetDeliveryQuotes | BW-006 | TV-SHP-001, TV-SHP-002, TV-SHP-010, TV-CHK-016, TV-CHK-020, TV-SHP-026, TV-SHP-028 | Journey and TV | Owner rules | M4, M6 |
| OP-FUL-002 | ValidateDeliveryChoice | BW-006 | TV-SHP-003, TV-CHK-016, TV-CHK-035, TV-SHP-026 | Journey and TV | Owner rules | M4, M6 |
| OP-FUL-003 | ListFulfillmentQueue | BW-007 | TV-SHP-011, TV-SHP-029 | Journey and TV | Owner rules | M6 |
| OP-FUL-004 | GetFulfillmentOrder | BW-007, BW-008 | TV-SHP-006, TV-SHP-011, TV-CAN-002, TV-SHP-029 | Journey and TV | Owner rules | M6 |
| OP-FUL-005 | StartPacking | BW-007, BW-008 | TV-SHP-006, TV-SHP-012, TV-CAN-002, TV-CAN-004, TV-SHP-029 | Journey and TV | Owner rules | M6 |
| OP-FUL-006 | CreateTestShipment | BW-007 | TV-SHP-004, TV-SHP-011, TV-SHP-012, TV-SHP-029 | Journey and TV | Owner rules | M6 |
| OP-FUL-007 | RecordHandover | BW-007 | TV-SHP-012, TV-CAN-003, TV-CAN-004 | Journey and TV | Owner rules | M6 |
| OP-FUL-008 | ReceiveTrackingUpdate | BW-007 | TV-SHP-005, TV-SHP-012, TV-SHP-013, TV-NTF-003, TV-SHP-027 | Journey and TV | Integration | M6 |
| OP-FUL-009 | RequestCancellationGuard | BW-008 | TV-SHP-006, TV-CAN-002, TV-CAN-004 | Journey and TV | Collaboration | M7 |
| OP-FUL-010 | ResolveCancellationGuard | BW-008 | TV-SHP-006, TV-CAN-004 | Journey and TV | Collaboration | M7 |
| OP-FUL-011 | GetDeliveryEvidence | BW-009, BW-011 | TV-RET-001, TV-RET-002, TV-RET-017, TV-RET-019, TV-SHP-018, TV-SHP-019, TV-SHP-020 | Journey and TV | Owner rules | M7 |
| OP-FUL-012 | ReportNonDelivery | BW-011 | TV-SHP-008, TV-SHP-013, TV-SHP-018, TV-SHP-019, TV-SHP-020, TV-RET-018 | Journey and TV | Owner rules | M7 |
| OP-FUL-013 | RecordInvestigationFinding | BW-011 | TV-SHP-013, TV-SHP-014, TV-SHP-021, TV-SHP-024, TV-ACC-028 | Journey and TV | Owner rules | M7 |
| OP-FUL-014 | RecordLateArrivalReview | BW-011 | TV-SHP-022 | Journey and TV | Owner rules | M7 |
| OP-FUL-015 | GetInvestigation | BW-011 | TV-SHP-013, TV-SHP-021 | Journey and TV | Owner rules | M7 |
| OP-FUL-016 | AcceptReplacementShipment | BW-010, BW-011 | TV-EXC-008, TV-SHP-014, TV-SHP-017, TV-SHP-029 | Journey and TV | Collaboration | M7 |
| OP-FUL-017 | InitializeVisitFulfillment | BW-001 | TV-ACC-032 | Journey and TV | Collaboration | M2 |
| OP-FUL-018 | RetireVisitFulfillment | BW-001 | TV-ACC-027 | Journey and TV | Collaboration | M2 |
| OP-FUL-019 | RequestEvidenceCorrection | BW-009, BW-011 | TV-RET-023 | Journey and TV | Owner rules | M7 |
| OP-FUL-020 | DecideEvidenceCorrection | BW-009, BW-011 | TV-RET-023 | Journey and TV | Owner rules | M7 |
| OP-FUL-021 | ListCourierParcels | BW-007 | TV-SHP-030, TV-ACC-074 | Journey and TV | Owner rules | M6 |
| OP-FUL-022 | AcceptCourierParcel | BW-007 | TV-SHP-030, TV-SHP-031 | Journey and TV | Owner rules | M6 |
| OP-FUL-023 | RecordOutForDelivery | BW-007 | TV-SHP-030, TV-SHP-031 | Journey and TV | Owner rules | M6 |
| OP-FUL-024 | RecordFailedAttempt | BW-007 | TV-SHP-030, TV-SHP-031 | Journey and TV | Owner rules | M6 |
| OP-FUL-025 | RecordCourierDelivery | BW-007 | TV-SHP-030, TV-SHP-031 | Journey and TV | Owner rules | M6 |
| OP-FUL-026 | ListDeliveryCompanyMessages | BW-007 | TV-CHK-049 | Journey and TV | Owner rules | M6 |
| OP-FUL-027 | ListOrderDeliveryMessages | BW-007 | TV-CHK-049 | Journey and TV | Owner rules | M6 |
| OP-FUL-028 | CountParcelsByDeliveryCompany | BW-003 | TV-ACC-063 | Journey and TV | Owner rules | M6 |

## SVC-004 Inventory

| OP | Operation | Journeys | TV cases | Coverage | Primary level | Milestone |
| --- | --- | --- | --- | --- | --- | --- |
| OP-INV-001 | GetAvailability | BW-004, BW-006 | TV-INV-005, TV-INV-006, TV-CAT-001, TV-SRC-009 | Journey and TV | Owner rules | M3 |
| OP-INV-002 | AdmitAllocation | BW-006 | TV-INV-001, TV-INV-002, TV-INV-007, TV-CHK-002, TV-CHK-005, TV-CHK-029 | Journey and TV | Persistence and concurrency | M4 |
| OP-INV-003 | CommitAllocation | BW-006 | TV-CHK-008, TV-CHK-009, TV-INV-009 | Journey and TV | Persistence and concurrency | M4 |
| OP-INV-004 | ReleaseAllocation | BW-006, BW-008 | TV-INV-003, TV-INV-008, TV-CAN-008, TV-CAN-009 | Journey and TV | Persistence and concurrency | M4 |
| OP-INV-005 | ReleaseCommittedAllocation | BW-006, BW-008 | TV-CAN-004, TV-CAN-009, TV-CHK-010, TV-INV-009 | Journey and TV | Persistence and concurrency | M4 |
| OP-INV-006 | RecordAllocationProgression | BW-007 | TV-SHP-011, TV-SHP-012, TV-INV-013, TV-INV-017 | Journey and TV | Collaboration | M6 |
| OP-INV-007 | ReceiveStock | BW-003 | TV-INV-014 | Journey and TV | Owner rules | M3 |
| OP-INV-008 | CorrectStock | BW-003 | TV-INV-014 | Journey and TV | Owner rules | M3 |
| OP-INV-009 | RecordStockDiscrepancy | BW-003 | TV-INV-014 | Journey and TV | Owner rules | M3 |
| OP-INV-010 | ApplyResaleCredit | BW-009 | TV-INV-012, TV-RET-012, TV-RET-013 | Journey and TV | Owner rules | M7 |
| OP-INV-011 | RecordNonSaleableHold | BW-009 | TV-RET-024, TV-INV-018 | Journey and TV | Owner rules | M7 |
| OP-INV-012 | GetStockForManagement | BW-003 | TV-INV-004 | Journey and TV | Owner rules | M3 |
| OP-INV-014 | InitializeVisitStock | BW-001 | TV-INV-004 | Journey and TV | Collaboration | M2 |
| OP-INV-015 | RetireVisitStock | BW-001 | TV-ACC-027 | Journey and TV | Collaboration | M2 |
| OP-INV-016 | ListLowStock | BW-003 | TV-INV-015, TV-ACC-063 | Journey and TV | Owner rules | M3 |
| OP-INV-017 | ListStockAdjustments | BW-003 | TV-INV-016, TV-ACC-062 | Journey and TV | Owner rules | M3 |

## SVC-010 Notifications

| OP | Operation | Journeys | TV cases | Coverage | Primary level | Milestone |
| --- | --- | --- | --- | --- | --- | --- |
| OP-NTF-001 | ListInAppUpdates | BW-013 | TV-NTF-001, TV-NTF-004, TV-NTF-005, TV-NTF-008 | Journey and TV | Owner rules | M5 |
| OP-NTF-002 | GetCommercePreference | BW-013 | TV-NTF-008, TV-NTF-010 | Journey and TV | Owner rules | M5 |
| OP-NTF-003 | SetCommercePreference | BW-013 | TV-NTF-008, TV-NTF-009, TV-NTF-010, TV-NTF-011, TV-NTF-012 | Journey and TV | Owner rules | M5 |
| OP-NTF-004 | ListSampleInbox | BW-013 | TV-NTF-002, TV-ACC-021 | Journey and TV | Owner rules | M5 |
| OP-NTF-005 | GetSampleMessage | BW-013 | TV-NTF-002, TV-ACC-021 | Journey and TV | Owner rules | M5 |
| OP-NTF-006 | DeliverConfidentialMessage | BW-002, BW-003 | TV-ACC-009, TV-ACC-021, TV-ACC-025, TV-NTF-008 | Journey and TV | Owner rules | M5 |
| OP-NTF-008 | ReceiveChannelResult | BW-013 | TV-NTF-004, TV-NTF-006, TV-NTF-012, TV-NTF-013 | Journey and TV | Integration | M5 |
| OP-NTF-009 | InitializeVisitInbox | BW-001 | TV-NTF-002 | Journey and TV | Collaboration | M2 |
| OP-NTF-010 | RetireVisitInbox | BW-001 | TV-ACC-027, TV-ACC-057 | Journey and TV | Collaboration | M2 |

## SVC-006 Ordering and promotions

| OP | Operation | Journeys | TV cases | Coverage | Primary level | Milestone |
| --- | --- | --- | --- | --- | --- | --- |
| OP-ORD-001 | PrepareCheckoutReview | BW-006 | TV-CHK-001, TV-CHK-003, TV-CHK-016, TV-CHK-017, TV-CHK-018, TV-CHK-020, TV-CHK-028, TV-CHK-035, TV-INV-006, TV-SHP-026 | Journey and TV | Owner rules | M4 |
| OP-ORD-002 | EvaluatePromotionCode | BW-006 | TV-CHK-017, TV-CHK-021, TV-CHK-022, TV-CHK-028, TV-CHK-036 | Journey and TV | Owner rules | M4 |
| OP-ORD-003 | ConfirmPurchase | BW-006 | TV-CHK-002, TV-CHK-005, TV-CHK-006, TV-CHK-007, TV-CHK-013, TV-CHK-014, TV-CHK-015, TV-CHK-025, TV-CHK-029, TV-CHK-033, TV-CHK-034, TV-INV-007, TV-ACC-002 | Journey and TV | Persistence and concurrency | M4 |
| OP-ORD-004 | GetOrder | BW-006, BW-013 | TV-ACC-007, TV-ACC-008, TV-ACC-033, TV-CHK-004, TV-NTF-005, TV-CHK-042, TV-CHK-046, TV-CHK-047 | Journey and TV | Owner rules | M4 |
| OP-ORD-005 | ListOrders | BW-002, BW-013 | TV-ACC-033, TV-NTF-010, TV-CHK-042, TV-CHK-046, TV-CHK-047 | Journey and TV | Owner rules | M4 |
| OP-ORD-007 | LookupGuestOrderAssociation | BW-002 | TV-ACC-008 | Journey and TV | Owner rules | M4 |
| OP-ORD-008 | ListLinkableGuestOrders | BW-002 | TV-ACC-010 | Journey and TV | Owner rules | M4 |
| OP-ORD-009 | LinkGuestOrders | BW-002 | TV-ACC-010, TV-ACC-011, TV-ACC-023 | Journey and TV | Persistence and concurrency | M4 |
| OP-ORD-010 | ValidateOrderAccess | BW-002, BW-013 | TV-ACC-007, TV-ACC-033, TV-NTF-005, TV-RET-005 | Journey and TV | Owner rules | M4 |
| OP-ORD-011 | ClaimPurchaseUnits | BW-009, BW-010, BW-011 | TV-RET-006, TV-RET-015, TV-EXC-003, TV-SHP-025 | Journey and TV | Persistence and concurrency | M7 |
| OP-ORD-012 | FinalizePurchaseUnitClaim | BW-009, BW-010, BW-011, BW-012 | TV-RET-006, TV-SHP-015 | Journey and TV | Persistence and concurrency | M7 |
| OP-ORD-013 | ReleasePurchaseUnitClaim | BW-009, BW-010, BW-011 | TV-RET-015, TV-SHP-015 | Journey and TV | Persistence and concurrency | M7 |
| OP-ORD-014 | GetPurchaseEligibility | BW-008, BW-009 | TV-RET-015, TV-CAN-008, TV-SHP-011 | Journey and TV | Owner rules | M7 |
| OP-ORD-015 | RequestCancellation | BW-008 | TV-CAN-001, TV-CAN-002, TV-CAN-003, TV-CAN-008, TV-CAN-009, TV-CAN-010 | Journey and TV | Collaboration | M7 |
| OP-ORD-016 | DecideCancellationReview | BW-008 | TV-CAN-002, TV-CAN-004 | Journey and TV | Collaboration | M7 |
| OP-ORD-017 | GetCancellation | BW-008 | TV-CAN-005 | Journey and TV | Owner rules | M7 |
| OP-ORD-018 | CreatePromotion | BW-003 | TV-CHK-023, TV-CHK-037, TV-CHK-038 | Journey and TV | Owner rules | M4 |
| OP-ORD-019 | UpdatePromotion | BW-003 | TV-CHK-022, TV-CHK-023, TV-CHK-037, TV-CHK-038 | Journey and TV | Owner rules | M4 |
| OP-ORD-020 | SetPromotionStatus | BW-003 | TV-CHK-023, TV-CHK-037 | Journey and TV | Owner rules | M4 |
| OP-ORD-021 | ListPromotions | BW-003 | TV-CHK-023 | Journey and TV | Owner rules | M4 |
| OP-ORD-022 | InitializeVisitOrders | BW-001 | TV-ACC-032 | Journey and TV | Collaboration | M2 |
| OP-ORD-023 | RetireVisitOrders | BW-001 | TV-ACC-027 | Journey and TV | Collaboration | M2 |
| OP-ORD-024 | InitiateStaffCancellation | BW-008 | TV-CAN-004, TV-CAN-005, TV-CAN-006 | Journey and TV | Collaboration | M7 |
| OP-ORD-025 | GetOrderReceipt | BW-006, BW-013 | TV-CHK-040, TV-CHK-044 | Journey and TV | Owner rules | M4 |
| OP-ORD-026 | SearchOrders | BW-003 | TV-CHK-041, TV-CHK-045 | Journey and TV | Owner rules | M4 |
| OP-ORD-027 | GetOrderActivitySummary | BW-003 | TV-ACC-063, TV-ACC-068 | Journey and TV | Owner rules | M4 |
| OP-ORD-028 | ConfirmReceipt | BW-007, BW-013 | TV-CHK-043, TV-RET-025 | Journey and TV | Owner rules | M6 |
| OP-ORD-029 | ListCustomers | BW-003 | TV-CHK-051 | Journey and TV | Owner rules | M4 |
| OP-ORD-030 | GetCustomer | BW-003 | TV-CHK-051 | Journey and TV | Owner rules | M4 |

## SVC-007 Payments

| OP | Operation | Journeys | TV cases | Coverage | Primary level | Milestone |
| --- | --- | --- | --- | --- | --- | --- |
| OP-PAY-001 | InitiatePayment | BW-006 | TV-CHK-005, TV-CHK-006, TV-CHK-013, TV-CHK-015, TV-CHK-033 | Journey and TV | Persistence and concurrency | M4 |
| OP-PAY-002 | GetPaymentStatus | BW-006, BW-013 | TV-CHK-006, TV-CHK-015, TV-NTF-003 | Journey and TV | Owner rules | M4 |
| OP-PAY-004 | ReceiveProviderCallback | BW-006, BW-010, BW-012 | TV-CHK-009, TV-CHK-012, TV-CHK-015, TV-CHK-031, TV-CHK-032, TV-EXC-009, TV-RFD-003, TV-SHP-005, TV-ACC-027, TV-CHK-039 | Journey and TV | Integration | M4 |
| OP-PAY-005 | InitiateExtraPayment | BW-010 | TV-EXC-004, TV-EXC-007, TV-EXC-010, TV-EXC-011, TV-EXC-013 | Journey and TV | Persistence and concurrency | M7 |
| OP-PAY-006 | PrepareRefundProposal | BW-012 | TV-ACC-012, TV-ACC-014, TV-ACC-029, TV-RFD-001 to TV-RFD-010, TV-CAN-006, TV-RET-010 | Journey and TV | Collaboration | M7 |
| OP-PAY-007 | ReviseRefundProposal | BW-012 | TV-ACC-014, TV-RFD-004 | Journey and TV | Collaboration | M7 |
| OP-PAY-008 | ApproveRefundProposal | BW-012 | TV-ACC-012, TV-ACC-014, TV-ACC-029, TV-RFD-004, TV-CAN-006, TV-EXC-007 | Journey and TV | Persistence and concurrency | M7 |
| OP-PAY-009 | RejectRefundProposal | BW-012 | TV-ACC-014, TV-RFD-004 | Journey and TV | Collaboration | M7 |
| OP-PAY-012 | GetRefundProposal | BW-012, BW-013 | TV-CAN-005, TV-RFD-003, TV-RFD-011 | Journey and TV | Owner rules | M7 |
| OP-PAY-013 | ListRefundProposals | BW-012 | TV-ACC-012 | Journey and TV | Owner rules | M7 |
| OP-PAY-014 | RequestQualifiedCompensation | BW-006, BW-010 | TV-CHK-010, TV-CHK-011, TV-CHK-012, TV-CHK-032, TV-EXC-014, TV-EXC-016 | Journey and TV | Persistence and concurrency | M4 |
| OP-PAY-015 | GetRefundableCapacity | BW-012 | TV-RFD-003, TV-RFD-009 | Journey and TV | Collaboration | M7 |
| OP-PAY-016 | GetRefundProgress | BW-012, BW-013 | TV-CAN-005, TV-NTF-003 | Journey and TV | Collaboration | M7 |
| OP-PAY-017 | InitializeVisitPayments | BW-001 | TV-ACC-032 | Journey and TV | Collaboration | M2 |
| OP-PAY-018 | RetireVisitPayments | BW-001 | TV-ACC-027, TV-ACC-057 | Journey and TV | Collaboration | M2 |
| OP-PAY-019 | GetRefundOutcome | BW-012, BW-013 | TV-RFD-011, TV-CAN-005 | Journey and TV | Owner rules | M7 |
| OP-PAY-020 | GetPaymentProviders | BW-006 | TV-CHK-048 | Journey and TV | Owner rules | M4 |
| OP-PAY-021 | ChangePaymentProvider | BW-006 | TV-CHK-048 | Journey and TV | Owner rules | M4 |
| OP-PAY-022 | ListPaymentProviderMessages | BW-006 | TV-CHK-049 | Journey and TV | Owner rules | M4 |
| OP-PAY-023 | ListOrderPaymentMessages | BW-006 | TV-CHK-049 | Journey and TV | Owner rules | M4 |
| OP-PAY-024 | GetOrderPaymentProviders | BW-007 | TV-CHK-050 | Journey and TV | Owner rules | M4 |

## Coverage gaps

Operations whose behavior no TV case describes need a new case before their milestone exits, or a decision that journey coverage is enough.

None today. Every public operation has at least one TV case; the cases added with the owner decisions closed the ten earlier gaps. This says the behavior is described, not that it is tested.

Every other contract question that affects a case is in the [owner decision queue](../13-delivery/owner-decisions-needed.md) and the [contract review findings](../13-delivery/contract-review-findings.md). Update this matrix when a case is added, split or removed.
