# SVC-004 Inventory

Version 0.1 | October 2026 | Status: Drafted; operations and events are Proposed; discrepancy resolution remains OPEN.

| Item | Value |
| --- | --- |
| Context | BC-005 Inventory |
| Code | INV |
| Workflows | BW-006 (admission), BW-007, BW-008, BW-009, BW-010, BW-011; WF-INV-001 to WF-INV-003 |
| Operations | 17 (OP-INV-001 to OP-INV-017) |
| Events published | 6 (EVT-INV-001 to EVT-INV-006) |
| Domain record | [Catalog and inventory](../../03-domains/catalog-and-inventory.md) |

## 1. Purpose and boundary

Inventory owns the single-location stock ledger: balance per variant, saleable and available quantity, holds, commitments, releases, ordinary receipts and corrections, resale credits and non-saleable holds. One owner protects competing commitments from checkout, exchanges and delivery remedies.

It does not decide whether a payment succeeded, whether a return passed inspection, or whether goods are saleable. Those are other owners' facts. A receipt, an inspection or an approved refund never credits saleable stock by itself.

## 2. Workflows served

| Workflow | Responsibility |
| --- | --- |
| BW-006 | Admit every exact line before payment; fixed 15-minute hold; commit, release and late recovery |
| BW-007, BW-008 | Record allocation progression at actual handoff; release eligible unshipped allocations on cancellation |
| BW-009 | Credit resale stock once after a separate decision; hold failed-resale goods as non-saleable |
| BW-010, BW-011 | Replacement allocation with a fixed 15-minute or 24-hour hold; exact-unit replacement after confirmed loss |
| BW-003 | Administrator receipts and corrections |

## 3. Owned records

| Record family | Meaning | Lifecycle |
| --- | --- | --- |
| Stock balance | Variant quantity at the one location | |
| Allocation | A hold or commitment for stated variants and quantities, with purpose, operation identity, creation time and fixed deadline | LC-006 |
| Adjustment | A receipt, correction or resale credit, with reason, actor and reference | |
| Non-saleable hold | Returned units that failed the resale check, with quantity, condition and reason | |
| Discrepancy record | A physical discrepancy that conflicts with commitments, awaiting permitted resolution | |

## 4. Operations

| ID | Operation | Kind | Caller and authority | Outcome and key rules | Source |
| --- | --- | --- | --- | --- | --- |
| OP-INV-001 | GetAvailability | Query | Guest or customer visitor, or service (Catalog, Basket, Ordering) | Available quantity for variants, stated as informative. Only an allocation is a promise. Shoppers see availability through the public catalog read; this endpoint itself is not anonymous | FR-INV-004, FR-INV-005 |
| OP-INV-002 | AdmitAllocation | Command | Service (Ordering, After-sales) | All-or-nothing for every exact variant and quantity. Returns the allocation and its original deadline: creation plus 15 minutes for checkout and for exchange extra payment, 24 hours for exchange refund approval. Refresh or repeat never extends it. A shortage rejects the whole request and leaves no partial hold. Also used for eligible late recovery of the original variants and quantities | FR-INV-002, FR-INV-007 to FR-INV-009, FR-INV-011, FR-INV-013 |
| OP-INV-003 | CommitAllocation | Command | Service | Conditionally commits a valid allocation once. A stale expiry cannot undo it, and a late commit cannot revive an expired hold | FR-INV-003, FR-INV-014 |
| OP-INV-004 | ReleaseAllocation | Command | Service | Releases only an unused hold: after definitive decline, failed attempt or recovery cleanup. Never releases a committed allocation | FR-INV-003, FR-INV-010 |
| OP-INV-005 | ReleaseCommittedAllocation | Command | Service (Ordering) | Releases committed but unshipped allocations for cancelled units, once | FR-CAN-007; BR-028 |
| OP-INV-006 | RecordAllocationProgression | Command | Service (Fulfillment) | One conditional progression per actual eligible handoff, with no duplicate stock effect. It moves the committed units to shipped once: physical on-hand and committed decrease, shipped increases and available stock is unchanged (DEC-194). Allocation lines stay the original intent and shipped totals are in the stock view; a handover may progress part of an allocation (DEC-199) | FR-SHP-010; BR-078 |
| OP-INV-007 | ReceiveStock | Command | Administrator | Ordinary receipt with reason and audit. Cannot oversell or release another commitment | FR-INV-015; PERM-032 |
| OP-INV-008 | CorrectStock | Command | Administrator | Manual correction with reason and audit. Not a second receipt. Cannot create negative saleable availability | FR-INV-015; PERM-032 |
| OP-INV-009 | RecordStockDiscrepancy | Command | Administrator | Records a discrepancy that would invalidate commitments, for permitted resolution. Does not override protected stock rules. Resolution policy is OPEN | BR-048; administration policy |
| OP-INV-010 | ApplyResaleCredit | Command | Service (After-sales) | Credits eligible quantity once against one resale decision reference. Repeated receipt, inspection or resale facts cannot each credit stock | FR-INV-012; PERM-026 |
| OP-INV-011 | RecordNonSaleableHold | Command | Service (After-sales) | Holds failed-resale units with quantity, condition and reason, excluded from availability. No disposal or repair in the first release. Also records the physical return as its own return-receipt ledger entry; the units stay on hand but not saleable (DEC-202) | FR-INV-016, DEC-169 |
| OP-INV-012 | GetStockForManagement | Query | Administrator, operations | Balance, holds and commitments. Operations sees only what its tasks need | PERM-032 |
| OP-INV-013 | ExpireHolds | Internal | Internal | Expires unused holds at their fixed deadline, conditionally on current state | FR-INV-008 |
| OP-INV-014 | InitializeVisitStock | Command | Service (Demonstration) | Creates the visit's scoped starting balances. Safe to repeat | BR-003 |
| OP-INV-015 | RetireVisitStock | Command | Service (Demonstration) | Retires the visit's scoped stock | BR-011 |
| OP-INV-016 | ListLowStock | Query | Operations, administrator | Active variants whose saleable stock is at or below a threshold (default five, DEC-213). Informational and holds nothing | FR-INV-017; PERM-047 |
| OP-INV-017 | ListStockAdjustments | Query | Administrator | Read-only history of receipts, corrections and resale credits with reason and actor | FR-INV-018; PERM-048 |

