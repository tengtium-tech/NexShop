# Data dictionary

Version 0.1 | October 2026 | Status: Proposed; generated from the OpenAPI component schemas. The UBL column is a provisional semantic reference to UBL 2.4 (DEC-144) and claims no document conformance.

Counts: 258 schemas, 989 fields

Shared definitions (money, quantity, identifiers, address, problem details) are in [common.json](schemas/common.json). Money is whole US cents, times are UTC and identifiers are opaque. Events are in the [event catalog](event-catalog.md).

## SVC-001 Access and identity

### RegistrationRequest

Register a normal customer account. It starts unverified.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| email | string | yes | Email address. |  |
| password | string | yes | Password. Never stored in clear and never logged. |  |
| display_name | string | yes | Name shown in the store. |  |

### Account

A customer account.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| account_id | Identifier | yes | Account identifier. | cac:AccountingCustomerParty/cac:Party/cac:PartyIdentification/cbc:ID |
| email | string | yes | Email address. | cac:Party/cac:Contact/cbc:ElectronicMail |
| email_verified | boolean | yes | True after the account email was verified. |  |
| created_at | Timestamp | yes | Creation instant. |  |
| outcome | Outcome | yes | Outcome class. |  |
| revision | Revision | yes | Account revision. |  |

### CustomerSignInRequest

Email and password sign-in.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| email | string | yes | Email address. |  |
| password | string | yes | Password. Never stored in clear and never logged. |  |

### CustomerExternalSignInRequest

External customer sign-in. Creates a customer account on first use.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| external_proof | string | yes | Single-use evidence of a completed external sign-in. The protocol belongs to the implementation branch. Confidential: never logged or published. | confidential, never logged |
| existing_account_password | string | no | Password of the existing account with the same email. Sent only to connect that account. Never stored in clear and never logged. |  |

### StaffSignInRequest

Password plus authenticator code. Both are required before any staff work is available.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| email | string | yes | Email address. |  |
| password | string | yes | Password. Never stored in clear and never logged. |  |
| authenticator_code | string | yes | Six-digit authenticator code. Its acceptance window belongs to the branch security profile (DEC-190); the email-proof lifetime does not define it. |  |

### StaffExternalSignInRequest

External staff sign-in. The evidence must show that both factors were completed.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| external_proof | string | yes | Single-use evidence of a completed external sign-in. The protocol belongs to the implementation branch. Confidential: never logged or published. | confidential, never logged |

### Session

An authenticated session with its idle and absolute limits.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| session_id | Identifier | yes | Session identifier. |  |
| subject_id | Identifier | yes | Account or staff identifier. |  |
| role | one of customer, operations, administrator | yes | Role of the subject. |  |
| access_token | string | yes | Bearer token for later calls. Confidential: shown once, never logged or published. | confidential, never logged |
| idle_expires_at | Timestamp | yes | Instant after which inactivity ends the session. |  |
| absolute_expires_at | Timestamp | yes | Instant after which the session ends regardless of activity. |  |
| visit_id | Identifier or null | yes | Visit of a demonstration persona, null for normal sign-in. |  |

### EmailProofRequest

Request a purpose-bound proof. The response never reveals whether the email or order exists.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| purpose | one of account_verification, password_recovery, guest_order_access | yes | What the proof is for. |  |
| email | string or null | yes | Account email for account purposes, null for a guest order. |  |
| order_reference | OrderReference or null | yes | Order reference for a guest order, null otherwise. The code goes only to the stored order email. |  |

### EmailProofAccepted

Generic acknowledgement of a proof request.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| accepted | constant True | yes | Always true when the request was well formed. |  |
| resend_available_at | Timestamp | yes | Earliest instant for another request, at least sixty seconds ahead. |  |
| outcome | Outcome | yes | Outcome class. |  |

### EmailProofSubmission

Submit a proof for its purpose.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| purpose | one of account_verification, password_recovery, guest_order_access | yes | What the proof is for. |  |
| email | string or null | yes | Account email for account purposes, null for a guest order. |  |
| order_reference | OrderReference or null | yes | Order reference for a guest order, null otherwise. |  |
| code | string | yes | Six-digit single-use code, valid for ten minutes. |  |

### ReplayedOutcome

Recorded outcome of a repeated command that carries a secret. It never repeats a consumed proof, a recovery result or a session credential (BR-074).

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| outcome | one of AlreadyApplied | yes | Outcome class of a repeat. |  |
| next_step | one of sign_in_again, request_new_code, request_factor_recovery | yes | What the caller does next. A staff member who lost their recovery codes asks a different administrator for factor recovery. |  |
| recorded_at | Timestamp | yes | When the original command was recorded. |  |

### ProofOutcome

Either the proof result or, for a repeat, the recorded outcome without a second grant.

One of: ProofResult or ReplayedOutcome.

### RecoveryOutcome

Either the recovery result or, for a repeat, the recorded outcome without consuming a second code.

One of: RecoveryCodeResult or ReplayedOutcome.

### ProofResult

Result of a proof. The grant is limited to its purpose.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| purpose | one of account_verification, password_recovery, guest_order_access | yes | What the proof was for. |  |
| verified | boolean | yes | True when the proof was valid and has now been consumed. |  |
| grant_id | Identifier or null | yes | Identifier of a guest-order or password-reset grant, null for account verification. |  |
| grant_token | string or null | yes | Bearer grant for the stated purpose only. Confidential: shown once, never logged or published. | confidential, never logged |
| grant_expires_at | Timestamp or null | yes | When the grant ends, null when none was issued. |  |
| order_id | Identifier or null | yes | Order a guest grant opens, null otherwise. |  |
| outcome | Outcome | yes | Outcome class. |  |

### PasswordResetRequest

Reset a password with a recovery grant.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| grant_token | string | yes | Recovery grant from a valid proof. Confidential: shown once, never logged or published. | confidential, never logged |
| new_password | string | yes | Password. Never stored in clear and never logged. |  |

### PasswordResetResult

Result of a reset. All sessions of the account end (DEC-172).

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| sessions_ended | constant True | yes | Always true after a successful reset. |  |
| outcome | Outcome | yes | Outcome class. |  |

### AuthorizationLookup

Whose context to resolve.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| subject_id | Identifier | yes | Account, staff or persona identifier. |  |
| visit_id | Identifier or null | yes | Visit to scope the lookup, null for normal operation. |  |

### AuthorizationContext

Identity facts for an owning service's own checks. It grants nothing by itself.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| subject_id | Identifier | yes | Subject. |  |
| role | one of guest, customer, operations, administrator | yes | Role. |  |
| email_verified | boolean | yes | Account email verification state. |  |
| staff_state | one of invited, active, suspended or null | yes | Staff state, null for a customer. |  |
| visit_id | Identifier or null | yes | Visit of the persona, null otherwise. |  |
| persona_id | Identifier or null | yes | Persona, null for normal identities. |  |

### GuestGrantCheckRequest

Check a guest grant for an order.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| grant_id | Identifier | yes | Guest grant. |  |
| order_id | Identifier | yes | Order. |  |

### GuestGrantCheck

Current decision, using the order's association version from Ordering.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| allowed | boolean | yes | False when the order is linked or the grant is stale. |  |
| association_version | integer | yes | Association version used for the decision. |  |

### InvitationRequest

Invite a staff member with a role.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| email | string | yes | Email address. |  |
| role | one of operations, administrator | yes | Selected role. |  |

### Invitation

A staff invitation. The code goes out only through the confidential delivery path.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| invitation_id | Identifier | yes | Invitation identifier. |  |
| email | string | yes | Email address. |  |
| role | one of operations, administrator | yes | Selected role. |  |
| expires_at | Timestamp | yes | Twenty-four hours after issue. |  |
| status | one of issued, accepted, expired, replaced, revoked | yes | Status. |  |
| outcome | Outcome | yes | Outcome class. |  |
| revision | Revision | yes | Revision. |  |

### ActivationRequest

Accept an invitation: set a password and prove the authenticator.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| invitation_code | string | yes | Code from the invitation. Confidential: shown once, never logged or published. | confidential, never logged |
| email | string | yes | Email address. |  |
| password | string | yes | Password. Never stored in clear and never logged. |  |
| authenticator_code | string | yes | Six-digit authenticator code. Its acceptance window belongs to the branch security profile (DEC-190); the email-proof lifetime does not define it. |  |

### ExternalActivationRequest

Accept an invitation with external staff sign-in instead of a password and authenticator.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| invitation_code | string | yes | Code from the invitation. Confidential: shown once, never logged or published. | confidential, never logged |
| external_proof | string | yes | Single-use evidence of a completed external sign-in. The protocol belongs to the implementation branch. Confidential: never logged or published. | confidential, never logged |

### ActivationResult

Staff access is active. Recovery codes are shown once, and only when NexShop holds the factors.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| staff_id | Identifier | yes | Staff identifier. |  |
| role | one of operations, administrator | yes | Role. |  |
| recovery_codes | list of string | no | Ten single-use recovery codes. Always present for password and authenticator activation; absent for external staff sign-in. Confidential: shown once, never logged or published. | confidential, never logged |
| outcome | Outcome | yes | Outcome class. |  |

### RecoveryCodeUse

Use a recovery code. It does not replace the password.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| email | string | yes | Email address. |  |
| password | string | yes | Password. Never stored in clear and never logged. |  |
| recovery_code | string | yes | Single-use recovery code. |  |

### RecoveryCodeResult

A recovery code was consumed. Fresh enrollment is required.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| re_enrollment_required | constant True | yes | Always true. |  |
| enrollment_token | string | yes | Token for enrolling a new authenticator. Confidential: shown once, never logged or published. | confidential, never logged |
| outcome | Outcome | yes | Outcome class. |  |

### FactorRecoveryRequest

A different administrator authorizes new enrollment after identity checks.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| identity_checks | list of string | yes | Identity checks performed, recorded without secrets. |  |
| reason | string | yes | Why the factor was lost. |  |

### FactorRecovery

Authorized factor recovery.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| staff_id | Identifier | yes | Staff member. |  |
| authorized_by | Identifier | yes | Authorizing administrator. |  |
| enrollment_expires_at | Timestamp | yes | When the new enrollment offer ends. |  |
| outcome | Outcome | yes | Outcome class. |  |

### RoleChangeRequest

New role for another staff member.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| role | one of operations, administrator | yes | New role. |  |

### SuspensionRequest

Suspend another staff member.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| reason | string | yes | Recorded reason. |  |

### StaffMember

A staff identity.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| staff_id | Identifier | yes | Staff identifier. |  |
| email | string | yes | Email address. |  |
| role | one of operations, administrator | yes | Role. |  |
| state | one of invited, active, suspended | yes | Access state. |  |
| revision | Revision | yes | Staff revision. |  |
| outcome | Outcome | yes | Outcome class. |  |

### StaffPage

A page of staff.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| items | list of StaffMember | yes | Staff. |  |
| next_cursor | string | yes | Cursor for the next page, empty at the end. |  |

### StaffActionCheckRequest

Ask whether a staff identity may perform an action now.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| staff_id | Identifier | yes | Staff identity. |  |
| permission | string | yes | Permission code from the permission catalog. |  |

### StaffActionCheck

Current decision. Owners call this at consequential actions and do not trust a cached role.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| allowed | boolean | yes | True when the identity is active with a role that permits the action. |  |
| role | one of operations, administrator | yes | Current role. |  |
| state | one of invited, active, suspended | yes | Current state. |  |

### VisitPersonasRequest

Bind the visit's synthetic identities.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| scenario_pack | string | yes | Scenario pack identifier. |  |

### VisitPersonas

The five synthetic identities of a visit.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| visit_id | Identifier | yes | Visit. |  |
| personas | list of object | yes | Two customers, one operations and two administrators. |  |
| outcome | Outcome | yes | Outcome class. |  |

### VisitScopeRequest

Initialize or retire this service's records for one visit.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| scenario_pack | string | yes | Scenario pack identifier. |  |

