# Shared architecture

Version 0.1 | October 2026 | Status: shared documentation section and coverage index.

I use this section to track the technology-neutral boundaries, responsibilities, collaboration and data ownership I need to define after the business baseline.

## Current NexShop records

| Record | Shared coverage |
| --- | --- |
| [Shared engineering direction](../discovery/decisions-and-open-questions.md#proposed-technical-direction-not-finalized) | Independently deployable services and candidate boundaries |
| [Shared/implementation ownership](../delivery/documentation-and-github-plan.md#repository-and-project-responsibilities) | Main owns shared behavior/contracts; variants own concrete implementation |
| [Business-area catalog](../03-domains/domain-catalog.md) | Starting business concerns for later boundary analysis |

## Work still needed

Context/service maps, dependency rules, coordination ownership and cross-service sequence/recovery designs are not yet specified. Shared database hosting never authorizes another service's private-data access.

Use the [documentation structure](../documentation-structure.md) for the common writing standard, current-versus-planned status and separation of shared/implementation material. Existing linked files remain the canonical detailed records during this structural pass.

