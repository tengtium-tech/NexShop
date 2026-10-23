# Cross-cutting platform behavior

Version 0.1 | October 2026 | Status: shared documentation section and coverage index.

I use this section to define shared identity/session scope, authorization, audit, reliable asynchronous work, configuration and operational expectations before selecting implementation libraries.

## Current NexShop records

| Record | Shared coverage |
| --- | --- |
| [Access and identity](../product/access-and-identity.md) | Normal account/staff protection and isolated demo scope |
| [Shared engineering requirements](../discovery/decisions-and-open-questions.md#proposed-technical-direction-not-finalized) | Service-owned state, reliable publication, idempotent consumers and observability |
| [Workflow audit/consistency sections](../product/workflows/README.md) | Business safeguards required before technical mechanisms |

## Work still needed

Concrete event publication/consumption, retry/dead-letter/reconciliation policies, service identity and correlation conventions still need design. Do not describe general requirements as a finished platform.

Use the [documentation structure](../documentation-structure.md) for the common writing standard, current-versus-planned status and separation of shared/implementation material. Existing linked files remain the canonical detailed records during this structural pass.