### VisitScopeResult

Result of a visit-scope operation.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| visit_id | Identifier | yes | Visit identifier. |  |
| state | one of initialized, already_initialized, retired, already_retired | yes | State of this service's records for the visit. |  |
| records | integer | yes | Records created or retired. |  |
| outcome | Outcome | yes | Outcome class. |  |

### SignOutResult

Result of ending the current session.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| outcome | one of Applied | yes | Outcome class. |  |
| ended_at | Timestamp | yes | When the session ended. |  |

### PasswordChangeRequest

Change the signed-in customer's password. Other sessions of the account end.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| current_password | string | yes | Password. Never stored in clear and never logged. |  |
| new_password | string | yes | Password. Never stored in clear and never logged. |  |

### PasswordChangeResult

Result of a password change.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| sessions_ended | integer | yes | Other sessions of the account that were ended. |  |
| outcome | Outcome | yes | Outcome class. |  |

### SavedAddress

A saved delivery address. Saving never changes an accepted order's address.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| address_id | Identifier | yes | Saved address identifier. |  |
| label | string | yes | Short customer label. |  |
| address | Address | yes | Saved delivery address inside the contiguous US or DC. |  |
| is_default | boolean | yes | Whether the customer chose it as the default, so checkout offers it first. The system never sets a default by itself (DEC-212). At most one address is the default. |  |
| revision | Revision | yes | Revision of the saved address, used to guard an update or removal. |  |

### SavedAddressList

The customer's saved addresses.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| items | list of SavedAddress | yes | Saved addresses, at most five. |  |

### UpdateAddressRequest

Change one saved address or make it the default. Fields left out stay as they are.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| label | string | no | New short customer label. |  |
| address | Address | no | Saved delivery address inside the contiguous US or DC. |  |
| make_default | boolean | no | Make this the default address. The previous default stops being the default. |  |

### SaveAddressRequest

Save a delivery address.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| label | string | yes | Short customer label. |  |
| address | Address | yes | Saved delivery address inside the contiguous US or DC. |  |
| make_default | boolean | yes | Whether this becomes the default address. Without it the new address is not the default, even when it is the first or the latest one saved (DEC-212). |  |

### SavedAddressRemoval

Result of removing a saved address.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| address_id | Identifier | yes | Removed address. |  |
| outcome | one of Applied, AlreadyApplied | yes | Outcome class. |  |

### AuditEntry

One recorded staff-access action. It never contains secrets, codes or proof.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| entry_id | Identifier | yes | Entry identifier. |  |
| occurred_at | Timestamp | yes | When it was recorded. |  |
| actor | Identifier | yes | Staff identity that acted. |  |
| action | one of invited, activated, role_changed, suspended, restored, factor_recovery_authorized, recovery_code_used | yes | What was done. |  |
| target_staff | Identifier | yes | Staff identity the action concerned. |  |
| detail | string | yes | Redacted detail. |  |

### AuditEntryPage

A page of staff-access audit entries.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| items | list of AuditEntry | yes | Entries, newest first. |  |
| next_cursor | string | yes | Cursor for the next page, empty at the end. |  |

## SVC-002 Demonstration

### Visit

One visitor's isolated workspace. Readiness is true only when every required owner has initialized its records.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| visit_id | Identifier | yes | Visit identifier. |  |
| status | one of pending_initialization, active, expired, retired | yes | Visit status (LC-001). |  |
| ready | boolean | yes | True only when every required owner is ready. A visible page is not readiness. |  |
| created_at | Timestamp | yes | Creation instant. The absolute limit counts from here. |  |
| idle_expires_at | Timestamp | yes | Two hours after the last qualifying activity. |  |
| absolute_expires_at | Timestamp | yes | One day after creation, never extended. |  |
| progress | list of object | yes | Per-owner initialization progress. |  |
| selected_persona_id | Identifier or null | yes | Selected persona, null before one is chosen or after the persona signed out. |  |
| persona_session_active | boolean | yes | True while a persona session is active. It is a grant separate from the visit grant, so signing out of a persona leaves the visit untouched (DEC-207). |  |
| access_token | string or null | yes | Visit bearer token, issued only when a visit starts or is restarted. Confidential: never logged or published. | confidential, never logged |
| outcome | Outcome | yes | Outcome class of this command. |  |
| revision | Revision | yes | Visit revision. |  |

### ScopeCheckRequest

Ask whether a visit is currently valid.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| visit_id | Identifier | yes | Visit. |  |

### ScopeCheck

Live visit validity. Revocation is authoritative even if a retirement event is late.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| valid | boolean | yes | True only for an active visit within both limits. |  |
| state | one of pending_initialization, active, expired, retired | yes | Visit state. |  |

### PersonaSelectionRequest

Select another persona of the same visit.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| persona_id | Identifier | yes | Persona to select. |  |

### RestartRequest

Confirmation to start fresh.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| confirmed | constant True | yes | Must be true. Start fresh affects only this visitor's visit. |  |

### RestartResult

The old visit is retired and a fresh one is starting.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| retired_visit_id | Identifier | yes | Visit that was retired. |  |
| new_visit | Visit | yes | The new isolated visit. |  |
| outcome | Outcome | yes | Outcome class. |  |

### GuideProgressRequest

Position in the guide. Navigation only: it never performs a commerce action.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| step_id | string | yes | Guide step identifier. |  |

### Guide

The optional guided walkthrough.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| steps | list of object | yes | Steps in order. |  |
| current_step_id | string or null | yes | Current step, null before the guide starts. |  |

### PersonaList

Personas of the visit.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| items | list of object | yes | Five personas. |  |

## SVC-003 Catalog and discovery

### Variant

A sellable variant.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| sku | Sku | yes | Variant identifier. | cac:Item/cac:SellersItemIdentification/cbc:ID |
| product_id | ProductId | yes | Product of the variant. |  |
| attributes | object | yes | Catalog attributes by name. Names and allowed values follow the attribute schema of the category. |  |
| price_cents | NonNegativeCents | yes | Current catalog unit price before tax, delivery and codes. | cac:Price/cbc:PriceAmount |
| lifecycle | one of draft, active, archived | yes | Lifecycle state. |  |
| availability | Availability | yes | Availability with its source. |  |
| revision | Revision | yes | Variant revision. |  |

### Availability

Availability stated with its source. Informative: only an Inventory allocation is a promise.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| available_quantity | integer | yes | Saleable quantity not held or committed. |  |
| saleable | boolean | yes | Whether any unit can be offered now. |  |
| source | constant inventory | yes | Always "inventory". |  |
| as_of | Timestamp | yes | When it was read. |  |

### Product

A product page grouping related variants.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| product_id | ProductId | yes | Product identifier. |  |
| category | one of keyboards, mice, headsets, webcams, usb-hubs, chargers | yes | Category. |  |
| brand | string | yes | Fictional brand. |  |
| name | string | yes | Product name. |  |
| description | string | yes | Short description. It is not a verified product fact. |  |
| attributes | object | yes | Catalog attributes by name. Names and allowed values follow the attribute schema of the category. |  |
| lifecycle | one of draft, active, archived | yes | Lifecycle state. |  |
| variants | list of Variant | yes | Variants. Archived and draft variants appear only to administrators. |  |
| revision | Revision | yes | Product revision. |  |

### ProductPage

A page of products.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| items | list of Product | yes | Products. |  |
| next_cursor | string | yes | Cursor for the next page, empty at the end. |  |

### VariantFactsRequest

Variants to read facts for.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| skus | list of Sku | yes | Variants. |  |

### VariantFacts

Current facts for owning services. A failed lookup never invents a purchasable line.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| items | list of object | yes | Facts. |  |

### SearchRequest

A shopper query with explicit filters and a sort.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| query | string | yes | Text the shopper typed. |  |
| filters | SearchFilters | yes | Explicit filters. They win over inferred values. |  |
| sort | one of relevance, price_asc, price_desc | yes | Ordering of matching cards. |  |
| cursor | string or null | yes | Cursor of the page, null for the first. |  |

### SearchFilters

Hard filters. Every filter holds in semantic and keyword mode.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| category | one of keyboards, mice, headsets, webcams, usb-hubs, chargers or null | no | Category, null for all categories. |  |
| price_min_cents | integer or null | no | Inclusive minimum of a qualifying variant's current unit price. |  |
| price_max_cents | integer or null | no | Inclusive maximum of a qualifying variant's current unit price. |  |
| in_stock | boolean | yes | When true only variants with stock qualify. |  |
| attributes | object | no | Attribute filters: a yes/no or listed value, or an object with a numeric minimum. |  |

### SearchInterpretation

The interpretation shown for review and editing.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| filters | SearchFilters | yes | Effective filters after interpretation. |  |
| conflicts | list of object | yes | Visible conflicts. |  |
| unsupported | list of string | yes | Expressions not applied. |  |

### Clarification

A focused question about an ambiguous or unsupported constraint.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| constraint | string | yes | Constraint in question. |  |
| question | string | yes | Question to ask. |  |
| choices | list of string | yes | Supported choices, empty when free input is needed. |  |

### ProductCard

One result card per product, showing a qualifying variant.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| product_id | ProductId | yes | Product. |  |
| name | string | yes | Name. |  |
| brand | string | yes | Brand. |  |
| featured_sku | Sku | yes | Variant identifier. | cac:Item/cac:SellersItemIdentification/cbc:ID |
| featured_price_cents | NonNegativeCents | yes | Current catalog unit price before tax, delivery and codes. | cac:Price/cbc:PriceAmount |
| featured_attributes | object | yes | Catalog attributes by name. Names and allowed values follow the attribute schema of the category. |  |
| match_details | list of object | yes | Details. Subjective qualities are never stated as facts. |  |

### SearchResponse

A page of results with the mode actually used.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| state | one of results, empty, clarification_needed, unavailable | yes | What happened. An outage or clarification is never an empty catalog. |  |
| mode | one of semantic, keyword | yes | Mode that produced the result, labeled in the interface. |  |
| interpretation | SearchInterpretation | yes | Interpretation for review. |  |
| clarification | Clarification or null | yes | Question when state is clarification_needed. |  |
| total_matches | integer | yes | Products that satisfy the hard filters. |  |
| cards | list of ProductCard | yes | Twelve cards per page from one stable order. |  |
| next_cursor | string | yes | Cursor for the next page, empty at the end. |  |

### ProductDraftRequest

A new product, prepared privately.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| category | one of keyboards, mice, headsets, webcams, usb-hubs, chargers | yes | Category. |  |
| brand | string | yes | Brand. |  |
| name | string | yes | Name. |  |
| description | string | yes | Description. |  |
| attributes | object | yes | Catalog attributes by name. Names and allowed values follow the attribute schema of the category. |  |

### ProductEditRequest

Fields to change.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| name | string | no | Name. |  |
| description | string | no | Description. |  |
| attributes | object | no | Catalog attributes by name. Names and allowed values follow the attribute schema of the category. |  |

### VariantUpsertRequest

Create or edit one variant of a product.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| attributes | object | yes | Catalog attributes by name. Names and allowed values follow the attribute schema of the category. |  |
| price_cents | NonNegativeCents | yes | Initial or current price in cents. |  |
| expected_revision | integer or null | yes | Revision to edit, null to create. |  |

### PriceRequest

A new current price. Accepted orders keep their prices.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| price_cents | NonNegativeCents | yes | New price in cents. |  |

### LifecycleChangeRequest

Activate, archive or restore a product or variant.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| target_kind | one of product, variant | yes | What changes. |  |
| target_id | Identifier | yes | Product or variant identifier. |  |

### LifecycleChange

Result of a lifecycle change.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| target_kind | one of product, variant | yes | What changed. |  |
| target_id | Identifier | yes | Identifier. |  |
| lifecycle | one of draft, active, archived | yes | Lifecycle state now. |  |
| revision | Revision | yes | Revision now. |  |
| outcome | Outcome | yes | Outcome class. |  |

### VisitScopeRequest

