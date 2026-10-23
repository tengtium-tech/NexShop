# Security and access

Version 0.1 | October 2026 | Status: shared documentation section and coverage index.

Apply customer ownership, staff-role boundaries and visitor isolation to every business and later service operation.

## Current NexShop records

| Record | Shared coverage |
| --- | --- |
| [Architecture trust/security view](../architecture/security-and-trust-boundaries.md) | Threat/control map, service/provider/resource/visit boundaries, proof secrecy and restricted operational replay |
| [Role-permission matrix](role-permission-matrix.md) | Forty-one action records separating view/request/preparation/authorization/execution, with scoped and unresolved authority |
| [Identity and permissions](../domains/access-and-identity.md) | Guest proof, verified accounts, normal staff factors and distinct refund identities |
| [Authorization in workflow specs](../workflows/journeys/README.md) | Action-specific access and data exposure |
| [Review gates](../project/decisions-and-open-questions.md#open-product-decisions) | Remaining action permissions, proof/session and recovery details |

## Work still needed

The permission matrix summarizes confirmed authority and explicitly retains unresolved action/lifecycle gates. Review the drafted architecture threat/trust and secret-handling controls; complete remaining action rules, concrete service authorization and numerical abuse/security parameters before the applicable implementation. No enforced security or production-security certification is implied by the written matrix.

Use the [documentation structure](../project/documentation-structure.md) for the common writing standard, current-versus-planned status and separation of shared/implementation material. Each linked document is maintained in its section as the authoritative record for that topic.
