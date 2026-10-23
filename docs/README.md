# NexShop documentation

Baseline v0.1 | October 2026

**Implementation branch:** React frontend and C# backend. Start with the [implementation profile](implementation/implementation-profile.md) for branch-specific technology, provider candidates, and verification status. The shared product baseline remains on [main](https://github.com/tengtium-tech/NexShop/tree/main).

**Implementation delivery:** [nexshop-react-csharp Project](https://github.com/users/tengtium-tech/projects/3), with its own Board and Backlog views.

This is the shared record for NexShop's discovery, confirmed decisions, delivery proposals, and future specifications. Documentation separates product discovery from technical design and implementation evidence.

## Reading order

The shared documentation uses named sections without numeric prefixes. Each document has one authoritative location. The [documentation structure](project/documentation-structure.md) defines placement and maintenance; the [business-area catalog](domains/domain-catalog.md) maps commerce responsibilities without selecting deployable service boundaries.

| Section | Contents |
| --- | --- |
| [Project](project/README.md) | Purpose, discovery, decisions and documentation conventions |
| [Business](business/README.md) | Consolidated product specification and shared business rules |
| [Workflows](workflows/README.md) | Connected journey catalog, individual specifications, lifecycles and diagrams |
| [Domains](domains/README.md) | Business-area catalog and detailed domain specifications |
| [Architecture](architecture/README.md) | Shared boundaries, service responsibilities and collaboration design |
| [Platform foundation](platform-foundation/README.md) | Shared identity, audit, reliable processing and configuration requirements |
| [Data and contracts](data-and-contracts/README.md) | Common business meanings, field mappings and future service contracts |
| [Experience](experience/README.md) | Customer, staff and recruiter navigation and screen requirements |
| [Security](security/README.md) | Ownership, permissions, isolation and trust requirements |
| [Testing](testing/README.md) | Planned acceptance scenarios and future verification evidence |
| [Operations](operations/README.md) | Availability, recovery, quota and hosting-verification requirements |
| [Delivery](delivery/README.md) | Milestones, GitHub planning and documentation coverage/review records |
| [Traceability](traceability/README.md) | Workflow, rule, acceptance, case and diagram crosswalks |
| [Reference](reference/README.md) | Standards evaluation and authoritative source references |

For product review, read the [consolidated product specification](business/product-specification.md), [business rules](business/business-rules.md), [workflows and diagrams](workflows/workflow-catalog.md), and [acceptance scenarios](testing/acceptance-scenarios.md). These shared drafts apply to every implementation branch. Detailed domain documents retain their requirement/workflow/verification identifiers.

For the full business workflow detail, use the [individual specifications](workflows/journeys/README.md), [business lifecycles](workflows/business-lifecycles.md) and [workflow verification matrix](traceability/workflow-verification-matrix.md). The [package review](delivery/workflow-package-review.md) records actual documentation checks and explicit remaining gates.

1. [Concept and project discovery](project/concept-and-project-discovery.md)
2. [Questions and answers](project/questions-and-answers.md)
3. [Decisions and open questions](project/decisions-and-open-questions.md)
4. [Documentation and GitHub plan](delivery/documentation-and-github-plan.md)
5. [Access and identity specification](domains/access-and-identity.md) — actor/account rules, two customer/one operations/two administrator demo personas, labeled sample orders/cases, and optional guide plus free exploration; details in progress
6. [Catalog and inventory specification](domains/catalog-and-inventory.md) — twenty-four fictional products across six categories and confirmed variant/stock direction; exact sample data and reservation details in progress
7. [Checkout and payments specification](domains/checkout-and-payments.md) — checkout admission, illustrative tax, one-code item discounts, and payments; detailed allocations/lifecycle in progress
8. [Shipping and fulfillment specification](domains/shipping-and-fulfillment.md) — test quotes, one original-order parcel, dispatch at recorded handover, and confirmed non-delivery remedy choices; details in progress
9. [Cancellation and refunds specification](domains/cancellation-and-refunds.md) — whole/partial cancellation and standard refund components; detailed allocations and fault cases pending
10. [Returns and exchanges specification](domains/returns-and-exchanges.md) — standard returns and exchange reservation, item valuation, and dispatch gates; detailed recovery and handling in progress
11. [Search and discovery specification](domains/search-and-discovery.md) — visible query filters, hard constraints, labeled keyword fallback, and no-match behavior; evaluation details in progress
12. [Customer notifications specification](domains/customer-notifications.md) — selected key milestones, in-app progress, initially enabled commerce emails with mute controls, and private synthetic demo messages; event mapping and delivery details in progress

Return to the [project overview](../README.md).

The [bounded-context and service-boundary baseline](architecture/bounded-contexts-and-service-boundaries.md) connects business models, adopted service/data ownership and journey coordinators under DEC-153 through DEC-155. Detailed contracts and the actual hosting footprint remain unverified.

The [checkout/payment collaboration draft](architecture/checkout-and-payment-collaboration.md) adds three logical sequence views and recovery checkpoints using the adopted owners. Detailed contracts and other cross-service journeys remain unfinished.

The [shared architecture package](architecture/README.md) is now a complete first draft for all scoped views and thirteen principal journeys. The [completion review](architecture/architecture-review-and-completion.md) separates adopted ownership from new engineering designs awaiting review and from downstream business/data/security/screen/evidence gates.

Business completion now includes a [glossary](business/business-glossary.md), [capability map](business/business-capability-map.md), confirmed [administration/stock policies](business/administration-and-stock-policies.md) and [money/cancellation policies](business/money-allocation-and-cancellation-policies.md). The [return evidence and eligibility policy](business/return-evidence-and-eligibility-policy.md) specifies structured details without uploads and no discretionary exceptions. The [business review](business/business-review-and-open-decisions.md) keeps unanswered material choices distinct from engineering details.

## Current status

| Artifact | Status |
| --- | --- |
| Project brief and discovery baseline | Documented project requirements |
| Shared section structure | Named sections contain the authoritative documents; legacy and numbered layouts are consolidated, with identifiers preserved |
| Consolidated product specification | First draft for review; confirmed behavior distinguished from proposed layout, guide and state labels |
| Shared business catalogs | BR-001 through BR-059 rules, BW-001 through BW-013 workflows with diagrams, and AS-001 through AS-030 planned acceptance scenarios; business review precedes detailed technical design |
| Structured workflow package | Thirteen individual business specifications, thirteen activity views, eleven lifecycle models/views, thirty-nine planned workflow cases and all 34 existing domain WF identifiers cross-referenced; business review pending |
| Role-to-screen coverage | Forty-one interactions/permission records and thirty-five proposed screen families; normal staff entry and shared workspace confirmed, with explicit workflow/permission/screen gaps before prototype design |
| Business completion pass | DEC-156 through DEC-168 and BR-047 through BR-059 recorded; glossary/capability and management/money, return-evidence/eligibility and commerce-email preference policies written, remaining material policy groups open |
| Whole-system coverage | Incomplete; per-area ownership/behavior, cross-service collaboration, foundation, contracts and operational/verification detail remain. See the coverage assessment |
| Product behavior and acceptance specifications | Access/identity, catalog/inventory, checkout/payment, shipping/fulfillment, cancellation/refund, return/exchange, search/discovery, and customer notifications specifications in progress; remaining workflows and detailed acceptance rules pending |
| Service boundaries and contracts | [Boundary/ownership baseline](architecture/bounded-contexts-and-service-boundaries.md) adopts twelve contexts, ten service boundaries and all thirteen journey handoffs under DEC-153 through DEC-155; aggregate detail, contracts and implementation evidence remain unfinished |
| System context | Shared draft identifies people, system boundary and external integrations; service ownership baseline is adopted separately, detailed contracts remain open |
| Checkout/payment collaboration | Shared design draft with three sequence views, owner checkpoints and planned verification links; contract review and execution remain pending |
| Shared architecture package | All scoped architecture views and BW-001 through BW-013 collaborations drafted; ownership baseline adopted, new engineering designs awaiting review, dependent contracts/specifications and execution evidence pending |
| Architecture principles | DDD and microservices remain shared; internal architecture is branch-owned under DEC-152. Detailed model/service boundaries, component choices and verification remain unfinished |
| Free hosting feasibility | Not verified by an actual deployment |
| GitHub repository | `tengtium-tech/NexShop`, initially private |
| GitHub Project | [NexShop](https://github.com/users/tengtium-tech/projects/2), private, with Board and Backlog views |
| Implementation Project | [First implementation board](https://github.com/users/tengtium-tech/projects/3), private, scoped to its implementation branch |
| Publication target | Reviewed source, documentation, and both boards alongside the first recruiter-ready working demo; current visibility remains unchanged |
| GitHub issues and milestones | Initial delivery work is tracked in the linked Project and repository |
| Application source code and tests | Not yet implemented |

## Documentation workflow

For UI/UX preparation, review the [role/interaction coverage](experience/role-and-interaction-coverage.md), [permission matrix](security/role-permission-matrix.md) and [screen/navigation catalog](experience/screen-and-navigation-catalog.md). Finish affected workflow/screen gaps before prototype design and update specifications from prototype findings. Required specifications must be completed and reviewed before application coding under DEC-150; a populated matrix is not whole-system readiness.

The [specification completeness review](delivery/specification-completeness-review.md) distinguishes the confirmed scope from unfinished product rules, architecture, and evidence. DEC-132 / PQA-145 makes documentation the current work; deployment-proof planning/execution is deferred. Its verification requirements remain in force.

Record answers with stable PQA identifiers and confirmed decisions with DEC identifiers. Preserve the context and any qualification. Mark unanswered product rules as OPEN rather than choosing them silently. A proposal becomes a decision only when accepted; an implemented capability requires code and evidence.

Develop remaining specifications in coherent, reviewable batches. Distinguish material product choices from engineering mechanisms that can be designed under accepted behaviour. Label proposed defaults clearly, group related business questions, and avoid treating every retry/locking/storage detail as a separate prerequisite for the product baseline.

DEC-142 makes the shared business phase the current work: review the rules, workflows/diagrams and acceptance scenarios first. After that review, design service boundaries/data ownership, shared domain concepts/data dictionary and service contracts. Keep implementation-specific architecture/tools on their branch.

DEC-143 keeps JSON for service exchange; DEC-144 selects UBL 2.4 as the semantic reference for shared commerce properties/meanings. Exact field mappings/constraints remain later shared design under OPEN-016. The [EDI standards evaluation](reference/edi-standards-evaluation.md) records the comparison and selected scope. External document-exchange proposals remain outside active scope; no JSON-to-UBL document conformance is claimed.

Expand discovery into product actors, rules, permissions, workflows, and acceptance scenarios. Each written workflow should describe normal, alternative, failure, timer, authorization, idempotency, concurrency, and recovery behavior. Use diagrams when they clarify the written specification; a rule must not exist only in a diagram.

Validate free account access and deployment behavior before finalizing infrastructure assumptions. Then document architecture decisions, service-owned data, APIs, events, security, observability, testing, operations, and recovery. Link requirements and verification cases to GitHub issues and pull requests as they exist.

Keep current documents coherent when decisions change. Record the date, reason, and superseded decision in the register or version history. Preserve completed version baselines through Git history once the repository exists; do not label future work as delivered.

Create new documents only when they contain substantive NexShop content. Future product, technical, operations, evidence, and design-journal material belongs under this documentation tree. Source code will live beside `docs` under the permanent project root.

Keep the shared baseline technology-neutral. Each implementation branch documents its stack, setup, compatibility with shared contracts, and verification evidence. A new stack must preserve accepted business rules and the $0 constraint.

The first implementation is documented on the [implementation branch](https://github.com/tengtium-tech/NexShop/tree/nexshop-react-csharp). Its [implementation profile](https://github.com/tengtium-tech/NexShop/blob/nexshop-react-csharp/docs/implementation/implementation-profile.md) owns technology, provider, and hosting details. Do not copy those choices into the shared product baseline.

Use the shared Project for common product decisions and overall visibility. Use the [implementation Project](https://github.com/users/tengtium-tech/projects/3) for branch-specific delivery. The same issue may appear in the overview and its implementation Project; do not create duplicate copies of that issue merely to populate another view.
