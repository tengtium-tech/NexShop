# SVC-001 Access

Version 0.1 | October 2026 | Status: Drafted; operations and events are Proposed; enrollment details, the staff authenticator window (deferred to the branch security profile, DEC-190) and owner-recovery implementation remain OPEN.

| Item | Value |
| --- | --- |
| Context | BC-001 Access and identity |
| Code | ACC |
| Workflows | BW-002, BW-003 (staff access), BW-001 (persona identity); WF-ACC-002 to WF-ACC-005, WF-ACC-007 to WF-ACC-009 |
| Operations | 26 (OP-ACC-001 to OP-ACC-026) |
| Events published | 3 (EVT-ACC-001 to EVT-ACC-003) |
| Domain record | [Access and identity](../../03-domains/access-and-identity.md) |

## 1. Purpose and boundary

Access owns who someone is and what proof they hold: normal customer accounts, verified email, purpose-bound proof codes, guest-order access grants, staff identities with their role, state and authentication factors, and the identity contexts used by demonstration personas.

Access does not own order ownership, which belongs to Ordering. It gives Ordering the name and email of people who signed up, on a call between services only, for the staff customer list (DEC-237). A verified identity is evidence, not an automatic attachment to an order. Access does not approve refunds, own visit validity (Demonstration), send messages (Notifications delivers confidential proof messages for it), or hold any commerce record. It grants no role beyond guest, customer, operations and administrator, and there is no owner or superuser role in the application.

## 2. Workflows served

| Workflow | Access responsibility |
| --- | --- |
| BW-001 | Resolve visit-bound synthetic persona identities for [Demonstration](demonstration.md) |
| BW-002 | Registration, sign-in, email verification, password recovery, guest-order proof; revoke guest grants after linking |
| BW-003 | Staff invitation, activation, sign-in, factor recovery, role change, suspension and restoration |

## 3. Owned records

| Record family | Meaning | Lifecycle |
| --- | --- | --- |
| Customer account | Email, password credential state, verified-email state, linked external identifier | LC-002 |
| Staff identity | Role (operations or administrator), access state (invited, active, suspended), authenticator enrollment, recovery-code set, or linked external identifier | LC-002 |
| Proof grant | A purpose-bound proof for one recipient and purpose: account verification, password recovery, guest-order access or staff invitation. Single use, with a validity period | LC-002 |
| Guest-order grant | Access to one unlinked order, bound to the order association version that Ordering holds | LC-002 |
| Session | Authenticated access context for a customer or staff identity | LC-002 |
| Persona identity | Synthetic identity bound to one visit | LC-001 |
| Security audit | Who did what to an identity, with outcome and no secrets | |

## 4. Operations

