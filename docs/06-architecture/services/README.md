# Service specifications

Version 0.1 | October 2026 | Status: Drafted; one specification for each of the ten adopted service responsibilities. Operations and events are Proposed engineering designs for review, not accepted contracts.

Each specification assembles what the existing records already say about one service: its boundary, owned records, operations, events, permissions, enforced rules, recovery behavior and open items. It adds no business role, policy or permission. Where a business choice is still unanswered, the specification names the OPEN record and does not choose. The six policy groups answered under DEC-171 through DEC-176 are recorded in [remaining business policies](../../02-business/remaining-business-policy-decision-batch.md) and are applied here.

The services come from DEC-153 through DEC-155 and the [boundary baseline](../bounded-contexts-and-service-boundaries.md). The [model and consistency view](../domain-model-and-consistency-boundaries.md), the collaboration documents and the [reliability protocol](../messaging-reliability-and-recovery.md) supply the behavior. The [role-permission matrix](../../09-security/role-permission-matrix.md) supplies authority.

## Services

| Service | Specification | Contexts | Code | Operations | Events published |
| --- | --- | --- | --- | --- | --- |
| SVC-001 Access | [access.md](access.md) | BC-001 | ACC | 26 | 3 |
| SVC-002 Demonstration | [demonstration.md](demonstration.md) | BC-002 | DEM | 10 | 2 |
| SVC-003 Catalog and discovery | [catalog-and-discovery.md](catalog-and-discovery.md) | BC-003, BC-004 | CAT | 14 | 3 |
| SVC-004 Inventory | [inventory.md](inventory.md) | BC-005 | INV | 17 | 6 |
| SVC-005 Basket | [basket.md](basket.md) | BC-006 | BSK | 10 | 0 |
| SVC-006 Ordering and promotions | [ordering-and-promotions.md](ordering-and-promotions.md) | BC-007, BC-008 | ORD | 30 | 6 |
| SVC-007 Payments | [payments.md](payments.md) | BC-009 | PAY | 24 | 6 |
| SVC-008 Fulfillment | [fulfillment.md](fulfillment.md) | BC-010 | FUL | 28 | 6 |
| SVC-009 After-sales | [after-sales.md](after-sales.md) | BC-011 | AFT | 30 | 3 |
| SVC-010 Notifications | [notifications.md](notifications.md) | BC-012 | NTF | 10 | 0 |

## Identifiers

Operations use `OP-AAA-nnn` and events use `EVT-AAA-nnn`, where `AAA` is the service code above. Each is defined in a table row of its service specification and is registered in the [documentation standard](../../01-project/documentation-standard.md). An operation is a business-level command or query a caller may request. It is not an endpoint, a method name or a message topic. Concrete interface definitions come in the next contract layer.

| Kind | Meaning |
| --- | --- |
| Command | Requests a change; the owner decides and records the outcome |
| Query | Reads owner facts without changing them |
| Internal | Runs inside the owning service for recovery, expiry or reconciliation; no other service calls it |
| Integration | Receives evidence from an external test environment or simulator and verifies it before acting |

## Shared conventions (Proposed)

These apply to every specification. They are engineering designs derived from the [reliability protocol](../messaging-reliability-and-recovery.md), and the contract layer will make them precise.

1. **Operation identity.** Every command carries a stable operation identity chosen by its initiator. Repeating it returns the recorded outcome. Reusing it with different terms is rejected and never produces a second effect.
2. **Revision guard.** A command that changes a record names the revision it expects. A losing concurrent update reloads and does not overwrite.
3. **Scope.** Every request carries the authenticated caller and the original actor. The owner checks the action, the resource owner and, for demonstration data, the live visit through [OP-DEM-004](demonstration.md). A caller's role claim, an order reference or a forwarded header is not authority.
4. **Outcome classes.** Applied, AlreadyApplied, Rejected (a business rule), Denied (authorization, ownership or scope), Conflict (stale revision or competing claim), Unresolved (the effect may or may not have happened) and Unavailable. An Unresolved outcome is reconciled through the same operation. It is never treated as a failure or retried as a new effect.
5. **Local commit with publication intent.** A service records its decision, the operation outcome and any events it must publish in one local transaction. Events are delivered at least once.
6. **Consumers deduplicate.** A consumer records receipt and its own effect together, and reuses the recorded outcome on a repeat. A late or reordered fact never overwrites a newer terminal decision.
7. **Events carry facts, not secrets.** An event names the fact, its source record and revision, the operation, the time in UTC and the scope. It never carries proof codes, recovery material, credentials or raw payment data.
8. **Visit scope.** For demonstration data every record belongs to one visit. Each sample-data owner provides an initialize operation and a retire operation that [demonstration](demonstration.md) calls. No service writes another service's private records.

