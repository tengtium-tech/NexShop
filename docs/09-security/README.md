# Security and access

Version 0.1 | October 2026 | Status: shared documentation section and coverage index.

Apply customer ownership, staff-role boundaries and visitor isolation to every business and later service operation.

## Current NexShop records

| Record | Shared coverage |
| --- | --- |
| [Privacy and data lifecycle](privacy-and-data-lifecycle.md) | Proposed classification/retirement procedure; existing retention periods linked, remaining purge clocks and protected history OPEN |
| [Demonstration threat model](threat-model.md) | Assets, trust boundaries and Planned abuse checks mapped to existing rules/permissions; additional request budgets Proposed |
| [Architecture trust/security view](../06-architecture/security-and-trust-boundaries.md) | Threat/control map, service/provider/resource/visit boundaries, proof secrecy and restricted operational replay |
| [Role-permission matrix](role-permission-matrix.md) | Fifty-seven action records separating view/request/preparation/authorization/execution, with scoped and unresolved authority |
| [Identity and permissions](../03-domains/access-and-identity.md) | Guest proof, verified accounts, normal staff factors and distinct refund identities |
| [Authorization in workflow specs](../04-workflows/journeys/README.md) | Action-specific access and data exposure |
| [Business questions](../01-project/decisions-and-open-questions.md#questions-the-business-had-to-answer) | Questions about roles, sign-in and recovery, and where the answers are |

## Work still needed

The permission matrix summarizes Confirmed authority and explicitly retains unresolved action/lifecycle gates. DEC-172 fixes normal-access limits; the threat model links to their canonical policy and proposes separate non-access abuse budgets. Review the model, concrete service authorization, callback adapters and remaining input/retention controls before applicable implementation. No enforced security or certification is implied.

Use the [documentation structure](../01-project/documentation-structure.md) for the common writing standard, current-versus-planned status and separation of shared/implementation material. Each linked document is maintained in its section as the authoritative record for that topic.