Operations used from other services: [OP-DEM-004](demonstration.md) for visit scope; [OP-ACC-017](access.md) for staff authority.

## 5. Events

Published:

| ID | Event | Published when | Consumers |
| --- | --- | --- | --- |
| EVT-INV-001 | AllocationCommitted | A commit is recorded | Ordering, After-sales |
| EVT-INV-002 | AllocationReleased | A release or cleanup is recorded | Ordering, After-sales |
| EVT-INV-003 | AllocationExpired | An unused hold reaches its deadline | Ordering, After-sales |
| EVT-INV-004 | StockAdjusted | A receipt, correction or resale credit is recorded | None selected beyond audit; availability changes reach consumers through EVT-INV-006 |
| EVT-INV-005 | NonSaleableHoldRecorded | Failed-resale units are held | After-sales |
| EVT-INV-006 | AvailabilityChanged | Saleable availability for a variant changes | Catalog, Basket (review facts) |

Consumed: EVT-CAT-001 VariantCreated, EVT-CAT-002 VariantLifecycleChanged, EVT-ORD-005 CancellationCommitted (trigger release), EVT-FUL-002 ParcelHandedOver (trigger progression), EVT-DEM-002 VisitRetired.

## 6. Permissions and scope

Services: OP-INV-002 to 006, 010, 011, 014, 015. Administrator: 007 to 009. Administrator and operations (view): 012. Operations keeps only the inspected-return resale and restocking journey (BR-048) and has no receipt or correction grant. Every operation checks the visit scope.

Added under DEC-196 (details Proposed): OP-INV-016 and OP-INV-017 administrator.

## 7. Rules enforced here

| Rule | Enforcement |
| --- | --- |
| BR-003 | One location, separate variant balances, no backorders; out-of-stock stays visible but cannot be ordered |
| BR-017, BR-018 | All-or-nothing admission; fixed 15-minute hold that refresh cannot extend; release of unused holds only |
| BR-020 | Exact late recovery of original variants and quantities, or release of provisional recovery holds |
| BR-021 | A zero-total purchase still needs normal admission; its commitment is protected from stale unpaid expiry |
| BR-035, BR-060 | Resale credit only after a separate decision and only once; failed-resale units held as non-saleable |
| BR-037 | Replacement holds: 15 minutes with extra payment, 24 hours awaiting refund approval; expiry keeps the case open |
| BR-048 | Administrator-only ordinary receipts and corrections; commitments protected |

## 8. Concurrency, failure and recovery

- Competing admissions are serialized per variant. Holds plus commitments never exceed saleable stock.
- A repeated operation returns its recorded outcome. A lost commit or release acknowledgement reconciles against the allocation record.
- Expiry races with payment success. Inspect the actual allocation state; committed allocations are never treated as unused.
- A discrepancy that conflicts with commitments is recorded, and unsafe admission or fulfillment pauses under the permitted resolution policy (OPEN).
- Search and basket views can be stale. Only this service's answer at admission counts.

- Stock vocabulary and conservation (DEC-194). Saleable stock is the units on hand that may be sold, including units currently held or committed. Available stock is saleable stock minus held minus committed. Non-saleable units are on hand but cannot be sold. Physical on-hand is saleable plus non-saleable. A recorded handover moves committed units to shipped once, so saleable stock and committed units fall, shipped rises and available stock is unchanged. On-hand plus shipped always equals the opening quantity plus receipts, corrections, resale credits and return receipts. Physically returned units that fail the resale check enter as a return-receipt entry and stay on hand as non-saleable (DEC-202).

## 9. Verification links

AS-011, AS-012, AS-013, AS-014, AS-017, AS-018, AS-022, AS-024, AS-025; VC-BW-006-01 to 04, VC-BW-008, VC-BW-009 and VC-BW-010 cases; the TV-INV family. All are Planned.

## 10. Open items

| Item | Status |
| --- | --- |
| Detailed discrepancy resolution workflow | OPEN-001, OPEN-005. DEC-175 fixes that a conflicting discrepancy is recorded and pauses unsafe work, and that an administrator resolves it |
| Starting quantities | OPEN-003 |
| Concurrent recovery and release contracts | OPEN-004, OPEN-006 |