## How the services cooperate

```mermaid
flowchart LR
    ACC["SVC-001 Access"] --- DEM["SVC-002 Demonstration"]
    CAT["SVC-003 Catalog"] --> BSK["SVC-005 Basket"]
    CAT --> ORD["SVC-006 Ordering"]
    BSK --> ORD
    ORD --> INV["SVC-004 Inventory"]
    ORD --> PAY["SVC-007 Payments"]
    ORD --> FUL["SVC-008 Fulfillment"]
    AFT["SVC-009 After-sales"] --> ORD
    AFT --> INV
    AFT --> PAY
    AFT --> FUL
    ORD -. events .-> NTF["SVC-010 Notifications"]
    PAY -. events .-> NTF
    FUL -. events .-> NTF
    AFT -. events .-> NTF
    ACC -. confidential delivery .-> NTF
```

Solid arrows are requests that need an authoritative answer. Dotted arrows are recorded facts or confidential delivery requests. The diagram selects no transport, ordering or call order. Every service also enforces identity, ownership and visit scope itself.

## Event flow

| Event | Published by | Consumed by |
| --- | --- | --- |
| EVT-ACC-001 CustomerEmailVerified | Access | Ordering |
| EVT-ACC-002 StaffAuthorityChanged | Access | Every service that holds staff-authorized work, notably Payments |
| EVT-ACC-003 GuestOrderGrantsRevoked | Access | Ordering |
| EVT-DEM-001 VisitReady | Demonstration | Notifications |
| EVT-DEM-002 VisitRetired | Demonstration | Every sample-data owner |
| EVT-CAT-001 to EVT-CAT-003 | Catalog | Basket, Inventory, Ordering |
| EVT-INV-001 to EVT-INV-006 | Inventory | Ordering, After-sales, Catalog |
| EVT-ORD-001 to EVT-ORD-006 | Ordering | Fulfillment, Inventory, Payments, Access, Notifications |
| EVT-PAY-001 to EVT-PAY-006 | Payments | Ordering, After-sales, Notifications |
| EVT-FUL-001 to EVT-FUL-006 | Fulfillment | Ordering, Inventory, After-sales, Notifications |
| EVT-AFT-001 to EVT-AFT-003 | After-sales | Notifications, Fulfillment, Ordering |

Each specification lists its own events with their triggers and consumers. Basket and Notifications publish no events that another service needs.

## Contracts

Operations and events here define meaning and responsibility. All ten services now have Proposed machine-readable contracts: see the [API catalog](../../07-data-and-contracts/api-catalog.md), [event catalog](../../07-data-and-contracts/event-catalog.md) and [contract conventions](../../07-data-and-contracts/contract-conventions.md). Basket and Notifications publish no events, so they have no event schema. Writing the contracts added the controlled-correction operations of DEC-171 (OP-FUL-019, OP-FUL-020, OP-AFT-020 and OP-AFT-021). Nothing here is implemented or tested.

## Contract review disposition

The [static contract review](../../13-delivery/contract-review-findings.md) traces all ten services to the principal journeys and distinguishes narrow corrections from owner choices. See the [API catalog](../../07-data-and-contracts/api-catalog.md) and the [status page](../../13-delivery/status-and-next-steps.md) for the current counts of operations, events and errors. Contracts remain Proposed; open findings block their affected behavior and this review does not establish whole-system readiness.
