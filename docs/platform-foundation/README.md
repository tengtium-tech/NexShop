# Cross-cutting platform behavior

Version 0.1 | October 2026 | Status: shared documentation section and coverage index.

Make shared identity/session scope, authorization, audit, reliable asynchronous work, configuration and operational expectations explicit without assigning libraries.

## Current NexShop records

| Record | Shared coverage |
| --- | --- |
| [Shared reliability protocol](../architecture/messaging-reliability-and-recovery.md) | Durable intent/publication, consumer deduplication, owner-conditional effects, deadline/revision guards and controlled replay |
| [Checkout/payment collaboration draft](../architecture/checkout-and-payment-collaboration.md) | Recoverable coordination, owner-conditional effects, publication/reconciliation expectations and explicit unfinished mechanisms |
| [Shared architecture principles](../architecture/architecture-principles-and-design-approach.md) | Shared DDD, authoritative rules, service-owned data and branch-selected component architecture |
| [Access and identity](../domains/access-and-identity.md) | Normal account/staff protection and isolated demo scope |
| [Shared engineering requirements](../project/decisions-and-open-questions.md#proposed-technical-direction-not-finalized) | Service-owned state, reliable publication, idempotent consumers and observability |
| [Workflow audit/consistency sections](../workflows/journeys/README.md) | Business safeguards required before technical mechanisms |

## Work still needed

The shared architecture now specifies logical publication/consumption and recovery responsibilities. Concrete contract identities/versions/errors, numerical retry limits, operational controls, service identity/configuration and executable verification remain to be specified. A drafted protocol is not an implemented platform.

Use the [documentation structure](../project/documentation-structure.md) for the common writing standard, current-versus-planned status and separation of shared/implementation material. Each linked document is maintained in its section as the authoritative record for that topic.
