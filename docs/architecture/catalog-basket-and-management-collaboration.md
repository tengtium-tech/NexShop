# Catalog, basket and management collaboration

Version 0.1 | October 2026 | Status: shared collaboration draft for BW-003/004/005; management policies, dictionary and executable verification pending.

## Search and catalog reads

[BW-004](../workflows/journeys/bw-004.md) and [search requirements](../domains/search-and-discovery.md) remain authoritative. SVC-003 owns both catalog and discovery but maintains distinct transactional catalog facts and derived search behavior. Inventory alone owns stock allocation; an availability display is an explicitly sourced read view.

For a query, preserve selected filters, interpret supported constraints, surface conflicts with explicit selection taking precedence, and ask for clarification when unresolved. Enforce hard filters for every matching sellable variant. Use its current catalog unit price before tax/delivery/promotions for budget filtering and sorting. Group one qualifying variant per product card and select that variant when opened. Explain matches only from catalog facts and satisfied filters.

Semantic unavailability selects a labeled keyword fallback with the same hard filters. No matches is a valid result with editable constraints; do not loosen them silently. Projection refresh must be revision-aware, retain variant identity and expose truthful availability/price facts. Checkout revalidates current facts; search does not freeze prices or create holds. Vocabulary, tie/representative-variant rules, pagination and evaluation thresholds remain OPEN-003/008, not unstated ranking defaults.

## Basket edits and sign-in merge

```mermaid
sequenceDiagram
    actor Shopper
    participant A as Access
    participant B as Basket
    participant C as Catalog / Inventory read facts
    Shopper->>A: Sign in
    A-->>Shopper: Verified identity context for permitted account actions
    Shopper->>B: Resume the same guest-to-account merge operation
    B->>B: Resolve guest source and latest account revision
    B->>B: Add same-variant quantities and conditionally save once
    alt Account revision changed before save
        B->>B: Reload latest account state and recalculate same merge
    else Save outcome recorded
        B->>B: Retire guest source only after successful saving
    end
    B->>C: Obtain current product and availability facts for review
    C-->>B: Current facts or truthful unavailable state
    B-->>Shopper: Combined basket with correction or pending-merge feedback
```

[BW-005](../workflows/journeys/bw-005.md) fixes quantity addition, latest-account recalculation, exactly-once merge effect and recoverable guest retirement. The conditional-save identity binds the specific guest source/version to the target account. A successful merge receipt is recorded with the saved account change. Competing operations cannot consume that guest source twice; a retry after lost acknowledgement resolves the existing receipt before reapplying quantities.

Guest-source edits must participate in the same source/version guard: a changed source is reconciled before finalizing, rather than silently discarding changes or applying an old source twice. Bounded contention/retry exhaustion shows unresolved merge, preserves sources and blocks checkout while permitting signed-in browsing. The exact user resolution for persistently changing sources remains technical/UI contract work under OPEN-013; no automatic replacement/discard policy is added.

Requested quantity may exceed current availability; preserve it and flag the shortage. Keep a discontinued/unavailable variant as an explained line until removed. Review current prices and availability before checkout; no stock/promotion hold is created. A failed facts lookup cannot invent a valid purchasable line.

## Management action protocol

One staff workspace presents authorized sections but is not an administrative super-service. The relevant owner authenticates normal staff factors or authorized synthetic scope, checks the action permission/current revision, conditionally applies the permitted mutation and records audit plus any projection update intent.

| Accepted capability | Owner and handoff | Unfinished policy boundary |
| --- | --- | --- |
| Maintain products/variants and current prices | Catalog changes its facts; Discovery refreshes its model; accepted purchases remain unchanged. | DEC-156 now defines draft/active/archive, reversible restoration and no permanent deletion. Exact fields/forms/assets/history presentation remain GAP-EXP-001/006. |
| Manage stock and resale adjustments | Inventory records authorized conditional adjustments; existing holds/commitments remain protected. After-sales supplies separate resale evidence. | DEC-157 restricts ordinary receipts/corrections to administrators with reason/audit; commitment-conflicting discrepancies and form detail remain GAP-EXP-001/003. |
| Manage promotions | Ordering/promotions enforces administrator-only mutation and preserves usage/accepted allocations. Existing holds and consumed uses participate in concurrent rule changes. | DEC-164 fixes edit/active-hold/late-recovery policy; exact time boundaries and concurrent operation contracts remain OPEN-014. |
| Manage staff invitations/access | Access owns role/invitation/enrollment lifecycle and audit. Demo personas cannot send real invitations. | DEC-158 selects controlled other-staff role/suspension/restoration; bootstrap, owner recovery and exact security rules remain GAP-EXP-002. |

Apply the confirmed administration policies under DEC-156 through DEC-158; missing details do not authorize permanent deletion or additional privileged overrides. Record an unsupported/unsettled action as requiring specification rather than routing around the owner through a shared data store. Audit/projection publication may retry without repeating the original mutation.

Verify against BW-003/004/005 and their existing TV/VC requirements: conditional writes, guest/account isolation, stale projection versus current admission, filtered fallback, duplicate merge and administrator-only actions. See [model boundaries](domain-model-and-consistency-boundaries.md), [reliability](messaging-reliability-and-recovery.md) and [security](security-and-trust-boundaries.md). This is architecture coverage of the accepted capabilities; it does not close the missing business task/screen rules or execute application tests.
