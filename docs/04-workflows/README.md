# Business workflows

Version 0.1 | October 2026 | Status: shared documentation section and coverage index.

Connect customer, operations and administrator activity to observable business outcomes and shared rules.

For the role-by-role UI/UX basis, use the [interaction coverage and gap map](../05-experience/role-and-interaction-coverage.md), [action permissions](../09-security/role-permission-matrix.md) and [screen/navigation catalog](../05-experience/screen-and-navigation-catalog.md). The thirteen journeys below remain the business-flow sources; a broad administration journey does not establish every management task as complete.

## Workflow map

Each workflow links to its written steps and its rendered activity diagram. The [catalog](workflow-catalog.md) provides the connected overview, and each individual specification includes actors, preconditions, normal flow, alternatives, deadlines, permissions, outcomes and planned verification.

| ID | Workflow specification | Activity diagram |
| --- | --- | --- |
| BW-001 | [Enter and explore a demonstration](journeys/bw-001.md) | [View diagram](diagrams/bw-001.svg) |
| BW-002 | [Register, recover access and prove order ownership](journeys/bw-002.md) | [View diagram](diagrams/bw-002.svg) |
| BW-003 | [Access staff work and administer the store](journeys/bw-003.md) | [View diagram](diagrams/bw-003.svg) |
| BW-004 | [Discover a product and choose a variant](journeys/bw-004.md) | [View diagram](diagrams/bw-004.svg) |
| BW-005 | [Prepare a basket and continue after sign-in](journeys/bw-005.md) | [View diagram](diagrams/bw-005.svg) |
| BW-006 | [Confirm a purchase and resolve payment](journeys/bw-006.md) | [View diagram](diagrams/bw-006.svg) |
| BW-007 | [Fulfill and track an original order](journeys/bw-007.md) | [View diagram](diagrams/bw-007.svg) |
| BW-008 | [Cancel all or part of a purchase](journeys/bw-008.md) | [View diagram](diagrams/bw-008.svg) |
| BW-009 | [Return received items and inspect condition](journeys/bw-009.md) | [View diagram](diagrams/bw-009.svg) |
| BW-010 | [Exchange inspected goods for a same-product variant](journeys/bw-010.md) | [View diagram](diagrams/bw-010.svg) |
| BW-011 | [Investigate non-delivery and resolve confirmed loss](journeys/bw-011.md) | [View diagram](diagrams/bw-011.svg) |
| BW-012 | [Prepare, approve and complete a refund](journeys/bw-012.md) | [View diagram](diagrams/bw-012.svg) |
| BW-013 | [Communicate actual business progress](journeys/bw-013.md) | [View diagram](diagrams/bw-013.svg) |

## Example: checkout and payment

![BW-006 checkout and payment activity diagram](diagrams/bw-006.svg)

The [BW-006 specification](journeys/bw-006.md) defines the written policy behind this diagram. The diagram illustrates the business flow and does not establish implemented or deployed behavior.

## Current NexShop records

| Record | Shared coverage |
| --- | --- |
| [Journey overview](workflow-catalog.md) | Thirteen connected business journeys |
| [Individual specifications](journeys/README.md) | Structured business paths, alternatives, deadlines, authorization and planned cases |
| [Business lifecycles](business-lifecycles.md) | Proposed status vocabulary, transitions and guards |
| [Verification matrix](../12-traceability/workflow-verification-matrix.md) | Preserved domain workflow IDs and rule/case/diagram mapping |

## Work still needed

The journey package is drafted for review. Full per-area and cross-service orchestration coverage remains incomplete; technical sequence and recovery contracts are later work.

Use the [documentation structure](../01-project/documentation-structure.md) for the common writing standard, current-versus-planned status and separation of shared/implementation material. Each linked document is maintained in its section as the authoritative record for that topic.
