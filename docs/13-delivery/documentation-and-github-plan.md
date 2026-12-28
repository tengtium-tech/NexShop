# NexShop documentation and GitHub delivery plan

Version 0.1 | October 2026 | Status: Drafted; initial delivery baseline. Repository: `tengtium-tech/NexShop`, initially private. The linked Project tracks planning and delivery; application development and deployment remain pending.

## Baseline and ownership

Keep all NexShop documents and future source in this repository. The authoritative discovery records are the [project brief](../01-project/concept-and-project-discovery.md), [Q&A](../01-project/questions-and-answers.md), and [decision register](../01-project/decisions-and-open-questions.md).

Preserve the strict $0 constraint, microservices architecture, public recruiter demo, customer and staff applications, isolated visitor data, semantic search, inventory reservations, and complete post-purchase scope. Hosting is a candidate until actual free-account and deployment verification succeeds.

## Repository and Project responsibilities

Use one `NexShop` monorepo so documents, contracts, and code changes can be reviewed together. Independent deployment does not require separate repositories. Keep written specifications and diagrams alongside source, use GitHub Issues for actionable work, and use the private [NexShop Project](https://github.com/users/tengtium-tech/projects/2) for status and planning. Link Project items to repository specifications rather than duplicating them.

Keep shared product documentation on the default branch independent of technology. Track variant-specific work by an Implementation field or label, and document each implementation branch's stack, setup, contract compatibility, and verification. Stack substitutions must not silently change business rules. The first [implementation branch](https://github.com/tengtium-tech/NexShop/tree/nexshop-react-csharp) is available for planning; its [implementation profile](https://github.com/tengtium-tech/NexShop/blob/nexshop-react-csharp/docs/implementation/implementation-profile.md) owns concrete technology and provider choices. Branch creation does not mean application code is complete.

The `main` branch owns shared product requirements and accepted contract specifications. Implementation branches bring in applicable shared changes, record any compatibility gaps, and pass common acceptance scenarios before claiming conformance. Keep variant-specific setup and deployment notes on the variant branch; do not merge technology choices back into the shared baseline.

## Local working directories

Keep the primary checkout on `main` at the project root. Place each implementation's linked working directory under the ignored `implementations/` directory, using its branch name as the folder name. These are Git worktrees of the same repository, not copied projects or separate repositories.

Edit shared product documentation in the primary checkout. Edit implementation-specific documentation and future application code in the corresponding worktree. Each worktree has its own checked-out branch and working files, while sharing repository history and remotes. Bring accepted shared changes into implementation branches deliberately; files do not automatically synchronize between working directories.

The parent checkout ignores `implementations/` so nested worktrees are not committed to `main`. The implementation branch owns its own repository-root documentation and future source/test/deployment folders. Create those development folders when substantive implementation work begins. Do not place a new repository or implementation source directly inside shared documentation folders.

The shared documentation uses the named sections below. Source, tests, deployment and automation entries remain proposals for future implementation:

```text
README.md
docs/
  README.md
  project/
  business/
  workflows/
    journeys/
    diagrams/
  domains/
  architecture/
  platform-foundation/
  data-and-contracts/
  experience/
  security/
  testing/
  operations/
  delivery/
  traceability/
  reference/
src/
  storefront/
  operations-dashboard/
  gateway/
  catalog/
  basket/
  orders/
  payments/
tests/
deploy/
.github/
  ISSUE_TEMPLATE/
  workflows/
```

The documentation placement is established under DEC-147; the source layout is a proposal, not a finalized service design or a request for empty placeholders. An implementation branch additionally maintains `docs/implementation/` for its concrete profile and setup/evidence records. Shipping and search code placement will follow the accepted boundaries. Separate staff and customer experiences need not imply separate frontend deployments.

## Documentation sequence

DEC-142 / PQA-155 prioritizes shared business documentation on main before detailed architecture and contracts. The [business rules](../02-business/business-rules.md), [workflow catalog and diagrams](../04-workflows/workflow-catalog.md), and [acceptance scenarios](../10-testing/acceptance-scenarios.md) are now review drafts linked to existing domain specifications and delivery issues. They apply to every implementation branch and do not represent executed tests or implemented features.

DEC-143 / PQA-156 distinguishes JSON service exchange from EDI-aligned shared domain-model business meanings. Finish the business review first; exact fields, mappings, schemas and architecture follow later. This does not add an external EDI import/export or partner-connection workflow.

Current work under DEC-132 / PQA-145 is documentation and specification completion. Planning/executing the small deployment proof is deferred to later work. Continue product rules, workflows, state models, acceptance scenarios, and provider-independent architecture drafts; keep provider-dependent technical choices provisional and hosting feasibility unverified. The [specification completeness review](specification-completeness-review.md) records coverage and remaining work.

1. Record discovery, questions, confirmed decisions, open details, audience, and constraints.
2. Specify actors, permissions, product rules, complete workflows, state models, and acceptance scenarios.
3. Review role/capability and permission coverage, finish affected workflow and screen details, then design the UI/UX prototype from that baseline. Feed findings back into the specifications.
4. Complete and review required service boundaries, shared business/data meanings, API/event contracts, identity, reliability, security, verification and operations specifications. Provider-dependent assumptions remain provisional while hosting proof is deferred.
5. Convert reviewed scope into dependent issues, milestones and board views. DEC-150 blocks application coding until required specifications are completed and reviewed; a populated screen/permission catalog alone is insufficient.
6. After that documentation gate, implement slices and perform the deferred free deployment/integration proof when it is taken up. Record actual cold-start/recovery, integration and application results with their limits; update specifications and evidence without treating planned scenarios as executed.

Identity implementation and detailed inventory/payment recovery transitions remain open. Reservation admission and fixed checkout/exchange hold deadlines are already confirmed; do not reopen them as unanswered choices. Technical choices must not replace remaining unanswered business rules with hidden defaults.

## Workflow standard and initial catalog

For the shared business phase, record each workflow's ID, purpose/domain, actors, trigger, preconditions, normal steps, main alternatives/failures, applicable timers, authorization, observable outcomes, rules and acceptance coverage. The consolidated catalog supplies the connected reading path; domain specifications retain detailed FR/WF/TV references. Written rules remain authoritative.

The [individual workflow package](../04-workflows/journeys/README.md) now applies that standard to all thirteen business journeys. Its [lifecycle models](../04-workflows/business-lifecycles.md) and [verification matrix](../12-traceability/workflow-verification-matrix.md) retain proposed vocabulary, domain-ID crosswalk, planned cases and review gates. Source/rendered diagrams illustrate written policy. The [package review](workflow-package-review.md) distinguishes documentation completion from business review, detailed technical design and actual implementation evidence.

During later technical design, attach owned data, commands/queries, API/event contracts, concrete states, idempotency/concurrency mechanisms and technical sequence diagrams. These details remain pending without making the business catalog a claim of completed technical design. Preserve existing audit, ownership, money and duplicate-effect safeguards while designing them.

The initial workflow catalog must cover:

- Demo sign-in, visitor-session isolation, switching customer/staff view, and reset/expiry.
- Browse/filter products, natural-language search, keyword fallback, and search evaluation.
- Catalog and stock management, basket updates, and stock reservation/release.
- Checkout, test payment, duplicate/delayed webhook handling, and payment reconciliation.
- Staff order review, packing, provider test shipment/label creation, simulator operation, and tracking updates.
- Customer order history, cancellation, test refunds, return request/review/receipt, and exchange fulfillment.
- Outbox dispatch, duplicate delivery, failed-message handling, provider outage, and restart/sleep recovery.

This is a coverage catalog; exact state transitions and contracts are not yet approved.

## GitHub Project workflow

The [shared overview](https://github.com/users/tengtium-tech/projects/2) holds common discovery and the overall delivery picture. Each implementation branch has a dedicated Project; the first [implementation Project](https://github.com/users/tengtium-tech/projects/3) contains its nine existing implementation epics. Both Projects are linked to the repository and remain private.

Repository issues are the work records. An issue can appear in both the overview and its implementation Project without duplicating the issue itself. Its title, description, milestone, comments, and open/closed state are shared; Project field values and view settings are independent and must be maintained deliberately. New technology variants receive separate scoped implementation issues and a dedicated Project. Project membership does not automatically track branch commits.

Columns: Backlog, Ready, In progress, In review, Done. Track blocked work with a separate field and an explicit reason.

Fields: Status, Priority, Area, Milestone, Work type, Implementation, Blocked. Current views: Board by status and Backlog table. Issues link their dependencies explicitly. Milestone dates and further filtered views can be added when scheduling is established; no delivery dates are promised yet.

Implementation is `Shared baseline` for product and acceptance work. Use the corresponding branch value for variant-specific work, and link its specification references to that branch. Ready identifies the next specification tasks; application epics remain Backlog until their specifications and dependencies are satisfied. Blocked means an active impediment, not simply future work awaiting its planned prerequisites.

Each issue includes the problem, intended outcome, scope/exclusions, requirement/workflow/ADR references, dependencies, acceptance criteria, verification steps, evidence, documentation changes, and its implementation pull request when one exists.

Proposed traceability: decision -> business/functional rule -> workflow -> issue -> pull request -> verification case -> dated evidence. Stable identifiers should be assigned when substantive records are written. Example `FR-CHK-001 -> WF-CHK-001 -> issue -> pull request -> TV-CHK-001` is illustrative, not evidence of created artifacts.

## Milestones and initial backlog

| ID | Outcome | Initial tasks | Evidence |
| --- | --- | --- | --- |
| M0 | Product baseline | Record discovery; specify customer/staff permissions, isolation, commerce rules, search and shipping scope; resolve open product decisions | Reviewed product rules, workflow catalog, and acceptance scenarios |
| M1 | Free deployment proof | Deploy minimal separate services; verify service communication, owned durable storage, basket/cache storage, and messaging; check test-provider access and search runtime feasibility; measure startup and recovery; record quotas/no-charge behavior | Reproducible notes, dated provider checks, measurements and unresolved limitations |
| M2 | Executable foundation | Create service and frontend shells, local dependency startup, identity/session boundaries, configuration, health checks, automated checks, and issue/review templates | Fresh-checkout setup, build and isolation checks |
| M3 | Catalog, basket and staff stock | Seed tech accessories; implement browsing, filters, basket versioning/expiry, staff catalog/stock tools and visitor-owned data | Customer/staff journey and authorization tests |
| M4 | Reliable checkout | Confirm prices/totals; reserve stock; persist checkout idempotency; integrate test payments, signatures, event deduplication and reconciliation | Competing checkouts, payload mismatch, timeouts, duplicate/reordered webhooks and late-payment cases |
| M5 | Messaging and recovery | Transactional outboxes, idempotent consumers, bounded retries, failed-message handling, reconnect and catch-up after sleep | Broker interruption and process-restart recovery evidence |
| M6 | Shipping and fulfillment | Staff fulfillment; provider test rates/labels/tracking as supported by validated account; simulator and honest mode labels | Completed order-to-shipment journey and tracking/retry tests |
| M7 | Cancellations, returns and exchanges | Implement cancellation rules, test refunds, return review/receipt and exchange stock/fulfillment under the accepted specification | Repeated refund requests, invalid transitions, return/exchange concurrency and stock/payment consistency cases |
| M8 | Evaluated semantic search | Build no-paid-dependency semantic search, index generation, query runtime, filtering, keyword fallback and evaluation dataset; investigate optional free hosted inference later | Relevance comparison, measured latency, resource/quota behavior and fallback checks |
| M9 | Complete recruiter release | Public demo onboarding, customer/staff tour, session reset, startup feedback, README, architecture diagram, screenshots, video and source/board links | All in-scope journeys verified on deployment, linked evidence and documented limits |

DEC-176 adopts M0 through M9 as the build order, with the deployment proof at M1, staff access and administration (BW-003) from M2, catalog and staff stock tools in M3, promotions with checkout in M4, and customer notifications (BW-013) starting in M5. DEC-150 is unchanged, and the recruiter-ready release M9 keeps the full accepted scope. Dependencies should still be refined when contracts are written. Earlier demonstrable releases may be published with accurate scope labels. Full release acceptance retains returns, exchanges, staff tools, and semantic search. The initial Project contains delivery epics and actionable discovery tasks; split epics into implementation issues as the specifications become complete. These planning records do not represent completed application features.

## Definition of done

Applicable acceptance criteria and security/behavior checks pass; specifications and contracts match the code; CI passes; no secrets or real personal data are committed; evidence is linked. Public demo work is checked on the deployment. Record results with environment and date, including failures and limits. Do not invent availability, throughput, search relevance, completed integrations, or production-readiness claims.

## Recruiter entry point

The root README will present current implementation status, live demo, startup expectations, customer/staff instructions, architecture, engineering highlights backed by evidence, local setup, documentation, Project board, and walkthrough. Add live links only after their destinations exist. Clearly identify test payments, test shipping, and simulated results.

DEC-122 / PQA-125 selects the free host's supplied address for the first public demonstration, without buying a domain. Record and test the actual assigned hostname, public secure access, and usable entry point under VERIFY-001 before placing that link in the overview or recruiter instructions. An illustrative address, hosting choice, or hostname alone does not establish a live working demo; no actual hostname has been assigned by this documentation.

DEC-114 and DEC-115 / PQA-117 and PQA-118 confirm an optional guided journey through shopping, fulfillment, and post-purchase work alongside free exploration and permitted role switching. Each isolated visit provides one operations persona and two distinct administrators, while retaining customer and guest shopping. Include both operations-prepared and administrator-prepared refund examples with a different administrator approving; switching persona views does not waive identity checks or imply two independent real people. Guide navigation must preserve workspace scope, expiry, and business gates. Exact sample records, step sequence, progress/resume behavior, and staff-factor presentation remain design work in [access and identity](../03-domains/access-and-identity.md#guided-walkthrough-and-free-exploration); no public walkthrough or deployed demo is established by this decision.

DEC-116 and DEC-117 / PQA-119 and PQA-120 confirm two customer personas with separate purchase ownership and clearly labeled initial sample orders/cases for fulfillment, delivery, returns, exchanges, and refunds. New purchases remain available alongside prepared scenarios. The same-visit ownership boundary complements isolation between visitors; sample records must not masquerade as current-visitor actions or actual external transactions. Exact sample data, dates, counts, and initialization remain pending in [initial sample orders and cases](../03-domains/access-and-identity.md#initial-sample-orders-and-cases).

DEC-139 / PQA-152 selects a login-first demo entry with visible default or suggested sample credentials, replacing the preceding storefront-first preference. Retain Browse as guest, Guided demo and About this project links. Sample-account access is restricted to the visitor's isolated workspace; normal registration/sign-in and staff factors remain separate product journeys. The [consolidated product draft](../02-business/product-specification.md) proposes the screen/navigation outline. FR-ACC-047 and planned TV-ACC-051 track this entry requirement; no screen is implemented yet.

### Backend-unavailable entry point

DEC-128 / PQA-136 requires keeping the project overview and valid documentation/source links visible when the frontend remains reachable but the live demo backend is temporarily unavailable. Clearly label the live demo as unavailable and offer retry. Links must point to actual destinations with the intended audience's access; the current private repository and Projects are not yet publicly accessible recruiter resources.

Verify the fallback without a working backend under VERIFY-001 and VERIFY-002. A visible overview is not a usable demonstration visit and does not satisfy the sixty-second startup target. This does not promise availability if the frontend itself is unreachable, authorize replaying commerce actions, or change the complete public-demo scope. Exact status detection, copy, and retry reconciliation remain under OPEN-009. No fallback has been implemented or deployed.

### Startup acceptance target

Hosting eligibility requires no payment card under DEC-119 / PQA-122. Free-limit suspension is accepted; verify that it stops or blocks service without paid fallback, automatic billable overages, or card-required activation. This is a candidate-selection gate rather than a verified property of any proposed provider. Keep the complete public-demo scope and sixty-second startup target visible when recording quota-related unavailability and deployment findings.

DEC-121 / PQA-124 permits multiple hosting/data providers. Evaluate both individual no-card/free eligibility and the assembled deployment, including inter-provider connectivity, latency, transfer/operation quotas, and sleep/suspension recovery. This does not mandate one provider per microservice or approve the proposed combination; service deployment and data ownership boundaries remain in force.

DEC-125 / PQA-128 permits evaluating shared database hosting with separate service-owned databases/schemas, credentials, and enforced permissions. Verify that service credentials cannot read or write another service's private data, and that migrations/export/restore preserve the intended ownership boundary. Measure aggregate storage, connections, compute, and shared failure/recovery behavior under VERIFY-003. This selects neither the exact isolation arrangement nor a provider, and sharing resources does not authorize shared application credentials or cross-service private-data access.

DEC-126 through DEC-127 / PQA-129 through PQA-130 record that no owned email domain is available and a transactional-email candidate will be evaluated on the implementation branch. Keep the host-provided website address and no-domain-purchase plan. Under VERIFY-010, check actual no-card activation, sender eligibility/recipient-visible identity, delivery, quota queues and short-lived proof expiry before claiming normal email works. Published plan terms and private synthetic inbox operation are not external-delivery evidence.

DEC-118 / PQA-121 confirms up to sixty seconds from the visitor's action to start a demonstration visit until it is usable, with visible startup progress and retry when the target is exceeded. A rendered landing page or successful health response alone is not evidence that the authorized personas and prepared records are usable. Preserve truthful unavailable/test/simulated labels while dependencies initialize.

DEC-120 / PQA-123 explicitly allows backend services to sleep after inactivity. Evaluate sleeping-service candidates under the same sixty-second end-to-end target, including dependent-service wake-up and isolated visit initialization. This does not approve any provider or establish that its published wake-up estimate meets the full demonstration's target.

DEC-123 / PQA-126 selects three simultaneous independent visitors as the initial deployment verification target. Exercise isolated shopping and staff workflows while checking responsiveness and the existing startup target, recording outcomes for each visit. The count is visitors, not their personas or application services. Exact workload, response criteria, cold/warm concurrency conditions, and repeated-run protocol remain open. Three is a target to test, not measured capacity, a promise about larger loads, or an automatic admission cap.

DEC-124 / PQA-127 selects a busy message with retry for new-visit startup during detected temporary overload, without maintaining a waiting queue. Keep this distinct from exhausted provider quota, outages, uncertain initialization, and commerce-action recovery. Detailed overload detection/admission thresholds and retry reconciliation remain open; this decision neither resets existing visits nor changes the sixty-second target. FR-ACC-038 and planned TV-ACC-040 through TV-ACC-041 record these boundaries.

This is a deployment acceptance target, not verified performance, uptime, or a promise that a proposed free provider can meet it. Verify end-to-end timing under actual deployment conditions, including startup after service sleep and initialization of an isolated visit, while preserving the strict $0 budget. Record environment, date, start/readiness timestamps, conditions, failures and exceeded attempts; do not hide an earlier miss by timing only a retry or a warmed request. Exact functional readiness checks, repetition/aggregation criteria, network conditions, and dependency/retry recovery remain under OPEN-009. No measurements or successful deployment are recorded here.

FR-ACC-035 through FR-ACC-036 and planned TV-ACC-035 through TV-ACC-037 connect this target to [demonstration startup](../03-domains/access-and-identity.md#demonstration-startup-target). Attach actual evidence to the [free-deployment proof](https://github.com/tengtium-tech/NexShop/issues/7) and [recruiter release](https://github.com/tengtium-tech/NexShop/issues/15) before claiming acceptance. Retry must reconcile authorized initialization without replaying commerce actions; it is not an implicit Start fresh reset or evidence that previous work failed.

## Manual releases for the first implementation

DEC-129 / PQA-137 selects manual releases after required checks pass for the first implementation's future public demo. Explicitly select the tested revision to publish. Ordinary commits, including documentation-only edits, do not update the live demo. This policy is scoped to the first [implementation branch](https://github.com/tengtium-tech/NexShop/tree/nexshop-react-csharp); future variants need their own release policy.

DEC-130 / PQA-143 initially selects one hosted public-demo environment for this implementation, with development and required checks locally or in CI. Do not plan a separate hosted staging copy initially. One environment may contain several independently deployable microservices and their service-owned data; it does not mean one backend service or merged ownership. CI access/allowances and the chosen hosting footprint still require $0/no-card verification. This policy does not select the environment footprint for future variants.

During implementation, ensure hosting integrations and deployment workflows preserve this rule rather than publishing on every push. Verify that an ordinary commit leaves the live version unchanged, a failed required check prevents release, and an explicit release deploys the chosen revision. Record revision, applicable check results, deployed components, and outcome. Perform deployment-specific checks after release; local/CI results do not establish hosted cold-start performance, connectivity, isolation, or quota behaviour. Exact release tooling, component-version coordination, check selection, and rollback/data-migration procedures remain design work. No release workflow, hosted environment, or hosting configuration has been created or tested, and recording this policy does not deploy the application or relax the complete scope and acceptance targets.

## Publication prerequisites

GitHub owner: `tengtium-tech`; repository: `NexShop`; repository and both Project visibilities: private. Both Projects are linked to the repository. DEC-131 / PQA-144 selects publication of the reviewed source, documentation, shared overview Project, and first implementation Project alongside the first recruiter-ready working demo. Keep visibility unchanged while preparing that release.

Before publication, review the intended repository and board content against the project's publication requirements, verify release readiness and the working demo, and ensure linked source, documentation, and tasks are suitable for recruiter access. Record actual publication and verify public-reader access to the repository and both boards when it occurs. The timing decision does not change visibility, publish content, provision infrastructure, or establish completed application features; no publication or deployment has occurred by this record.
