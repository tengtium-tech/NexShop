# NexShop

The React frontend and C# backend implementation of NexShop, a microservices commerce platform for a tech-accessories retailer.

**Branch:** `nexshop-react-csharp` — NexShop — React / C#.

**Stage:** Shared business specifications and complete first architecture draft, October 2026. Design review and dependent specifications remain in progress. This implementation branch has no runnable application yet; source code, framework versions and deployment remain pending.

**Project organization:** Keep NexShop documentation and future source code together in this repository.

**Implementation Project:** [nexshop-react-csharp](https://github.com/users/tengtium-tech/projects/3) tracks this branch's deployment proof, features, and release.

**Shared overview:** [NexShop planning and delivery](https://github.com/users/tengtium-tech/projects/2) tracks shared discovery and overall delivery. Each implementation has its own Project.

## Product direction

**Project ownership:** NexShop is an individual portfolio project. The repository owner is responsible for its conception, documentation, project management and development.

NexShop is designed to demonstrate end-to-end product delivery, distributed systems, reliable commerce workflows and search relevance through a public portfolio demo. The store represents the US market and uses USD, synthetic customers and addresses, test payments, and test shipping.

The confirmed scope covers stock reservations, shopping, checkout, order management, fulfillment, tracking, cancellations, refunds, returns, and exchanges. Optional demonstration access uses pre-created identities with separate data for each visitor session. Confirmed business rules are documented; remaining policy details and technical contracts require further specification.

Normal shopping supports both guest and signed-in checkout, with registration and account recovery. Pre-created demonstration identities are optional access paths. Operations staff and store administrators have separate responsibilities; detailed permissions are being specified.

Products have selectable variants with separate identifiers, prices, and stock. The first release manages one stock location and blocks purchases of unavailable quantities while keeping out-of-stock products visible.

The operating budget is strictly **$0**, using free resources without automatic billable overages or adding a payment card for hosting. Suspension at free limits is accepted; actual provider eligibility and deployment feasibility remain unverified. The planned architecture uses independently deployable microservices with explicit data ownership.

## Implementation approach

The product specification is independent of any programming language or framework. Different implementation branches can use different technology stacks while following the same product rules, service contracts, security requirements, and acceptance scenarios.

The [default branch](https://github.com/tengtium-tech/NexShop/tree/main) holds the technology-neutral product baseline. This branch owns the React/C# implementation choices, provider candidates, setup, and implementation evidence. See the [implementation profile](docs/implementation/implementation-profile.md).

| Implementation | Branch | Project | Status |
| --- | --- | --- | --- |
| NexShop — React / C# | `nexshop-react-csharp` | [Implementation board](https://github.com/users/tengtium-tech/projects/3) | Initial implementation documentation; application code pending |

For the selected stack, integrations, hosting candidates, and setup status, refer to this branch's [implementation profile](docs/implementation/implementation-profile.md).

## Documentation

| Document | Purpose |
| --- | --- |
| [Business completion and decisions](docs/business/business-review-and-open-decisions.md) | Current business-policy completion, confirmed management/money choices and grouped remaining decisions |
| [Complete shared architecture draft](docs/architecture/README.md) | All scoped views and thirteen journeys, with a coverage/review checklist and explicit remaining contract/business/evidence gates |
| [Documentation index](docs/README.md) | Reading order, document status, and maintenance workflow |
| [Shared documentation structure](docs/project/documentation-structure.md) | Named sections and modular business-area coverage before detailed design |
| [System context](docs/architecture/system-context.md) | People, system boundary, external integrations and trust/evidence limits |
| [Architecture principles](docs/architecture/architecture-principles-and-design-approach.md) | Shared DDD, service ownership and branch-owned internal architecture choices |
| [Bounded contexts and service boundaries](docs/architecture/bounded-contexts-and-service-boundaries.md) | Adopted context/service map, authoritative ownership and all thirteen journey handoffs; detailed contracts pending |
| [Checkout and payment collaboration](docs/architecture/checkout-and-payment-collaboration.md) | Three sequence views for admission/settlement, decline/uncertainty/expiry and late recovery; design draft, not executed evidence |
| [Whole-system coverage assessment](docs/delivery/documentation-coverage-assessment.md) | Current coverage, remaining specifications and documentation priorities |
| [Consolidated product specification](docs/business/product-specification.md) | Confirmed scope and main journeys, login-first demo entry, proposed screens/state outline, and release acceptance catalog |
| [Business rules catalog](docs/business/business-rules.md) | Shared policies for access, shopping, money, fulfillment and post-purchase work |
| [Business workflows and diagrams](docs/workflows/workflow-catalog.md) | Connected customer, operations and administrator journeys |
| [Role and interaction coverage](docs/experience/role-and-interaction-coverage.md) | Every in-scope role's capabilities, responses, workflow sources and remaining gaps |
| [Role-permission matrix](docs/security/role-permission-matrix.md) | Action-level authority, ownership, approval separation and explicit unresolved permissions |
| [Screen and navigation catalog](docs/experience/screen-and-navigation-catalog.md) | Proposed screen families, dedicated normal staff entry, shared staff workspace and prototype review checklist |
| [Individual workflow specifications](docs/workflows/journeys/README.md) | Consistent business specifications for all thirteen journeys, with activity diagrams |
| [Business lifecycles](docs/workflows/business-lifecycles.md) | Business status meanings and guarded transitions, with proposed vocabulary marked |
| [Workflow verification matrix](docs/traceability/workflow-verification-matrix.md) | Domain workflow crosswalk, planned cases, rules and diagram references |
| [Shared acceptance scenarios](docs/testing/acceptance-scenarios.md) | Business outcomes linked to rules, workflows, release coverage and delivery issues |
| [Concept and project discovery](docs/project/concept-and-project-discovery.md) | Product purpose, audience, scope, constraints, and success criteria |
| [Questions and answers](docs/project/questions-and-answers.md) | Discovery answers and the context behind decisions |
| [Decisions and open questions](docs/project/decisions-and-open-questions.md) | Confirmed decisions, proposed architecture, and unresolved details |
| [Documentation and GitHub plan](docs/delivery/documentation-and-github-plan.md) | Repository structure, milestones, issue standard, and board workflow |
| [Specification completeness review](docs/delivery/specification-completeness-review.md) | Confirmed coverage, remaining product/design work, and documentation completion criteria |
| [Access and identity](docs/domains/access-and-identity.md) | Actors, customer accounts, checkout access, and permission decisions in progress |
| [Catalog and inventory](docs/domains/catalog-and-inventory.md) | Product variants, stock ownership, availability, and reservation decisions in progress |
| [Checkout and payments](docs/domains/checkout-and-payments.md) | Final confirmation, reviewed prices, stock admission, and payment recovery decisions in progress |

## Availability

The [repository](https://github.com/tengtium-tech/NexShop), [shared overview](https://github.com/users/tengtium-tech/projects/2), and [implementation board](https://github.com/users/tengtium-tech/projects/3) are private. The live demo and walkthrough are not yet available. Candidate hosting and integration providers remain subject to account and deployment validation.

Plan to publish the reviewed source, documentation, and both boards alongside the first recruiter-ready working demo. This publication target does not change current visibility or establish release readiness.

Current work: complete and review the shared business/workflow specifications alongside the adopted context/service ownership baseline. Acceptance of these boundaries does not establish complete business/workflow review or implementation readiness. Detailed domain-model fields and contracts remain unfinished. JSON service exchange and EDI-aligned business semantics are recorded directions for later shared design. Planning/executing the deployment proof is deferred; provider-dependent technical designs and free deployment feasibility remain unverified.