| ID | Operation | Kind | Caller and authority | Outcome and key rules | Source |
| --- | --- | --- | --- | --- | --- |
| OP-ACC-001 | RegisterCustomer | Command | Public | Creates an unverified account. Browsing and sign-in work while unverified | FR-ACC-003, FR-ACC-011; PERM-005 |
| OP-ACC-002 | SignInCustomer | Command | Customer | Email and password, or external sign-in evidence. A first external sign-in creates a customer account; a matching existing email needs that account's password once (DEC-224). Does not grant staff access. A retry with the same operation identity returns the recorded outcome and never a session credential, a consumed proof or a second code (DEC-189). | FR-ACC-014, FR-ACC-055; PERM-006 |
| OP-ACC-003 | RequestEmailProof | Command | Public or customer | Purpose-bound request for verification, password recovery or guest-order access. Generic response before verification. For a guest order, Ordering supplies the stored recipient through [OP-ORD-007](ordering-and-promotions.md); the caller cannot choose the destination. The code goes out through [OP-NTF-006](notifications.md). Code validity, attempt and resend limits follow DEC-172. A retry with the same operation identity returns the recorded outcome and never a session credential, a consumed proof or a second code (DEC-189). | FR-ACC-008, FR-ACC-017, FR-ACC-023; PERM-007, PERM-013 |
| OP-ACC-004 | SubmitEmailProof | Command | Public or customer | Verifies and consumes the proof once. Result is limited to its purpose. A guest-order code cannot verify an account or reset a password. A retry with the same operation identity returns the recorded outcome and never a session credential, a consumed proof or a second code (DEC-189). | FR-ACC-008, FR-ACC-023; TV-ACC family |
| OP-ACC-005 | ResetPassword | Command | Holder of valid recovery proof | Sets a new password only after valid recovery proof. Does not remove a staff authenticator requirement. A successful reset ends all of the account's sessions (DEC-172) | FR-ACC-017; PERM-008 |
| OP-ACC-006 | GetAuthorizationContext | Query | Service | Returns the caller's identity, verified-email state, staff role and state, and visit persona, for the owning service's own checks | FR-ACC-007 |
| OP-ACC-007 | ValidateGuestOrderGrant | Query | Service (Ordering, Fulfillment, After-sales, Notifications) | Confirms a guest grant against the current order association version obtained from [OP-ORD-010](ordering-and-promotions.md). A grant for a linked order is denied | FR-ACC-007, FR-ACC-021 |
| OP-ACC-008 | InviteStaff | Command | Administrator | Records a scoped invitation with the selected role and audit. A demonstration persona cannot send one | FR-ACC-020, FR-ACC-048; PERM-034 |
| OP-ACC-009 | ActivateStaff | Command | Invitee | Requires invitation proof, password setup and authenticator enrollment, then issues single-use recovery codes. External staff evidence may replace password and authenticator, and then no codes are issued (DEC-224). An invitation is not an active administrator. The authenticator acceptance window belongs to the branch security profile (DEC-190). A retry with the same operation identity returns a redacted recorded outcome without the codes; a staff member who lost them asks a different administrator for factor recovery (DEC-198) | FR-ACC-020, FR-ACC-022, FR-ACC-056; PERM-020 |
| OP-ACC-010 | SignInStaff | Command | Staff | Password plus authenticator, or external evidence of both (DEC-224). No staff work is available before both succeed. The authenticator acceptance window belongs to the branch security profile (DEC-190). A retry with the same operation identity returns the recorded outcome and never a session credential, a consumed proof or a second code (DEC-189). | FR-ACC-018, FR-ACC-056; PERM-021 |
| OP-ACC-011 | UseRecoveryCode | Command | Staff | Consumes one code conditionally. Not used with external staff sign-in. Does not bypass password proof or the controls for replacing the factor. A retry with the same operation identity returns the recorded outcome and never a session credential, a consumed proof or a second code (DEC-189). | FR-ACC-022; PERM-022 |
| OP-ACC-012 | AuthorizeFactorRecovery | Command | A different administrator | Controlled identity verification, then new enrollment, with audit. A staff member cannot authorize their own recovery. Last-administrator lockout is outside the application (PERM-035) | FR-ACC-024 |
| OP-ACC-013 | ChangeStaffRole | Command | Administrator | Changes another staff member's role with audit. Denied for self and for any change that removes the last active administrator | FR-ACC-048, DEC-158; PERM-034 |
| OP-ACC-014 | SuspendStaff | Command | Administrator | Removes staff authority without erasing history. Same denials as role change. Ends that person's staff sessions (DEC-175) | FR-ACC-048, FR-ACC-049 |
| OP-ACC-015 | RestoreStaff | Command | Administrator | Restores authority while keeping password and authenticator protection | FR-ACC-049 |
| OP-ACC-016 | ListStaff | Query | Administrator | Staff, roles and states for management | PERM-034 |
| OP-ACC-017 | ValidateStaffAction | Query | Service | Confirms that a staff identity is active with a role that permits a named action at this moment. Owners call it at consequential actions and do not trust a cached role | FR-ACC-005, FR-ACC-012 |
| OP-ACC-018 | BindVisitPersonas | Command | Service (Demonstration) | Creates or reconciles the visit's two customers, one operations and two administrator identities. Stable per visit; repeat is safe | FR-ACC-030, FR-ACC-034 |
| OP-ACC-019 | RetireVisitPersonas | Command | Service (Demonstration) | Revokes the visit's persona identities and sessions | FR-ACC-025 |
| OP-ACC-020 | SignOut | Command | Any signed-in actor | Ends the current session only. A repeat after the credential is revoked gets the normal not-signed-in answer, which counts as signed out (DEC-206). A demonstration persona ends its persona session, a grant separate from the visit grant, and keeps the visit (DEC-207) | FR-ACC-050; PERM-042 |
| OP-ACC-021 | ChangePassword | Command | Customer | Requires the current password and a new password that differs from it. Ends the account's other sessions and keeps the current one. Staff change a password through recovery, not here | FR-ACC-051; PERM-043 |
| OP-ACC-022 | ListSavedAddresses | Query | Customer | The customer's own saved addresses, at most five | FR-ACC-052; PERM-044 |
| OP-ACC-023 | SaveAddress | Command | Customer | Saves one address with a label, at most five. Eligibility for the supported region is rechecked at checkout, and an accepted order's address is never changed. Saving never sets the default by itself; only the customer's choice does (DEC-212) | FR-ACC-052; PERM-044 |
| OP-ACC-024 | RemoveSavedAddress | Command | Customer | Removes one saved address against its revision. If it was the default, none is the default until the customer picks one. Accepted orders keep their own address | FR-ACC-052; PERM-044 |
| OP-ACC-025 | ListStaffAuditHistory | Query | Administrator | Read-only history of staff-access actions, newest first, with no secrets, codes or proof | FR-ACC-053; PERM-048 |
| OP-ACC-026 | UpdateSavedAddress | Command | Customer | Changes a saved address or makes it the default, against its revision. Eligibility is rechecked at checkout, and an accepted order's address is never changed (DEC-208) | FR-ACC-052; PERM-044 |

