# Shared architecture

Version 0.1 | October 2026 | Status: shared documentation section and coverage index.

Record technology-neutral system boundaries, responsibilities, service collaboration and data ownership after the business baseline.

## Current NexShop records

| Record | Shared coverage |
| --- | --- |
| [Shared engineering direction](../project/decisions-and-open-questions.md#proposed-technical-direction-not-finalized) | Independently deployable services and candidate boundaries |
| [Shared/implementation ownership](../delivery/documentation-and-github-plan.md#repository-and-project-responsibilities) | Main owns shared behavior/contracts; variants own concrete implementation |
| [Business-area catalog](../domains/domain-catalog.md) | Starting business concerns for later boundary analysis |

## Work still needed

Context/service maps, dependency rules, coordination ownership and cross-service sequence/recovery designs are not yet specified. Shared database hosting never authorizes another service's private-data access.

Use the [documentation structure](../project/documentation-structure.md) for the common writing standard, current-versus-planned status and separation of shared/implementation material. Each linked document is maintained in its section as the authoritative record for that topic.

