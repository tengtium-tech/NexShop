# Shared data and contracts

Version 0.1 | October 2026 | Status: shared documentation section and coverage index.

Preserve common business meanings across variants. JSON is the selected service exchange format; UBL 2.4 is the semantic reference for applicable commerce definitions.

The [architecture approach](../06-architecture/architecture-principles-and-design-approach.md#domain-models-and-exchange-contracts) separates context-specific domain models, shared exchange meanings and persistence/provider representations. Adopting DDD does not expose internal aggregates as public JSON contracts or settle the outstanding UBL field mappings.

## Current NexShop records

| Record | Shared coverage |
| --- | --- |
| [Conceptual model / consistency](../06-architecture/domain-model-and-consistency-boundaries.md) and [interaction protocol](../06-architecture/messaging-reliability-and-recovery.md) | Owner record families, invariants and logical contract obligations; concrete dictionary/UBL mappings and API/event schemas remain next work |
| [Checkout/payment collaboration draft](../06-architecture/checkout-and-payment-collaboration.md) | Required owner evidence, operation correlation, deadline and conditional outcome contracts to specify; no schemas selected |
| [Provider-neutral integration ports](integration-ports.md) | Proposed payment, shipping and email adapter actions, callback field mappings, uncertainty and labelled modes; existing contracts unchanged |
| [Contract conventions](contract-conventions.md) | Proposed conventions: money, time, identifiers, operation identity, revision guards, outcome classes, errors, paging, versions and security schemes |
| [API catalog](api-catalog.md) | Generated list of the 191 public operations and 8 internal operations of all ten services, each defined in its OpenAPI document under [openapi](openapi/access.json) (one file per service) |
| [Permission catalog](permission-catalog.md) | One permission code for each operation, tied to the role-permission matrix |
| [Error catalog](error-catalog.md) | 102 shared and service error codes with HTTP status, outcome class and rule |
| [Event catalog](event-catalog.md) | 35 events with [schemas](schemas/events-ordering-and-promotions.json) for the eight services that publish events, the [common envelope](schemas/event-envelope.json) and [shared definitions](schemas/common.json) |
| [Privacy and data lifecycle](../09-security/privacy-and-data-lifecycle.md) | Record classification, owner scope and cleanup/recovery handling; clocks and account retirement follow DEC-181 and DEC-182 |
| [Contract review findings](../13-delivery/contract-review-findings.md) | Ten-service static comparison and narrowly scoped corrections; other changes require owner review |
| [Contract input resolutions](open-input-proposals.md) | How quote validity, basket clearing and the UBL review were settled (DEC-183 to DEC-186) |
| [Local UBL mapping review](ubl-mapping-review.md) | Local semantic questions and review scope; no annotation change or conformance claim |
| [Data dictionary](data-dictionary.md) | Generated field tables of all ten services with a provisional UBL 2.4 reference |
| [Seed data](seed/catalog.json) | Proposed machine-readable sample catalog, [personas](seed/personas.json), [promotions](seed/promotions.json) and [sample orders and cases](seed/sample-cases.json), described in [demonstration sample data](../02-business/demonstration-sample-data.md) |
| [Shared data requirement](../02-business/product-specification.md#edi-conformance-requirement) | Selected semantic reference, mapping requirement and conformance limits |
| [Standards evaluation](../14-reference/edi-standards-evaluation.md) | Research basis and selected scope |
| [Current business record notes](../04-workflows/workflow-catalog.md#shared-business-records-and-later-design) | Concepts that must retain consistent meaning |

The [ownership table](../06-architecture/bounded-contexts-and-service-boundaries.md#who-owns-which-fact) names the service that owns each fact.

## Work still needed

All ten services have Proposed contracts, and the UBL references are provisional until OPEN-016 is reviewed. [Provider-neutral ports](integration-ports.md) are now Proposed; exact adapter handoff and branch capabilities still need review and evidence. The [quality profile](../11-operations/quality-requirements.md) is Proposed, the [threat model](../09-security/threat-model.md) is Drafted and the [test strategy](../10-testing/test-strategy.md) defines Planned contract checks; none establishes runtime behavior. Internal database columns and concrete implementations are not selected here.

Use the [documentation structure](../01-project/documentation-structure.md) for the common writing standard, current-versus-planned status and separation of shared/implementation material. Each linked document is maintained in its section as the authoritative record for that topic.