## 5. Events

Published:

| ID | Event | Published when | Consumers |
| --- | --- | --- | --- |
| EVT-ACC-001 | CustomerEmailVerified | A customer's email verification is recorded | Ordering (offers eligible guest orders for linking) |
| EVT-ACC-002 | StaffAuthorityChanged | Role change, suspension or restoration is recorded | Payments and any owner holding staff-authorized work |
| EVT-ACC-003 | GuestOrderGrantsRevoked | Guest grants for a linked order are removed | Ordering (reconciliation of the linking operation) |

Consumed: EVT-ORD-006 OrderLinkedToAccount (remove guest grants and publish EVT-ACC-003), EVT-DEM-002 VisitRetired (retire persona identities).

Proof codes, invitation codes and recovery material are never published. Confidential delivery uses [OP-NTF-006](notifications.md), not an event.

## 6. Permissions and scope

Public: OP-ACC-001, 003, 004. Customer: 002, 005. Staff identity: 009 to 011. Administrator: 008, 013 to 016. A different administrator: 012. Services: 006, 007, 017 to 019. Demonstration roles cannot invite staff, change global settings or enter another visit (BR-010). Authority comes from the [permission matrix](../../09-security/role-permission-matrix.md); a menu or role label grants nothing.

Added under DEC-196 (details Proposed): OP-ACC-020 any signed-in actor; OP-ACC-021 to 024 and 026 customer; OP-ACC-025 administrator.

Normal customer account retirement (DEC-182) is a controlled, owner-reviewed procedure outside the operations above: interactive access is deactivated first, protected purchase and financial references are reviewed, and only what is safe is removed. It is neither a visit retirement nor a staff suspension, and no erase operation exists.

## 7. Rules enforced here

| Rule | Enforcement in Access |
| --- | --- |
| BR-005 | Email and password or external sign-in for customers; verified email required before account checkout and guest-order linking (checked by Ordering through OP-ACC-006) |
| BR-006 | Guest access needs a short-lived code to the order's stored email; linked orders become account-only |
| BR-007 | Normal staff are invited, then need password and authenticator or external evidence of both; single-use recovery codes; different-administrator recovery |
| BR-008, BR-049 | Role separation; no self role or suspension change; last active administrator protected |
| BR-010 | Ownership and visit isolation for every persona; role switching cannot change a refund preparer |

## 8. Concurrency, failure and recovery

- A lost proof-delivery response reconciles the same proof request. It does not issue a second valid code beside the first.
- A repeated proof submission returns the recorded result; a consumed code cannot be used again.
- Concurrent staff changes preserve at least one active administrator. A change that would leave none loses.
- After linking, every guest-order access is checked against the current association version, so a delayed revocation cannot leave a linked order reachable as a guest order.
- A suspended identity is denied new staff actions at once. Already-admitted work in other services is handled under OPEN-001 and OPEN-012; no service borrows the suspended person's session.

## 9. Verification links

AS-006, AS-007, AS-004, AS-003; VC-BW-002-01 to VC-BW-002-03 and VC-BW-003-01 to VC-BW-003-03; the TV-ACC family in the domain record. All are Planned.

## 10. Open items

| Item | Status |
| --- | --- |
| Changed-email and already-linked-order guest cases | OPEN-011 |
| Initial administrator setup, exact identity checks and enrollment details | OPEN-012, GAP-EXP-002. Last-administrator recovery is an owner procedure outside the application (DEC-172, PERM-035) |
| Detailed fulfillment actions and initial setup | OPEN-001 |
