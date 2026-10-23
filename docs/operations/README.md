# Operations and external dependencies

Version 0.1 | October 2026 | Status: shared documentation section and coverage index.

Track quota/sleep/restart behavior, test integrations, durable recovery and availability under the strict $0/no-card constraint.

## Current NexShop records

| Record | Shared coverage |
| --- | --- |
| [Hosting verification gates](../project/decisions-and-open-questions.md#hosting-and-external-provider-verification) | Capabilities and evidence still required |
| [Startup acceptance target](../delivery/documentation-and-github-plan.md#startup-acceptance-target) | Usable visit timing, concurrent visitors and truthful failure behavior |
| [Release policy](../delivery/documentation-and-github-plan.md#manual-releases-for-the-first-implementation) | Explicitly selected tested releases; ordinary commits do not publish |

## Work still needed

Deployment proof is deferred. Shared runbook requirements, backup/restore, reconciliation after sleep and failed-work handling need design; provider/runtime setup stays on implementation branches.

Use the [documentation structure](../project/documentation-structure.md) for the common writing standard, current-versus-planned status and separation of shared/implementation material. Each linked document is maintained in its section as the authoritative record for that topic.