Initialize or retire this service's records for one visit.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| scenario_pack | string | yes | Scenario pack identifier. |  |

### VisitScopeResult

Result of a visit-scope operation.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| visit_id | Identifier | yes | Visit identifier. |  |
| state | one of initialized, already_initialized, retired, already_retired | yes | State of this service's records for the visit. |  |
| records | integer | yes | Records created or retired. |  |
| outcome | Outcome | yes | Outcome class. |  |

## SVC-004 Inventory

### AvailabilityResponse

Informative availability. Only an allocation is a promise.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| items | list of object | yes | Variants asked for. |  |

### AllocationRequest

Request to admit stock for an owner. All lines are admitted or none.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| purpose | one of checkout, exchange_extra_payment, exchange_refund_approval, late_recovery, delivery_replacement | yes | Why stock is admitted. Sets the fixed deadline: 15 minutes for checkout and exchange extra payment, 24 hours for exchange refund approval, none for late recovery and delivery replacement. |  |
| owner | RecordRef | yes | Order or case that owns the allocation. |  |
| lines | list of object | yes | Variants and quantities. |  |

### Allocation

A hold or commitment of stock. Its lines show the original allocated quantities (intent); shipped totals are in the stock view (BR-078).

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| allocation_id | Identifier | yes | Allocation identifier. |  |
| purpose | one of checkout, exchange_extra_payment, exchange_refund_approval, late_recovery, delivery_replacement | yes | Purpose. |  |
| owner | RecordRef | yes | Owner. |  |
| status | one of held, committed, released, expired | yes | Allocation status (LC-006). |  |
| lines | list of object | yes | Allocated lines. |  |
| created_at | Timestamp | yes | Creation instant. The deadline counts from here and refresh never changes it. |  |
| deadline | Timestamp or null | yes | Fixed deadline of an unused hold, null for protected allocations. |  |
| outcome | Outcome | yes | Outcome class of this command. |  |
| revision | Revision | yes | Allocation revision. |  |

### ReleaseRequest

Release of an unused hold.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| reason | one of declined, failed_attempt, recovery_cleanup, case_closed | yes | Why. |  |

### ReleaseCommittedRequest

Release of committed but unshipped units for a committed cancellation.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| cancellation_id | Identifier | yes | Committed cancellation. |  |
| units | list of object | yes | Units to release. |  |

### ProgressionRequest

Allocation progression at an actual handoff. It moves these committed units to shipped once (BR-078).

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| handover_ref | string | yes | Fulfillment handover record. |  |
| units | list of object | yes | Units handed over. |  |

### StockReceiptRequest

An ordinary stock receipt.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| sku | Sku | yes | Variant. | cac:Item/cac:SellersItemIdentification/cbc:ID |
| quantity | Quantity | yes | Whole units. | cbc:Quantity |
| reason | string | yes | Reason recorded with the receipt. |  |
| reference | string | yes | Delivery note or reference. |  |

### StockCorrectionRequest

A manual balance correction.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| sku | Sku | yes | Variant. | cac:Item/cac:SellersItemIdentification/cbc:ID |
| delta_quantity | integer | yes | Signed change in whole units, never zero. |  |
| reason | string | yes | Reason recorded with the correction. |  |

### StockAdjustment

A recorded receipt, correction or resale credit.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| adjustment_id | Identifier | yes | Adjustment identifier. |  |
| sku | Sku | yes | Variant. | cac:Item/cac:SellersItemIdentification/cbc:ID |
| actor | Identifier | yes | Staff identity that recorded the adjustment. |  |
| reason | string | yes | Reason recorded with the adjustment. |  |
| kind | one of receipt, correction, resale_credit, return_receipt | yes | Kind. |  |
| quantity_delta | integer | yes | Signed change in saleable units. Zero for a return receipt, which adds non-saleable units on hand. |  |
| on_hand_delta | integer | yes | Signed change in physical on-hand units (BR-081). |  |
| resulting_quantity | integer | yes | Saleable quantity after the change. |  |
| recorded_at | Timestamp | yes | When recorded. |  |
| outcome | Outcome | yes | Outcome class. |  |

### DiscrepancyRequest

A physical count that disagrees with the ledger.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| sku | Sku | yes | Variant. | cac:Item/cac:SellersItemIdentification/cbc:ID |
| observed_quantity | integer | yes | Quantity counted. |  |
| note | string | no | What was found. |  |

### Discrepancy

A recorded discrepancy awaiting permitted resolution.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| discrepancy_id | Identifier | yes | Discrepancy identifier. |  |
| sku | Sku | yes | Variant. | cac:Item/cac:SellersItemIdentification/cbc:ID |
| recorded_quantity | integer | yes | Ledger quantity. |  |
| observed_quantity | integer | yes | Counted quantity. |  |
| conflicts_with_commitments | boolean | yes | True when the count is below held plus committed units. |  |
| paused_admission | boolean | yes | True when admission for this variant is paused until resolution. |  |
| status | one of open, resolved | yes | Status. |  |
| outcome | Outcome | yes | Outcome class. |  |

### ResaleCreditRequest

Credit eligible returned goods after the separate resale decision.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| decision_ref | string | yes | After-sales resale decision. A decision credits stock once. |  |
| sku | Sku | yes | Variant. | cac:Item/cac:SellersItemIdentification/cbc:ID |
| quantity | Quantity | yes | Whole units. | cbc:Quantity |

### NonSaleableHoldRequest

Hold returned units that failed the resale check (DEC-169).

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| decision_ref | string | yes | After-sales resale decision. |  |
| sku | Sku | yes | Variant. | cac:Item/cac:SellersItemIdentification/cbc:ID |
| quantity | Quantity | yes | Whole units. | cbc:Quantity |
| condition_note | string | yes | Condition found. |  |
| reason_code | string | yes | Reason for the failed check. |  |

### NonSaleableHold

Units held as non-saleable.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| hold_id | Identifier | yes | Hold identifier. |  |
| sku | Sku | yes | Variant. | cac:Item/cac:SellersItemIdentification/cbc:ID |
| quantity | Quantity | yes | Whole units. | cbc:Quantity |
| decision_ref | string | yes | Decision that created it. |  |
| receipt_adjustment_id | Identifier | yes | Return-receipt ledger entry that counted these units on hand (BR-081). |  |
| outcome | Outcome | yes | Outcome class. |  |

### StockView

Stock facts for staff.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| items | list of object | yes | Variants. |  |
| next_cursor | string | yes | Cursor for the next page, empty at the end. |  |

### VisitScopeRequest

Initialize or retire this service's records for one visit.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| scenario_pack | string | yes | Scenario pack identifier. |  |

### VisitScopeResult

Result of a visit-scope operation.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| visit_id | Identifier | yes | Visit identifier. |  |
| state | one of initialized, already_initialized, retired, already_retired | yes | State of this service's records for the visit. |  |
| records | integer | yes | Records created or retired. |  |
| outcome | Outcome | yes | Outcome class. |  |

### LowStockList

Variants at or below the threshold.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| threshold | integer | yes | Saleable units at or below which a variant is listed. |  |
| items | list of object | yes | Variants, lowest stock first. |  |

### StockAdjustmentPage

A page of recorded stock adjustments.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| items | list of StockAdjustment | yes | Adjustments, newest first. |  |
| next_cursor | string | yes | Cursor for the next page, empty at the end. |  |

## SVC-005 Basket

### BasketLine

A requested variant and quantity. The requested quantity may exceed availability.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| sku | Sku | yes | Variant. | cac:Item/cac:SellersItemIdentification/cbc:ID |
| product_id | ProductId | yes | Product. |  |
| quantity | Quantity | yes | Requested units. Never reduced silently. | cbc:Quantity |
| unit_price_cents | integer or null | yes | Current catalog price at review, null when facts are unavailable. | cac:Price/cbc:PriceAmount |
| flags | list of one of short, discontinued, price_changed, facts_unavailable | yes | Explained flags: shortage, discontinued, price change or unavailable facts. |  |

### Basket

A guest or account basket. It reserves no stock and freezes no price.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| basket_id | Identifier | yes | Basket identifier. |  |
| owner | OwnerRef | yes | Guest source or account. |  |
| revision | Revision | yes | Basket revision. |  |
| lines | list of BasketLine | yes | Lines. |  |
| merge_status | one of none, saved, unresolved | yes | State of the sign-in merge (LC-003). |  |
| facts_as_of | Timestamp | yes | When price and availability facts were read. |  |

### SetQuantityRequest

New requested total of one variant.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| quantity | Quantity | yes | Requested total units of this variant after the edit. |  |

### MergeRequest

Merge the guest basket into the signed-in account basket once.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| guest_basket_id | Identifier | yes | Guest source. |  |
| guest_source_revision | Revision | yes | Revision of the guest source the caller saw. |  |

### MergeStatus

Merge outcome. An unresolved merge blocks checkout while browsing continues.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| merge_id | Identifier | yes | Merge identifier, stable for the guest source version and account. |  |
| status | one of saved, unresolved, not_started | yes | Merge status. |  |
| guest_basket_id | Identifier | yes | Guest source. |  |
| account_basket_id | Identifier | yes | Account basket. |  |
| retry_available | boolean | yes | True when the same merge can be retried. |  |
| outcome | Outcome | yes | Outcome class of this command. |  |
| revision | Revision | yes | Merge revision. |  |

### CheckoutInput

Reviewed shopping intent for checkout.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| basket_id | Identifier | yes | Basket. |  |
| revision | Revision | yes | Revision to confirm against. |  |
| lines | list of object | yes | Requested lines. |  |
| merge_status | one of none, saved, unresolved | yes | Merge state. |  |
| can_check_out | boolean | yes | False while a merge is unresolved or a line needs correction. |  |

### BasketReleaseRequest

Result of a confirmation for the basket. Lines are cleared only from the revision the order was prepared from (BR-072).

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| order_id | Identifier | yes | Order the confirmation produced or rejected. |  |
| basket_revision | Revision | yes | Basket revision the accepted order was prepared from. |  |
| result | one of purchase_ready, rejected | yes | Confirmation result. Only a purchase that reached readiness may clear the basket. |  |

### BasketReleaseResult

Basket state after the confirmation. A rejected attempt leaves the basket unchanged.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| basket_id | Identifier | yes | Basket. |  |
| revision | Revision | yes | Revision now. |  |
| cleared | boolean | yes | True when lines were cleared. False when the basket changed after the order was prepared and was left intact. |  |
| outcome | Outcome | yes | Outcome class. |  |

### VisitScopeRequest

Initialize or retire this service's records for one visit.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| scenario_pack | string | yes | Scenario pack identifier. |  |

### VisitScopeResult

Result of a visit-scope operation.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| visit_id | Identifier | yes | Visit identifier. |  |
| state | one of initialized, already_initialized, retired, already_retired | yes | State of this service's records for the visit. |  |
| records | integer | yes | Records created or retired. |  |
| outcome | Outcome | yes | Outcome class. |  |

## SVC-006 Ordering and promotions

### DeliveryChoice

Selected delivery choice.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| quote_id | Identifier | yes | Delivery quote identifier. |  |
| service_code | string | yes | Test or simulated service code. |  |
| rate_cents | NonNegativeCents | yes | Customer-paid delivery charge before tax. |  |
| source | one of test, simulated | yes | Whether the quote came from the test provider or the labeled simulator. |  |
| valid_until | Timestamp | yes | End of the choice's validity at review: ten minutes after issue or the source's earlier expiry (BR-071). An accepted order is never repriced. |  |
| business_days_min | integer | yes | Fewest business days quoted from handover to delivery (DEC-228). |  |
| business_days_max | integer | yes | Most business days quoted from handover to delivery (DEC-228). |  |

### CheckoutReviewRequest

