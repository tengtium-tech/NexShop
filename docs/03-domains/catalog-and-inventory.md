# Catalog and inventory

Version 0.1 | October 2026 | Status: specification in progress, not implementation evidence.

References: DEC-005, DEC-010, DEC-041 through DEC-050, DEC-053, DEC-062, DEC-064 through DEC-069, DEC-086 through DEC-088, DEC-092, DEC-093, DEC-098 through DEC-100; PQA-008, PQA-015, PQA-043 through PQA-053, PQA-056, PQA-065, PQA-067 through PQA-072, PQA-089 through PQA-091, PQA-095, PQA-096, PQA-101 through PQA-103. Delivery tasks: [commerce rules](https://github.com/tengtium-tech/NexShop/issues/3) and [catalog, basket, and staff stock](https://github.com/tengtium-tech/NexShop/issues/9).

## Purpose, areas and exclusions

This document specifies two [business areas](domain-catalog.md): **Catalog** and **Inventory**. Query interpretation, ranking and result explanation (Discovery) are specified in [search and discovery](search-and-discovery.md).

| Area | Responsible for | Does not control |
| --- | --- | --- |
| Catalog | Products, variants, categories, attributes, current catalog prices and the draft/active/archived lifecycle (FR-CAT-001 through FR-CAT-007) | Accepted purchase prices, which are fixed by the order. Catalog data does not promise stock |
| Inventory | The single stock location, saleable and available quantity, holds and allocations, releases, receipts and corrections (FR-INV-001 through FR-INV-016) | Whether a payment or refund succeeded. Payment or refund status alone never adjusts saleable stock, and receiving returned goods does not make them saleable |

Out of scope here: basket contents ([access and identity](access-and-identity.md)), checkout admission sequencing and promotion capacity ([checkout and payments](checkout-and-payments.md)), and return inspection findings ([returns and exchanges](returns-and-exchanges.md)).

## Product model

NexShop is one retailer selling physical tech accessories. Group related configurations on a product page and let the shopper select a sellable variant. Examples include keyboard color/layout or a headset's configuration; exact product specifications and variant attributes remain to be specified.

Each variant has its own stable sellable identifier, price, and stock. A product-page grouping is not a shared stock balance: selecting a different variant can change the price and availability. Basket and order lines must identify the selected variant so another configuration's stock is never consumed accidentally. Customer-facing identifier format and product-level price presentation remain open.

Catalog lifecycle and administrator stock task rules are specified in the [shared administration policies](../02-business/administration-and-stock-policies.md) under DEC-156/157. Existing accepted orders/cases retain their references and terms when a product is archived; new admission is blocked.

## Initial sample catalog

Use twenty-four fictional products with fictional brands across these six categories:

- Keyboards
- Mice
- Headsets
- Webcams
- USB hubs
- Chargers

Count distinct product-page groupings, not sellable variants. Variant configurations add to the number of purchasable choices; twenty-four variants distributed among fewer products would not meet this baseline. All six categories must be represented, but DEC-174 selects four products in each category for the stable demonstration scenario pack.

Clearly identify these as fictional sample products in the demonstration. Keep specifications, prices, and images consistent across browse cards, product pages, selected variants, and search evidence. A fictional specification is a property of the sample catalog, not a measured claim about an actual manufactured product. Images must correspond to the represented sample product/options; a sample label does not establish image ownership or permission. Exact names, category counts, attribute values, assets and their permitted use, prices, variant counts, and starting stock remain preparation work. No product dataset or image assets have been created by this decision.

The sample catalog supplies the evidence for [search interpretation and evaluation](search-and-discovery.md#evidence-and-evaluation-direction). Match details may use stored sample attributes and satisfied filters, but must not invent absent qualities. The initial count describes the prepared baseline; administrator edits during an isolated demonstration do not redefine that baseline or change another visitor's catalog.

## First-release stock model

At sign-in, matching-variant guest and saved-account quantities are added for review under DEC-133 / PQA-146. This changes requested basket quantities, not inventory availability or reservations. Follow the [basket continuity workflow](access-and-identity.md#basket-continuity-at-sign-in-wf-acc-001) for merge rules and remaining conflict/retry details.

DEC-136 / PQA-149 saves a successful merge once to the account and retires the guest basket only after that save succeeds. Failed saving preserves recoverable originals; uncertain/repeated attempts cannot apply the same guest quantities again. This persistence rule does not reserve stock or remove checkout review/validation gates.

If the merged request exceeds available stock, DEC-134 / PQA-147 keeps the requested quantity visible with a shortage flag and permits customer edit/removal. Block checkout while the quantity remains unavailable; do not silently reduce it or delete the line to fit inventory. The basket still holds no stock, and final checkout validates current availability.

For a variant no longer offered for sale, DEC-135 / PQA-148 retains an explained unavailable line after merge and requires customer removal before checkout. Do not substitute another variant or silently remove the selection. Stock availability does not override saleability. This does not specify broader product visibility, deletion, or historical-data retention.

Use one stock location and inventory pool. Track inventory separately for each sellable variant within that location and, for isolated demonstration data, within its authorized workspace. Do not add cross-warehouse allocation, transfers, or multi-location shipment logic to this first-release baseline.

Limited stock and concurrency-safe checkout reservations are already required. Availability is the quantity of saleable on-hand stock not committed to active reservations or paid-order allocations. Basket contents are shopping intent and do not themselves reserve stock. A stock check alone is not a reservation; the authoritative reservation operation must enforce availability under competing requests.

Do not accept backorders. Keep out-of-stock product information visible, but block purchases of unavailable quantities until stock is replenished. Do not silently change the selected variant or reduce an order quantity to fit stock. If any line lacks stock on final confirmation, reject the entire checkout attempt, do not charge or retain partial reservations, identify the unavailable items, and preserve the basket for revision.

## Confirmed requirements

| ID | Requirement |
| --- | --- |
| FR-CAT-001 | Group related configurations under a product page with a selectable variant. |
| FR-CAT-002 | Each sellable variant has its own identifier, price, and stock. |
| FR-CAT-003 | Preserve the selected variant identity through basket and order processing. |
| FR-CAT-004 | Revalidate authoritative prices during checkout and show changed prices/totals for customer review before confirmation; do not silently use revised amounts. |
| FR-CAT-005 | Prepare twenty-four fictional sample products across keyboards, mice, headsets, webcams, USB hubs, and chargers; count products separately from their sellable variants. |
| FR-CAT-006 | Clearly label fictional sample products and keep their specifications, prices, and images consistent with the represented product and variant across catalog and search views. |
| FR-CAT-007 | Administrators maintain draft/active/archived products and variants with reversible archive/restoration, active-parent saleability checks and preserved historical references; no permanent first-release deletion. Follow DEC-156 and the shared administration policy. |
| FR-INV-001 | Use one stock location/pool for the first release, with separate variant balances. |
| FR-INV-002 | Reserve stock at final Place order confirmation before completing payment, and prevent competing requests from overselling it. Checkout entry does not hold stock. |
| FR-INV-003 | Release unpaid reservations after applicable failed-payment outcomes or at the fixed fifteen-minute deadline. Do not expire stock already committed to a verified paid order as though it were unpaid. |
| FR-INV-004 | Keep out-of-stock products visible, but block purchase of unavailable quantities. No backorders are accepted in the first release. |
| FR-INV-005 | Adding items to a basket does not reserve stock. Confirm availability again at the authoritative checkout boundary. |
| FR-INV-006 | Preserve inventory ownership and demonstration-workspace isolation when checking, reserving, releasing, or adjusting stock. |
| FR-INV-007 | If any line is unavailable, reject the whole attempt and release any provisional partial holds safely; do not charge or create an automatic partial purchase. Preserve the basket for revision. |
| FR-INV-008 | The pending-payment reservation deadline is fixed at creation plus fifteen minutes; refresh does not extend it, and delayed cleanup must not make an expired hold usable. |
| FR-INV-009 | For eligible reservation-expiry recovery after verified late payment and prior stock release, reacquire all original variants/quantities for the same order without overselling; if full admission fails, release provisional recovery holds and route cancellation/refund under the compensation policy. |
| FR-INV-010 | After definitive decline, release the failed attempt's stock. A fresh customer confirmation must pass new admission for a new order; do not extend or reopen the declined order's reservation. |
| FR-INV-011 | Exchange stock awaiting extra payment has a fixed fifteen-minute hold from creation without refresh extension; expiry releases unpaid stock, keeps the case open, and cannot release valid committed allocation. |
| FR-INV-012 | Permit operations/admin restocking only for eligible received goods after a separate resale check; audit condition, saleability, quantity, and staff identity and prevent duplicate stock credit. |
| FR-INV-013 | With no extra payment due, exchange stock awaiting required refund approval has a fixed twenty-four-hour limit from reservation, without refresh extension; release expired stock and keep the case open without completing a refund. |
| FR-INV-014 | Protect accepted zero-total stock commitments from stale unpaid expiry; late paid checkout recovery must satisfy both exact stock and required promotion admission, or release provisional resources before qualifying compensation. |
| FR-INV-015 | Restrict ordinary stock receipts/manual corrections to administrators with reason/audit and protected existing commitments. Operations retains only its confirmed fulfillment/separate inspected-return restocking authority under DEC-157. |
| FR-INV-016 | Keep failed-resale received units recorded/held as non-saleable with quantity, condition and reason, excluded from purchase availability and separate from refund/exchange progress. No first-release disposal/repair workflow or general operations stock-correction grant follows (DEC-169). |

## Actors and ownership

Customers choose configurations and quantities; the application enforces availability. Store administrators manage catalog, prices, and stock under the accepted role model. Operations staff handle fulfillment and post-purchase workflows. Operations staff or administrators may restock eligible physically returned goods after a separate resale check with audited condition, saleability, quantity, and actor. This does not grant operations unrestricted manual stock-adjustment, catalog, or pricing authority; other stock/receipt permissions still require specification.

Catalog and inventory service ownership remains a technical-design decision. Shared requirements do not select a language, database, locking mechanism, or provider. Implementations must prove the same stock invariants through their own architecture.

## Initial journey catalog

| ID | Journey | Specification status |
| --- | --- | --- |
| WF-CAT-001 | Browse a product and select a variant | Variant grouping and variant-specific price/stock confirmed; exact attributes and display states pending |
| WF-CAT-002 | Manage products and variants | Administrator responsibility confirmed; publication, editing, and history rules pending |
| WF-INV-001 | Determine variant availability | Single location and no-backorder behavior confirmed; stock visibility/adjustment rules pending |
| WF-INV-002 | Reserve stock for checkout | Final-confirmation trigger, all-or-nothing admission, fixed fifteen-minute unpaid hold, and fresh-order admission after definitive decline confirmed; detailed reconciliation pending |
| WF-INV-003 | Release or consume a reservation | Failure/expiry release and late-payment full stock reacquisition confirmed; fulfillment, cancellation, and race details pending |

### Product selection: WF-CAT-001

The shopper opens the shared product page and selects a variant. Show the applicable price and availability for that variant. A basket line keeps that choice; a later product edit or a lack of stock must not quietly substitute another configuration. Out-of-stock variants remain identifiable, with purchase blocked until enough stock is available.

Search uses one product card with a qualifying variant's matching price/options, and opening that result selects the same variant. Search budget filters use its current catalog unit price before illustrative tax, delivery, and codes. Do not combine one variant's low price with another variant's required attributes or silently switch to the product's default variant. See [search and discovery](search-and-discovery.md#price-basis-and-matching-product-cards).

### Concurrent stock: WF-INV-002

At final Place order confirmation, validate the reviewed purchase and reserve its variant quantities without permitting overlapping requests to consume the same units. Admit the purchase only when every line can be reserved. A definitive shortage rejects the whole attempt; any provisional partial holds are released, no charge is made, and the basket remains available for revision. Retried operations must not create duplicate reservations.

This is an all-or-nothing business outcome, not a promise of a cross-service database transaction. If communication fails while a reservation outcome is unknown, reconcile it rather than creating another independent purchase or charging while admission is uncertain. The unpaid reservation expires fifteen minutes after creation and is not renewed by refresh. Enforce that deadline at the authoritative inventory boundary even if background cleanup is delayed.

After verified payment and stock commitment, the order's allocation must not be released by an old unpaid-reservation expiry operation. For eligible reservation-expiry recovery after verified late payment and release, try to reacquire all original stock without creating a new purchase or overselling. Partial recovery does not permit partial fulfillment: release those provisional holds and route cancellation/refund if complete recovery is impossible. Do not both commit fulfillment and compensate the same payment. An explicitly cancelled or definitively declined order cannot be silently revived by this path; conflicting evidence requires reconciliation/review. See [checkout and payments](checkout-and-payments.md).

Whole-order, selected-item, and partial-quantity cancellations are supported under the confirmed fulfillment cutoffs. Release only applicable cancelled allocations and preserve the remaining purchase; duplicate requests must not credit stock twice. Late-payment recovery must not restore explicitly cancelled quantities. Exact partial-cancellation payment/allocation transitions remain open. A physically returned item does not become saleable merely because it was received; the separate resale check controls saleable credit, while DEC-169 holds failed units as non-saleable. Detailed resale validation/corrections remain required; disposal/repair are outside the first release. See [cancellation and refunds](cancellation-and-refunds.md) and [returns and exchanges](returns-and-exchanges.md).

Checkout stock and limited promotion holds share the original fifteen-minute deadline. Late paid recovery requires both exact stock and applicable original promotion capacity; failed quota recovery cannot leave a compensated purchase allocated for fulfillment. Accepted zero-total orders commit stock after normal admission without a provider charge; stale unpaid expiry cannot release that allocation. See [checkout and payments](checkout-and-payments.md).

For exchanges, reserve replacement stock only after return inspection passes and the customer accepts the replacement quote, before collecting extra payment. Earlier selection does not hold stock. A hold awaiting extra payment lasts fifteen minutes from creation without refresh extension; expiry releases unpaid stock and leaves the case open. Verified payment coordinated with the valid hold commits stock, protected against stale expiry. With no extra payment due, stock awaiting required difference-refund approval has a fixed twenty-four-hour limit from reservation, without refresh extension; expiry releases stock and keeps the case open. Dispatch requires valid stock and the settlement gates. At shortage, offer customer choice of another available same-product variant or an eligible refund. Verified late extra payment first tries exact accepted replacement recovery for an eligible case; otherwise compensate only that late extra payment, preserving original-item accounting. See [exchange confirmation and dispatch](returns-and-exchanges.md#wf-exc-002-confirm-reserve-settle-and-dispatch) and [late extra-payment recovery](returns-and-exchanges.md#wf-exc-003-recover-late-exchange-extra-payment).

## Verification catalog

These are planned cases, not executed tests:

- **TV-CAT-001:** Selecting a different variant shows and preserves that variant's identifier, price, and availability.
- **TV-CAT-002:** A basket/order cannot consume another variant's inventory through a changed client identifier or stale product grouping.
- **TV-INV-001:** With one unit available and two competing reservation requests, at most one unit is allocated.
- **TV-INV-002:** Zero or insufficient available stock blocks purchasing that quantity without creating a backorder or silently substituting/reducing items.
- **TV-INV-003:** Failed/expired reservations release stock safely; duplicate release attempts cannot increase stock twice.
- **TV-INV-004:** Separate demonstration workspaces cannot inspect or change each other's variant balances.
- **TV-INV-005:** Basket presence does not hold stock, and checkout does not trust a stale browser availability display.
- **TV-INV-006:** Entering checkout creates no stock hold; final confirmation reserves only the validated purchase.
- **TV-INV-007:** A shortage on one line prevents the entire purchase, releases provisional partial holds, preserves the basket, and does not charge.
- **TV-CAT-003:** A changed price is shown for review and reconfirmation; no stale browser amount or silently changed total is charged.
- **TV-CAT-004:** The prepared baseline contains twenty-four distinct products and represents all six confirmed categories; extra variants do not inflate the product count.
- **TV-CAT-005:** Fictional sample labeling is visible and specifications, prices, images, and selected variant agree across browse, detail, and search views; missing evidence cannot become an asserted product quality.
- **TV-CAT-006:** Creating or editing a draft, and activating, archiving or restoring a product or variant, follow the lifecycle rules: archived items stay visible on existing orders and cases, cannot be admitted to new purchases, and nothing is permanently deleted.
- **TV-INV-008:** Refresh, delayed cleanup, or a sleeping worker cannot extend a pending-payment reservation beyond fifteen minutes.
- **TV-INV-009:** A stale expiry/release action cannot release inventory committed to a paid order or a later recovery allocation.
- **TV-INV-010:** Late-payment reacquisition is all-or-nothing under concurrency; a failed reacquisition leaves no provisional partial allocation and proceeds to the compensation path.
- **TV-INV-011:** Exchange top-up holds enforce the fixed fifteen-minute deadline, release unpaid stock once while preserving the case, and protect committed allocation against stale expiry.
- **TV-INV-012:** Returned goods reach saleable stock only through an authorized, audited resale check; replay/concurrency cannot credit more eligible units than received.
- **TV-INV-013:** A recorded carrier handover moves committed units to shipped once. Physical on-hand and committed decrease, shipped increases, available stock is unchanged, and on-hand plus shipped equals the opening quantity plus receipts, corrections and resale credits. A repeat or an expiry cannot move or release shipped units (DEC-194).
- **TV-INV-014:** Only an administrator records ordinary stock receipts, corrections and discrepancies, each with a reason and audit. A correction cannot oversell, create negative availability or release another commitment, and a repeated request cannot credit twice.
- **TV-INV-015:** The low-stock list shows active variants at or below the threshold (default five), lowest first. Archived variants are excluded, and the list holds nothing and changes no availability (DEC-196).
- **TV-INV-016:** The stock adjustment history is administrator-only and newest first. It shows reason and actor for every receipt, correction and resale credit, and it cannot be edited (DEC-196).
- **TV-INV-017:** A handover may progress part of an allocation. The remaining committed units stay committed until their own handover or release, the allocation lines keep their original quantities, shipped totals appear in the stock view, and an expiry never releases shipped units (DEC-199).
- **TV-INV-018:** Physically returned units that fail the resale check are recorded as a return-receipt ledger entry, stay on hand as non-saleable and keep on-hand plus shipped equal to the opening quantity plus receipts, corrections, resale credits and return receipts. Operations gain no ordinary receipt authority (DEC-202).

## Next decisions

Define detailed payment/compensation races; basket merge conflicts; exact fictional catalog contents, category distribution, attributes, images, prices, variant counts and starting quantities; general stock adjustments and paid-allocation consumption; detailed resale criteria and controlled correction validation (non-saleable hold confirmed under DEC-169); exchange decline and expired-approval recovery transitions. The twenty-four-product, six-category fictional catalog baseline is confirmed alongside operations/admin resale-restocking authority, exchange stock limits, late-extra-payment recovery, and shortage choices. Shipping and post-purchase states will connect these workflows to the order lifecycle.

## Added capabilities (DEC-196)

These requirements were added at the owner's request after a review found actor features that were never defined. The capability is Confirmed under DEC-196. The details marked Proposed are design choices for review, not decisions.

| ID | Requirement |
| --- | --- |
| FR-INV-017 | Warn administrators about active variants whose saleable stock is at or below a threshold. The default is five units (DEC-213) and the administrator may change it in the view. The warning holds nothing and changes no availability. |
| FR-INV-018 | Let administrators read the history of stock receipts, corrections and resale credits with reason and actor, read-only. |
