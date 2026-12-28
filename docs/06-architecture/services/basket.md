# SVC-005 Basket

Version 0.1 | October 2026 | Status: Drafted; operations are Proposed; retry bounds and operation contracts remain OPEN.

| Item | Value |
| --- | --- |
| Context | BC-006 Basket |
| Code | BSK |
| Workflows | BW-005; WF-ACC-001 |
| Operations | 10 (OP-BSK-001 to OP-BSK-010) |
| Events published | 0 |
| Domain record | [Access and identity](../../03-domains/access-and-identity.md#basket-continuity-at-sign-in-wf-acc-001) |

## 1. Purpose and boundary

Basket owns shopping intent: guest and account baskets, requested variant quantities, and the outcome of merging a guest basket into an account basket at sign-in. A basket is not an order and not a stock hold, and it does not freeze prices.

It does not own prices, availability, stock or purchase terms. It reads current facts from Catalog and Inventory for review, and Ordering revalidates everything at checkout. Basket never silently reduces, removes or substitutes a requested line.

## 2. Workflows served

| Workflow | Responsibility |
| --- | --- |
| BW-005 | Prepare a basket without signing in; combine guest and account baskets once at sign-in, show the result for review, retire the guest source only after the save succeeds, block checkout while a merge is unresolved |
| BW-006 | Supply the reviewed shopping intent for checkout |

## 3. Owned records

| Record family | Meaning | Lifecycle |
| --- | --- | --- |
| Basket | Guest or account basket with a revision | LC-003 |
| Line | One variant and requested quantity. The requested quantity may exceed availability | LC-003 |
| Merge operation | A guest source and its version bound to one target account, with its recorded receipt and status (saved, unresolved) | LC-003 |

## 4. Operations

| ID | Operation | Kind | Caller and authority | Outcome and key rules | Source |
| --- | --- | --- | --- | --- | --- |
| OP-BSK-001 | GetBasket | Query | Guest (own basket) or customer | Lines with current price, shortage and discontinued flags from Catalog and Inventory facts. A failed lookup shows unavailable, never a made-up valid line. Creates no hold | FR-ACC-041, FR-ACC-042; BR-015 |
| OP-BSK-002 | SetLineQuantity | Command | Guest or customer | Sets the requested total of one variant against the expected revision. Adding from a product page adds to the existing quantity; different variants stay distinct. The sign-in merge stays additive (DEC-192). A product-page add reads the basket, computes the total and submits it with the revision; a conflict leads to renewed review (DEC-200) | PERM-003, PERM-004; BR-014; BR-076 |
| OP-BSK-003 | RemoveLine | Command | Guest or customer | Removes a line the customer chose to remove. Required for discontinued lines before checkout | FR-ACC-042 |
| OP-BSK-004 | MergeGuestBasket | Command | Customer at sign-in | Adds same-variant quantities against the latest account revision and saves once, with a stable identity bound to the guest source, its version and the account. Retires the guest source only after a successful save. If the account changed first, recalculates against the latest state and retries without overwriting newer edits | FR-ACC-040, FR-ACC-043, FR-ACC-045; PERM-010 |
| OP-BSK-005 | GetMergeStatus | Query | Customer | Shows the merge outcome or the unresolved problem. Signed-in browsing continues | FR-ACC-046 |
| OP-BSK-006 | RetryMerge | Command | Customer | Resumes the same merge operation. A lost acknowledgement resolves the existing receipt before any quantity is reapplied | FR-ACC-044 |
| OP-BSK-007 | GetCheckoutInput | Query | Service (Ordering) | Returns the reviewed shopping intent and its version. Reports an unresolved merge so account checkout is blocked | BR-015; DEC-138 |
| OP-BSK-008 | ReleaseBasketAfterOrder | Command | Service (Ordering) | Clears the accepted contribution at purchase readiness, only when the basket is still at the revision the order was prepared from. A changed basket or a rejected admission leaves the basket unchanged (DEC-185) | FR-CHK-006; BR-072 |
| OP-BSK-009 | InitializeVisitBaskets | Command | Service (Demonstration) | Creates the visit's scoped baskets. Safe to repeat | BR-011 |
| OP-BSK-010 | RetireVisitBaskets | Command | Service (Demonstration) | Retires the visit's baskets | BR-011 |

Operations used from other services: [OP-CAT-003](catalog-and-discovery.md) and [OP-INV-001](inventory.md) for review facts; [OP-ACC-006](access.md) for identity; [OP-DEM-004](demonstration.md) for visit scope.

## 5. Events

Published: none that another service needs. Merge outcomes are returned to the caller and shown to the customer.

Consumed: EVT-CAT-002 VariantLifecycleChanged and EVT-CAT-003 VariantPriceChanged (refresh review flags), EVT-INV-006 AvailabilityChanged, EVT-DEM-002 VisitRetired.

## 6. Permissions and scope

OP-BSK-001 to 003 belong to the basket's own guest or customer. OP-BSK-004 to 006 require a signed-in customer. OP-BSK-007 and 008 are service calls from Ordering. Guest and account baskets stay separate until the explicit merge.

## 7. Rules enforced here

| Rule | Enforcement |
| --- | --- |
| BR-014 | No stock reserved; same-variant quantities add once; combined result saved before the guest source is retired; newer edits preserved; uncertain saves reconciled before retry |
| BR-015 | Shortages and discontinued variants retained and explained; correction required before checkout; unresolved merge blocks checkout while browsing and retry continue |

## 8. Concurrency, failure and recovery

- The merge identity binds the specific guest source version to the target account, so two competing merges cannot consume the same source twice.
- A guest source that changes during the merge is reconciled before finalizing. It is not discarded and not applied twice.
- Bounded contention or exhausted retries leave the merge unresolved with both sources preserved. The user-facing resolution for a source that keeps changing is OPEN-013, and no automatic discard policy exists.
- A failed save never loses the original baskets. A cache loss is never a license to invent a saved merge.

## 9. Verification links

AS-009; VC-BW-005-01 to VC-BW-005-03; the TV-ACC cases for basket continuity. All are Planned.

## 10. Open items

| Item | Status |
| --- | --- |
| Retry bounds, operation and version contracts, guest-source consistency, cleanup | OPEN-013 (engineering detail unless it changes accepted behavior) |
| Evidence the clearing request carries beyond the basket revision | Contract input; the clearing policy itself is settled by DEC-185 |
| Basket storage promised continuity at $0 | VERIFY-004 |
