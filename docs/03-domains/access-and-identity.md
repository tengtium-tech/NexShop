# Access and identity

Version 0.1 | October 2026 | Status: specification in progress, not implementation evidence.

References: DEC-006, DEC-008, DEC-020 through DEC-040, DEC-049, DEC-067, DEC-070, DEC-082, DEC-108, DEC-111, DEC-114 through DEC-118; PQA-022 through PQA-042, PQA-052, PQA-070, PQA-073, PQA-085, PQA-111, PQA-114, PQA-117 through PQA-121. Delivery task: [access and isolated-session behavior](https://github.com/tengtium-tech/NexShop/issues/2).

## Purpose, areas and exclusions

This document specifies two [business areas](domain-catalog.md): **Access and demonstration** and **Basket**.

| Area | Responsible for | Does not control |
| --- | --- | --- |
| Access and demonstration | Customer and guest proof, staff identities and factors, role-based access, and the isolated visit lifecycle with its synthetic personas | Order money, stock or shipment facts. Signing in alone never changes an order. Purchase ownership is checked here but the purchase record belongs to Ordering |
| Basket | Shopping intent, requested quantities and guest/account basket continuity, including the sign-in merge (WF-ACC-001, FR-ACC-016) | Stock holds, accepted prices or orders. A basket neither reserves stock nor freezes a price; checkout reviews current prices and availability under [checkout and payments](checkout-and-payments.md) |

Out of scope here: catalog content ([catalog and inventory](catalog-and-inventory.md)), payment and refund authority ([cancellation and refunds](cancellation-and-refunds.md)), and notification delivery ([customer notifications](customer-notifications.md)).

## Product intent

NexShop is a complete commerce product with normal customer and staff journeys. Optional pre-created demonstration identities make the product easy to explore, but do not replace registration, sign-in, account recovery, or guest checkout. The public portfolio deployment continues to use synthetic data and test operations under the shared budget and isolation requirements.

## Actors and responsibilities

| Actor | Confirmed responsibility | Details still open |
| --- | --- | --- |
| Guest | Browse, search, prepare a basket, check out without an account, and prove unlinked guest-order ownership with an emailed code | Basket merge conflicts, code/session limits, and eligible post-purchase actions; linked orders require account access |
| Signed-in customer | Use email/password and email-code password recovery; verify email before account checkout or linking guest orders; combine and review baskets at sign-in | Proof/session limits and detailed linking/merge eligibility |
| Operations staff | Invited password/authenticator setup with single-use recovery codes, or external staff sign-in (FR-ACC-056); fulfillment, audited return/exchange request authorization and inspection, evidence-based audited loss/non-receipt confirmation, refund-proposal preparation, and eligible returned-goods restocking after a separate resale check | Emergency recovery, exception overrides, other cancellation/fulfillment/stock-adjustment actions; cannot authorize ordinary refunds independently |
| Store administrator | Invited password/authenticator setup or external staff sign-in (FR-ACC-056); staff responsibilities plus catalog, prices, stock, audited promotion creation/change/activation/disabling, staff access management, and refund authorization; no self-approval | Initial administrator setup, emergency recovery, suspension, and other privileged restrictions |
| Courier (demonstration only) | Work the parcels handed to one delivery company: accept, record out for delivery, a failed attempt or the delivery (DEC-227, FR-ACC-057), and collect the returns their company picks up (DEC-229) | None for the demonstration; there is no normal courier account |
| Demonstration participant | Explore two customers with separate purchase ownership, guest checkout, one operations persona, and two distinct administrators; start with labeled sample orders/cases and optional guide plus free exploration; access expires at two hours idle or one day absolute | Reset/cleanup, session/persona linkage, exact scenario data, walkthrough details, and privileged-action simulation; no real invitations, global settings, or cross-visitor access |

These are responsibilities, not a complete permission matrix. Do not infer unrestricted refunds, global account management, or unrestricted access to every visitor's records from a role name. Deployment-owner operations and global secrets are not established storefront/dashboard permissions.

DEC-148 and DEC-149 confirm one staff workspace with role-based sections and dedicated normal staff sign-in. Customer work remains separate; operations and administrators share screens for common authorized tasks. See the [role-permission matrix](../09-security/role-permission-matrix.md), [interaction coverage](../05-experience/role-and-interaction-coverage.md) and [screen catalog](../05-experience/screen-and-navigation-catalog.md). Unverified customers, invitees and recovery situations are access states rather than additional roles. The matrix preserves unresolved permissions instead of granting them from a screen or role name.

## Confirmed requirements

| ID | Requirement |
| --- | --- |
| FR-ACC-001 | Product browsing, search, and basket preparation are available without sign-in. |
| FR-ACC-002 | Checkout offers both a guest path and a signed-in customer path. Registration is not mandatory for guest checkout. |
| FR-ACC-003 | Specify customer registration, sign-in, and account recovery as normal account journeys. |
| FR-ACC-004 | Keep optional pre-created demonstration access alongside the normal guest and account journeys. |
| FR-ACC-005 | Separate operations-staff and store-administrator permissions, with exact permissions specified before implementation. |
| FR-ACC-006 | Preserve ownership checks and separate visitor-session data for demonstration identities. Customer and staff views within a demonstration visit reference the same isolated records. |
| FR-ACC-007 | Account and guest-order access must not expose another customer's orders, payment state, or post-purchase actions. Specify the proof of ownership before building these workflows. |
| FR-ACC-008 | Guest order access requires a short-lived verification code sent to that order's stored email address. An order reference alone never grants access. |
| FR-ACC-009 | Require account-email verification before offering eligible guest orders associated with the same email for linking. The customer explicitly selects the orders to link; no automatic attachment occurs. |
| FR-ACC-010 | Operations staff or administrators may prepare ordinary requested-refund proposals. A different store administrator authorizes them before execution. Qualified system compensation is the explicit DEC-049 exception; approval is not proof of provider-side success. |
| FR-ACC-011 | Allow registration and sign-in while account email is unverified. Enforce verification before account-based checkout or guest-order linking. |
| FR-ACC-012 | Ordinary requested-refund approval requires administrator authority and a different staff identity from the preparer. Role changes, repeated requests, or staff-supplied technical-error labels do not bypass this rule. Qualified compensation is governed by the system policy in DEC-049. |
| FR-ACC-013 | Offer customer, operations, and administrator demonstration roles within the same isolated synthetic workspace. Disable real staff invitations, global settings, and cross-visitor access for every demonstration persona. |
| FR-ACC-014 | Normal customer sign-in uses email and password, or external sign-in under FR-ACC-055. Verification and recovery are separate journeys. |
| FR-ACC-015 | Expire demonstration-workspace access at the earlier of two hours of inactivity and one day from creation. A later visit starts with fresh isolated data rather than inheriting an expired workspace. |
| FR-ACC-016 | Combine the guest basket with the saved account basket when signing in, present the combined result for review, and check quantities, current prices, and availability before checkout. |
| FR-ACC-017 | Customer password recovery requires a short-lived code delivered to the account's stored email before allowing a new password. |
| FR-ACC-018 | All normal operations-staff and administrator accounts require a password plus an authenticator-app code for sign-in, proven by NexShop or by an external identity provider under FR-ACC-056. Enrollment and factor-recovery rules must be specified before implementation. |
| FR-ACC-019 | Deliver demonstration-persona verification/recovery messages only to the visit's private synthetic inbox. Never expose normal customer codes there or send real email for these personas. |
| FR-ACC-020 | A store administrator invites a normal staff member with a selected role. Require the recipient to set a password and enroll an authenticator before granting staff access, or to complete external staff sign-in under FR-ACC-056. |
| FR-ACC-021 | On guest-order linking, invalidate existing guest grants/proofs for that order and deny new guest-verification access. Require sign-in to its owning customer account. |
| FR-ACC-022 | Generate single-use staff recovery codes at authenticator enrollment. Recovery-code use must not bypass password proof or the controls for replacing the lost factor. Emergency recovery follows FR-ACC-024; detailed identity checks and owner recovery remain to be specified. |
| FR-ACC-023 | Registered-customer email verification requires a valid short-lived code delivered to the account email. Verification and password-recovery codes are purpose-specific, even when their entry screens are similar. |
| FR-ACC-024 | If a staff authenticator and all recovery codes are lost, a different administrator must perform controlled identity verification and authorize new enrollment with an audit record. A last-administrator lockout requires a separate owner procedure. |
| FR-ACC-025 | Provide a Start fresh action requiring confirmation for the current demonstration visit. Create a new isolated workspace and safely retire the old one without affecting other visits. |
| FR-ACC-026 | Operations staff or administrators may restock eligible received returns after a separate resale check with audited condition, saleability, quantity, and staff identity. This does not grant operations unrelated stock, pricing, or catalog powers. |
| FR-ACC-027 | Operations staff or administrators may authorize return/exchange requests and record inspection results with an audit record. This does not grant policy-override authority or bypass ordinary distinct-administrator refund approval. |
| FR-ACC-028 | Only store administrators create, change, activate, or disable promotion codes/rules, with an audit record. Operations may view applied discounts on authorized orders but cannot manage promotions. |
| FR-ACC-029 | Operations staff or an administrator may confirm loss/non-receipt after evidence review within the authorized workspace, auditing the finding, evidence, and actor. Confirmation does not bypass ordinary distinct-administrator refund approval; see the [delivery-problem workflow](shipping-and-fulfillment.md#wf-shp-003-report-and-resolve-loss-or-non-receipt). |
| FR-ACC-030 | Provide one operations persona and two distinct administrator identities in each isolated demonstration visit; role switching cannot turn a proposal's preparer into a different identity or authorize self-approval. |
| FR-ACC-031 | Offer an optional guided walkthrough through shopping, fulfillment, and post-purchase work alongside free exploration and permitted persona switching. |
| FR-ACC-032 | Guided progress and free exploration use the same authorized visit and business rules; navigation or skipping instructions cannot bypass ownership, payment, stock, refund approval, expiry, or reset boundaries. |
| FR-ACC-033 | Initialize each demonstration visit with clearly labeled sample orders/cases covering fulfillment, delivery, returns, exchanges, and refunds, while allowing new purchases under the same product rules. |
| FR-ACC-034 | Provide two distinct customer personas and enforce purchase ownership within the visit as well as across visits; shared workspace membership or knowledge of another customer's order reference does not grant customer access. |
| FR-ACC-035 | Target a usable authorized demonstration visit within sixty seconds from the visitor's startup action; showing a page alone does not establish that the visit is ready. Actual deployment performance must be measured. |
| FR-ACC-036 | Show factual startup progress and offer retry when the sixty-second target is exceeded; do not falsely label an unavailable or still-initializing visit as ready. |
| FR-ACC-037 | Verify the initial deployment with three simultaneous independent visitors using isolated shopping/staff workflows, checking responsiveness, ownership, and the existing sixty-second startup target. Do not present this testing target as measured capacity or an automatic visitor cap. |
| FR-ACC-038 | During detected temporary overload, explain that a new demonstration visit cannot start yet and offer retry without a waiting queue; preserve the sixty-second target and do not infer an admission cap from the three-visitor test target. |
| FR-ACC-039 | When the frontend remains reachable but the live demo backend is unavailable, keep the project overview and valid documentation/source links visible, clearly label the live demo unavailable, and offer retry. A visible fallback is not a ready visit. |
| FR-ACC-040 | When sign-in merges a guest basket and saved account basket, add quantities for the same sellable variant and show the combined basket for review. Different variants remain distinct; checkout stock validation still applies. |
| FR-ACC-041 | If a merged basket requests more stock than currently available, retain the requested quantity and flag the shortage. Allow customer edit/removal and block checkout while that quantity is unavailable; never silently reduce or remove the line to fit stock. |
| FR-ACC-042 | Retain a variant no longer offered for sale as an unavailable merged-basket line with an explanation. Require customer removal before checkout; do not silently remove the line or substitute a different variant. |
| FR-ACC-043 | Save the combined account basket once when merge succeeds, without requiring an extra acceptance action before saving, then present it for review. Retire the guest basket only after the account save succeeds. |
| FR-ACC-044 | A failed save must not lose the original baskets. Reconcile uncertain or repeated merge attempts before reapplying guest quantities; never add the same guest contribution twice or claim a save succeeded without confirmation. |
| FR-ACC-045 | If another device changes the account basket before merge saving, recalculate against its latest state and retry without overwriting newer edits. Save the successful result once and show it for review; reconcile an uncertain previous merge before any new addition. |
| FR-ACC-046 | If sign-in succeeds but basket merging cannot finish, keep the customer signed in and allow browsing. Show the merge problem and retry, preserve recoverable data, and block checkout until the merge is resolved. |
| FR-ACC-047 | Present a login-first public demonstration entry with visible default or suggested sample credentials. Keep guest browsing, Guided demo and About this project accessible; sample-account access must preserve visitor isolation and normal account access rules. |
| FR-ACC-048 | Administrators may invite, change roles and suspend/restore other staff with audit. Deny self-directed role/suspension changes and any change removing the last activated, unsuspended administrator under DEC-158. |
| FR-ACC-049 | Staff restoration preserves required password/authenticator protection; invitations are not active administrators. Suspension removes staff authority without erasing history, while owner-recovery and exact session/execution rules remain separately specified. |

## Initial journey catalog

| ID | Journey | Specification status |
| --- | --- | --- |
| WF-ACC-001 | Browse and prepare a basket as a guest | Entry behavior and combine/review at sign-in confirmed; conflict/concurrency details pending |
| WF-ACC-002 | Complete guest checkout and later access the order | Email-code ownership proof confirmed; access flow below; timing and detailed failure rules pending |
| WF-ACC-003 | Register and sign in as a customer | Email/password, email-code verification, and verification gates confirmed; proof/session limits pending |
| WF-ACC-004 | Recover account access | Customer email-code password recovery confirmed; limits, session changes, and staff factor recovery pending |
| WF-ACC-005 | Associate guest orders with an account | Verified-email matching and customer opt-in confirmed; flow below; detailed eligibility and post-link access pending |
| WF-ACC-006 | Enter and switch roles within an isolated demonstration visit | Two customers, one operations/two administrators, guest checkout, labeled sample orders/cases, optional guide plus free exploration, restrictions, and expiry confirmed; session/persona linkage, exact scenario/guide details, and cleanup pending |
| WF-ACC-007 | Perform staff actions under role permissions | Roles, staff authenticator requirement, and refund approval split confirmed; remaining action matrix and enrollment/recovery pending |
| WF-ACC-008 | Invite and activate a staff member | Invitation, password setup, and authenticator prerequisites confirmed; invitation proof/expiry and initial administrator setup pending |
| WF-ACC-009 | Recover and replace a lost staff authenticator | Single-use codes and different-administrator emergency authorization confirmed; identity checks, replacement details, and owner fallback pending |

Full normal flows, branches, remaining timers, resulting states, and diagrams will follow the outstanding decisions. This document selects email/password for normal customer sign-in and the demonstration idle/absolute access limits. It does not select an identity provider, wire contract, token format, normal account-session duration, or verification/recovery timing.

## Basket continuity at sign-in: WF-ACC-001

A visitor may build a basket anonymously. If the visitor signs in to a customer account with a saved basket, combine their guest and account baskets and present the result for review. Signing in and combining baskets do not reserve stock, freeze prices, or bypass account-email verification before account checkout.

DEC-133 / PQA-146 selects addition for matching sellable variants: guest quantity two plus saved-account quantity three becomes a requested quantity of five. Retain distinct variant identities; different colors/layouts of one product are not automatically the same basket line. Other distinct variants remain in the combined basket.

DEC-134 / PQA-147 selects retaining the requested quantity when stock is insufficient. If the merged basket requests five keyboards and only three are currently available, show five and flag the shortage. Let the customer edit or remove the line, without silently capping it at three or removing it. Block checkout while any requested quantity is unavailable. If availability changes, normal current-stock validation still applies; the earlier shortage does not reserve stock or permanently invalidate the basket.

DEC-135 / PQA-148 selects retaining a variant no longer offered for sale as an unavailable line. Explain why it cannot be purchased and require the customer to remove it before checkout. Do not silently drop the selection or replace it with another color, layout, or variant. Existing stock does not make an unsellable variant eligible for purchase. This rule concerns basket review; broader catalog visibility and retention design are not selected here.

DEC-136 / PQA-149 selects saving the combined account basket once when the merge succeeds, then showing it for review. No separate Accept merged basket action is required before persistence. Retire the source guest basket only after confirmed successful saving to the account. Retirement means it cannot contribute again to a repeated merge; exact storage cleanup is a later design detail.

DEC-137 / PQA-150 selects recalculation using the latest account basket if another device changes it before merge saving. For example, guest quantity two plus an account quantity changed from three to four becomes six, saved once if successful and shown for review. Preserve the newer account edit rather than overwriting it with a result calculated from the old quantity. Revalidate the recalculated basket's current prices, availability, and saleability under the existing review rules.

If saving definitively fails, preserve the original baskets for recovery and do not report the combined basket as saved. If the result is uncertain, reconcile the authoritative outcome before reapplying guest quantities; a lost response does not prove the merge failed. Retrying or signing in again must not add the same guest contribution twice or overwrite edits made after a successful merge by replaying its old result. Recalculation concerns a contribution not already committed. Detailed retry/failure presentation, retry bounds, operation/version contracts, guest-source changes during merging, reconciliation, and cleanup remain under OPEN-013.

DEC-138 / PQA-151 keeps successful sign-in valid when the basket merge cannot finish. Allow browsing, explain the merge problem, and offer retry. Block account checkout until the merge is resolved; do not silently continue with only the old saved basket. Preserve recoverable data and reconcile uncertain outcomes before retrying. Detailed retry bounds and recovery mechanisms are technical-design work under OPEN-013.

The customer must be able to review resulting items, quantities, current prices, and availability before checkout. Saving the merged basket does not itself satisfy that review or place an order. Stock validation is still required; a combined quantity is shopping intent, not proof of availability or a stock reservation. Preserve normal account ownership and demonstration-workspace isolation throughout merging and recovery.

## Guest order verification: WF-ACC-002

Precondition: an unlinked guest purchase exists with a stored contact email. The order reference identifies a purchase but is not an access credential. Once the order is linked to a customer account, guest verification and previously issued guest access must no longer grant access to it.

1. The guest submits the order reference through the order-access flow.
2. For an eligible order, send a short-lived code to its stored email address. The caller cannot substitute another destination email in this request.
3. The guest submits the received code for that verification request and order.
4. Validate the code and its request/order scope before granting access limited to that order.
5. Enforce applicable order-state and permission rules independently for tracking, cancellation, return, exchange, or refund-related actions.

Safeguards to specify in detail: single-use proof, generic responses before verification, bounded request/attempt rates, resend behavior, expiry, delivery failure, order-access duration, and privacy-safe audit records. Missing, wrong, expired, or reused proof must not grant access. Normal customer-account access is not granted by guest-order verification.

## Registered-customer verification gate: WF-ACC-003

Normal customer sign-in uses email and password. Registration and sign-in do not require completed email verification. An unverified customer may use public browsing and basket functions. Before placing an account order or linking guest orders, require verified account email. Signing in alone is not proof of email verification.

When an unverified customer reaches a protected step, present the verification requirement and preserve shopping intent. Failure, expiry, or interrupted delivery must not bypass the gate. The guest checkout path remains separate; choosing it does not grant account-order history or guest-order linking privileges.

Verify the account email through a short-lived code delivered to that address. Scope the proof to the account and verification purpose. Only successful verification satisfies the checkout/linking gate; a guest-order code or password-recovery code cannot be reused as account-verification proof. Proof lifetime, retry limits, resend/delivery failure, changed-email behavior, and other protected account actions remain to be specified.

## Customer password recovery: WF-ACC-004

1. The customer requests password recovery for an account.
2. For an eligible account, send a short-lived recovery code to its stored email address. The requester cannot substitute the destination.
3. Validate the submitted proof for the account and recovery purpose before allowing a new password.
4. Apply the new password and consume the recovery proof. Repeated use must not authorize another reset.
5. Apply the session-invalidation policy once that policy is specified.

Use a generic pre-verification response and bounded request/attempt behavior. Wrong, expired, reused, or differently scoped codes must not reset a password. A guest-order access code is not an account-recovery code. Password recovery does not automatically waive an additional staff authenticator requirement. Code lifetime, delivery failure, resend rules, session invalidation, and staff recovery remain open.

## External sign-in

DEC-224 adds external sign-in for normal accounts. An external identity provider proves who a person is. Access decides what they may do, keeps the link to the provider's permanent identifier and issues the NexShop session under the limits of DEC-172. Signing out of NexShop ends only the current NexShop session, not the person's session with the provider.

Customers choose between external sign-in and email with password (FR-ACC-055). A customer who joined through a provider may set a password later through WF-ACC-004. If someone has forgotten the password of the account they want to connect, they recover it first. Being asked for that password does not use up the sign-in evidence, which stays valid until it succeeds or expires. Losing access to the provider does not close the account.

Staff use a separate provider configuration from customers (FR-ACC-056). Suspension in NexShop takes effect even while the provider account is still active. Demonstration personas never use external sign-in.

The implementation branch chooses the providers, the protocol and the evidence checks. At minimum it checks the signature, issuer, intended application, expiry and one-time use. If the provider is unavailable, say so and do not weaken the checks.

## Normal staff sign-in

Both operations staff and store administrators sign in with a password and an authenticator-app code, or with an external provider that proves both factors (FR-ACC-056). Password validation alone does not grant a staff session. Define enrollment, failed-attempt handling, lost-factor recovery, factor changes, and privileged-session invalidation before implementing normal staff access.

Normal staff account provisioning and authenticator recovery are distinct from the optional demonstration path. Public demonstration controls must not create normal staff accounts, reveal real factors, or disable staff verification.

### Staff invitation and activation: WF-ACC-008

1. An authorized store administrator chooses the invited staff role and intended recipient.
2. Deliver an invitation bound to that recipient and the approved role.
3. The recipient proves possession of the invitation through the specified acceptance mechanism, sets a password, and enrolls an authenticator, or completes external staff sign-in instead.
4. Grant staff access only after all required setup succeeds and the invitation remains valid.
5. Record the inviter, intended role, acceptance, and activation outcome without exposing credentials.

An invitation alone is not an active staff session. Uncompleted, revoked, expired, or replayed invitations must not activate an account. Invitation proof format/lifetime, duplicate/existing-account handling, role changes during acceptance, and the first-administrator bootstrap remain open. Public demonstration personas cannot send real invitations or activate normal staff accounts.

### Lost authenticator recovery: WF-ACC-009

Generate single-use recovery codes during staff authenticator enrollment and allow the staff member to store them securely. A recovery code substitutes for proof of the lost factor during a controlled recovery path, not for the account password. Consume it when used so retries or concurrent requests cannot reuse it to gain another recovery authorization.

Specify replacement-factor enrollment, invalidation of the old factor, replacement of recovery-code sets, session handling, and security notifications before implementation. A normal email password reset or a public sample inbox cannot remove the staff-factor requirement.

If all recovery codes and the authenticator are lost, a different administrator performs controlled identity verification and authorizes new enrollment. Record the affected identity, authorizer, justification, and outcome without storing credentials. The affected staff member cannot authorize their own emergency recovery. If no accessible administrator remains, use a separately documented owner recovery procedure outside the ordinary self-service flow. Exact identity checks, re-enrollment restrictions, notifications, and the last-administrator procedure remain open; this decision does not permit an unchecked factor-removal button.

## Explicit guest-order linking: WF-ACC-005

Preconditions: the customer is signed in and the account email is verified. Detailed eligibility rules remain open; access after linking is account-only.

1. Identify eligible guest orders matching the verified account email.
2. Offer the eligible purchases for review without attaching them automatically.
3. The customer selects which orders to link and confirms.
4. Recheck identity, verified-email match, and current eligibility before attaching selected orders to that customer account.
5. Invalidate previous guest grants/proofs and disable new guest-verification access for the linked orders.
6. Return the resulting account-order associations without duplicating orders or changing their commercial/payment history. Subsequent access requires the owning customer account to sign in.

An email typed into an unverified profile is insufficient. Concurrent requests and retries must not assign an order to multiple accounts or leave guest access usable after linking succeeds. Rules for already-linked orders, changed email addresses, and conflicting link attempts remain open. Linking does not recreate an order or abandon an existing cancellation/return case.

## Refund authority boundary

For customer-requested or staff-initiated refunds, operations staff or an administrator review the case and prepare a proposal for a different administrator's approval. The proposal identifies the affected purchase and requested refund. A store administrator with a different staff identity from the preparer approves or rejects it. An administrator who prepares a proposal also needs approval from another administrator. Switching roles does not change the preparer's identity or permit self-approval. Execution must use the approved proposal; material changes require a fresh approval. Provider failure or an uncertain result must remain distinct from approval and be reconciled without duplicate refunds.

DEC-049 permits narrowly defined system compensation for verified technical failures, with duplicate protection and an audit record. This is an explicit exception, not unrestricted refund authority for staff. A staff-supplied reason cannot reclassify an ordinary refund to bypass approval. Ambiguous cases require review. See [checkout and payment compensation](checkout-and-payments.md).

Amount calculations, partial refunds, cancellation/return eligibility, and detailed refund states belong to the upcoming commerce specification. This authority decision does not resolve those business rules.

## Optional demonstration-role boundary: WF-ACC-006

Provide two distinct customer personas, guest shopping, one operations persona, and two administrators with distinct staff identities within each visit's isolated synthetic workspace. Exact sample identity details remain open. Its personas must observe the same product permissions and refund preparer/approver checks. One visitor can explore multiple synthetic staff identities; that demonstrates identity-level authorization and does not establish two independent real people.

Sharing a visit does not give one customer access to the other's purchases, case actions, or protected purchase content. Switching to another explicitly selected demonstration persona changes the active identity rather than transferring purchase ownership or merging accounts. Customer access still requires that identity's ownership; staff access follows the staff role within the visit. Guest verification and explicit account linking retain their existing proof/ownership gates.

The staff composition supports an operations-prepared proposal approved by an administrator, and an administrator-prepared proposal approved by the other administrator. Keep the preparer's identity attached to the proposal; changing a role label, reopening a view, or revisiting a guide step cannot make self-approval valid. Both administrators may be tried in the same synthetic visit under its normal restrictions.

Every demonstration role is denied real staff invitations, global application settings, and access to another visitor's workspace. A demonstration administrator is not a deployment owner or global operator. Choosing a role must not change the workspace scope. Session linkage, reset/cleanup, and simulated staff-management behavior remain open; this decision does not change normal staff onboarding or authenticator requirements.

Demonstration access expires at the earlier of `last qualifying activity + 2 hours` and `workspace creation + 1 day`. Activity may extend the idle deadline but not the absolute deadline. A valid visit can resume its isolated data; an expired visit receives a fresh workspace. Expired access must not become valid again merely because another request arrives.

DEC-174 defines qualifying activity as intentional authorized navigation, search, basket or case actions and persona switching, excluding background polling, health checks and automatic retries. Define how role views share the activity clock. Access expiry is distinct from physical deletion: specify how pending test payments, queued events, reconciliation, and stored records are settled or retired before cleanup. No immediate destructive cleanup behavior is selected by the access-lifetime decision.

### Login-first recruiter entry

DEC-139 / PQA-152 revises the preceding storefront-first preference. Open the public demonstration on a login screen with clearly labeled sample accounts and visible default or suggested credentials, allowing recruiters to explore without creating an account. Keep Browse as guest, Guided demo and About this project easy to find. Guest browsing remains available without sign-in; the entry screen does not make registration mandatory.

Provide sample access for the confirmed two customers, one operations persona and two administrators. Publicly displayed sample credentials grant access only within the visitor's isolated synthetic workspace; they are not normal customer/staff credentials or authority to enter another visitor's records. Normal email/password sign-in, registration and recovery remain available separately. Normal staff authenticator requirements remain in force.

Proposed presentation: show a compact sample-account selector and a Copy or Fill credentials action, clearly separate from normal account sign-in. Exact labels, sample values, staff-factor demonstration and session initialization are design work. A sample-account selection must not itself approve refunds or perform other commerce actions. See the [consolidated product draft](../02-business/product-specification.md) for the proposed screen outline.

### Guided walkthrough and free exploration

Offer an optional guided path through shopping, fulfillment, and post-purchase work, while allowing independent browsing and switching among permitted personas. Following the guide and exploring freely use the same visit's synthetic records and authorized workspace. Leaving the guide does not itself reset the visit or bypass its expiry.

Guide instructions must reflect actual recorded outcomes and preserve the underlying workflows: navigating, skipping an instruction, or returning to a completed step cannot itself charge, dispatch, approve a refund, reserve stock, or grant another role. Repeated navigation must not duplicate business actions. Normal and test/simulated behavior must retain their existing labels; guide completion is not executed-test or deployment evidence.

Exact guide screens, step sequence, sample record contents, progress persistence, scenario recovery, and staff-factor presentation remain design work. In particular, distinguish prepared synthetic scenarios from actions completed by the current visitor; no sample order or walkthrough has been implemented by this decision. See the [recruiter delivery plan](../13-delivery/documentation-and-github-plan.md#recruiter-entry-point).

### Demonstration startup target

From the visitor's action to start the demonstration, target a usable authorized visit within sixty seconds, including access to the prepared personas and sample records for interaction. Show factual startup progress. If the target is exceeded, explain that startup has not met the target and offer retry instead of claiming readiness. This is a confirmed acceptance target, not measured performance or a verified free-hosting capability.

DEC-120 / PQA-123 permits backend services to sleep after inactivity. A returning visitor may see startup progress while dependencies wake, but the end-to-end target remains sixty seconds. Include startup after idle sleep in actual deployment verification; permission to sleep does not establish readiness, extend the timing target, or relax authorization, stock/payment reconciliation, and visit-expiry rules.

DEC-123 / PQA-126 sets the initial verification target at three simultaneous independent visitors, each with an isolated visit. Exercise shopping and staff workflows while checking responsiveness and the existing startup target. Count visitors rather than personas, browser views, services, or providers. This does not establish measured capacity or impose a three-visit admission limit; exact workload, response criteria, overload detection/admission thresholds, and repeat-run protocol remain design work under OPEN-009.

Retry must preserve ownership/workspace boundaries and reconcile any startup already in progress; a timeout does not prove initialization never completed. It must not replay purchases, payments, or other commerce actions. Exact retry/resume and initialization behavior remains design work. Keep original attempt timings so retry cannot conceal an earlier target miss. See the [startup acceptance protocol](../13-delivery/documentation-and-github-plan.md#startup-acceptance-target) for evidence still required under OPEN-009.

### Temporary overload during new-visit startup

DEC-124 / PQA-127 selects a clear busy message and retry when detected temporary overload prevents starting a new demonstration visit. Do not maintain a waiting queue, silently show an unready visit as usable, or promise a queue position. The detection/admission criteria need design and measurement; the three-visitor testing target does not make a fourth visitor automatically ineligible.

This rule concerns new demonstration startup, not checkout/payment retry or an automatic reset/eviction of existing visits. A known rejected startup and an uncertain initialization outcome require different reconciliation; retry must not duplicate a visit or replay commerce actions. Keep the sixty-second target and truthful attempt outcomes. Distinguish temporary overload from a provider outage or exhausted free quota; a retry is an option, not a promise that quota or service availability has recovered.

### Backend-unavailable overview

DEC-128 / PQA-136 selects an overview and status fallback when the frontend remains reachable but the live demo backend is unavailable. Keep the project overview and valid documentation/source links accessible, state that the live demo is unavailable, and offer retry. Do not present live shopping or staff workflows as ready based on the overview alone. Publish links with the intended audience's access; currently private repository/Project links do not yet provide public recruiter access.

Verify that the fallback can render without a working backend. Retry retains the existing initialization, ownership, and commerce-reconciliation rules; it is not an automatic reset or replay of an interrupted purchase. This requirement does not promise availability if the frontend is also unreachable or replace the sixty-second usable-visit target. Status detection, wording, and recovery details remain under OPEN-009. See the [delivery fallback requirement](../13-delivery/documentation-and-github-plan.md#backend-unavailable-entry-point); the fallback has not been implemented or deployed.

### Initial sample orders and cases

Start each visit with clearly labeled sample orders and cases for fulfillment, delivery, returns, exchanges, and refunds. These complement the confirmed sample product catalog and new shopping rather than requiring recruiters to create every earlier order before exploring post-purchase work. Associate each purchase with its customer or unlinked guest ownership and keep editable records isolated from other visits.

Prepared records must have coherent synthetic histories, quantities, accepted amounts, stock effects, and approval identities. Label their provenance as sample data rather than claiming the current visitor placed the order or an external provider actually processed a transaction. Use the ordinary product rules for subsequent actions; a seeded delivered order does not authorize bypassing a return deadline, and a sample refund proposal still requires a different administrator's approval.

Exact counts and scenario selection, customer allocation, dates relative to visit creation, inventory/payment reconciliation, and initialization/retry behavior remain design work. The existing return/report windows and visit lifetime still apply; this decision does not advance a real clock, rewrite deadlines to make actions eligible, or create any provider integration evidence. Confirmed Start fresh creates a fresh isolated visit with its initial sample state and retires the old visit safely under the existing reset rules.

### Start fresh

Allow the visitor to request a fresh demonstration workspace after an explicit confirmation. Bind the action to the current authorized visit; it cannot name another visitor's workspace for reset. Create fresh synthetic data, move that visit's customer/staff views to the new workspace, and retire access to the old one.

Preserve isolation while retiring pending work. Older callbacks and queued events remain associated with their original workspace; they must not update the fresh workspace or another visit. Exact retirement/cleanup timing and pending-test-operation handling still require design. This is not a normal customer account deletion, a store-wide reset, or a way to modify production configuration.

### Private synthetic inbox

Each demonstration visit has a private in-app inbox for its synthetic verification, recovery, and commerce-update messages (DEC-111 / PQA-114; [customer notifications](customer-notifications.md)). It is part of the same isolated workspace, not a global mailbox. Demonstration-persona flows do not send real email. Normal customer and staff messages or codes must never be copied into this inbox, even if a request attempts to label a normal identity as a demonstration identity.

Use the inbox to demonstrate proof entry and expiry rather than pretending an external email was delivered. The application must determine message scope from the authorized identity/workspace. Authentication-factor demonstration details remain open; an authenticator-app factor must not be represented as a normal customer email-code factor.

Normal customer delivery must still be validated at $0 under VERIFY-010. The sample inbox does not establish real email-provider access or replace the normal account recovery requirement.

## Verification catalog

The following are planned acceptance cases, not executed tests:

- **TV-ACC-001:** Anonymous visitors can browse/search and prepare a basket.
- **TV-ACC-002:** Both guest and signed-in checkout paths are available without forcing guest registration.
- **TV-ACC-003:** Registration, sign-in, recovery, and optional demonstration entry remain distinct journeys.
- **TV-ACC-004:** Operations staff cannot perform administrator-only actions once the permission matrix is accepted.
- **TV-ACC-005:** Different demonstration sessions cannot read or modify each other's records.
- **TV-ACC-006:** Customer and staff views of the same demonstration visit can follow its purchase journey.
- **TV-ACC-007:** A guest order requires the selected proof of ownership before access, account linking, or post-purchase action.
- **TV-ACC-008:** Order-reference lookup alone cannot reveal protected order data or substitute a code-delivery email address.
- **TV-ACC-009:** Wrong, expired, reused, or differently scoped verification codes do not grant order access.
- **TV-ACC-010:** Eligible matching guest orders are offered only after verified account-email proof, and only selected orders are linked.
- **TV-ACC-011:** Concurrent/repeated linking does not create duplicate or conflicting ownership.
- **TV-ACC-012:** Operations staff cannot authorize a refund; approval and provider execution success remain separate states.
- **TV-ACC-013:** An unverified account can sign in but cannot place an account order or link guest purchases until verification succeeds.
- **TV-ACC-014:** An administrator cannot approve their own refund proposal, including after a role change; a different authorized administrator may approve an eligible proposal.
- **TV-ACC-015:** All three demonstration role types can explore their permitted synthetic workspace, while real invitations, global settings, and cross-visitor actions are denied.
- **TV-ACC-016:** Normal customer sign-in uses email/password and does not silently verify the contact email.
- **TV-ACC-017:** Either idle expiry or the absolute one-day boundary denies further workspace access; continued activity cannot extend the absolute deadline or resurrect expired access.
- **TV-ACC-018:** Signing in combines and presents guest/account baskets for review; checkout revalidates quantities, current prices, and availability.
- **TV-ACC-019:** Password recovery accepts only valid account/purpose-scoped email proof; invalid, expired, reused, or guest-order codes cannot authorize a reset.
- **TV-ACC-020:** Password-only sign-in cannot grant either normal staff role; both require the authenticator step.
- **TV-ACC-021:** Synthetic inbox messages are visible only within their visit; normal identities cannot route their codes into that inbox and demonstration personas do not trigger real email delivery.
- **TV-ACC-022:** An invitation without completed password/authenticator setup cannot grant normal staff access; revoked/expired/replayed invitations are rejected.
- **TV-ACC-023:** After successful account linking, previously granted guest access and fresh guest-verification attempts cannot access the linked order.
- **TV-ACC-024:** Staff recovery codes require password proof, are single-use under retries/concurrency, and cannot be replaced by a guest/recovery-email code or synthetic message.
- **TV-ACC-025:** Only valid account/purpose-scoped email-verification proof satisfies the account checkout/linking gate; recovery and guest-order codes do not.
- **TV-ACC-026:** Emergency factor recovery requires a different authorized administrator and auditable identity checks; affected staff cannot authorize their own recovery, and the normal flow does not bypass last-administrator safeguards.
- **TV-ACC-027:** Confirmed Start fresh affects only the current visit; old workspace access is retired and old callbacks/events cannot mutate new or unrelated workspace data.
- **TV-ACC-028:** Loss/non-receipt confirmation requires an authorized operations/admin identity, evidence, and an audit record within the case's workspace; a customer identity, another workspace, or the finding alone cannot authorize an ordinary refund.
- **TV-ACC-029:** Each prepared visit offers one operations persona and two distinct administrators; operations/admin-prepared proposals require a different administrator's approval, including after role/view switching.
- **TV-ACC-030:** Optional guided and free exploration operate on the same authorized visit without forcing a reset or changing scope/expiry; navigation cannot impersonate normal staff or access another visitor's records.
- **TV-ACC-031:** Skipping or replaying guide steps cannot bypass business gates, duplicate actions, or present seeded scenarios as actions actually completed by the visitor; both refund approval examples preserve identity-level separation.
- **TV-ACC-032:** A prepared visit includes labeled sample orders/cases for all five confirmed areas and permits new shopping; sample provenance, coherent history, and normal eligibility/approval gates remain intact.
- **TV-ACC-033:** The two customer personas cannot access each other's purchases, cases, or protected purchase content within one visit; switching the selected persona cannot transfer ownership, bypass guest proof, or grant cross-visitor access.
- **TV-ACC-034:** Sample initialization and Start fresh preserve visit isolation and do not reuse mutable records from another visitor or claim provider transactions/current-visitor actions that did not occur; exact fixture/retry cases await design.
- **TV-ACC-035:** Measure end-to-end startup from the visitor's start action to a usable authorized visit with prepared personas/sample records; at or below sixty seconds meets the selected timing target, while a rendered shell alone does not prove readiness.
- **TV-ACC-036:** Startup beyond sixty seconds shows the exceeded/unready state and retry with factual progress; failed dependencies and delayed responses cannot falsely claim readiness or expose another visit.
- **TV-ACC-037:** Retrying uncertain initialization reconciles the authorized visit without replaying commerce actions, violating expiry/reset boundaries, or erasing the original attempt's measured timing; exact recovery cases await design.
- **TV-ACC-038:** Three simultaneous independent visits can be exercised through the selected shopping/staff workload while preserving per-visit isolation, within-visit customer ownership, staff approval identities, and ordinary business gates; record actual outcomes rather than claiming capacity from configuration alone.
- **TV-ACC-039:** Record each concurrent visitor's startup and responsiveness outcomes, including original misses/retries and cold versus warm conditions; exact workload/response thresholds await design, and a target of three cannot silently become an admission cap or a claim about untested larger loads.
- **TV-ACC-040:** Detected temporary overload gives new startup a factual busy message and retry without a waiting queue, false readiness/position, or an automatic fourth-visitor rejection derived from the three-visitor target.
- **TV-ACC-041:** Busy/retry does not reset existing visits, replay checkout/payment actions, duplicate uncertain initialization, or falsely treat an outage/exhausted quota as recovered; detailed detection and reconciliation cases await design.

- **TV-ACC-042:** With the frontend reachable and the backend unavailable, the project overview and valid documentation/source links remain accessible, the live demo is labeled unavailable, and retry is offered without requiring backend initialization to render the fallback.
- **TV-ACC-043:** The fallback does not claim a usable visit or a met startup target, promise recovery from retry, replay commerce actions, reset existing visits, or imply availability during frontend failure; verify intended audience access to linked resources.

- **TV-ACC-044:** Matching-variant guest quantity two and account quantity three produce requested quantity five for review; distinct variants stay separate. The merged basket does not reserve stock, freeze prices, place an order, or bypass checkout stock checks. TV-ACC-047 through TV-ACC-048 cover the confirmed save/retry invariants; detailed concurrent-edit/recovery design remains under OPEN-013.

- **TV-ACC-045:** A merged request for five units with only three available retains five and flags the shortage. The customer may edit/remove the line; checkout remains blocked while a requested quantity is unavailable. No silent quantity reduction/removal, reservation, charge, or order occurs, and later stock changes require normal current-stock validation.

- **TV-ACC-046:** A no-longer-sold variant remains visible as an explained unavailable line after merge, blocks checkout until customer removal, and is neither silently dropped nor replaced by another variant. Available stock alone cannot bypass its unsellable state; other basket lines remain intact.

- **TV-ACC-047:** A successful merge saves the combined account basket once and presents it for review without an extra acceptance action. The guest basket is retired only after saving; repeated attempts or later sign-in cannot apply that same guest contribution again.
- **TV-ACC-048:** A definitive save failure leaves the original baskets recoverable and does not display false success. An uncertain response is reconciled before reapplying guest quantities, without duplicate addition, loss of ownership, or cross-workspace access; detailed recovery mechanics remain to be designed.

- **TV-ACC-049:** If account quantity three changes to four on another device before merge saving, guest quantity two is recalculated to six using the latest account state and saved once if successful. An uncertain earlier result is reconciled before addition; retries cannot duplicate the contribution or overwrite newer edits with an old saved result. Existing stock/saleability and checkout-review gates remain in force.

- **TV-ACC-050:** If sign-in succeeds while merge completion fails or remains uncertain, the customer stays signed in and can browse, sees the merge problem/retry, and cannot check out until resolution. Recovery preserves data, reconciles unknown outcomes, and cannot add the guest contribution twice or silently use the old saved basket as a checkout fallback.

- **TV-ACC-051:** The public entry presents sample-account credentials and the guest/guide/project links. A recruiter can enter a sample persona without registration; the resulting access stays within that visit and preserves customer ownership, distinct refund-approval identities and demo restrictions. Normal accounts retain their own sign-in and staff-factor requirements. This is a planned verification scenario, not an executed result.

- **TV-ACC-052:** Normal staff enter through dedicated sign-in with required password/authenticator proof before accessing their role-scoped workspace. This is a planned case, not executed evidence.
- **TV-ACC-053:** Operations and administrators use common task screens but administrator-only controls remain restricted, including different-identity refund approval and demo restrictions. Shared screens or public sample credentials cannot grant normal staff access. This is a planned case, not executed evidence.
- **TV-ACC-054:** Editing a basket line to quantity three sets the requested total to three. Adding two of the same variant from a product page to a line of three gives five. The sign-in merge still adds guest and account quantities (DEC-192).
- **TV-ACC-055:** After an accepted order the basket is cleared only when it is still at the revision the order was prepared from. A basket edited in the meantime is left intact, and a repeated or uncertain clearing request applies once (DEC-185).
- **TV-ACC-056:** A lost response to a sign-in, email-proof, recovery-code or staff sign-in command, repeated with the same operation identity, returns the recorded outcome and never a consumed proof, a second code or a session credential (DEC-189).
- **TV-ACC-057:** Purge and retirement keep minimal redacted financial, approval, ownership and reconciliation history for ninety days after safe resolution, and longer while a replay horizon or unresolved reference remains. Content and log clocks start at creation and polling never resets them (DEC-181).
- **TV-ACC-058:** A normal customer account is retired only through an authenticated, owner-reviewed request that deactivates access and reviews protected purchase and financial references first. No inactivity rule and no erase operation exists (DEC-182).
- **TV-ACC-059:** Signing out ends only the current session. The credential is refused afterwards, a repeat sign-out after revocation gets the normal not-signed-in answer, other sessions and the demonstration visit are untouched, and a staff or persona session ends the same way (DEC-196).
- **TV-ACC-060:** Changing a password needs the current password. A wrong current password, an unchanged password or one that breaks the rule changes nothing. Success ends the account's other sessions and keeps the current one (DEC-196).
- **TV-ACC-061:** A customer keeps at most five saved addresses and a sixth is refused. Saving, replacing or removing one never changes an accepted order's address, and another customer's saved address is reported as not found (DEC-196).
- **TV-ACC-062:** Only an administrator can read the staff-access audit history. Operations and customers are denied, entries show actor, action, target and time and never a secret, code or proof, and the history cannot be edited (DEC-196).
- **TV-ACC-063:** The store overview is open to operations staff and administrators and refused to couriers and customers (DEC-226), and its order counts and low-stock warnings agree with the owning services' records, as do the parcels by delivery company (DEC-239). When one owner is unavailable that part says so and the rest still shows (DEC-196).
- **TV-ACC-064:** A retry after a lost staff activation response returns a redacted recorded outcome and no recovery codes. A staff member who lost the codes needs a different administrator to authorize factor recovery, and the codes are never shown twice (DEC-198).
- **TV-ACC-065:** A product-page add reads the basket, computes the new total and submits it with the basket revision. A concurrent edit makes the submission conflict, and the shopper sees a renewed review instead of a silent overwrite (DEC-200).
- **TV-ACC-066:** Signing out of a demonstration persona ends only the persona session. The visit, its visit grant and its data stay, the persona can no longer act, and selecting a persona again starts a new persona session (DEC-207).
- **TV-ACC-067:** A saved address is changed or made the default only through a guarded update. A stale revision conflicts, making one address the default clears the previous default, removing the default leaves none until the customer picks one, and accepted orders never change (DEC-208).
- **TV-ACC-068:** The store overview counts orders accepted in the chosen period, counted back from the time shown, and reports their current state (DEC-226). Each order is in exactly one state, and the accepted value is the sum of accepted totals before any later cancellation or refund (DEC-211).
- **TV-ACC-069:** Saving an address never sets the default, whether it is the first or the latest one saved. The default changes only when the customer chooses it, and with no default chosen checkout shows the saved addresses without a preselected one (DEC-212).
- **TV-ACC-070:** A first external customer sign-in creates one unverified customer account with no staff access. A later sign-in with the same provider identifier opens that account even if the provider's email has changed (DEC-224).
- **TV-ACC-071:** An external sign-in whose email matches an existing account is refused until that account's password is proven, then the two are connected. A wrong password connects nothing and counts as a failed sign-in (DEC-224).
- **TV-ACC-072:** External sign-in evidence that is forged, expired, reused, meant for another application or carries an email the provider does not vouch for is refused and creates nothing (DEC-224).
- **TV-ACC-073:** External staff sign-in needs an activated invitation and evidence of both factors. An unknown, suspended or single-factor identity gets no staff session, and a role claimed by the provider changes nothing (DEC-224).
- **TV-ACC-074:** A sample courier signs in through the staff entry and gets only the courier page, with their parcels and return pickups. The fulfillment queue, order lookup, store overview, refunds and staff access are refused, and operations staff and administrators are refused the courier operations (DEC-227).

## Confirmed normal-access limits (DEC-172)

Normal customer and staff sign-in use the limits confirmed under DEC-172 and BR-063: six-digit single-use email proof valid ten minutes and bound to its purpose, five wrong attempts per code, resend limits, customer sessions of thirty minutes idle and twenty-four hours absolute, staff sessions of fifteen minutes idle and eight hours absolute, twenty-four-hour staff invitations, ten single-use recovery codes per set, progressive sign-in throttling with no indefinite lockout, and all sessions ended by a password reset. The full table is in [access and recovery limits](../02-business/remaining-business-policy-decision-batch.md#access-and-recovery-limits). These values are product choices, not security claims, and demonstration limits are unchanged.

Last-administrator recovery is an owner procedure outside the application using separately held offline material. It records its reason, ends affected staff sessions and requires fresh enrollment, and it grants no refund, stock or customer-data override. Changed-email and already-linked-order guest cases remain OPEN-011.

## Next decisions

Define code/session limits, invitation acceptance details, initial administrator setup, emergency identity checks and owner recovery, and remaining action permissions; account-linking edge cases and basket conflicts; exact sample scenarios/timestamps and initialization, guide steps/progress, session/persona linkage, qualifying activity, cleanup, and authenticator presentation. Two customers with separate purchase ownership, one operations/two administrators, initial labeled sample orders/cases, and guided plus free exploration are confirmed. Timing and technical safeguards remain design work; detailed fulfillment, returns, stock changes, and refund eligibility follow the commerce workflows. Keep concrete provider/framework choices on implementation branches.

## Added capabilities (DEC-196)

These requirements were added at the owner's request after a review found actor features that were never defined. The capability is Confirmed under DEC-196. The details marked Proposed are design choices for review, not decisions.

| ID | Requirement |
| --- | --- |
| FR-ACC-050 | Let every signed-in actor (customer, guest-session visitor, operations, administrator and demonstration persona) end the current session. Ending a session never ends another session or the demonstration visit. A repeat after the credential is revoked gets the normal not-signed-in answer, which counts as signed out (DEC-206). A demonstration persona session is a grant separate from the visit grant, so signing out of a persona leaves the visit untouched (DEC-207). |
| FR-ACC-051 | Let a signed-in customer change their password by giving the current password and a new one. Proposed details: the new password must differ and meet the password rule, the account's other sessions end and the current one stays. Staff change a password only through recovery. |
| FR-ACC-052 | Let a customer keep saved delivery addresses with a label and a default, at most five (DEC-196). An address must be inside the supported region when used at checkout. A guarded update changes an address or the default, and removal is guarded the same way (DEC-208). Saving, updating or removing one never changes an accepted order (FR-CHK-030). A saved address is the default only when the customer chooses it; saving never sets the default automatically, even for the first or the latest address (DEC-212). |
| FR-ACC-053 | Let an administrator read the staff-access audit history (invitations, activation, role changes, suspension, restoration and factor recovery), read-only and without secrets, codes or proof. Stock adjustment history is FR-INV-018, and refund decisions stay in the refund proposal lists. |
| FR-ACC-054 | Give operations staff and administrators a store overview that composes owner reads: recent order counts, the pending work already in the queues and low-stock warnings. Each part states honestly when its owner is unavailable. Order counts cover the chosen period and report current states (DEC-211, DEC-226). Also count the parcels each delivery company received in the period, and how many are delivered (DEC-239). |
| FR-ACC-055 | Let a customer sign in through an external identity provider as well as by email and password (DEC-224). Match a returning person by the provider's permanent identifier, never by email. A first sign-in creates an ordinary customer account. If the email already belongs to an account, connect them only after that account's password is proven. Refuse a sign-in whose email the provider does not vouch for. This never grants staff access, and account email verification (FR-ACC-023) still applies. |
| FR-ACC-056 | An implementation may let normal staff prove their password and second factor through an external identity provider instead of through NexShop (DEC-224). The provider's result must show that both were completed. An administrator's invitation is still required, and the role always comes from Access. A staff identity uses one method only. With this method, the provider handles lost passwords and factors, and NexShop issues no recovery codes. |
| FR-ACC-057 | Provide a courier role in the demonstration only, with a sample courier for each delivery company (DEC-227). A courier uses the staff entry, belongs to exactly one delivery company and reaches only the courier work of FR-SHP-020 and the return pickups of FR-RET-020. It has no operations or administrator authority, no store overview and no customer purchase access. No invitation creates a normal courier account. |
