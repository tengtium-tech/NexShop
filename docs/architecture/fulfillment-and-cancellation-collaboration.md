# Fulfillment and cancellation collaboration

Version 0.1 | October 2026 | Status: shared protocol design draft for BW-007/008; detailed contracts and unresolved policy inputs remain pending.

## Owners and business boundary

[BW-007](../workflows/journeys/bw-007.md), [BW-008](../workflows/journeys/bw-008.md), [shipping](../domains/shipping-and-fulfillment.md) and [cancellation/refund requirements](../domains/cancellation-and-refunds.md) are authoritative. Ordering owns accepted terms and purchase-unit claims; Fulfillment owns packing/handover and serializes the cancellation boundary. Inventory owns allocation release and Payments owns financial progress.

Self-service cancellation is permitted before packing. Between packing and recorded handover, a staff decision is required. After handover use the applicable return process; no cancellation override is created. Selected quantities and whole orders are supported. The accepted address cannot be edited; cancellation/new purchase uses the existing rules.

## Packing and dispatch sequence

```mermaid
sequenceDiagram
    actor Operations
    participant O as Ordering
    participant F as Fulfillment
    participant I as Inventory
    participant S as Test shipping or labeled simulator
    O-->>F: Eligible purchase with accepted terms and committed resources
    Operations->>F: Start packing current remaining purchase
    F->>F: Serialize against active change guards and current phase
    F->>O: Reconcile authoritative remaining quantities and eligibility
    O-->>F: Current accepted remaining purchase or pending change
    F->>F: Record packing only with coherent quantity revision
    F->>S: Prepare one original-order parcel and test shipping facts
    S-->>F: Supported test or simulated result
    Note over F,S: A label alone does not mean dispatch
    Operations->>F: Record authorized carrier handover
    F->>F: Guard current parcel, quantities and absence of conflicting change
    F-->>O: Recorded handover and later verified tracking progress
    F-->>I: Owner-controlled allocation progression evidence
```

The original parcel contains all remaining original-order items; replacement/return parcels are separate cases. Handover/recorded delivery evidence supplies deadlines; callbacks need provenance, association and stale/correction handling. A lost test-label response is reconciled as the same shipping operation, not assumed handover. Provider limitations retain the clearly labeled simulator fallback, not live postage.

Inventory's exact physical consumption transition remains an explicit fulfillment/inventory contract input; the architecture requires one conditional allocation progression per actual eligible handoff and no duplicate stock effect. A tracking event alone cannot restock goods, approve refunds or override an investigation.

## Cancellation versus packing protocol

A read of “not packing” followed by an unrelated write is insufficient. The design uses a durable Fulfillment change guard, serialized locally against packing/handover decisions, plus Ordering's eligible-unit claim. This is a recorded workflow state, not an open distributed database transaction or a lock that silently expires.

```mermaid
sequenceDiagram
    actor Requester
    participant O as Ordering
    participant F as Fulfillment
    participant I as Inventory
    participant P as Payments
    Requester->>O: Cancel permitted selected quantities
    O->>O: Authenticate and conditionally claim eligible purchase units
    O->>F: Request phase-appropriate change guard for same operation
    F->>F: Serialize with packing and handover
    F-->>O: Granted, needs permitted staff review, too late or unresolved
    alt Guard granted with required decision evidence
        O->>O: Commit cancellation and remaining terms against same claim
        O-->>F: Durable committed change and new remaining revision
        F->>F: Apply revision and resolve guard before incompatible packing
        O->>I: Release only eligible unshipped cancelled allocations
        I-->>O: Actual release or pending cleanup
        O->>P: Establish ordinary refund eligibility for verified paid value
        P-->>O: Proposal and actual financial progress remain separate
        O-->>Requester: Confirmed cancellation with separate refund progress
    else Guard denied or decision unresolved
        O->>O: Reconcile or release provisional claim from recorded outcome
        O-->>Requester: Actual pending, review-required or denied result
    end
```

1. Ordering reserves the eligible units conditionally, preserving the same cancellation identity and current purchase lineage.
2. Fulfillment grants the guard only at the current valid phase and with required staff evidence. Packing/handover cannot pass an incompatible active guard; a concurrent phase transition wins or loses through the same local serialization boundary.
3. Ordering commits the cancellation once, preserving retained prices/terms, and records the result/publication intent durably. Fulfillment consumes that exact decision and updates remaining quantities before resolving the guard.
4. If Ordering cannot commit, it records an abort/rejection and releases its provisional claim. Fulfillment resolves the guard only from that authoritative recorded outcome. An acknowledgement timeout triggers reconciliation, never a guessed abort or automatic cancellation.
5. Allocation cleanup and financial work resume idempotently from their own results. Failure after cancellation commit does not silently restore cancelled items or repeat a refund. A persistent unknown guard blocks conflicting packing until recovery establishes the result.

The guard protocol does not grant new staff authority. Staff review action/evidence rules still follow the [permission matrix](../security/role-permission-matrix.md) and GAP-EXP-003. DEC-161 now requires protecting a request that passes the authoritative cutoff/staff gate, pausing conflicting fulfillment and reconciling the existing payment without another charge. Finalize eligible cancellation from known facts; verified paid value follows ordinary distinct-administrator refund approval, and unknown value remains unresolved.

## Financial and failure boundaries

For a paid whole pre-dispatch cancellation, preserve the confirmed full-amount refund rule including original delivery/tax. For selected cancelled quantities while items remain, use accepted net unit/component allocations and retain delivery under the confirmed policy; never reprice retained items. DEC-159/160 now define discount/unit distribution and line/delivery tax rounding in the shared money policy. DEC-162/163 now select percentage-target rounding and first-exchange item/tax settlement; remaining execution lineage/contracts stay OPEN-005/014. Ordinary proposals require distinct-administrator approval in [refund collaboration](refund-and-notification-collaboration.md); a cancellation is not a qualifying technical-failure label.

Denied or uncertain phase changes expose factual progress without silently dropping the request. Owner restarts reconcile active guards and purchase-unit claims before packing resumes. Verify the “packing wins,” “cancellation wins,” lost-acknowledgement, partial cleanup, selected-quantity, stale handover and refund-pending cases against the existing BW-007/008 VC/TV scenarios. No such application test or real shipment is claimed as executed here.
