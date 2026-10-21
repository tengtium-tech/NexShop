# Access and identity

Version 0.1 | 21 October 2026 | Status: specification in progress, not implementation evidence.

References: DEC-006, DEC-008, DEC-020 through DEC-022; PQA-022 through PQA-024. Delivery task: [access and isolated-session behavior](https://github.com/tengtium-tech/NexShop/issues/2).

## Product intent

NexShop is a complete commerce product with normal customer and staff journeys. Optional pre-created demonstration identities make the product easy to explore, but do not replace registration, sign-in, account recovery, or guest checkout. The public portfolio deployment continues to use synthetic data and test operations under the shared budget and isolation requirements.

## Actors and responsibilities

| Actor | Confirmed responsibility | Details still open |
| --- | --- | --- |
| Guest | Browse, search, prepare a basket, and check out without a customer account | Order-access verification, basket continuity, post-purchase ownership, and account linking |
| Signed-in customer | Shop and check out with an account; use registration, sign-in, and recovery journeys | Contact verification, recovery proof, session rules, and linking prior guest purchases |
| Operations staff | Fulfillment and post-purchase work | Exact cancellation, refund, return, exchange, and stock-adjustment authority |
| Store administrator | Staff responsibilities plus catalog, prices, stock, and staff-access management | Approval limits, staff provisioning, and privileged action restrictions |
| Demonstration participant | Explore the corresponding customer/staff responsibilities within isolated synthetic session data | Available personas, reset/expiry, session linkage, and privileged-action simulation |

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

## Initial journey catalog

| ID | Journey | Specification status |
| --- | --- | --- |
| WF-ACC-001 | Browse and prepare a basket as a guest | Entry behavior confirmed; continuity details pending |
| WF-ACC-002 | Complete guest checkout and later access the order | Required; ownership-verification and secure access rules pending |
| WF-ACC-003 | Register and sign in as a customer | Required; verification and session rules pending |
| WF-ACC-004 | Recover account access | Required; recovery proof, delivery, and expiry rules pending |
| WF-ACC-005 | Associate guest orders with an account | Ownership behavior to be decided before this workflow is accepted |
| WF-ACC-006 | Enter and switch roles within an isolated demonstration visit | Required; persona availability, session linkage, and reset rules pending |
| WF-ACC-007 | Perform staff actions under role permissions | Roles confirmed; action matrix and approvals pending |

Full normal flows, branches, timers, resulting states, and diagrams will follow the outstanding decisions. No sign-in method, provider, wire contract, token format, or timeout is selected by this document.

## Verification catalog

The following are planned acceptance cases, not executed tests:

- **TV-ACC-001:** Anonymous visitors can browse/search and prepare a basket.
- **TV-ACC-002:** Both guest and signed-in checkout paths are available without forcing guest registration.
- **TV-ACC-003:** Registration, sign-in, recovery, and optional demonstration entry remain distinct journeys.
- **TV-ACC-004:** Operations staff cannot perform administrator-only actions once the permission matrix is accepted.
- **TV-ACC-005:** Different demonstration sessions cannot read or modify each other's records.
- **TV-ACC-006:** Customer and staff views of the same demonstration visit can follow its purchase journey.
- **TV-ACC-007:** A guest order requires the selected proof of ownership before access, account linking, or post-purchase action.

## Next decisions

Decide guest order access and account linking; staff refund/return approval boundaries; registration/contact verification and recovery behavior; demonstration personas and session lifecycle. Keep these decisions separate from provider or framework selection, which belongs to implementation branches.
