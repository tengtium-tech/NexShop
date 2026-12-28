# Operations and external dependencies

Version 0.1 | October 2026 | Status: shared documentation section and coverage index.

Track quota/sleep/restart behavior, test integrations, durable recovery and availability under the strict $0/no-card constraint.

## Current NexShop records

| Record | Shared coverage |
| --- | --- |
| [Demonstration quality requirements](quality-requirements.md) | Proposed latency, workload, availability, data-volume and recovery profiles; existing startup/visitor thresholds retained; no measured result |
| [Operational architecture and qualities](../06-architecture/operations-observability-and-quality.md) | Readiness/degradation, cost/capacity gates, diagnostics, owner-scoped restore and deliberate release requirements |
| [Hosting verification gates](../01-project/decisions-and-open-questions.md#hosting-and-external-provider-verification) | Capabilities and evidence still required |
| [Startup acceptance target](../13-delivery/documentation-and-github-plan.md#startup-acceptance-target) | Usable visit timing, concurrent visitors and truthful failure behavior |
| [Release policy](../13-delivery/documentation-and-github-plan.md#manual-releases-for-the-first-implementation) | Explicitly selected tested releases; ordinary commits do not publish |

## Work still needed

Deployment proof is deferred. Shared operational architecture now describes restore, sleep/restart recovery, failed-work and release responsibilities. Executable runbooks, resource/threshold settings and measured results stay on implementation branches and remain unfinished.

Use the [documentation structure](../01-project/documentation-structure.md) for the common writing standard, current-versus-planned status and separation of shared/implementation material. Each linked document is maintained in its section as the authoritative record for that topic.
