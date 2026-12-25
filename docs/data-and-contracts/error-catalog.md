# Error catalog

Version 0.1 | October 2026 | Status: Proposed; the shared error codes and those of all ten services.

Counts: 102 errors

Every error response is `application/problem+json` with the code, an outcome class and a retryable flag. A response never contains secrets, proof codes or another customer's data. Another customer's or visit's record is reported as not found, never as forbidden. An unresolved outcome means the effect may or may not have happened: repeat the same operation or read its status, and never treat it as a failure. See [contract conventions](contract-conventions.md).

| ID | Title | HTTP | Outcome | Retryable | Rule | Meaning |
| --- | --- | --- | --- | --- | --- | --- |
| ERR-CMN-001 | Unauthenticated | 401 | Denied | no | BR-005 | No valid credential for this operation. |
| ERR-CMN-002 | Forbidden | 403 | Denied | no | BR-008 | The caller's role or scope does not permit this action. |
| ERR-CMN-003 | NotFound | 404 | Denied | no | BR-010 | The record does not exist or the caller may not know it exists. Used for another customer's or visit's record. |
| ERR-CMN-004 | InvalidRequest | 400 | Rejected | no | none | The request does not match the contract. |
| ERR-CMN-005 | OperationIdConflict | 409 | Conflict | no | none | The operation identity was already used with different terms. No second effect occurs. |
| ERR-CMN-006 | RevisionConflict | 409 | Conflict | yes | none | The expected revision is stale. Reload and decide again. |
| ERR-CMN-007 | Unavailable | 503 | Unavailable | yes | BR-044 | The service or a dependency cannot serve this now. No effect is implied. |
| ERR-CMN-008 | VisitNotActive | 403 | Denied | no | BR-011 | The demonstration visit is expired or retired. |
| ERR-CMN-009 | OutcomeUnresolved | 202 | Unresolved | yes | BR-019 | The effect may or may not have happened. Repeat the same operation or read its status. Never treat this as failure. |
| ERR-CMN-010 | RateLimited | 429 | Rejected | yes | BR-063 | Too many requests. Retry after the stated delay. |
| ERR-ACC-013 | AddressLimitReached | 422 | Rejected | no | none | The account already has five saved addresses. Remove one first. |
| ERR-ACC-014 | PasswordNotAccepted | 422 | Rejected | no | BR-005 | The new password does not meet the password rule or equals the current one. Nothing changed. |
| ERR-ACC-015 | ExistingAccountProofRequired | 422 | Rejected | no | BR-005 | An account already uses this email. Prove its password once to connect external sign-in. Nothing was created or connected. |
| ERR-CMN-011 | CallbackRejected | 401 | Denied | no | BR-073 | The callback evidence could not be trusted: it did not arrive through the authenticated adapter, or its association or replay check failed. No business effect occurred. |
| ERR-ORD-001 | TermsChanged | 409 | Conflict | no | BR-016 | The reviewed terms differ from the current authoritative terms. Review again before confirming. |
| ERR-ORD-002 | BasketMergeUnresolved | 422 | Rejected | no | BR-015 | Account checkout is blocked while the basket merge is unresolved. |
| ERR-ORD-003 | EmailNotVerified | 422 | Rejected | no | BR-005 | Account checkout and guest-order linking need a verified account email. |
| ERR-ORD-004 | StockUnavailable | 422 | Rejected | no | BR-017 | At least one line cannot be admitted. The whole attempt is rejected, nothing is charged and no partial hold remains. |
| ERR-ORD-005 | PromotionRejected | 422 | Rejected | no | BR-023 | The code is unknown, inactive, outside its dates, below its minimum, has no eligible items or has no capacity left. |
| ERR-ORD-006 | DestinationOutOfRegion | 422 | Rejected | no | BR-025 | The destination is outside the contiguous US and DC. |
| ERR-ORD-007 | DeliveryQuoteChanged | 409 | Conflict | no | BR-016 | The selected delivery quote is no longer valid or changed price. Review again. |
| ERR-ORD-008 | AdmissionDeadlineExpired | 409 | Conflict | no | BR-018 | The fixed admission deadline passed. An expired hold is never revived. |
| ERR-ORD-009 | OrderClosed | 422 | Rejected | no | BR-019 | The order was closed after a definitive decline and cannot take another payment. Start a new checkout. |
| ERR-ORD-010 | UnitsNotEligible | 422 | Rejected | no | BR-028 | The requested units exceed what remains eligible for this purpose. |
| ERR-ORD-011 | ClaimConflict | 409 | Conflict | no | BR-032 | An active or resolved claim already covers some of these units. |
| ERR-ORD-012 | CancellationTooLate | 422 | Rejected | no | BR-027 | The parcel was handed over. Use the return or delivery-problem route. |
| ERR-ORD-013 | GuestAccessRevoked | 403 | Denied | no | BR-006 | The order is linked to an account. Sign in to the owning account. |
| ERR-ORD-014 | LinkNotEligible | 422 | Rejected | no | BR-006 | The order is already linked, belongs to another owner or does not match the verified email. |
| ERR-ORD-015 | PromotionLimitBelowUse | 422 | Rejected | no | BR-055 | A limit below consumed plus held uses is not allowed. |
| ERR-ORD-016 | CancellationNotPending | 409 | Conflict | no | BR-027 | The cancellation is not awaiting a decision. |
| ERR-ORD-017 | DeliveryNotRecorded | 422 | Rejected | no | BR-083 | Receipt can be confirmed only after the carrier's delivery is recorded. Nothing was changed. |
| ERR-ORD-018 | ReceiptNotAvailable | 422 | Rejected | no | BR-084 | The receipt is available once the purchase is ready: payment verified or no payment required. Nothing was changed. |
| ERR-INV-001 | InsufficientStock | 422 | Rejected | no | BR-017 | Available quantity is below the requested quantity for at least one line. The response lists the lines. |
| ERR-INV-002 | AllocationExpired | 409 | Conflict | no | BR-018 | The hold reached its fixed deadline. A late commit cannot revive it. |
| ERR-INV-003 | AllocationStateInvalid | 409 | Conflict | no | BR-018 | The allocation is not in a state that allows this operation, for example releasing a committed allocation as unused. |
| ERR-INV-004 | StockWouldGoNegative | 422 | Rejected | no | BR-048 | The change would create negative saleable availability. |
| ERR-INV-005 | CommitmentsProtected | 422 | Rejected | no | BR-048 | The change would release another order's commitment. Record a discrepancy instead. |
| ERR-INV-006 | UnknownSku | 422 | Rejected | no | BR-003 | The variant does not exist in this scope. |
| ERR-PAY-001 | AmountMismatch | 422 | Rejected | no | BR-019 | Amount or currency differs from the accepted total of the order. |
| ERR-PAY-002 | PaymentClosed | 409 | Conflict | no | BR-019 | The payment was definitively declined. A new order is needed. |
| ERR-PAY-003 | SelfApprovalDenied | 403 | Denied | no | BR-040 | The approver is the preparer or is not a different administrator. |
| ERR-PAY-004 | ProposalRevisionStale | 409 | Conflict | yes | BR-040 | Approval must name the current proposal revision. |
| ERR-PAY-005 | ExceedsRefundableCapacity | 422 | Rejected | no | BR-067 | A funding payment has less refundable value than the proposal needs. |
| ERR-PAY-006 | NotEligibleForRefund | 422 | Rejected | no | BR-040 | The eligibility reference does not cover these components. |
| ERR-PAY-007 | DestinationNotPermitted | 422 | Rejected | no | BR-067 | Refunds go only to the original test payment. A caller-chosen destination or store credit is refused. |
| ERR-PAY-008 | CompensationNotQualified | 422 | Rejected | no | BR-020 | The case is not one of the accepted qualifying exceptions or lacks independent evidence. |
| ERR-PAY-009 | CallbackInvalid | 401 | Denied | no | BR-019 | Origin, association, amount, currency or replay check failed. Nothing was recorded. |
| ERR-PAY-010 | ProposalNotApproved | 409 | Conflict | no | BR-040 | The proposal is not in the approved state for this step. |
| ERR-PAY-011 | ProviderNotReady | 422 | Rejected | no | BR-019 | The payment provider is unknown or not set up (DEC-232). |
| ERR-PAY-012 | ProviderAlreadyActive | 409 | Conflict | no | BR-019 | This provider already takes new payments (DEC-232). |
| ERR-ACC-001 | ProofInvalid | 422 | Rejected | no | BR-006 | The code is wrong, expired, already used or for another purpose. Nothing is granted. |
| ERR-ACC-002 | ProofAttemptsExhausted | 422 | Rejected | no | BR-063 | Five wrong attempts invalidated the code. Request a new one. |
| ERR-ACC-003 | ResendTooSoon | 429 | Rejected | yes | BR-063 | A code was requested too recently or too often. Retry after the stated delay. |
| ERR-ACC-004 | RegistrationNotAccepted | 422 | Rejected | no | BR-005 | The registration could not be completed. The response does not reveal whether the email already exists. |
| ERR-ACC-005 | CredentialsInvalid | 401 | Denied | no | BR-005 | Sign-in failed. The response does not say which part was wrong. |
| ERR-ACC-006 | SignInThrottled | 429 | Rejected | yes | BR-063 | Too many failed sign-ins. Further attempts are delayed, up to fifteen minutes, with no indefinite lockout. |
| ERR-ACC-007 | StaffFactorRequired | 403 | Denied | no | BR-007 | Normal staff access needs the password and an authenticator code, or external evidence of both. A password alone grants nothing. |
| ERR-ACC-008 | InvitationInvalid | 422 | Rejected | no | BR-063 | The invitation is expired, revoked, replaced or already used. |
| ERR-ACC-009 | SelfChangeDenied | 403 | Denied | no | BR-049 | A staff member cannot change their own role or suspension. |
| ERR-ACC-010 | LastAdministratorProtected | 422 | Rejected | no | BR-049 | The change would leave no active administrator. |
| ERR-ACC-011 | RecoveryCodeInvalid | 422 | Rejected | no | BR-007 | The recovery code is unknown or already used. |
| ERR-ACC-012 | RecoveryNotAuthorized | 403 | Denied | no | BR-007 | Factor recovery must be authorized by a different administrator after identity checks. |
| ERR-DEM-001 | ServiceBusy | 503 | Unavailable | yes | BR-044 | A new visit cannot start yet. Retry; there is no waiting queue. |
| ERR-DEM-002 | InitializationIncomplete | 409 | Conflict | yes | BR-044 | The visit is not ready because an owner has not finished initializing its records. |
| ERR-DEM-003 | PersonaNotInVisit | 403 | Denied | no | BR-010 | The persona does not belong to this visit. |
| ERR-DEM-004 | ConfirmationRequired | 422 | Rejected | no | BR-011 | Start fresh needs an explicit confirmation. |
| ERR-DEM-005 | GuideStepUnknown | 422 | Rejected | no | BR-009 | The guide step does not exist. |
| ERR-CAT-001 | LifecycleTransitionInvalid | 422 | Rejected | no | BR-047 | The change is not allowed from the current state. Draft becomes active, active becomes archived, archived is restored to active. |
| ERR-CAT-002 | ActiveParentRequired | 422 | Rejected | no | BR-047 | A variant can be offered only under an active product. |
| ERR-CAT-003 | PriceInvalid | 422 | Rejected | no | BR-003 | A price must be a positive whole number of cents. |
| ERR-CAT-004 | DuplicateVariant | 409 | Conflict | no | BR-003 | A variant with this identifier already exists. |
| ERR-BSK-001 | UnknownVariant | 422 | Rejected | no | BR-015 | The variant does not exist or is not offered, so it cannot be added. An existing line is never removed silently. |
| ERR-BSK-002 | MergeSourceChanged | 409 | Conflict | yes | BR-014 | The guest basket changed during the merge. Retry the same merge; nothing was applied twice. |
| ERR-BSK-003 | MergeNotPending | 409 | Conflict | no | BR-014 | There is no unresolved merge to retry. |
| ERR-FUL-001 | PhaseConflict | 409 | Conflict | no | BR-027 | The fulfillment phase no longer allows this action. The recorded milestone wins over a stale page. |
| ERR-FUL-002 | GuardActive | 409 | Conflict | yes | BR-027 | A cancellation guard is active, so packing and handover wait for its resolution. |
| ERR-FUL-003 | ShipmentNotPrepared | 422 | Rejected | no | BR-026 | Handover needs a prepared parcel. A label alone is not dispatch. |
| ERR-FUL-004 | RegionNotSupported | 422 | Rejected | no | BR-025 | The destination is outside the contiguous US and DC. The simulator does not widen the region. |
| ERR-FUL-005 | ReportWindowClosed | 422 | Rejected | no | BR-041 | The report is later than delivery plus 30 elapsed days, or handover plus 60 when no delivery is recorded. |
| ERR-FUL-006 | EvidenceRequired | 422 | Rejected | no | BR-041 | A finding needs at least one evidence reference. A report alone confirms nothing. |
| ERR-FUL-007 | ReplacementNotEligible | 422 | Rejected | no | BR-042 | Not every gate for a replacement shipment holds yet. |
| ERR-FUL-008 | TrackingEvidenceStale | 409 | Conflict | no | BR-026 | An older tracking fact cannot overwrite newer evidence. It was not applied. |
| ERR-FUL-009 | CorrectionNotAuthorized | 403 | Denied | no | BR-062 | A correction must be decided by an administrator other than its requester. |
| ERR-AFT-001 | RequestOutsideWindow | 422 | Rejected | no | BR-030 | The request is later than recorded delivery plus 30 elapsed days. No discretionary exception exists. |
| ERR-AFT-002 | NoDeliveryRecorded | 422 | Rejected | no | BR-030 | A return needs a recorded delivery. Missing parcels use the delivery-problem route. |
| ERR-AFT-003 | HandoverWindowMissed | 422 | Rejected | no | BR-033 | Carrier handover was not recorded within 14 days of authorization. |
| ERR-AFT-004 | InspectionRequired | 409 | Conflict | no | BR-036 | This step needs a passed inspection first. |
| ERR-AFT-005 | ResaleAlreadyDecided | 409 | Conflict | no | BR-035 | A resale decision was already recorded for these units. Stock is credited once. |
| ERR-AFT-006 | NotSameProduct | 422 | Rejected | no | BR-036 | A replacement must be a variant of the same product. |
| ERR-AFT-007 | ReplacementUnavailable | 422 | Rejected | no | BR-038 | The replacement cannot be admitted. Choose another same-product variant or an eligible refund. |
| ERR-AFT-008 | QuoteNoLongerValid | 409 | Conflict | no | BR-037 | The quote changed, its fifteen-minute validity ended or its hold expired. Review a new quote. |
| ERR-AFT-009 | CaseStateInvalid | 409 | Conflict | no | BR-033 | The case is not in a state that allows this operation. |
| ERR-AFT-010 | RemedyAlreadyChosen | 409 | Conflict | no | BR-061 | A remedy already covers these units. One entitlement is never both replaced and refunded. |
| ERR-AFT-011 | DeadlineNotExtendable | 422 | Rejected | no | BR-057 | A correction or request cannot extend a deadline or waive a condition. |
| ERR-AFT-012 | CorrectionNotAuthorized | 403 | Denied | no | BR-062 | A correction must be decided by an administrator other than its requester. |
| ERR-AFT-013 | WarehouseUnknown | 422 | Rejected | no | BR-033 | A drop-off needs a warehouse from the current list (DEC-230). |
| ERR-AFT-014 | LastWarehouse | 409 | Conflict | no | BR-033 | The last warehouse cannot be removed (DEC-230). |
| ERR-AFT-015 | WarehouseNameTaken | 409 | Conflict | no | BR-033 | Another warehouse already has this name (DEC-230). |
| ERR-AFT-016 | ReplacementAvailable | 409 | Conflict | no | BR-034 | The faulty item is in stock, so a replacement is authorized instead of a refund (DEC-231). |
| ERR-NTF-001 | PreferenceScopeDenied | 403 | Denied | no | BR-058 | The caller may not change this preference. Staff and other personas have no override. |
| ERR-NTF-002 | RecipientNotAuthorized | 403 | Denied | no | BR-043 | The recipient is not authorized for this message, so nothing is sent. |
| ERR-NTF-003 | MessageKindInvalid | 422 | Rejected | no | BR-043 | The message reference is not a confidential message. |