Basket and choices to review.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| basket_id | Identifier | yes | Basket being reviewed. |  |
| basket_revision | Revision | yes | Basket revision the shopper saw. |  |
| delivery_address | Address | yes | Accepted delivery address, fixed for the life of the order. | cac:Delivery/cac:DeliveryLocation/cac:Address |
| delivery_quote_id | Identifier | yes | Selected test or labeled-simulator delivery quote. |  |
| promotion_code | string or null | no | Optional promotion code, at most one per order. |  |
| guest_email | string or null | no | Contact email for a guest order; the stored recipient for guest proof. Empty for an account checkout. |  |

### ReviewLine

One reviewed line.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| line_ref | integer | yes | Position of the line in the review. |  |
| sku | Sku | yes | Selected variant. | cac:Item/cac:SellersItemIdentification/cbc:ID |
| product_id | ProductId | yes | Product of the variant. |  |
| quantity | Quantity | yes | Units ordered. | cbc:Quantity |
| unit_price_cents | NonNegativeCents | yes | Current catalog unit price. | cac:Price/cbc:PriceAmount |
| discount_cents | NonNegativeCents | yes | Share of the accepted discount allocated to this line. |  |
| net_cents | NonNegativeCents | yes | Line amount after discount. | cbc:LineExtensionAmount |
| tax_cents | NonNegativeCents | yes | Illustrative tax rounded for this line. | cac:TaxTotal/cbc:TaxAmount |
| availability | one of available, short, unavailable, discontinued | yes | Informative availability at review. Only admission at confirmation is authoritative. |  |

### ReviewIssue

A problem the shopper must fix before confirming.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| code | string | yes | Error code. |  |
| sku | Sku | no | Affected variant, absent when not line-specific. |  |
| detail | string | yes | Explanation. |  |

### CheckoutReview

Reviewed purchase terms. Confirming requires the digest and fails if the terms changed.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| terms_digest | string | yes | Digest of the reviewed terms. The server recomputes it at confirmation. |  |
| basket_id | Identifier | yes | Reviewed basket. |  |
| basket_revision | Revision | yes | Reviewed basket revision. |  |
| lines | list of ReviewLine | yes | Reviewed lines. |  |
| delivery | DeliveryChoice | yes | Selected delivery. |  |
| promotion_code | string or null | yes | Applied code, if any. |  |
| totals | Totals | yes | Accepted-total preview. |  |
| issues | list of ReviewIssue | yes | Problems that block confirmation. |  |
| can_confirm | boolean | yes | True only when there are no blocking issues. |  |
| reviewed_at | Timestamp | yes | When the review was computed. |  |

### PromotionEvaluationRequest

Code to evaluate against lines.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| code | string | yes | Promotion code, upper case letters and digits. |  |
| lines | list of object | yes | Lines to evaluate. |  |

### PromotionEvaluation

Result of evaluating a code. It is not a reservation.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| code | string | yes | Promotion code, upper case letters and digits. |  |
| eligible | boolean | yes | Whether the code applies now. |  |
| discount_cents | NonNegativeCents | yes | Discount the code would give. |  |
| reason_codes | list of one of not_found, inactive, outside_dates, below_minimum, no_eligible_items, limit_reached | yes | Reasons when not eligible. |  |

### PurchaseRequest

Final confirmation of a reviewed purchase.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| basket_id | Identifier | yes | Basket being reviewed. |  |
| basket_revision | Revision | yes | Basket revision the shopper saw. |  |
| delivery_address | Address | yes | Accepted delivery address, fixed for the life of the order. | cac:Delivery/cac:DeliveryLocation/cac:Address |
| delivery_quote_id | Identifier | yes | Selected test or labeled-simulator delivery quote. |  |
| promotion_code | string or null | no | Optional promotion code, at most one per order. |  |
| guest_email | string or null | no | Contact email for a guest order; the stored recipient for guest proof. Empty for an account checkout. |  |
| terms_digest | string | yes | Digest returned by the review. |  |

### PaymentSummary

Payment progress of the order. It carries no payment identifier (BR-079).

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| required | boolean | yes | False for a zero-total order. |  |
| status | one of pending, unknown, verified, declined, not_required | yes | Payment evidence status (LC-005). |  |

### Purchase

Outcome of a confirmation.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| order_id | Identifier | yes | Order identifier. | cbc:ID |
| order_reference | OrderReference | yes | Customer-facing reference. |  |
| status | one of awaiting_payment, accepted, closed_after_decline, admission_expired, fulfillment_blocked, cancelled | yes | Order status (LC-004). |  |
| outcome | Outcome | yes | Outcome class of this command. |  |
| admission_deadline | Timestamp or null | yes | Fixed fifteen-minute deadline of the stock and promotion holds, null for a zero-total order. |  |
| totals | Totals | yes | Accepted totals. |  |
| payment | PaymentSummary | yes | Payment progress. |  |
| revision | Revision | yes | Order revision. |  |

### OrderLine

Accepted order line.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| line_id | Identifier | yes | Line identifier. | cac:OrderLine/cac:LineItem/cbc:ID |
| sku | Sku | yes | Selected variant. | cac:Item/cac:SellersItemIdentification/cbc:ID |
| product_id | ProductId | yes | Product of the variant. |  |
| quantity | Quantity | yes | Units ordered. | cbc:Quantity |
| unit_price_cents | NonNegativeCents | yes | Accepted unit price at confirmation. A later catalog price change never changes it. | cac:Price/cbc:PriceAmount |
| discount_cents | NonNegativeCents | yes | Share of the accepted discount allocated to this line. |  |
| net_cents | NonNegativeCents | yes | Line amount after discount. | cbc:LineExtensionAmount |
| tax_cents | NonNegativeCents | yes | Illustrative tax rounded for this line. | cac:TaxTotal/cbc:TaxAmount |

### Progress

Authoritative progress composed from the owning services. Read-only.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| payment_status | one of pending, unknown, verified, declined, not_required | yes | Payment evidence status. |  |
| fulfillment_phase | one of none, awaiting_packing, packing, handed_over, delivered | yes | Fulfillment phase from Fulfillment. |  |
| cancellation_status | one of requested, pending_staff_review, protected, committed, rejected or null | yes | Latest cancellation status, null when none. |  |
| refund_status | one of proposed, approved, submitted, completed, failed, uncertain, rejected or null | yes | Latest refund status, null when none. |  |

### Order

Accepted purchase and its authoritative progress.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| order_id | Identifier | yes | Order identifier. | cbc:ID |
| order_reference | OrderReference | yes | Customer-facing reference. |  |
| owner | OwnerRef | yes | Owning account or unlinked guest order. | cac:BuyerCustomerParty |
| status | one of awaiting_payment, accepted, closed_after_decline, admission_expired, fulfillment_blocked, cancelled | yes | Order status (LC-004). |  |
| revision | Revision | yes | Order revision. |  |
| placed_at | Timestamp | yes | When the order was accepted. | cbc:IssueDate |
| currency | Currency | yes | Order currency. | cbc:DocumentCurrencyCode |
| delivery_address | Address | yes | Accepted delivery address, fixed for the life of the order. | cac:Delivery/cac:DeliveryLocation/cac:Address |
| lines | list of OrderLine | yes | Accepted lines. | cac:OrderLine |
| totals | Totals | yes | Accepted totals. |  |
| promotion_code | string or null | yes | Accepted code, if any. |  |
| delivery | DeliveryChoice | yes | Accepted delivery choice. |  |
| progress | Progress | yes | Authoritative progress. |  |
| timeline | list of OrderTimelineStep | yes | The customer-facing timeline, composed from the owners' recorded facts (DEC-203). |  |
| courier_step | CourierStep or null | yes | The courier's latest step for the original parcel, null before a courier accepts it (DEC-227). |  |
| association_version | integer | yes | Authorization version. It changes when the order is linked to an account. |  |
| estimated_delivery | EstimatedDelivery or null | yes | Estimated delivery, null when the order is unpaid, delivered, cancelled or closed (DEC-228). |  |

### OrderSummary

Order in a list.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| order_id | Identifier | yes | Order identifier. |  |
| order_reference | OrderReference | yes | Customer-facing reference. |  |
| status | one of awaiting_payment, accepted, closed_after_decline, admission_expired, fulfillment_blocked, cancelled | yes | Order status. |  |
| placed_at | Timestamp | yes | When accepted. |  |
| total_cents | NonNegativeCents | yes | Accepted total. |  |
| current_step | one of order_accepted, payment_confirmed, packing, handed_over, out_for_delivery, delivered, received, cancelled, closed | yes | The step the order is at now. |  |
| estimated_delivery | EstimatedDelivery or null | yes | Estimated delivery, null when the order is unpaid, delivered, cancelled or closed (DEC-228). |  |

### OrderPage

A page of orders.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| items | list of OrderSummary | yes | Orders, newest first. |  |
| next_cursor | string | yes | Cursor for the next page, empty at the end. |  |

### GuestOrderLookupRequest

Reference of the guest order to find.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| order_reference | OrderReference | yes | Reference the guest typed. |  |

### GuestOrderLookup

Confidential association used only to deliver a guest proof.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| order_id | Identifier | yes | Order identifier. |  |
| association_version | integer | yes | Current authorization version. |  |
| recipient_email | string | yes | Stored order email. Confidential: never logged, never in an event. | confidential, never logged |

### LinkRequest

Guest orders the verified customer chose to link.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| order_ids | list of Identifier | yes | Orders to link. |  |

### LinkResult

Outcome of a linking request.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| linked | list of object | yes | Orders now account-only. |  |
| not_linked | list of object | yes | Orders left unchanged, with the reason. |  |

### AccessCheckRequest

Who is asking for an order.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| order_id | Identifier | yes | Order identifier. |  |
| subject_kind | one of account, guest_grant | yes | Kind of subject. |  |
| subject_id | Identifier | yes | Account or grant identifier. |  |
| grant_version | integer or null | no | Association version the grant was issued against, for a guest grant. |  |

### AccessCheck

Current access decision.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| allowed | boolean | yes | Whether the subject may access the order now. |  |
| association_version | integer | yes | Current authorization version. |  |

### ClaimRequest

Request to claim eligible units for one purpose.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| order_id | Identifier | yes | Order identifier. |  |
| purpose | one of cancellation, staff_cancellation, return, exchange, delivery_remedy | yes | Why the units are claimed. |  |
| case_id | Identifier | yes | Cancellation or case that owns the claim. |  |
| units | list of UnitSelection | yes | Selected units. |  |

### Claim

A conditional claim on purchase units.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| claim_id | Identifier | yes | Claim identifier. |  |
| order_id | Identifier | yes | Order identifier. |  |
| purpose | one of cancellation, staff_cancellation, return, exchange, delivery_remedy | yes | Purpose of the claim. |  |
| case_id | Identifier | yes | Owning case. |  |
| units | list of UnitSelection | yes | Claimed units. |  |
| status | one of active, finalized, released | yes | Claim status. |  |
| revision | Revision | yes | Claim revision. |  |

### ClaimFinalizeRequest

Case decision that finalizes a claim.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| outcome_ref | string | yes | Reference to the case owner's recorded decision. |  |

### ClaimReleaseRequest

Terminal outcome that releases a claim.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| terminal_outcome_ref | string | yes | Reference to the recorded terminal outcome. A timeout is never a terminal outcome. |  |
| reason | one of rejected, abandoned, withdrawn, superseded | yes | Why the claim is released. |  |

### Eligibility

What remains eligible on an order, with its funding lineage.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| order_id | Identifier | yes | Order identifier. |  |
| association_version | integer | yes | Authorization version. |  |
| accepted_totals | Totals | yes | Accepted totals. |  |
| units | list of object | yes | Units by line. |  |
| delivery_components | list of object | yes | Delivery components. |  |
| active_claims | list of Claim | yes | Claims that are active or finalized. |  |

### CancellationRequest

Units to cancel.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| units | list of UnitSelection | yes | Selected units. |  |
| reason_code | one of customer_request | yes | Why. |  |

### StaffCancellationRequest

