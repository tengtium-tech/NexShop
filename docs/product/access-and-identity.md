# Access and identity

Version 0.1 | 21 October 2026 | Status: specification in progress, not implementation evidence.

References: DEC-006, DEC-008, DEC-020 through DEC-031; PQA-022 through PQA-033. Delivery task: [access and isolated-session behavior](https://github.com/tengtium-tech/NexShop/issues/2).

## Product intent

NexShop is a complete commerce product with normal customer and staff journeys. Optional pre-created demonstration identities make the product easy to explore, but do not replace registration, sign-in, account recovery, or guest checkout. The public portfolio deployment continues to use synthetic data and test operations under the shared budget and isolation requirements.

## Actors and responsibilities

| Actor | Confirmed responsibility | Details still open |
| --- | --- | --- |
| Guest | Browse, search, prepare a basket, check out without an account, and prove order ownership with an emailed code | Basket merge conflicts, code/session limits, eligible post-purchase actions, and access after account linking |
| Signed-in customer | Use email/password; register/sign in before email verification; verify email before account checkout or linking guest orders; combine and review baskets at sign-in | Verification/recovery proof, normal account-session rules, and detailed linking/merge eligibility |
| Operations staff | Fulfillment/post-purchase work and refund-proposal preparation | Exact cancellation, return, exchange, and stock-adjustment authority; cannot authorize refunds independently |
| Store administrator | Staff responsibilities plus catalog, prices, stock, staff-access management, and refund authorization; cannot approve own refund proposals | Staff provisioning and other privileged action restrictions |
| Demonstration participant | Explore customer, operations, and administrator roles in isolated data until two hours idle or one day from creation; no real staff invitations, global settings, or cross-visitor access | Reset/cleanup, session linkage, persona counts, and privileged-action simulation |

These are responsibilities, not a complete permission matrix. Do not infer unrestricted refunds, global account management, or unrestricted access to every visitor's records from a role name. Deployment-owner operations and global secrets are not established storefront/dashboard permissions.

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
| FR-ACC-010 | Operations staff may prepare refund proposals. A store administrator must authorize a proposal before refund execution is permitted. Approval is not proof of provider-side refund success. |
| FR-ACC-011 | Allow registration and sign-in while account email is unverified. Enforce verification before account-based checkout or guest-order linking. |
| FR-ACC-012 | The refund approver must have administrator authority and a different staff identity from the proposal preparer. Role changes or repeated requests do not bypass this rule. |
| FR-ACC-013 | Offer customer, operations, and administrator demonstration roles within the same isolated synthetic workspace. Disable real staff invitations, global settings, and cross-visitor access for every demonstration persona. |
| FR-ACC-014 | Normal customer sign-in uses email and password. Verification and recovery are separate journeys. |
| FR-ACC-015 | Expire demonstration-workspace access at the earlier of two hours of inactivity and one day from creation. A later visit starts with fresh isolated data rather than inheriting an expired workspace. |
| FR-ACC-016 | Combine the guest basket with the saved account basket when signing in, present the combined result for review, and check quantities, current prices, and availability before checkout. |

## Initial journey catalog

| ID | Journey | Specification status |
| --- | --- | --- |
| WF-ACC-001 | Browse and prepare a basket as a guest | Entry behavior and combine/review at sign-in confirmed; conflict/concurrency details pending |
| WF-ACC-002 | Complete guest checkout and later access the order | Email-code ownership proof confirmed; access flow below; timing and detailed failure rules pending |
| WF-ACC-003 | Register and sign in as a customer | Email/password and sign-in before verification confirmed; proof/session details pending |
| WF-ACC-004 | Recover account access | Required; recovery proof, delivery, and expiry rules pending |
| WF-ACC-005 | Associate guest orders with an account | Verified-email matching and customer opt-in confirmed; flow below; detailed eligibility and post-link access pending |
| WF-ACC-006 | Enter and switch roles within an isolated demonstration visit | Role types, restrictions, and idle/absolute expiry confirmed; session linkage, persona counts, and cleanup/reset details pending |
| WF-ACC-007 | Perform staff actions under role permissions | Roles and refund approval split confirmed; remaining action matrix pending |

Full normal flows, branches, remaining timers, resulting states, and diagrams will follow the outstanding decisions. This document selects email/password for normal customer sign-in and the demonstration idle/absolute access limits. It does not select an identity provider, wire contract, token format, normal account-session duration, or verification/recovery timing.

## Basket continuity at sign-in: WF-ACC-001

A visitor may build a basket anonymously. If the visitor signs in to a customer account with a saved basket, combine their guest and account baskets and present the result for review. Signing in and combining baskets do not reserve stock, freeze prices, or bypass account-email verification before account checkout.

The customer must be able to review resulting items, quantities, current prices, and availability before checkout. Do not silently lose a guest basket or silently complete a purchase. Exact duplicate-variant quantity combination, unavailable-item presentation, concurrent basket updates, replay handling, and when the consumed guest basket is cleared remain open.

## Guest order verification: WF-ACC-002

Precondition: a guest purchase exists with a stored contact email. The order reference identifies a purchase but is not an access credential.

1. The guest submits the order reference through the order-access flow.
2. For an eligible order, send a short-lived code to its stored email address. The caller cannot substitute another destination email in this request.
3. The guest submits the received code for that verification request and order.
4. Validate the code and its request/order scope before granting access limited to that order.
5. Enforce applicable order-state and permission rules independently for tracking, cancellation, return, exchange, or refund-related actions.

Safeguards to specify in detail: single-use proof, generic responses before verification, bounded request/attempt rates, resend behavior, expiry, delivery failure, order-access duration, and privacy-safe audit records. Missing, wrong, expired, or reused proof must not grant access. Normal customer-account access is not granted by guest-order verification.

## Registered-customer verification gate: WF-ACC-003

Normal customer sign-in uses email and password. Registration and sign-in do not require completed email verification. An unverified customer may use public browsing and basket functions. Before placing an account order or linking guest orders, require verified account email. Signing in alone is not proof of email verification.

When an unverified customer reaches a protected step, present the verification requirement and preserve shopping intent. Failure, expiry, or interrupted delivery must not bypass the gate. The guest checkout path remains separate; choosing it does not grant account-order history or guest-order linking privileges.

Verification method, proof lifetime, retry limits, changed-email behavior, and other account actions requiring verification remain to be specified. Do not treat the guest order-access code as an unrestricted account sign-in credential.

## Explicit guest-order linking: WF-ACC-005

Preconditions: the customer is signed in and the account email is verified. Eligibility and access after linking still require final rules.

1. Identify eligible guest orders matching the verified account email.
2. Offer the eligible purchases for review without attaching them automatically.
3. The customer selects which orders to link and confirms.
4. Recheck identity, verified-email match, and current eligibility before attaching selected orders to that customer account.
5. Return the resulting account-order associations without duplicating orders or changing their commercial/payment history.

An email typed into an unverified profile is insufficient. Concurrent requests and retries must not assign an order to multiple accounts. Rules for already-linked orders, changed email addresses, and invalidating previous guest access remain open.

## Refund authority boundary

Operations staff review the case and prepare a proposal for administrator review. The proposal identifies the affected purchase and requested refund. A store administrator with a different staff identity from the preparer approves or rejects it. An administrator who prepares a proposal also needs approval from another administrator. Switching roles does not change the preparer's identity or permit self-approval. Execution must use the approved proposal; material changes require a fresh approval. Provider failure or an uncertain result must remain distinct from approval and be reconciled without duplicate refunds.

Amount calculations, partial refunds, cancellation/return eligibility, and detailed refund states belong to the upcoming commerce specification. This authority decision does not resolve those business rules.

## Optional demonstration-role boundary: WF-ACC-006

Provide customer, operations, and administrator role types within each visit's isolated synthetic workspace. Its personas must observe the same product permissions and refund preparer/approver checks. The demonstration may let one visitor explore multiple synthetic staff identities; that demonstrates identity-level authorization and does not establish two independent real people.

Every demonstration role is denied real staff invitations, global application settings, and access to another visitor's workspace. A demonstration administrator is not a deployment owner or global operator. Choosing a role must not change the workspace scope. Exact persona counts, session linkage, reset/cleanup, and simulated staff-management behavior remain open.

Demonstration access expires at the earlier of `last qualifying activity + 2 hours` and `workspace creation + 1 day`. Activity may extend the idle deadline but not the absolute deadline. A valid visit can resume its isolated data; an expired visit receives a fresh workspace. Expired access must not become valid again merely because another request arrives.

Define what counts as qualifying visitor activity and how role views share the activity clock. Access expiry is distinct from physical deletion: specify how pending test payments, queued events, reconciliation, and stored records are settled or retired before cleanup. No immediate destructive cleanup behavior is selected by the access-lifetime decision.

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

## Next decisions

Decide verification/recovery methods and staff security; code/normal-account-session limits and account-linking edge cases; basket merge conflicts; remaining staff permissions; demonstration persona counts, activity, reset, and cleanup rules. Keep these decisions separate from provider or framework selection, which belongs to implementation branches.
