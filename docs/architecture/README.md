# Shared architecture

Version 0.1 | October 2026 | Status: shared documentation section and coverage index.

Record technology-neutral system boundaries, responsibilities, service collaboration and data ownership after the business baseline.

## Current NexShop records

| Record | Shared coverage |
| --- | --- |
| [Checkout and payment collaboration](checkout-and-payment-collaboration.md) | Draft admission/settlement, decline/uncertainty/expiry and late-payment recovery sequences, with narrow compensation and planned verification |
| [Architecture principles and design approach](architecture-principles-and-design-approach.md) | Shared DDD, service ownership, internal architecture options and implementation-branch responsibilities |
| [Bounded contexts and service boundaries](bounded-contexts-and-service-boundaries.md) | Adopted model/service grouping, authoritative ownership, relationship diagram and all thirteen journey handoffs; detailed contracts pending |
| [System context](system-context.md) | People, NexShop's logical boundary, external test/email integrations, trust boundaries and evidence limits |
| [Shared engineering direction](../project/decisions-and-open-questions.md#proposed-technical-direction-not-finalized) | Independently deployable services, adopted boundaries and unfinished technical design |
| [Shared/implementation ownership](../delivery/documentation-and-github-plan.md#repository-and-project-responsibilities) | Main owns shared behavior/contracts; variants own concrete implementation |
| [Business-area catalog](../domains/domain-catalog.md) | Starting business concerns for later boundary analysis |

## Work still needed

The system-context draft is available for review. DDD, independently deployable microservices and explicit data ownership remain shared requirements; DEC-152 makes internal component architecture a branch decision and supersedes the Clean Architecture mandate in DEC-151. The [boundary baseline](bounded-contexts-and-service-boundaries.md) adopts twelve contexts, ten service boundaries and authoritative data/coordination ownership under DEC-153 through DEC-155. Aggregate/invariant detail, contracts and sequence/recovery designs remain unfinished. Each branch must record its component choices and appropriate verification. Shared database hosting never authorizes another service's private-data access.

Use the [documentation structure](../project/documentation-structure.md) for the common writing standard, current-versus-planned status and separation of shared/implementation material. Each linked document is maintained in its section as the authoritative record for that topic.
