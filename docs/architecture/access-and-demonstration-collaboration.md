# Access and demonstration collaboration

Version 0.1 | October 2026 | Status: shared logical collaboration draft for BW-001/002 and staff access in BW-003; security policy parameters and implementation evidence pending.

## Scope and authority

The sources are [demonstration](../workflows/journeys/bw-001.md), [identity and ownership](../workflows/journeys/bw-002.md), [staff access](../workflows/journeys/bw-003.md), [Access requirements](../domains/access-and-identity.md) and the [permission matrix](../security/role-permission-matrix.md). Access owns identity/proof; Ordering owns order association; Demonstration owns visit validity; every service owns its authorization decisions. An unverified account, invitation or recovery situation is an access state, not a new business role.

## Normal accounts, guest proof and linking

Access creates/validates purpose-bound email proofs for registration verification, password recovery or guest order access. For a guest order, Ordering supplies its stored recipient association through an owner-controlled confidential lookup; caller-supplied email or order number alone grants no access. Responses must avoid disclosing another customer's purchases. Exact code lifetime, attempt limits, session invalidation and exceptional matching cases remain OPEN-011/012.

```mermaid
sequenceDiagram
    actor Customer
    participant A as Access
    participant O as Ordering
    participant N as Confidential message delivery
    Customer->>A: Request proof for the intended purpose
    A->>O: Resolve authorized stored order association when needed
    O-->>A: Scoped association or safe denial
    A->>A: Record purpose-bound proof and protected delivery intent
    A-->>N: Deliver to the authorized normal recipient
    Customer->>A: Submit proof for this purpose
    A->>A: Verify and consume eligible proof once
    A-->>Customer: Restricted proof result
    Customer->>O: Explicitly link selected eligible guest orders
    O->>O: Verify account email and conditional order eligibility
    O->>O: Commit owning account and revoke guest authorization version
    O-->>A: Make association/revocation available for reconciliation
    O-->>Customer: Account-only access to linked orders
```

The linking steps apply only after verified-account matching and explicit customer selection; a guest-access proof by itself does not link an account. Ordering changes the authoritative association and authorization version together. Every guest-order access validates the current order association/version rather than trusting a stale proof cache. Delayed revocation delivery cannot leave linked orders accessible as guest orders. Lost link acknowledgement resumes the same conditional operation; linking to another owner is denied, not overwritten.

Normal email/password sign-in may allow unverified browsing; account checkout and guest-order linking require verified email. Basket continuity is handled by its owner in [shopping collaboration](catalog-basket-and-management-collaboration.md). Password recovery verifies its own proof and changes only permitted credential state; it never silently removes staff factors.

## Normal staff and recovery boundaries

An administrator's scoped invitation records the selected role. Access activates staff privileges only after password setup and authenticator enrollment, or external staff sign-in that proves both factors (DEC-224). Dedicated normal staff sign-in validates password plus authenticator before the shared role-based workspace is available. Single-use recovery codes are consumed conditionally, with audit and protection against replay.

Another administrator may authorize controlled factor recovery after the accepted identity checks; a staff member cannot authorize their own emergency bypass. Last-administrator lockout requires the separate owner procedure still missing under GAP-EXP-002. The architecture offers no default owner credential, public endpoint or dashboard override for it. DEC-158 now selects administrator management of other staff roles/suspension/restoration, with no self-change or removal of the last active administrator. Initial bootstrap, exact security/session policy and owner recovery remain separate inputs.

## Visit startup, persona scope and retirement

```mermaid
sequenceDiagram
    actor Visitor
    participant D as Demonstration
    participant A as Access
    participant S as Each sample-data owner
    Visitor->>D: Start or resume own visit
    D->>D: Admit valid visit or return busy or expired status
    D->>A: Resolve visit-bound synthetic persona membership
    D->>S: Initialize or reconcile this visit's sample records
    S-->>D: Owner-recorded initialization outcome
    D-->>Visitor: Ready only after required participants are ready
    Visitor->>D: Confirm Start fresh for own visit
    D->>D: Revoke old visit access and record retirement
    D-->>S: Retire scoped access and reconcile active sample work
    D-->>A: Retire old visit-persona linkage
    D-->>Visitor: Start a fresh isolated visit through normal admission
```

Initialization uses stable visit/owner operation identities and owner-controlled contracts. It cannot write another service's private storage, copy normal accounts/proofs, invite real staff or create global settings. Partial startup is not ready; a retry reconciles existing work rather than duplicating sample orders. The target remains usable within 60 seconds, with factual progress/retry if exceeded and busy/retry without a waiting queue during detected overload.

Two synthetic customers, one operations persona and two administrators retain distinct identities within the visit. Persona switching changes the selected identity only through authorized membership; it does not change a refund proposal's preparer. A guide can navigate but cannot auto-authorize commerce actions.

Idle expiry after two hours and an absolute one-day maximum revoke visitor access. Every service validates live visit scope before a new action; revocation is authoritative even if a retirement message is delayed. Background reconciliation may safely finish/retire already recorded synthetic work under restricted system authority, without reopening the visit or exposing it to a new visitor. Exact activity definition, in-progress form behavior, cleanup retention and scenario timestamps remain OPEN-002/009; expiry is not an invented physical deletion schedule.

## Failure and verification coverage

| Condition | Required response |
| --- | --- |
| Proof/link response lost | Reconcile the same purpose/association operation; never attach orders from an unverified claim. |
| Stale guest proof after linking | Ordering denies against current account-only association/version even before cache/invalidation delivery completes. |
| Factor/invitation incomplete | Deny normal staff authority; keep state recoverable through the accepted enrollment/recovery path. |
| Partial sample initialization/reset | Keep progress and owner results, deny expired/foreign access and reconcile only the correct visit. |
| Spoofed persona, expired visit or cross-customer identifier | Deny at the resource owner; a shared demo visit does not merge customer ownership. |

Verify these handoffs against BW-001/002/003, their existing VC/TV cases and [security boundaries](security-and-trust-boundaries.md). Secret/code handling, rate/attempt limits, owner recovery and retention require the downstream security/workflow specifications before implementation. No real email integration, sample initialization or sign-in test is reported as executed here.
