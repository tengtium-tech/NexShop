# Traceability and review

Version 0.1 | October 2026 | Status: shared documentation section and coverage index.

Connect decisions, rules, workflow outcomes, diagrams, verification and later service/data contracts using stable identifiers.

## Current NexShop records

| Record | Shared coverage |
| --- | --- |
| [Role and interaction coverage](../05-experience/role-and-interaction-coverage.md) | INT-001 through INT-057 map roles, responses, workflow sources and gaps |
| [Role-permission matrix](../09-security/role-permission-matrix.md) | PERM-001 through PERM-057 correspond to the same-numbered interactions |
| [Screen and navigation catalog](../05-experience/screen-and-navigation-catalog.md) | SCR-001 through SCR-045 trace proposed screen families back to accepted interactions |
| [Decision register](../01-project/decisions-and-open-questions.md) | Confirmed decisions and unresolved gates |
| [Workflow verification matrix](workflow-verification-matrix.md) | Current business traceability and domain-ID crosswalk |
| [Acceptance catalog](../10-testing/acceptance-scenarios.md) | Cross-implementation and release-level outcomes |
| [Operation coverage matrix](operation-coverage-matrix.md) | Each public operation tied to its journeys, TV cases, test level and milestone, with the operations that have journey coverage only |

## Work still needed

The interaction/permission/screen records extend the existing workflow traceability. Later area/service ownership, field mappings, API/event contracts, detailed screen requirements and executed evidence must extend it further. Existing identifiers are preserved; do not silently rename a workflow or report an unexecuted review/test as passed.

Use the [documentation structure](../01-project/documentation-structure.md) for the common writing standard, current-versus-planned status and separation of shared/implementation material. Each linked document is maintained in its section as the authoritative record for that topic.

