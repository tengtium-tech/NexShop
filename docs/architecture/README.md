# Shared architecture

Version 0.1 | October 2026 | Status: complete first shared architecture draft across all scoped views and thirteen journeys; ownership baseline adopted, new engineering designs awaiting review and execution evidence.

The package defines technology-neutral system boundaries, service-owned models, collaboration/recovery, trust and operational qualities. DDD, independently deployable microservices and explicit ownership are shared. Clean Architecture, vertical slices, minimal organization and modular internals remain branch/component choices under DEC-152.

## Start here

Read the [coverage and completion review](architecture-review-and-completion.md) for the all-journey map, design status, verification checklist and remaining dependencies. Architecture writing is complete as a first draft; whole-project specifications, review, prototype inputs, coding and hosting proof are distinct gates.

## Structure and model views

| Document | Purpose and status |
| --- | --- |
| [System context](system-context.md) | People, external systems and the logical NexShop boundary; outside view draft. |
| [Architecture principles](architecture-principles-and-design-approach.md) | Shared DDD/microservices and branch-owned internal architecture choices. |
| [Bounded contexts and service boundaries](bounded-contexts-and-service-boundaries.md) | Adopted twelve-context/ten-service grouping, authoritative ownership and coordination under DEC-153 through DEC-155. |
| [Components and deployment view](system-components-and-deployment-view.md) | Logical frontend/service/process/storage/integration boundaries; no approved provider/resource footprint. |
| [Domain model and consistency boundaries](domain-model-and-consistency-boundaries.md) | Conceptual record families, local invariants, purchase-unit/financial guards and conditional updates. |
| [Service specifications](services/README.md) | One specification for each of the ten services: boundary, owned records, operations, events, permissions, enforced rules, recovery and open items. Operations and events are Proposed. |

## Journey collaboration and recovery

| Document | Journey coverage |
| --- | --- |
| [Access and demonstration](access-and-demonstration-collaboration.md) | BW-001/002 and staff access in BW-003: proofs, linking/revocation, factors, startup and visit retirement. |
| [Catalog, basket and management](catalog-basket-and-management-collaboration.md) | BW-003/004/005: owner-scoped management, strict-filter search/fallback and recoverable basket merge. |
| [Checkout and payment](checkout-and-payment-collaboration.md) | BW-006: admission, zero/positive settlement, decline/uncertainty, expiry and narrow late compensation. |
| [Fulfillment and cancellation](fulfillment-and-cancellation-collaboration.md) | BW-007/008: packing/handover, durable cancellation guard, quantity updates, cleanup and financial handoff. |
| [Returns, exchanges and delivery remedies](returns-exchanges-and-delivery-collaboration.md) | BW-009/010/011: inspection, separate resale, replacement settlement/expiry, investigation and remedy lineage. |
| [Refunds and notifications](refund-and-notification-collaboration.md) | BW-012/013: distinct-identity proposal approval, financial capacity, verified execution and recipient-scoped milestones. |

## Cross-cutting views

| Document | Purpose |
| --- | --- |
| [Messaging, reliability and recovery](messaging-reliability-and-recovery.md) | Immediate decisions versus recorded facts, durable intent, duplicate/revision guards, conditional effects and controlled replay. |
| [Security and trust boundaries](security-and-trust-boundaries.md) | Browser/service/provider trust, action/resource/visit authority, proof secrets, private storage and operational controls. |
| [Operations, observability and quality](operations-observability-and-quality.md) | Readiness/degradation, cost/capacity targets, diagnostics, restore, deliberate releases and deferred branch proof. |
| [Coverage and completion review](architecture-review-and-completion.md) | All architectural views, all thirteen journeys, explicit policy/contract/evidence dependencies and review checklist. |

All new engineering views are design drafts, not implicit acceptance of business exceptions or selected technologies. Logical arrows are not network/provisioning evidence. Internal modules/workers/read views do not add business services automatically.

## After this architecture draft

Review these canonical designs, then complete the shared dictionary/UBL mappings, concrete API/event/error/version/security contracts and the existing business/screen gaps. Put internal component patterns, resources, runbooks and measured evidence on implementation branches. No new architecture overview is required merely to continue; update the affected view from review/prototype findings.

Source behavior remains in the [business-area catalog](../domains/domain-catalog.md), [journeys](../workflows/journeys/README.md), [permission matrix](../security/role-permission-matrix.md) and [decision register](../project/decisions-and-open-questions.md). Follow the [documentation standard](../project/documentation-structure.md). Strict $0/no-card hosting proof remains deferred and unverified.
