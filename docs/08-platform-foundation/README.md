# Cross-cutting platform behavior

Version 1.0 | December 2026 | Status: first version.

Make shared identity/session scope, authorization, audit, reliable asynchronous work, configuration and operational expectations explicit without assigning libraries.

## Current NexShop records

| Record | Shared coverage |
| --- | --- |
| [Shared reliability protocol](../06-architecture/messaging-reliability-and-recovery.md) | Durable intent/publication, consumer deduplication, owner-conditional effects, deadline/revision guards and controlled replay |
| [Checkout/payment collaboration draft](../06-architecture/checkout-and-payment-collaboration.md) | Recoverable coordination, owner-conditional effects, publication/reconciliation expectations and explicit unfinished mechanisms |
| [Shared architecture principles](../06-architecture/architecture-principles-and-design-approach.md) | Shared DDD, authoritative rules, service-owned data and branch-selected component architecture |
| [Access and identity](../03-domains/02-access-and-identity.md) | Normal account/staff protection and isolated demo scope |
| [Shared engineering requirements](../01-project/03-decisions-and-open-questions.md#how-the-project-works) | Service-owned state, reliable publication, idempotent consumers and observability |
| [Workflow audit/consistency sections](../04-workflows/journeys/README.md) | Business safeguards required before technical mechanisms |

## Work still needed

The shared architecture now specifies logical publication/consumption and recovery responsibilities. Concrete contract identities/versions/errors, numerical retry limits, operational controls, service identity/configuration and executable verification remain to be specified. A drafted protocol is not an implemented platform.

Use the [documentation structure](../01-project/06-documentation-structure.md) for the common writing standard, current-versus-planned status and separation of shared/implementation material. Each linked document is maintained in its section as the authoritative record for that topic.
