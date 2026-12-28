# Individual business workflow specifications

Version 0.1 | October 2026 | Status: shared business package drafted; review pending.

This package specifies thirteen connected business journeys for every implementation branch. It preserves all 34 existing domain WF identifiers through the [verification matrix](../../12-traceability/workflow-verification-matrix.md#existing-domain-workflow-crosswalk), rather than creating replacement domain IDs. The journey catalog remains the overview; the individual pages provide a consistent business specification.

## Specification standard

Each page contains purpose/scope, actors, preconditions, trigger, normal flow, decisions/alternatives, failures/recovery, timers, manual review, authorization/data exposure, consistency/audit needs, resulting outcomes, notifications, rule/verification references, an activity view and explicit remaining gates. Written policy is authoritative. Status names are proposed vocabulary where not already prescribed; they do not silently create new policies.

Detailed endpoints, service messages, technical sequence diagrams, database columns and infrastructure stay in the later phase. Do not fill those sections with invented values to make a workflow appear complete.

## Specifications

| Journey | Individual specification | Current status |
| --- | --- | --- |
| BW-001 | [enter and explore a demonstration](bw-001.md) | Business specification drafted; review pending |
| BW-002 | [register, recover access and prove order ownership](bw-002.md) | Business specification drafted; review pending |
| BW-003 | [access staff work and administer the store](bw-003.md) | Business specification drafted; review pending |
| BW-004 | [discover a product and choose a variant](bw-004.md) | Business specification drafted; review pending |
| BW-005 | [prepare a basket and continue after sign-in](bw-005.md) | Business specification drafted; review pending |
| BW-006 | [confirm a purchase and resolve payment](bw-006.md) | Business specification drafted; review pending |
| BW-007 | [fulfill and track an original order](bw-007.md) | Business specification drafted; review pending |
| BW-008 | [cancel all or part of a purchase](bw-008.md) | Business specification drafted; review pending |
| BW-009 | [return received items and inspect condition](bw-009.md) | Business specification drafted; review pending |
| BW-010 | [exchange inspected goods for a same-product variant](bw-010.md) | Business specification drafted; review pending |
| BW-011 | [investigate non-delivery and resolve confirmed loss](bw-011.md) | Business specification drafted; review pending |
| BW-012 | [prepare, approve and complete a refund](bw-012.md) | Business specification drafted; review pending |
| BW-013 | [communicate actual business progress](bw-013.md) | Business specification drafted; review pending |

## Supporting records

- [Business lifecycles](../business-lifecycles.md): eleven models and guarded transition tables; proposed status vocabulary is marked.
- [Workflow verification matrix](../../12-traceability/workflow-verification-matrix.md): rules, acceptance cases, per-workflow VC cases, diagrams, lifecycles and domain-ID crosswalk.
- [Workflow package review](../../13-delivery/workflow-package-review.md): actual documentation checks and remaining gates.
- [Business rules](../../02-business/business-rules.md) and [acceptance scenarios](../../10-testing/acceptance-scenarios.md): shared policy and release-level outcomes.

The [journey table](../../06-architecture/bounded-contexts-and-service-boundaries.md#who-leads-each-journey) shows which service leads each journey, BW-001 through BW-013, and which services take part.

For BW-006, the [checkout/payment collaboration draft](../../06-architecture/checkout-and-payment-collaboration.md) provides logical service sequences and recovery checkpoints. Companion service collaborations are now drafted for every principal journey; detailed contracts and design/execution review remain unfinished.

The [architecture all-journey coverage map](../../06-architecture/architecture-review-and-completion.md#all-principal-journeys-and-interaction-owners) links every BW specification to its canonical collaboration and owners. The [architecture package](../../06-architecture/README.md) adds reliability, trust, conceptual model and operational views without changing accepted business behavior.

## Completion meaning

The shared workflow documentation is complete as a structured draft when every journey has its specification, activity view, outcome/lifecycle references and verification mapping. That is distinct from business review, resolution of an affected policy gate, detailed technical design, implemented code and passed tests. No application test or deployment is reported by these documents.
