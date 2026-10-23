# Shared data and contracts

Version 0.1 | October 2026 | Status: shared documentation section and coverage index.

Preserve common business meanings across variants. JSON is the selected service exchange format; UBL 2.4 is the semantic reference for applicable commerce definitions.

The [architecture approach](../architecture/architecture-principles-and-design-approach.md#domain-models-and-exchange-contracts) separates context-specific domain models, shared exchange meanings and persistence/provider representations. Adopting DDD does not expose internal aggregates as public JSON contracts or settle the outstanding UBL field mappings.

## Current NexShop records

| Record | Shared coverage |
| --- | --- |
| [Shared data requirement](../business/product-specification.md#edi-conformance-requirement) | Selected semantic reference, mapping requirement and conformance limits |
| [Standards evaluation](../reference/edi-standards-evaluation.md) | Research basis and selected scope |
| [Current business record notes](../workflows/workflow-catalog.md#shared-business-records-and-later-design) | Concepts that must retain consistent meaning |

The [proposed ownership map](../architecture/bounded-contexts-and-service-boundaries.md#authoritative-data-and-decision-ownership) identifies the source owner for later shared concepts and contracts. Review model/service assignments and invariants before finalizing fields, UBL mappings or message schemas.

## Work still needed

Glossary/data dictionary, required-field mappings, money/quantity representations, API/event catalogs, errors and compatibility rules remain to be written. Internal database columns and concrete implementations are not selected here.

Use the [documentation structure](../project/documentation-structure.md) for the common writing standard, current-versus-planned status and separation of shared/implementation material. Each linked document is maintained in its section as the authoritative record for that topic.
