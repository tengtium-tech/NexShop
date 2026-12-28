# SVC-003 Catalog and discovery

Version 0.1 | October 2026 | Status: Drafted; operations and events are Proposed; clarification wording and evaluation acceptance remain OPEN.

| Item | Value |
| --- | --- |
| Contexts | BC-003 Catalog, BC-004 Discovery |
| Code | CAT |
| Workflows | BW-004, BW-003 (catalog management); WF-CAT-001, WF-CAT-002, WF-SRC-001 to WF-SRC-004 |
| Operations | 14 (OP-CAT-001 to OP-CAT-014) |
| Events published | 3 (EVT-CAT-001 to EVT-CAT-003) |
| Domain records | [Catalog and inventory](../../03-domains/catalog-and-inventory.md), [Search and discovery](../../03-domains/search-and-discovery.md) |

## 1. Purpose and boundary

The service owns product and variant identity, categories, attributes and current catalog prices (Catalog), and the interpretation and ranking of product searches (Discovery). The two share one service but keep separate models: catalog facts are transactional, search views are derived and can be rebuilt.

It does not own stock. Availability shown here is a read view sourced from Inventory, and only Inventory can allocate. A current price is not an accepted purchase price; accepted prices live with Ordering. Search and browsing never reserve stock or promotion capacity.

## 2. Workflows served

| Workflow | Responsibility |
| --- | --- |
| BW-004 | Browse, search with visible filters, clarification, labeled keyword fallback, one qualifying variant per product card, sorting |
| BW-003 | Administrator product, variant and price management with draft, active and archived states |
| BW-001 | A visit-scoped sample catalog of 24 fictional products across six categories |

## 3. Owned records

| Record family | Meaning |
| --- | --- |
| Product | A product page grouping related configurations; counts toward the 24 |
| Variant | A sellable configuration with its own identifier, current price and attributes |
| Category and attribute | Keyboards, mice, headsets, webcams, USB hubs, chargers and their attributes |
| Lifecycle state | Draft, active or archived for a product and for a variant; reversible, no permanent deletion |
| Catalog revision | Guards concurrent edits and drives projection refresh |
| Search view | Derived, rebuildable matching view with variant identity, price and sourced availability |

## 4. Operations

| ID | Operation | Kind | Caller and authority | Outcome and key rules | Source |
| --- | --- | --- | --- | --- | --- |
| OP-CAT-001 | GetProduct | Query | Public, visit-scoped once a visit exists (DEC-191) | Product, variants, current price, attributes and availability stated with its source. Unavailable products stay visible | FR-CAT-001, FR-INV-004; PERM-001, PERM-003 |
| OP-CAT-002 | ListProducts | Query | Public, visit-scoped once a visit exists (DEC-191) | Browse by category. Only active products and variants appear to shoppers | PERM-001; BR-047 |
| OP-CAT-003 | GetVariantFacts | Query | Service (Basket, Ordering, After-sales) | Current identity, price and saleability for named variants. A failed lookup never invents a purchasable line | FR-CAT-004; BR-047 |
| OP-CAT-004 | SearchProducts | Query | Public, visit-scoped once a visit exists (DEC-191) | Takes a query, explicit filters and a sort. Returns the interpretation for review, the actual mode used (semantic or labeled keyword fallback), cards with one qualifying variant each, catalog-grounded match details, a clarification request or an explained empty result. Hard filters hold in every mode. Explicit filters win over inferred values. Negation only on yes/no attributes, subjective words only rank, the featured variant is the lowest-priced qualifying one, and results show twelve cards per page in a stable order (DEC-178) | FR-SRC-001 to FR-SRC-015; BR-012, BR-013; PERM-002 |
| OP-CAT-005 | ListCatalogForManagement | Query | Administrator | Includes drafts and archived items with their current state and revision. No change history is provided in the first release (DEC-214) | PERM-030 |
| OP-CAT-006 | CreateProductDraft | Command | Administrator | Prepares a product privately. Not offered for purchase | FR-CAT-007; PERM-030 |
| OP-CAT-007 | EditProduct | Command | Administrator | Revision-guarded edit with audit. Never rewrites accepted purchases | FR-CAT-007; PERM-030 |
| OP-CAT-008 | CreateOrEditVariant | Command | Administrator | Variant identity stays distinct. Another configuration is never an automatic substitute | FR-CAT-002; PERM-030 |
| OP-CAT-009 | SetVariantPrice | Command | Administrator | Changes the current price only. Audit recorded | FR-CAT-004; PERM-031 |
| OP-CAT-010 | ActivateProductOrVariant | Command | Administrator | Makes it available for new admission when every other saleability condition holds | FR-CAT-007, DEC-156 |
| OP-CAT-011 | ArchiveProductOrVariant | Command | Administrator | Reversible. Blocks new admission; existing orders and cases keep their references | FR-CAT-007, DEC-156 |
| OP-CAT-012 | RestoreProductOrVariant | Command | Administrator | Reverses an archive | FR-CAT-007, DEC-156 |
| OP-CAT-013 | InitializeVisitCatalog | Command | Service (Demonstration) | Creates the visit's scoped sample catalog. Safe to repeat | FR-CAT-005, FR-CAT-006 |
| OP-CAT-014 | RetireVisitCatalog | Command | Service (Demonstration) | Retires the visit's scoped catalog. Administrator edits in one visit never change another visitor's catalog | BR-011 |