Units staff cancel on a paid purchase that cannot be fulfilled (DEC-175).

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| units | list of UnitSelection | yes | Selected units. |  |
| reason_code | one of unfulfillable_paid_purchase, stock_discrepancy | yes | Why. |  |
| note | string | no | Staff note. |  |

### Cancellation

A cancellation and its progress. Refund progress is separate.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| cancellation_id | Identifier | yes | Cancellation identifier. |  |
| order_id | Identifier | yes | Order identifier. |  |
| route | one of self_service, staff_review, staff_initiated | yes | Route taken. |  |
| status | one of requested, pending_staff_review, protected, committed, rejected | yes | Cancellation status. |  |
| units | list of UnitSelection | yes | Units covered. |  |
| claim_id | Identifier | yes | Unit claim held for this cancellation. |  |
| outcome | Outcome | yes | Outcome class of this command. |  |
| refund_eligibility_established | boolean | yes | True when ordinary refund eligibility was established for verified paid value. |  |
| revision | Revision | yes | Cancellation revision. |  |

### CancellationDecisionRequest

Staff decision on a pending request.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| decision | one of approve, reject | yes | Decision. |  |
| reason_code | string | yes | Recorded reason. |  |

### PromotionCreate

New item-discount code.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| code | string | yes | Promotion code, upper case letters and digits. |  |
| type | one of percentage, fixed | yes | Discount type. |  |
| value | integer | yes | Percent (1 to 100) for percentage, cents for fixed. |  |
| min_eligible_subtotal_cents | NonNegativeCents | yes | Minimum eligible item subtotal before the discount. |  |
| eligible_products | array or null | yes | Eligible products, null for all. |  |
| starts_at | Timestamp | yes | First instant the code can be admitted. |  |
| ends_at | Timestamp | yes | Last instant the code can be admitted. |  |
| global_limit | integer | yes | Total uses allowed. |  |

### PromotionUpdate

Fields to change. Edits apply to new admission only (DEC-164).

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| min_eligible_subtotal_cents | NonNegativeCents | no | New minimum. |  |
| starts_at | Timestamp | no | New start. |  |
| ends_at | Timestamp | no | New end. |  |
| global_limit | integer | no | New limit. Never below consumed plus held uses. |  |

### PromotionStatusRequest

Activate or disable a code.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| status | one of active, disabled | yes | New status. |  |

### Promotion

A code and its usage.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| code | string | yes | Promotion code, upper case letters and digits. |  |
| type | one of percentage, fixed | yes | Discount type. |  |
| value | integer | yes | Percent for percentage, cents for fixed. |  |
| min_eligible_subtotal_cents | NonNegativeCents | yes | Minimum eligible item subtotal. |  |
| eligible_products | array or null | yes | Eligible products, null for all. |  |
| starts_at | Timestamp | yes | Start. |  |
| ends_at | Timestamp | yes | End. |  |
| global_limit | integer | yes | Total uses allowed. |  |
| consumed_uses | integer | yes | Uses consumed by paid or zero-total orders. A paid use stays consumed. |  |
| held_uses | integer | yes | Uses held by unpaid admissions. |  |
| status | one of active, disabled | yes | Status. |  |
| revision | Revision | yes | Code revision. |  |

### PromotionPage

A page of codes.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| items | list of Promotion | yes | Codes. |  |
| next_cursor | string | yes | Cursor for the next page, empty at the end. |  |

### VisitScopeRequest

Initialize or retire this service's records for one visit.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| scenario_pack | string | yes | Scenario pack identifier. |  |

### VisitScopeResult

Result of a visit-scope operation.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| visit_id | Identifier | yes | Visit identifier. |  |
| state | one of initialized, already_initialized, retired, already_retired | yes | State of this service's records for the visit. |  |
| records | integer | yes | Records created or retired. |  |
| outcome | Outcome | yes | Outcome class. |  |

### OrderReceipt

The owner's receipt for a purchase that has reached readiness: payment verified or no payment required. It lists only committed cancellations and completed refunds. It is a test purchase and not a tax invoice (BR-084).

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| order_id | Identifier | yes | Order identifier. |  |
| order_reference | OrderReference | yes | Customer-facing reference. |  |
| placed_at | Timestamp | yes | When the order was accepted. |  |
| currency | Currency | yes | Order currency. |  |
| delivery_address | Address | yes | Accepted delivery address, fixed for the life of the order. | cac:Delivery/cac:DeliveryLocation/cac:Address |
| lines | list of OrderLine | yes | Accepted lines. |  |
| totals | Totals | yes | Accepted totals. |  |
| promotion_code | string or null | yes | Accepted code, if any. |  |
| payment_label | one of test_payment, no_payment_required | yes | How the purchase was settled. |  |
| adjustments | list of object | yes | Later adjustments. |  |
| notice | string | yes | Fixed notice that this is a test purchase and not a tax invoice. |  |

### OrderSearchResult

An order found by staff. The customer email is masked.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| order_id | Identifier | yes | Order identifier. |  |
| order_reference | OrderReference | yes | Customer-facing reference. |  |
| status | one of awaiting_payment, accepted, closed_after_decline, admission_expired, fulfillment_blocked, cancelled | yes | Order status. |  |
| placed_at | Timestamp | yes | When accepted. |  |
| total_cents | NonNegativeCents | yes | Accepted total. |  |
| customer_hint | string | yes | Masked customer email, for example j***@example.com. Never the full address. |  |

### OrderSearchPage

A page of orders found by staff.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| items | list of OrderSearchResult | yes | Matching orders, newest first. |  |
| next_cursor | string | yes | Cursor for the next page, empty at the end. |  |

### CustomerSummary

One customer with totals, also before a first order (DEC-235, DEC-237).

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| customer_id | Identifier | yes | Customer identifier. |  |
| name | string | yes | Name on the newest order, or the sign-up name before a first order. |  |
| email | string | yes | Email on the newest order, or the sign-up email before a first order. Whole for an administrator, masked for operations (DEC-236). |  |
| paid_orders | integer | yes | Number of paid orders. |  |
| spent_cents | NonNegativeCents | yes | Sum of the totals of paid orders, before refunds. |  |
| refunded_cents | NonNegativeCents | yes | Sum refunded on those orders. |  |
| last_order_at | Timestamp or null | yes | When the newest order was placed, null before a first order. |  |

### CustomerPage

A page of customers.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| items | list of CustomerSummary | yes | Customers, newest order first, then people without an order. |  |
| next_cursor | string | yes | Cursor for the next page, empty at the end. |  |

### CustomerOrder

One order on the page of a customer.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| order_id | Identifier | yes | Order identifier. |  |
| order_reference | OrderReference | yes | Customer-facing reference. |  |
| status | one of awaiting_payment, accepted, closed_after_decline, admission_expired, fulfillment_blocked, cancelled | yes | Order status. |  |
| placed_at | Timestamp | yes | When placed. |  |
| total_cents | NonNegativeCents | yes | Order total. |  |
| refunded_cents | NonNegativeCents | yes | Refunded on this order. |  |

### CustomerDetails

One customer with totals and orders. Cases and delivery problems are read from their own services (DEC-235).

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| summary | CustomerSummary | yes | The customer and the totals. |  |
| first_order_at | Timestamp or null | yes | When the first order was placed, null before a first order. |  |
| orders | list of CustomerOrder | yes | Every order, newest first. |  |

### OrderActivitySummary

Counts of the orders accepted in the window, with their current state at the time shown (DEC-211). The window is today (the current UTC calendar day) or the last seven UTC days, counted from when each order was accepted.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| window | one of today, 7d | yes | Reporting window in UTC. |  |
| generated_at | Timestamp | yes | When the counts were read. |  |
| orders_placed | integer | yes | Orders accepted in the window. The three state counts below are subsets of it. |  |
| awaiting_payment | integer | yes | Of those orders, how many are awaiting verified payment now. |  |
| ready_for_fulfillment | integer | yes | Of those orders, how many are ready for fulfillment now. |  |
| cancelled | integer | yes | Of those orders, how many are cancelled now. |  |
| accepted_value_cents | NonNegativeCents | yes | Sum of the accepted totals of all those orders. A later cancellation or refund does not reduce it. |  |

### OrderTimelineStep

One step of the customer-facing order timeline. A step is shown as done only when its fact is recorded. Only the original parcel moves the shipping steps; replacement parcels appear on their case timeline. An order whose payment was declined or whose payment window expired ends on closed, and nothing is charged (DEC-217).

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| step | one of order_accepted, payment_confirmed, packing, handed_over, out_for_delivery, delivered, received, cancelled, closed | yes | The step. |  |
| state | one of done, current, held, pending, not_applicable | yes | Where the order is with this step. Payment confirmed is not applicable for a zero total, and later steps are not applicable once an order is cancelled or closed. Held means the step is current but paused, for example during a protected cancellation or a blocked fulfillment. Out for delivery is not applicable when the parcel was delivered without that record (DEC-228). |  |
| recorded_at | Timestamp or null | yes | When the owner recorded the step, null until then. |  |

### CourierStep

The courier's latest recorded step for the original parcel, in the demonstration (DEC-227). Delivery is a timeline step, not a courier step.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| step | one of accepted, out_for_delivery, attempt_failed, returned | yes | The step. |  |
| reason | string or null | yes | Why an attempt failed, null otherwise. |  |
| recorded_at | Timestamp | yes | When the courier recorded the step. |  |

### EstimatedDelivery

Estimated delivery range in business days, never a guarantee (DEC-228).

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| earliest | string | yes | Earliest expected day. |  |
| latest | string | yes | Latest expected day. |  |

### ReceiptConfirmation

The customer's confirmation that the order arrived. It is a status step only (BR-083).

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| order_id | Identifier | yes | Order. |  |
| confirmed_at | Timestamp | yes | When the customer confirmed. |  |
| outcome | Outcome | yes | Outcome class. |  |

## SVC-007 Payments

### PaymentRequest

Request to start the one test payment of an accepted order.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| order_id | Identifier | yes | Order to pay. |  |
| order_reference | OrderReference | yes | Order reference. |  |
| amount_cents | NonNegativeCents | yes | Accepted total. It must equal the order total. | cac:PrepaidPayment/cbc:PaidAmount |
| currency | Currency | yes | Currency. |  |
| deadline | Timestamp | yes | Original fixed admission deadline, never extended. |  |

### Payment

A test payment and its verified evidence status (LC-005).

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| payment_id | Identifier | yes | Payment identifier. |  |
| purpose | one of order, exchange_extra | yes | What it pays. |  |
| owner | RecordRef | yes | Order or exchange case. |  |
| amount_cents | NonNegativeCents | yes | Amount. | cac:PrepaidPayment/cbc:PaidAmount |
| currency | Currency | yes | Currency. |  |
| status | one of pending, unknown, verified, declined | yes | Evidence status. Unknown is not a decline. |  |
| provider_reference | string or null | yes | Reference at the test environment, null before one exists. |  |
| created_at | Timestamp | yes | Creation instant. |  |
| outcome | Outcome | yes | Outcome class of this command. |  |
| revision | Revision | yes | Payment revision. |  |

### ProviderCallback

Provider-neutral callback after adapter normalization. The adapter verifies the signature first.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| event_id | string | yes | Provider event identity used for replay protection. |  |
| type | one of payment_succeeded, payment_declined, refund_succeeded, refund_failed | yes | What happened. |  |
| reference | string | yes | Provider reference of the payment or refund. |  |
| amount_cents | NonNegativeCents | yes | Amount the provider reports. |  |
| currency | Currency | yes | Currency the provider reports. |  |
| occurred_at | Timestamp | yes | When the provider says it happened. It does not prove a hold is still usable. |  |

### CallbackAck

Acknowledgement to the provider.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| accepted | boolean | yes | True when recorded or already recorded. |  |
| outcome | Outcome | yes | Outcome class. |  |

### ExtraPaymentRequest

Start the extra payment of an accepted exchange quote.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| case_id | Identifier | yes | Exchange case. |  |
| quote_id | Identifier | yes | Accepted quote. |  |
| amount_cents | NonNegativeCents | yes | Extra payment from the reviewed settlement. |  |
| currency | Currency | yes | Currency. |  |

