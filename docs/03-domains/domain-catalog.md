# Business-area documentation catalog

Version 0.1 | October 2026 | Status: documentation grouping linked to the adopted service ownership/boundary baseline; detailed area specifications remain unfinished.

## Purpose and boundary

These ten commerce areas organize the shared documentation from the beginning. They group accepted NexShop capabilities and existing sources; they are not a selection of ten microservices, final aggregates, database schemas or deployment units. The adopted context/service baseline maps these concerns separately; future splits or combinations require an updated shared boundary decision.

A complete area specification must eventually say what it is responsible for, what it does not control, the business records/rules/lifecycles it defines, the workflows and actors it supports, facts it needs from others, facts it supplies, and its acceptance/recovery boundaries. Contract endpoints, database columns and concrete runtime choices come later. Existing per-area records below are drafts, not proof of implementation readiness.

The [bounded-context and service-boundary baseline](../06-architecture/bounded-contexts-and-service-boundaries.md) records how these concerns map to model boundaries, ten independently deployable service responsibilities and authoritative owners under DEC-153 through DEC-155. The twelve-context/ten-service baseline is not a one-area/one-service rule or verification of a hosted resource footprint.

The [conceptual model and consistency design](../06-architecture/domain-model-and-consistency-boundaries.md) refines the adopted owners into record families, quantity/financial guards and conditional mutation rules. The [architecture coverage review](../06-architecture/architecture-review-and-completion.md) links all principal journeys while preserving each remaining business/contract input.

## Current area coverage

| Documentation area | Current responsibilities | Business records to define | Boundary and handoff | Existing sources / journeys | Remaining work |
| --- | --- | --- | --- | --- | --- |
| Access and demonstration | Customer/guest proof, staff identities/permissions and isolated visit lifecycle | Account/customer identity, role grant, guest proof, visit and persona | Purchase ownership must be checked across all commerce areas; no authority to alter order money from sign-in alone. | [Current domain record](access-and-identity.md); BW-001, BW-002, BW-003 | Exact action matrix, recovery/retirement behavior and later identity/service contracts. OPEN-001, OPEN-002, OPEN-011, OPEN-012. |
| Catalog and discovery | Fictional product/variant facts, category/attribute definitions and product finding | Product, variant, category, catalog facts and interpreted filters | Inventory supplies availability facts; checkout independently validates accepted purchase terms. | [Current domain record](catalog-and-inventory.md); BW-003, BW-004 | Exact sample content, catalog editing lifecycle, query evaluation and later read-model contracts. OPEN-003, OPEN-008. |
| Inventory | Variant availability, checkout/exchange allocations and separate resale stock decisions | Stock balance, hold/allocation, received quantity and resale decision | Ordering/exchanges request admission; payment/refund status alone must not adjust saleable stock. | [Current domain record](catalog-and-inventory.md); BW-006, BW-009, BW-010 | Detailed stock adjustment/consumption/release ownership and competing/recovery transitions. OPEN-003, OPEN-004, OPEN-006. |
| Basket | Shopping intent, requested quantities and guest/account continuity | Basket, variant line, requested quantity and merge outcome | A basket is not an order or stock hold; checkout reviews current prices/availability. | [Current domain record](access-and-identity.md); BW-005 | Detailed operation/version contracts and source consistency; core merge policy is already accepted. OPEN-013. |
| Ordering and checkout | Reviewed purchase snapshot, all-or-nothing admission and cancellation quantities | Order, accepted line/terms, admission outcome and cancellation adjustment | Coordinate stock/promotion/payment evidence; financial completion and shipment status remain separately authoritative. | [Current domain record](checkout-and-payments.md); BW-006, BW-008 | Exact coordination ownership, money/quantity allocation, accepted-quote lifetime and later service contracts. OPEN-004, OPEN-005, OPEN-014. |
| Payments and refunds | Verified test settlement, ordinary refund proposals/approval and qualified compensation | Payment, financial reference, refund proposal/approval/outcome and compensation evidence | Orders/cases establish eligibility; a refund does not by itself dispatch, cancel units or restock goods. | [Current domain record](cancellation-and-refunds.md); BW-006, BW-010, BW-012 | Complete financial state/reconciliation contracts and exact component allocations. OPEN-004, OPEN-005, OPEN-006, OPEN-014. |
| Fulfillment and delivery | Test quotes, original-order parcel/packing/handover and delivery investigation | Delivery choice/source, parcel, shipment milestone, tracking evidence and delivery-problem finding | Use accepted order address/remaining quantities; losses and refunds require separate authority/remedy records. | [Current domain record](shipping-and-fulfillment.md); BW-007, BW-011 | Origin/parcel/quote constraints, tracking corrections and replacement/remedy handling contracts. OPEN-001, OPEN-007. |
| Returns and exchanges | Eligible-unit claims, request authorization, inspection and replacement resolution | Return case, claimed unit, handover/receipt/inspection, exchange quote and replacement outcome | Coordinate separate saleability, inventory, payment/refund and shipment facts without merging their approval gates. | [Current domain record](returns-and-exchanges.md); BW-009, BW-010 | Evidence/inspection exceptions, exact financial mappings and full replacement recovery contracts. OPEN-006, OPEN-014. |
| Promotions | Administrator-managed item-code rules and redemption capacity | Promotion code, eligibility rule, reserved/consumed use and accepted discount allocation | Checkout reserves limited use with stock; paid cancellation/refund never restores a consumed use. | [Current domain record](checkout-and-payments.md); BW-003, BW-006 | Dedicated code-management/usage lifecycle and contract details, with accepted eligibility policies preserved. OPEN-014. |
| Customer notifications | Authorized factual milestone updates, commerce preference and private sample inbox | Milestone update, recipient scope, preference and actual channel outcome | Consume business facts; sending cannot create payment, refund, dispatch or inspection completion. | [Current domain record](customer-notifications.md); BW-013 | DEC-167/168 select preference scope and pre-send/no-backlog behavior; event/template/recipient mappings, concurrent handoff contracts, retries and retention remain OPEN-015. |

Catalog/discovery additionally uses [search rules](search-and-discovery.md); ordering/cancellation additionally uses [cancellation rules](cancellation-and-refunds.md). The [workflow matrix](../12-traceability/workflow-verification-matrix.md) preserves all detailed WF identifiers.

## Standard for each future area specification

1. Purpose, confirmed scope and exclusions.
2. Actors, actions and ownership boundaries, distinguishing accepted policy from proposed design.
3. Common business vocabulary and primary records, with applicable UBL 2.4 semantic mappings when designed.
4. Business rules, state meanings, workflows, alternatives and relevant deadlines.
5. Incoming/outgoing business facts and collaboration; specify authoritative sources rather than shared private-data access.
6. Authorization, data exposure, audit and consistency/recovery expectations.
7. Screens/notifications and verification links where applicable.
8. Coverage status, unresolved material decisions and technical work deferred to the proper phase.

JSON exchange and UBL business semantics are distinct. Future services own their private data, even where hosting resources are shared. Cross-service collaboration uses explicit owner-controlled contracts rather than private-table access.