Operations used from other services: Inventory's availability facts through [OP-INV-001](inventory.md); [OP-DEM-004](demonstration.md) for visit scope; [OP-ACC-017](access.md) for staff authority.

## 5. Events

Published:

| ID | Event | Published when | Consumers |
| --- | --- | --- | --- |
| EVT-CAT-001 | VariantCreated | A variant is created | Inventory (opens a balance record for it) |
| EVT-CAT-002 | VariantLifecycleChanged | A product or variant is activated, archived or restored | Basket (flags discontinued lines), Inventory, Ordering |
| EVT-CAT-003 | VariantPriceChanged | A current price changes | Basket (review facts) |

Consumed: EVT-INV-006 AvailabilityChanged (refreshes the sourced availability view), EVT-DEM-002 VisitRetired.

A price or lifecycle change is not propagated into accepted orders. Checkout revalidates current facts itself.

## 6. Permissions and scope

Public: OP-CAT-001, 002, 004. Services: 003, 013, 014. Administrator only: 005 to 012. Operations has no catalog editing grant (PERM-030, PERM-031). Search cannot reach orders, credentials or another visitor's data (FR-SRC-007).

## 7. Rules enforced here

| Rule | Enforcement |
| --- | --- |
| BR-003 | 24 products in six categories; each variant keeps its own identifier and price; one location, no backorders |
| BR-012 | Visible interpretation; hard filters in every mode; explicit selection wins; ambiguity asks for clarification; no silent relaxing |
| BR-013 | Labeled keyword fallback; catalog-grounded explanations; one qualifying variant per card; budget and price sort use its current unit price before tax, delivery and codes |
| BR-047 | Draft, active and archived states; reversible; no deletion |

## 8. Concurrency, failure and recovery

- Edits are revision-guarded. A losing concurrent edit reloads.
- The search view refreshes from catalog revisions and stays revision-aware. A stale view cannot make a variant purchasable, because checkout rechecks current facts.
- If semantic interpretation is unavailable, keyword search with the same hard filters is used and labeled. No matches is a valid result.
- A failed availability lookup shows a truthful unavailable state, not a guess.

## 9. Verification links

AS-002, AS-008; VC-BW-004-01 to VC-BW-004-03; the TV-CAT and TV-SRC families. All are Planned. No relevance or latency result exists.

## 10. Open items

| Item | Status |
| --- | --- |
| Clarification wording, latency and release thresholds | OPEN-008. DEC-178 fixes the vocabulary, negation, ties and paging; the judged query set is drafted |
| Exact sample product names, attributes, assets and starting quantities | OPEN-003. DEC-174 fixes four products per category |
| Product, price and availability management forms and history | GAP-EXP-001, GAP-EXP-006 |
| Semantic runtime fit at $0 | VERIFY-007, VERIFY-008 |