### RefundProposalRequest

Prepare an ordinary refund from an eligibility reference. Splits across payments are computed by Payments.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| eligibility | RecordRef | yes | Order or case whose owner supplies the eligible components. |  |
| reason_code | string | yes | Business reason, for example cancellation, return, fault, loss or exchange difference. |  |
| components | list of object | yes | Components to refund. |  |

### RefundProposalRevisionRequest

Revised components. A material change creates a new revision that needs fresh approval.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| reason_code | string | yes | Business reason. |  |
| components | list of object | yes | Revised components. |  |

### RefundProposal

A refund proposal, its approval and its progress (LC-010).

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| proposal_id | Identifier | yes | Proposal identifier. |  |
| status | one of proposed, approved, submitted, completed, failed, uncertain, rejected | yes | Refund status. |  |
| revision | Revision | yes | Proposal revision. Approval names the exact revision. |  |
| preparer | Identifier | yes | Staff identity that prepared it. Role switching never changes this. |  |
| approver | Identifier or null | yes | Approving administrator, null until approved or rejected. |  |
| eligibility | RecordRef | yes | Eligibility reference. |  |
| reason_code | string | yes | Business reason. |  |
| total_cents | NonNegativeCents | yes | Total proposed. | cbc:PayableAmount |
| funding_lines | list of object | yes | How the total returns across the funding payments, pro rata (DEC-177). |  |
| created_at | Timestamp | yes | Creation instant. |  |
| outcome | Outcome | yes | Outcome class of this command. |  |

### RefundOutcome

What a customer may see about a refund on their own order or case. Preparer, approver and per-payment funding detail stay staff-only (BR-077).

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| proposal_id | Identifier | yes | Proposal identifier. |  |
| owner | RecordRef | yes | Order or case the refund belongs to. |  |
| status | one of proposed, approved, submitted, completed, failed, uncertain, rejected | yes | Refund status. |  |
| total_cents | NonNegativeCents | yes | Total of the refund as currently proposed or paid. | cbc:PayableAmount |
| created_at | Timestamp | yes | Creation instant. |  |

### ApprovalRequest

Approval of an exact revision.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| revision | Revision | yes | Revision being approved. |  |

### RejectionRequest

Rejection of an exact revision.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| revision | Revision | yes | Revision being rejected. |  |
| reason_code | string | yes | Recorded reason. |  |

### RefundProposalPage

A page of proposals.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| items | list of RefundProposal | yes | Proposals. |  |
| next_cursor | string | yes | Cursor for the next page, empty at the end. |  |

### CompensationRequest

Request automatic compensation for an accepted qualifying exception.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| kind | one of late_checkout_recovery_failed, late_exchange_extra_payment_unrecoverable | yes | Accepted exception. |  |
| owner | RecordRef | yes | Order or exchange case. |  |
| payment_id | Identifier | yes | Captured payment to compensate. |  |
| evidence_refs | list of string | yes | Independent evidence. A staff label is not evidence. |  |

### Compensation

A compensation and its refund progress.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| compensation_id | Identifier | yes | Compensation identifier. |  |
| status | one of proposed, approved, submitted, completed, failed, uncertain, rejected | yes | Refund status of the compensation. |  |
| amount_cents | NonNegativeCents | yes | Amount, only the eligible captured and not-yet-refunded value. |  |
| payment_id | Identifier | yes | Payment compensated. |  |
| outcome | Outcome | yes | Outcome class of this command. |  |

### RefundableCapacity

Remaining refundable value per payment.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| payments | list of object | yes | Payments of the order or case. |  |

### RefundProgress

Refund progress composed for order and case pages.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| items | list of object | yes | Proposals. |  |

### VisitScopeRequest

Initialize or retire this service's records for one visit.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| scenario_pack | string | yes | Scenario pack identifier. |  |

### VisitScopeResult

Result of a visit-scope operation.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| visit_id | Identifier | yes | Visit identifier. |  |
| state | one of initialized, already_initialized, retired, already_retired | yes | State of this service's records for the visit. |  |
| records | integer | yes | Records created or retired. |  |
| outcome | Outcome | yes | Outcome class. |  |

### PaymentProviderChoice

The payment provider for new payments, what can be chosen, and the history (DEC-232).

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| active | string | yes | Provider that takes new payments. |  |
| providers | list of PaymentProviderOption | yes | Providers that are connected. |  |
| changes | list of PaymentProviderChange | yes | Newest changes first. |  |

### PaymentProviderOption

A connected payment provider.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| name | string | yes | Name of the payment provider. |  |
| ready | boolean | yes | Whether it is set up and can be chosen. |  |

### PaymentProviderChange

One change of the payment provider for new payments.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| provider | string | yes | Provider chosen. |  |
| previous_provider | string | yes | Provider used before. |  |
| reason | string | yes | Reason the administrator gave. |  |
| changed_by | string | yes | Display name of the administrator. |  |
| changed_at | Timestamp | yes | When it was changed. |  |

### PaymentProviderChangeRequest

Choose the payment provider for new payments (DEC-232).

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| provider | string | yes | Provider to use, one that is set up. |  |
| reason | string | yes | Why it is changed. |  |

### ProviderMessage

One message exchanged with a payment provider or delivery company, limited to listed safe fields (DEC-233).

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| message_id | Identifier | yes | Message identifier. |  |
| order_reference | string or null | yes | Order the message is about, null when it names no single order. |  |
| provider | string | yes | Company the message was exchanged with. |  |
| direction | one of sent, received | yes | Whether the message was sent to the company or received from it. |  |
| purpose | string | yes | What the message is for, in plain words. |  |
| method | string | yes | Request method. |  |
| address | string | yes | Address of the call without its query. A buyer sees only the company's host for payment messages (DEC-197). |  |
| result_code | integer or null | yes | Status code of the answer, null when no answer came. |  |
| request | string or null | yes | Listed fields of the request, laid out for reading. Null when none may be shown. |  |
| answer | string or null | yes | Listed fields of the answer, laid out for reading. Null when none may be shown. |  |
| company_request_number | string or null | yes | The company's own number for the call. Null when it sent none, and always in a buyer's view of payment messages (DEC-197). |  |
| duration_ms | integer | yes | Time until the answer, in milliseconds. |  |
| occurred_at | Timestamp | yes | When the message was first exchanged. |  |
| times | integer | yes | How often the same question had the same answer. |  |
| last_occurred_at | Timestamp | yes | When it was last exchanged. |  |

### ProviderMessagePage

A page of provider messages.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| items | list of ProviderMessage | yes | Messages. |  |
| next_cursor | string | yes | Cursor for the next page, empty at the end. |  |

### OrderPaymentProvidersRequest

The paid items to look up (DEC-234).

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| payment_for | list of Identifier | yes | Identifiers of orders, or of exchanges with their own payment. |  |

### OrderPaymentProvider

The payment provider of one paid order or exchange (DEC-234).

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| payment_for | Identifier | yes | Identifier of the order or exchange that was paid. |  |
| provider | string | yes | Name of the payment provider. |  |

### OrderPaymentProviders

Payment providers by order (DEC-234).

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| items | list of OrderPaymentProvider | yes | One entry for each paid order or exchange. The others are left out. |  |

## SVC-008 Shipping and fulfillment

### QuoteRequest

Items and destination to quote.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| destination | Address | yes | Destination address. | cac:Delivery/cac:DeliveryLocation/cac:Address |
| items | list of object | yes | Items. |  |

### DeliveryQuote

One delivery choice.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| quote_id | Identifier | yes | Quote identifier. |  |
| service_code | string | yes | Test or simulated service code. |  |
| rate_cents | NonNegativeCents | yes | Customer-paid delivery charge before tax. | cac:AllowanceCharge/cbc:Amount |
| source | one of test, simulated | yes | Where the quote or shipment came from. A simulator is always labeled and never claims real postage. |  |
| valid_until | Timestamp | yes | End of validity: ten minutes after issue, or the source's own earlier expiry (BR-071). |  |
| business_days_min | integer | yes | Fewest business days quoted from handover to delivery (DEC-228). |  |
| business_days_max | integer | yes | Most business days quoted from handover to delivery (DEC-228). |  |

### DeliveryQuotes

Available choices.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| items | list of DeliveryQuote | yes | Choices. |  |

### ChoiceValidationRequest

Check that a reviewed choice is unchanged.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| quote_id | Identifier | yes | Quote. |  |
| rate_cents | NonNegativeCents | yes | Rate the shopper reviewed. |  |

### ChoiceValidation

Whether the choice still stands.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| valid | boolean | yes | True only when the service, rate and source are unchanged and the choice has not expired. |  |
| current_rate_cents | NonNegativeCents | yes | Current rate. |  |
| valid_until | Timestamp | yes | End of the choice's validity. |  |
| expired | boolean | yes | True when the validity ended. The choice needs renewed review and an accepted order is never repriced. |  |

### FulfillmentOrder

Physical progress of an order and its remaining quantities.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| fulfillment_id | Identifier | yes | Fulfillment order identifier. There is one for the original parcel and one for each replacement case (BR-082). |  |
| order_id | Identifier | yes | Order. |  |
| kind | one of original, replacement | yes | Original parcel or a replacement parcel. |  |
| case_id | Identifier or null | yes | Case the replacement belongs to, null for the original parcel. |  |
| phase | one of awaiting_packing, packing, ready_for_handover, handed_over, delivered | yes | Phase (LC-007). |  |
| shipment_ids | list of Identifier | yes | Parcels prepared for this fulfillment order. |  |
| remaining_units | list of UnitSelection | yes | Units still to ship. |  |
| guard_status | one of none, active | yes | Cancellation guard. |  |
| revision | Revision | yes | Revision of the remaining quantities. |  |

### FulfillmentQueue

A page of orders to work.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| items | list of FulfillmentOrder | yes | Orders. |  |
| next_cursor | string | yes | Cursor for the next page, empty at the end. |  |

### ShipmentRequest

Prepare one parcel for all remaining items.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| quote_id | Identifier | yes | Selected quote. |  |

### Shipment

A parcel and its handover. A label alone is not dispatch.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| shipment_id | Identifier | yes | Shipment identifier. |  |
| order_id | Identifier | yes | Order. |  |
| fulfillment_id | Identifier | yes | Fulfillment order the parcel belongs to (BR-082). |  |
| kind | one of original, replacement | yes | Original parcel or a replacement parcel. |  |
| status | one of prepared, handed_over, delivered | yes | Status. |  |
| label_source | one of test, simulated | yes | Where the quote or shipment came from. A simulator is always labeled and never claims real postage. |  |
| tracking_label | string | yes | Test or simulated tracking label. |  |
| units | list of UnitSelection | yes | Units in the parcel. |  |
| handed_over_at | Timestamp or null | yes | Recorded carrier handover, which is dispatch. |  |
| delivered_at | Timestamp or null | yes | Recorded delivery. |  |
| outcome | Outcome | yes | Outcome class. |  |
| revision | Revision | yes | Shipment revision. |  |

### HandoverRequest

Record carrier handover.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| carrier_ref | string | yes | Test or simulated carrier reference. |  |

### TrackingUpdate

Provider-neutral tracking fact after adapter normalization.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| event_id | string | yes | Provider event identity for replay protection. |  |
| tracking_label | string | yes | Tracking label. |  |
| status | one of in_transit, out_for_delivery, delivered, exception | yes | Reported status. |  |
| occurred_at | Timestamp | yes | When it happened. |  |
| source | one of test, simulated | yes | Where the quote or shipment came from. A simulator is always labeled and never claims real postage. |  |

### TrackingAck

Acknowledgement.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| accepted | boolean | yes | True when recorded or already recorded. |  |
| outcome | Outcome | yes | Outcome class. |  |

### GuardRequest

