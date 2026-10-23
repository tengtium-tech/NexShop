# NexShop documentation

Baseline v0.1 | October 2026

**Implementation branch:** React frontend and C# backend. Start with the [implementation profile](technical/implementation-profile.md) for branch-specific technology, provider candidates, and verification status. The shared product baseline remains on [main](https://github.com/tengtium-tech/NexShop/tree/main).

**Implementation delivery:** [nexshop-react-csharp Project](https://github.com/users/tengtium-tech/projects/3), with its own Board and Backlog views.

This is the shared record for NexShop's discovery, confirmed decisions, delivery proposals, and future specifications. Documentation separates product discovery from technical design and implementation evidence.

## Reading order

Start with the [shared documentation structure](documentation-structure.md), which organizes project, business, workflows, domains, architecture, foundation, data/contracts, experience, security, testing, operations, delivery, traceability and references into numbered sections. Each section links actual NexShop records and states missing work. The [business-area catalog](03-domains/domain-catalog.md) supplies the modular coverage map; these are documentation groupings, not finalized deployable service boundaries.

Start with the [consolidated product specification](product/product-specification.md), then read the [business rules](product/business-rules.md), [workflows and diagrams](product/workflow-catalog.md), and [acceptance scenarios](product/acceptance-scenarios.md). These shared drafts apply to every implementation branch. Detailed domain documents below retain their requirement/workflow/verification identifiers.

For the full business workflow detail, use the [individual specifications](product/workflows/README.md), [business lifecycles](product/business-lifecycles.md) and [workflow verification matrix](product/workflow-verification-matrix.md). The [package review](delivery/workflow-package-review.md) records actual documentation checks and explicit remaining gates.

1. [Concept and project discovery](discovery/concept-and-project-discovery.md)
2. [Questions and answers](discovery/questions-and-answers.md)
3. [Decisions and open questions](discovery/decisions-and-open-questions.md)
4. [Documentation and GitHub plan](delivery/documentation-and-github-plan.md)
5. [Access and identity specification](product/access-and-identity.md) — actor/account rules, two customer/one operations/two administrator demo personas, labeled sample orders/cases, and optional guide plus free exploration; details in progress
6. [Catalog and inventory specification](product/catalog-and-inventory.md) — twenty-four fictional products across six categories and confirmed variant/stock direction; exact sample data and reservation details in progress
7. [Checkout and payments specification](product/checkout-and-payments.md) — checkout admission, illustrative tax, one-code item discounts, and payments; detailed allocations/lifecycle in progress
8. [Shipping and fulfillment specification](product/shipping-and-fulfillment.md) — test quotes, one original-order parcel, dispatch at recorded handover, and confirmed non-delivery remedy choices; details in progress
9. [Cancellation and refunds specification](product/cancellation-and-refunds.md) — whole/partial cancellation and standard refund components; detailed allocations and fault cases pending
10. [Returns and exchanges specification](product/returns-and-exchanges.md) — standard returns and exchange reservation, item valuation, and dispatch gates; detailed recovery and handling in progress
11. [Search and discovery specification](product/search-and-discovery.md) — visible query filters, hard constraints, labeled keyword fallback, and no-match behavior; evaluation details in progress
12. [Customer notifications specification](product/customer-notifications.md) — selected key milestones, in-app progress, initially enabled commerce emails with mute controls, and private synthetic demo messages; event mapping and delivery details in progress

Return to the [project overview](../README.md).

## Current status

| Artifact | Status |
| --- | --- |
| Project brief and discovery baseline | Documented project requirements |
| Shared section structure | Numbered navigation sections and business-area coverage map established; current detailed source paths preserved |
| Consolidated product specification | First draft for review; confirmed behavior distinguished from proposed layout, guide and state labels |
| Shared business catalogs | BR-001 through BR-046 rules, BW-001 through BW-013 workflows with diagrams, and AS-001 through AS-030 planned acceptance scenarios; business review precedes detailed technical design |
| Structured workflow package | Thirteen individual business specifications, thirteen activity views, eleven lifecycle models/views, thirty-nine planned workflow cases and all 34 existing domain WF identifiers cross-referenced; business review pending |
| Whole-system coverage | Incomplete; per-area ownership/behavior, cross-service collaboration, foundation, contracts and operational/verification detail remain. See the coverage assessment |
| Product behavior and acceptance specifications | Access/identity, catalog/inventory, checkout/payment, shipping/fulfillment, cancellation/refund, return/exchange, search/discovery, and customer notifications specifications in progress; remaining workflows and detailed acceptance rules pending |
| Service boundaries and contracts | Candidate design; not finalized |
| Free hosting feasibility | Not verified by an actual deployment |
| GitHub repository | `tengtium-tech/NexShop`, initially private |
| GitHub Project | [NexShop](https://github.com/users/tengtium-tech/projects/2), private, with Board and Backlog views |
| Implementation Project | [First implementation board](https://github.com/users/tengtium-tech/projects/3), private, scoped to its implementation branch |
| Publication target | Reviewed source, documentation, and both boards alongside the first recruiter-ready working demo; current visibility remains unchanged |
| GitHub issues and milestones | Initial delivery work is tracked in the linked Project and repository |
| Application source code and tests | Not implemented by this task |

## Documentation workflow

The [specification completeness review](delivery/specification-completeness-review.md) distinguishes the confirmed scope from unfinished product rules, architecture, and evidence. DEC-132 / PQA-145 makes documentation the current work; deployment-proof planning/execution is deferred. Its verification requirements remain in force.

Record answers with stable PQA identifiers and confirmed decisions with DEC identifiers. Preserve the context and any qualification. Mark unanswered product rules as OPEN rather than choosing them silently. A proposal becomes a decision only when accepted; an implemented capability requires code and evidence.

Develop remaining specifications in coherent, reviewable batches. Distinguish material product choices from engineering mechanisms that can be designed under accepted behaviour. Label proposed defaults clearly, group related business questions, and avoid treating every retry/locking/storage detail as a separate prerequisite for the product baseline.

DEC-142 makes the shared business phase the current work: review the rules, workflows/diagrams and acceptance scenarios first. After that review, design service boundaries/data ownership, shared domain concepts/data dictionary and service contracts. Keep implementation-specific architecture/tools on their branch.

DEC-143 keeps JSON for service exchange; DEC-144 selects UBL 2.4 as the semantic reference for shared commerce properties/meanings. Exact field mappings/constraints remain later shared design under OPEN-016. The [EDI standards evaluation](technical/edi-standards-evaluation.md) records the comparison and selected scope. External document-exchange proposals remain outside active scope; no JSON-to-UBL document conformance is claimed.

Expand discovery into product actors, rules, permissions, workflows, and acceptance scenarios. Each written workflow should describe normal, alternative, failure, timer, authorization, idempotency, concurrency, and recovery behavior. Use diagrams when they clarify the written specification; a rule must not exist only in a diagram.

Validate free account access and deployment behavior before finalizing infrastructure assumptions. Then document architecture decisions, service-owned data, APIs, events, security, observability, testing, operations, and recovery. Link requirements and verification cases to GitHub issues and pull requests as they exist.

Keep current documents coherent when decisions change. Record the date, reason, and superseded decision in the register or version history. Preserve completed version baselines through Git history once the repository exists; do not label future work as delivered.

Create new documents only when they contain substantive NexShop content. Future product, technical, operations, evidence, and design-journal material belongs under this documentation tree. Source code will live beside `docs` under the permanent project root.

Keep the shared baseline technology-neutral. Each implementation branch documents its stack, setup, compatibility with shared contracts, and verification evidence. A new stack must preserve accepted business rules and the $0 constraint.

The first implementation is documented on the [implementation branch](https://github.com/tengtium-tech/NexShop/tree/nexshop-react-csharp). Its [implementation profile](https://github.com/tengtium-tech/NexShop/blob/nexshop-react-csharp/docs/technical/implementation-profile.md) owns technology, provider, and hosting details. Do not copy those choices into the shared product baseline.

Use the shared Project for common product decisions and overall visibility. Use the [implementation Project](https://github.com/users/tengtium-tech/projects/3) for branch-specific delivery. The same issue may appear in the overview and its implementation Project; do not create duplicate copies of that issue merely to populate another view.
