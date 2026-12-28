# Business areas and domain models

Version 0.1 | October 2026 | Status: shared documentation section and coverage index.

Organize commerce knowledge into cohesive documentation areas with responsibilities, exclusions, business records and handoffs.

The shared [DDD approach and architecture policy](../06-architecture/architecture-principles-and-design-approach.md) guides the next model/boundary work; internal component architecture is chosen in each implementation branch. Documentation areas are not automatically bounded contexts or deployable services; exact model language, invariant boundaries and assignments require explicit design.

Use the [boundary and ownership baseline](../06-architecture/bounded-contexts-and-service-boundaries.md) for adopted context/service assignments and journey handoffs under DEC-153 through DEC-155. Detailed area models, invariants and existing policy gaps still require specification.

The [model/consistency view](../06-architecture/domain-model-and-consistency-boundaries.md) and [complete architecture draft](../06-architecture/architecture-review-and-completion.md) now connect area records to conceptual invariants and every principal service collaboration. They do not close missing area task/policy or dictionary/schema specifications.

## Current NexShop records

| Record | Shared coverage |
| --- | --- |
| [Business-area catalog](domain-catalog.md) | Ten initial documentation groupings mapped to current requirements and workflows |
| [Business rules](../02-business/business-rules.md) | Shared policy basis |
| [Lifecycle meanings](../04-workflows/business-lifecycles.md) | Existing business-state distinctions |

## Domain specifications

| Specification | Scope |
| --- | --- |
| [Access and identity](access-and-identity.md) | Customer/guest access, staff permissions and isolated demonstration visits |
| [Catalog and inventory](catalog-and-inventory.md) | Products, variants, stock availability and reservations |
| [Checkout and payments](checkout-and-payments.md) | Purchase admission, promotions, totals and test-payment resolution |
| [Shipping and fulfillment](shipping-and-fulfillment.md) | Test delivery, packing, handover, tracking and non-delivery |
| [Cancellation and refunds](cancellation-and-refunds.md) | Cancellation eligibility, financial adjustments and refund approval |
| [Returns and exchanges](returns-and-exchanges.md) | Claims, inspection, replacements and resale decisions |
| [Search and discovery](search-and-discovery.md) | Query interpretation, catalog-backed matching, filters and sorting |
| [Customer notifications](customer-notifications.md) | Milestone messages, preferences and private synthetic inboxes |

These specifications remain drafts with their recorded review/design gates. A document's presence does not establish implementation or deployment.

## Work still needed

These groupings are a documentation scaffold, not an approved count of deployable microservices. Each area still needs reviewed ownership boundaries, glossary/records and later contract/data mappings.

Use the [documentation structure](../01-project/documentation-structure.md) for the common writing standard, current-versus-planned status and separation of shared/implementation material. Each linked document is maintained in its section as the authoritative record for that topic.