Request a change guard for a cancellation.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| order_id | Identifier | yes | Order. |  |
| cancellation_id | Identifier | yes | Cancellation. |  |
| units | list of UnitSelection | yes | Units to cancel. |  |

### GuardResult

Decision of the guard by the current phase.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| result | one of granted, needs_staff_review, too_late, unresolved | yes | Result. |  |
| guard_id | Identifier or null | yes | Guard identifier when granted. |  |
| phase | one of awaiting_packing, packing, ready_for_handover, handed_over, delivered | yes | Phase when decided. |  |
| revision | Revision | yes | Fulfillment revision. |  |
| outcome | Outcome | yes | Outcome class. |  |

### GuardResolutionRequest

Resolve the guard from Ordering's recorded decision.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| decision | one of committed, aborted | yes | Recorded decision. |  |
| remaining_revision | integer or null | yes | Order revision after a committed cancellation. |  |

### DeliveryEvidence

Recorded instants used for deadlines.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| order_id | Identifier | yes | Order. |  |
| shipments | list of object | yes | Parcels. |  |

### NonDeliveryReportRequest

A customer report of non-receipt.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| shipment_id | Identifier | yes | Parcel reported. |  |
| description | string | yes | What the customer reports. |  |

### Investigation

A delivery investigation. A timely report starts it and confirms nothing.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| investigation_id | Identifier | yes | Investigation identifier. |  |
| order_id | Identifier | yes | Order. |  |
| shipment_id | Identifier | yes | Parcel. |  |
| window_basis | one of delivery_plus_30_days, handover_plus_60_days | yes | Which deadline applied. |  |
| status | one of reported, finding_recorded, late_arrival_review | yes | Status. |  |
| finding | object or null | yes | Audited finding, null until recorded. |  |
| outcome | Outcome | yes | Outcome class. |  |
| revision | Revision | yes | Investigation revision. |  |

### FindingRequest

An audited finding after evidence review. It authorizes no refund.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| kind | one of loss, non_receipt, missing_units | yes | Finding. |  |
| units | list of UnitSelection | yes | Affected units. |  |
| evidence_refs | list of string | yes | Evidence. |  |

### LateArrivalRequest

Late arrival of the original after a remedy started.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| arrival_evidence_ref | string | yes | Evidence of the arrival. |  |
| review_note | string | yes | Staff review note. |  |

### ReplacementShipmentRequest

An eligible replacement from After-sales. Every gate already holds.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| order_id | Identifier | yes | Original order. |  |
| case_id | Identifier | yes | Case. |  |
| units | list of UnitSelection | yes | Replacement units. |  |

### CorrectionRequest

Request a correction of an evidenced delivery fact (DEC-171).

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| target | one of handover_time, delivery_time, affected_quantity | yes | Fact to correct. |  |
| shipment_id | Identifier | yes | Parcel concerned. |  |
| corrected_value | string | yes | Corrected value. |  |
| evidence_refs | list of string | yes | Evidence. |  |
| reason | string | yes | Why the recorded fact is wrong. |  |

### Correction

A correction and its decision. The original fact and history are kept.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| correction_id | Identifier | yes | Correction identifier. |  |
| status | one of requested, approved, rejected | yes | Status. |  |
| target | one of handover_time, delivery_time, affected_quantity | yes | Fact. |  |
| original_value | string | yes | Value before. |  |
| corrected_value | string | yes | Requested value. |  |
| requested_by | Identifier | yes | Requester. |  |
| decided_by | Identifier or null | yes | Administrator other than the requester, null until decided. |  |
| outcome | Outcome | yes | Outcome class. |  |
| revision | Revision | yes | Revision. |  |

### CorrectionDecisionRequest

Decision on a correction.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| decision | one of approve, reject | yes | Decision. |  |
| reason | string | yes | Recorded reason. |  |

### VisitScopeRequest

Initialize or retire this service's records for one visit.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| scenario_pack | string | yes | Scenario pack identifier. |  |

### VisitScopeResult

Result of a visit-scope operation.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| visit_id | Identifier | yes | Visit identifier. |  |
| state | one of initialized, already_initialized, retired, already_retired | yes | State of this service's records for the visit. |  |
| records | integer | yes | Records created or retired. |  |
| outcome | Outcome | yes | Outcome class. |  |

### CourierParcel

A parcel handed to the courier's delivery company (DEC-227).

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| shipment_id | Identifier | yes | Shipment identifier. |  |
| order_reference | OrderReference | yes | Customer-facing order reference. |  |
| delivery_address | Address | yes | Recipient and accepted delivery address. |  |
| service | string | yes | Delivery service the customer chose. |  |
| tracking_label | string | yes | Test or simulated tracking label. |  |
| units | list of UnitSelection | yes | Units in the parcel. |  |
| step | one of awaiting_acceptance, accepted, out_for_delivery, attempt_failed, returned, delivered | yes | Where the parcel is with the courier. Awaiting acceptance means handed over and not yet accepted. |  |
| failed_reason | string or null | yes | Reason of the latest failed attempt, null when there is none. |  |
| handed_over_at | Timestamp or null | yes | Latest carrier handover, null after a return to the warehouse. |  |
| delivered_at | Timestamp or null | yes | Recorded delivery. |  |
| revision | Revision | yes | Shipment revision. |  |

### CourierParcels

A page of the courier's parcels, open ones first.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| delivery_company | string | yes | Delivery company the courier works for. |  |
| items | list of CourierParcel | yes | Parcels. |  |
| next_cursor | string | yes | Cursor for the next page, empty at the end. |  |

### DeliveryCompanyCount

Parcels one delivery company received in the period (DEC-239).

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| delivery_company | string | yes | Name of the delivery company. |  |
| parcels | integer | yes | Parcels handed over in the period. |  |
| delivered | integer | yes | How many of those are delivered. |  |

### DeliveryCompanyCounts

Parcels by delivery company, most first.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| items | list of DeliveryCompanyCount | yes | One entry for each company with parcels in the period. |  |

### FailedAttemptRequest

A delivery attempt that failed.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| reason | string | yes | Why the parcel could not be delivered. The customer sees it. |  |
| return_to_warehouse | boolean | yes | True returns the parcel to the warehouse for a new handover. False keeps it with the courier for another try. |  |

### ProviderMessage

One message exchanged with a payment provider or delivery company, limited to listed safe fields (DEC-233).

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| message_id | Identifier | yes | Message identifier. |  |
| order_reference | string or null | yes | Order the message is about, null when it names no single order. |  |
| provider | string | yes | Company the message was exchanged with. |  |
| direction | one of sent, received | yes | Whether the message was sent to the company or received from it. |  |
| purpose | string | yes | What the message is for, in plain words. |  |
| method | string | yes | Request method. |  |
| address | string | yes | Address of the call without its query. A buyer sees only the company's host for payment messages (DEC-197). |  |
| result_code | integer or null | yes | Status code of the answer, null when no answer came. |  |
| request | string or null | yes | Listed fields of the request, laid out for reading. Null when none may be shown. |  |
| answer | string or null | yes | Listed fields of the answer, laid out for reading. Null when none may be shown. |  |
| company_request_number | string or null | yes | The company's own number for the call. Null when it sent none, and always in a buyer's view of payment messages (DEC-197). |  |
| duration_ms | integer | yes | Time until the answer, in milliseconds. |  |
| occurred_at | Timestamp | yes | When the message was first exchanged. |  |
| times | integer | yes | How often the same question had the same answer. |  |
| last_occurred_at | Timestamp | yes | When it was last exchanged. |  |

### ProviderMessagePage

A page of provider messages.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| items | list of ProviderMessage | yes | Messages. |  |
| next_cursor | string | yes | Cursor for the next page, empty at the end. |  |

## SVC-009 After-sales

### EligibleUnits

Units eligible for a return or exchange, from Ordering and recorded delivery.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| order_id | Identifier | yes | Order. |  |
| units | list of object | yes | Eligible units. |  |

### ReturnRequest

A structured return or fault report. No file uploads (DEC-165).

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| order_id | Identifier | yes | Order. |  |
| kind | one of standard, fault | yes | Standard change-of-mind return or a received-item fault. |  |
| fault_category | one of defective, damaged_on_arrival, incorrect_item or null | yes | Fault category, null for a standard return. |  |
| units | list of UnitSelection | yes | Selected units and quantities. |  |
| reason | string | yes | Structured reason code. |  |
| description | string | yes | Customer description. |  |

### ExchangeQuote

A same-product replacement quote after passed inspection (DEC-163, DEC-177). It shows credits, prices and the settlement only, never payment identifiers or funding lines (BR-079).

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| quote_id | Identifier | yes | Quote identifier. |  |
| case_id | Identifier | yes | Case. |  |
| credit_item_cents | NonNegativeCents | yes | Accepted net item value of the returned unit. |  |
| credit_tax_cents | NonNegativeCents | yes | Recorded tax of the returned unit. |  |
| replacement_sku | Sku | yes | Replacement variant of the same product. |  |
| replacement_item_cents | NonNegativeCents | yes | For an identical variant, the returned unit's recorded net item value; for another variant of the same product, its accepted current item price. Repeat exchanges use the returned replacement unit's recorded value (DEC-177). |  |
| replacement_tax_cents | NonNegativeCents | yes | For an identical variant, the returned unit's recorded item tax; for another variant of the same product, newly calculated illustrative item tax under BR-054. |  |
| replacement_delivery_cents | NonNegativeCents | yes | Customer-paid replacement delivery, zero when the store covers it. |  |
| replacement_delivery_tax_cents | NonNegativeCents | yes | Tax on that delivery. |  |
| settlement_cents | integer | yes | Replacement total minus credit. Positive is an extra payment, negative a difference refund, zero neither. | cbc:PayableAmount |
| settlement_kind | one of extra_payment, difference_refund, none | yes | What the settlement requires. |  |
| valid_until | Timestamp | yes | End of validity: fifteen minutes after the quote is issued (BR-070). A new quote is needed after it, and refreshing never extends a stock hold. |  |

### Case

A return, exchange or delivery-remedy case. Request, authorization, handover, receipt, inspection, resale, refund and dispatch stay separate facts.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| case_id | Identifier | yes | Case identifier. |  |
| kind | one of return, exchange, delivery_remedy | yes | Kind. |  |
| order_id | Identifier | yes | Order. |  |
| status | one of requested, authorized, rejected, handover_recorded, received, inspection_passed, inspection_not_accepted, quote_ready, quote_accepted, awaiting_extra_payment, awaiting_refund_approval, ready_for_dispatch, resolved | yes | Case status (LC-008, LC-009). |  |
| units | list of UnitSelection | yes | Units claimed. |  |
| claim_id | Identifier | yes | Unit claim held in Ordering. |  |
| handover_deadline_at | Timestamp or null | yes | Authorization plus 14 days, null before authorization. |  |
| return_method | one of drop_off, pickup or null | yes | How the items come back, null before authorization, after a rejection and for a delivery remedy (DEC-229). |  |
| pickup_company | string or null | yes | Delivery company that picks the items up, null for a drop-off. It is the company that delivered the order. |  |
| return_address | string or null | yes | Name and address of the chosen warehouse, copied when it was chosen. Null for a pickup and until staff choose one (DEC-230). |  |
| drop_off_receipt | string or null | yes | Drop-off receipt number the buyer gave, null until then. It proves nothing until staff record the handover. |  |
| fault_remedy | one of replacement, refund or null | yes | What a fault report earns, null for other cases and before authorization. A planned replacement becomes a refund if the stock runs out before the inspection passes (DEC-231). |  |
| quote | ExchangeQuote or null | yes | Current quote, null when none. |  |
| timeline | list of CaseTimelineStep | yes | The customer-facing case timeline, composed from the facts recorded for the case (DEC-215). |  |
| inspection_result | one of passed, not_accepted or null | yes | Inspection result once recorded, null before. |  |
| outcome | Outcome | yes | Outcome class of this command. |  |
| revision | Revision | yes | Case revision. |  |

### CaseTimelineStep

