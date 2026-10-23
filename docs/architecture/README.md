# Shared architecture

Version 0.1 | October 2026 | Status: shared documentation section and coverage index.

Record technology-neutral system boundaries, responsibilities, service collaboration and data ownership after the business baseline.

## Current NexShop records

| Record | Shared coverage |
| --- | --- |
| [Architecture principles and design approach](architecture-principles-and-design-approach.md) | Shared DDD, proportionate modeling, Clean Architecture dependency direction and implementation-branch obligations |
| [System context](system-context.md) | People, NexShop's logical boundary, external test/email integrations, trust boundaries and evidence limits |
| [Shared engineering direction](../project/decisions-and-open-questions.md#proposed-technical-direction-not-finalized) | Independently deployable services and candidate boundaries |
| [Shared/implementation ownership](../delivery/documentation-and-github-plan.md#repository-and-project-responsibilities) | Main owns shared behavior/contracts; variants own concrete implementation |
| [Business-area catalog](../domains/domain-catalog.md) | Starting business concerns for later boundary analysis |

## Work still needed

The system-context draft is available for review, and DDD/Clean Architecture principles are adopted under DEC-151. Detailed bounded contexts, service/data/aggregate ownership, coordination and sequence/recovery designs remain to be specified. Each implementation branch must later demonstrate the shared dependency rules with its concrete organization and verification. Shared database hosting never authorizes another service's private-data access.

Use the [documentation structure](../project/documentation-structure.md) for the common writing standard, current-versus-planned status and separation of shared/implementation material. Each linked document is maintained in its section as the authoritative record for that topic.