One step of the case timeline. A step is done only when its fact is recorded. Handover, receipt and inspection do not apply to a delivery remedy, and later steps do not apply once a request is rejected.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| step | one of requested, authorized, handed_over, received, inspected, resolved, rejected | yes | The step. |  |
| state | one of done, current, pending, not_applicable | yes | Where the case is with this step. |  |
| recorded_at | Timestamp or null | yes | When the step was recorded, null until then. |  |

### CasePage

A page of cases.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| items | list of Case | yes | Cases. |  |
| next_cursor | string | yes | Cursor for the next page, empty at the end. |  |

### AuthorizationDecisionRequest

Authorize or reject a request. No discretionary exceptions exist (DEC-166).

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| decision | one of authorize, reject | yes | Decision. |  |
| reason_code | string | yes | Recorded reason. |  |
| return_method | one of drop_off, pickup | no | How the items come back when authorizing: buyer drop-off, the default, or courier pickup, which is available in the demonstration only (DEC-229). Ignored for a rejection. |  |
| warehouse_id | Identifier | no | Warehouse the buyer sends the items to. Required when authorizing a drop-off, ignored otherwise (DEC-230). |  |
| fault_remedy | one of replacement, refund | no | What a confirmed fault earns when authorizing. Required for a fault report and must match the stock: replacement while the units are in stock, refund only when they are not. Ignored otherwise (DEC-231). |  |

### HandoverRecordRequest

Return-carrier handover, evidenced by test or simulated data.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| carrier_ref | string | yes | Carrier reference. |  |
| handed_over_at | Timestamp | yes | Recorded handover instant. |  |

### ReceiptRequest

Physical receipt of returned units.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| received_at | Timestamp | yes | Receipt instant. |  |
| units | list of UnitSelection | yes | Units received. |  |

### InspectionRequest

Inspection findings, recorded by staff.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| result | one of passed, not_accepted | yes | Result. |  |
| fault_confirmed | boolean or null | yes | Whether a reported fault was confirmed, null for a standard return. |  |
| findings | string | yes | Findings. |  |
| accessories_complete | boolean | yes | Whether required accessories are present. |  |

### ResaleDecisionRequest

The separate resale decision. Stock is credited once.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| units | list of object | yes | Decisions. |  |

### ResaleDecision

A recorded resale decision.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| decision_id | Identifier | yes | Decision identifier. |  |
| case_id | Identifier | yes | Case. |  |
| credited_units | integer | yes | Units credited to saleable stock. |  |
| held_units | integer | yes | Units held as non-saleable. |  |
| outcome | Outcome | yes | Outcome class. |  |

### RefundEligibility

Eligible refund components of a case with their funding payments.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| case_id | Identifier | yes | Case. |  |
| components | list of object | yes | Components. |  |

### ExchangeRequest

Request a same-product replacement.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| order_id | Identifier | yes | Order. |  |
| units | list of UnitSelection | yes | Units to exchange. |  |
| replacement_sku | Sku | yes | Replacement variant. It must belong to the same product. |  |
| reason | string | yes | Reason code. |  |
| fault_category | one of defective, damaged_on_arrival, incorrect_item or null | yes | Fault category, null for a change of mind. |  |

### QuoteAcceptanceRequest

Accept the reviewed quote.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| quote_id | Identifier | yes | Quote accepted. |  |
| revision | Revision | yes | Case revision the customer saw. |  |

### AlternativeRequest

Choice at a replacement shortage.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| choice | one of other_variant, refund | yes | Choice. |  |
| replacement_sku | Sku or null | yes | Variant when the choice is other_variant, null for a refund. |  |

### RemedyOptions

Options after a confirmed delivery finding.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| case_id | Identifier | yes | Remedy case. |  |
| options | list of object | yes | Options. |  |

### RemedySelectionRequest

The customer's remedy. One entitlement is never both replaced and refunded.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| kind | one of replacement, refund | yes | Remedy. |  |
| units | list of UnitSelection | yes | Units. |  |

### CaseCorrectionRequest

Request a correction of a recorded case fact (DEC-171).

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| target | one of handover_time, receipt_time, inspection_finding, claimed_quantity | yes | Fact to correct. |  |
| corrected_value | string | yes | Corrected value. |  |
| evidence_refs | list of string | yes | Evidence. |  |
| reason | string | yes | Why the recorded fact is wrong. |  |

### CaseCorrection

A correction and its decision. The original fact and history are kept and no deadline is extended.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| correction_id | Identifier | yes | Correction identifier. |  |
| case_id | Identifier | yes | Case. |  |
| status | one of requested, approved, rejected | yes | Status. |  |
| target | one of handover_time, receipt_time, inspection_finding, claimed_quantity | yes | Fact. |  |
| original_value | string | yes | Value before. |  |
| corrected_value | string | yes | Requested value. |  |
| requested_by | Identifier | yes | Requester. |  |
| decided_by | Identifier or null | yes | Administrator other than the requester, null until decided. |  |
| outcome | Outcome | yes | Outcome class. |  |
| revision | Revision | yes | Revision. |  |

### CaseCorrectionDecisionRequest

Decision on a correction.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| decision | one of approve, reject | yes | Decision. |  |
| reason | string | yes | Recorded reason. |  |

### VisitScopeRequest

Initialize or retire this service's records for one visit.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| scenario_pack | string | yes | Scenario pack identifier. |  |

### VisitScopeResult

Result of a visit-scope operation.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| visit_id | Identifier | yes | Visit identifier. |  |
| state | one of initialized, already_initialized, retired, already_retired | yes | State of this service's records for the visit. |  |
| records | integer | yes | Records created or retired. |  |
| outcome | Outcome | yes | Outcome class. |  |

### ReturnDropOffRequest

The buyer's statement that the items were dropped off (DEC-229).

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| receipt_number | string | yes | Number on the drop-off receipt. |  |

### ReturnPickup

A return the courier's delivery company picks up (DEC-229).

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| case_id | Identifier | yes | Case identifier. |  |
| order_reference | OrderReference | yes | Customer-facing order reference. |  |
| pickup_address | Address | yes | Buyer and address, taken from the order's accepted delivery address. |  |
| units | list of UnitSelection | yes | Units to collect. |  |
| collect_by | Timestamp | yes | Handover deadline of the case. |  |
| collected_at | Timestamp or null | yes | Recorded collection, null until then. |  |
| revision | Revision | yes | Case revision. |  |

### ReturnPickupPage

A page of the courier's return pickups. A pickup leaves the list when the warehouse receipt is recorded.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| delivery_company | string | yes | Delivery company the courier works for. |  |
| items | list of ReturnPickup | yes | Pickups. |  |
| next_cursor | string | yes | Cursor for the next page, empty at the end. |  |

### ReturnWarehouseRequest

The warehouse a drop-off goes to (DEC-230).

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| warehouse_id | Identifier | yes | Chosen warehouse. |  |

### WarehouseRequest

Name and address of a return warehouse (DEC-230).

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| name | string | yes | Unique name. |  |
| address | string | yes | Full address as the buyer sees it. Line breaks are kept. |  |

### Warehouse

A place buyers send returns to. It holds no stock figures (DEC-230).

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| warehouse_id | Identifier | yes | Warehouse identifier. |  |
| name | string | yes | Unique name. |  |
| address | string | yes | Full address as the buyer sees it. Line breaks are kept. |  |
| revision | Revision | yes | Warehouse revision. |  |

### WarehousePage

A page of return warehouses, by name.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| items | list of Warehouse | yes | Warehouses. |  |
| next_cursor | string | yes | Cursor for the next page, empty at the end. |  |

## SVC-010 Notifications

### InAppUpdate

A milestone update shown in the store. It states a recorded fact and creates none.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| update_id | Identifier | yes | Update identifier. |  |
| message_ref | string | yes | Message catalog entry, MSG-001 to MSG-016. |  |
| title | string | yes | Headline from the message catalog. |  |
| body | string | yes | Text from the message catalog with its values filled. |  |
| source_event | string | yes | Event that recorded the milestone. |  |
| record | RecordRef | yes | Order or case the update is about. |  |
| created_at | Timestamp | yes | When recorded. |  |
| read | boolean | yes | Whether the customer opened it. |  |

### InAppUpdatePage

A page of updates.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| items | list of InAppUpdate | yes | Updates, newest first. |  |
| next_cursor | string | yes | Cursor for the next page, empty at the end. |  |

### CommercePreference

Commerce-email preference. Account-wide for a registered customer, per order for a verified guest (DEC-167).

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| scope | one of account, guest_order | yes | Scope. |  |
| scope_id | Identifier | yes | Account or guest order. |  |
| email_enabled | boolean | yes | Whether commerce email is enabled. In-app progress is unaffected. |  |
| effective_at | Timestamp | yes | When the setting took effect. |  |
| revision | Revision | yes | Preference revision. |  |
| outcome | Outcome | yes | Outcome class. |  |

### SetPreferenceRequest

Mute or enable commerce email. Re-enabling never sends a muted backlog.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| scope | one of account, guest_order | yes | Scope. |  |
| scope_id | Identifier | yes | Account or proved guest order. |  |
| email_enabled | boolean | yes | New setting. |  |

### SampleMessage

A synthetic message in one visit's private inbox.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| message_id | Identifier | yes | Message identifier. |  |
| persona_id | Identifier | yes | Persona that receives it. |  |
| message_ref | string | yes | Message catalog entry, MSG-001 to MSG-016. |  |
| kind | one of commerce, confidential | yes | Commerce update or confidential message. |  |
| subject | string | yes | Subject. |  |
| body | string | yes | Body. A confidential sample message shows a synthetic code. |  |
| received_at | Timestamp | yes | When it arrived. |  |

### SampleInboxPage

A page of sample messages.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| items | list of SampleMessage | yes | Messages of one persona. |  |
| next_cursor | string | yes | Cursor for the next page, empty at the end. |  |

### ConfidentialDeliveryRequest

Deliver a proof, recovery or invitation message requested by Access.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| message_ref | string | yes | Message catalog entry, MSG-001 to MSG-016. |  |
| recipient_kind | one of account, guest_order, invitee, persona | yes | Who receives it. |  |
| recipient_id | Identifier | yes | Account, order, invitation or persona. |  |
| recipient_email | string or null | yes | Destination for normal email, null for a persona. Confidential: never logged or published. | confidential, never logged |
| values | object | yes | Values for the template, such as the code. Confidential: never logged or published. | confidential, never logged |
| visit_id | Identifier or null | yes | Visit of a persona, null for normal email. |  |

### DeliveryReceipt

Hand-off of a message to its channel. Acceptance is not delivery.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| delivery_id | Identifier | yes | Delivery attempt identifier. |  |
| channel | one of email, sample_inbox | yes | Channel used. |  |
| status | one of handed_off, failed, uncertain | yes | Attempt status. Uncertain is not failure. |  |
| outcome | Outcome | yes | Outcome class. |  |

### ChannelResult

Provider-neutral channel outcome after adapter normalization.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| delivery_id | Identifier | yes | Delivery attempt. |  |
| provider_event_id | string | yes | Provider event identity for replay protection. |  |
| status | one of delivered, bounced, deferred | yes | Reported outcome. |  |
| occurred_at | Timestamp | yes | When it happened. |  |

### ChannelAck

Acknowledgement.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| accepted | boolean | yes | True when recorded or already recorded. |  |
| outcome | Outcome | yes | Outcome class. |  |

### VisitScopeRequest

Initialize or retire this service's records for one visit.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| scenario_pack | string | yes | Scenario pack identifier. |  |

### VisitScopeResult

Result of a visit-scope operation.

| Field | Type | Required | Description | UBL reference |
| --- | --- | --- | --- | --- |
| visit_id | Identifier | yes | Visit identifier. |  |
| state | one of initialized, already_initialized, retired, already_retired | yes | State of this service's records for the visit. |  |
| records | integer | yes | Records created or retired. |  |
| outcome | Outcome | yes | Outcome class. |  |
