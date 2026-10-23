# NexShop — React / C# implementation profile

Branch: `nexshop-react-csharp` | Created October 2026 | Status: documentation and planning only.

## Selected implementation

React is the selected frontend and C# the selected backend for the first NexShop implementation. This profile records technology choices, the shared service baseline and verification evidence. Application development and deployment remain pending.

| Area | Selection | Status |
| --- | --- | --- |
| Customer storefront | React | Selected; code and framework/build-tool versions pending |
| Staff operations dashboard | React | Selected; code and hosting arrangement pending |
| Backend services | C# | Selected; code pending |
| Backend framework/runtime | ASP.NET Core on .NET | Proposed implementation framework; runtime and package versions must be pinned during the foundation milestone |
| Frontend supporting tools | TypeScript and a static frontend build | Candidates; exact tooling and versions pending |

The selected frontend/backend pairing defines this branch. The product scope is the same as the [shared baseline on main](https://github.com/tengtium-tech/NexShop/tree/main). Branch existence does not mean runnable services, application tests, deployment, or public demo availability.

## Ownership and shared behavior

The shared [DDD approach and architecture policy](../architecture/architecture-principles-and-design-approach.md) applies to this branch under DEC-152. DDD, independently deployable microservices, service-owned data, accepted business behavior and shared contracts remain required. Internal architecture is a component-level branch decision: Clean Architecture, vertical slices, minimal organization or modular internals may be selected or combined where compatible. Modules remain inside independently deployable services.

Component architecture choices remain pending; Clean Architecture is not automatically selected for this branch. Record each component's responsibility, chosen approach, rationale/tradeoffs, dependency organization, data/contract implications and planned verification before implementing it. Clean Architecture dependency restrictions apply only to components that adopt that approach. Concrete folders, projects, packages and wiring remain later design; this decision creates no application code or fixed project template.

The [complete first shared architecture package](../architecture/README.md) now covers all thirteen principal journeys, conceptual model/consistency boundaries, logical components/deployment, messaging/recovery, trust and operational qualities. Its [completion review](../architecture/architecture-review-and-completion.md) distinguishes adopted ownership from new engineering drafts and downstream policy/contract/evidence gates. This branch must map reviewed designs to concrete components, contracts, resources and executable runbooks without treating documentation checks as implementation or hosting proof.

`main` owns shared product requirements, decision identifiers, business workflows, and accepted service contracts. This branch is intended to implement those requirements; its documentation records technology choices, configuration plans, provider research and any measured results. Bring applicable shared changes into this branch and record compatibility gaps. Do not merge branch-specific technology decisions into the shared baseline.

The shared [bounded-context and service-boundary baseline](../architecture/bounded-contexts-and-service-boundaries.md) adopts twelve contexts grouped into ten independently deployable service responsibilities under DEC-153 through DEC-155. Catalog/discovery share SVC-003 and ordering/promotions share SVC-006 while preserving distinct context models. Authoritative ownership, coordinators and purchase-unit/financial guard responsibilities are adopted; their detailed algorithms, invariants and contracts remain unfinished. A later boundary split or merge requires an updated shared decision. This branch has not committed to ten hosted resources, a gateway/worker topology or a provider allocation. Verify the microservices design against the strict $0/no-card and startup/capacity requirements during the deferred hosting proof. Internal component architecture choices remain pending under DEC-152.

Services own their data; another service must not access it directly. Shared contracts must define immediate decisions, versioned asynchronous facts and recovery behavior before implementation. Neither this profile nor acceptance of the boundary baseline creates those contracts or verifies service isolation.

## Supporting technology candidates

| Capability | Candidate | Design or validation still required |
| --- | --- | --- |
| Durable service-owned state | PostgreSQL | Database/role ownership, migrations, concurrency, connection budgets, backups, and restore |
| Basket and disposable cache | Redis | Data isolation, expiry, versioning, connection compatibility, and loss/quota behavior |
| Message transport | RabbitMQ | Outbox publishers, idempotent consumers, retry/dead-letter handling, capacity, and recovery |
| Local dependency startup | Docker Compose | Reproducible configuration and safe examples without credentials |
| Observability | OpenTelemetry | Correlation, redaction, operational signals, export destination, and storage budget |
| Specification diagrams | Mermaid | Written requirements remain authoritative |

These preserve the existing implementation candidates without imposing them on future variants. No framework version, package selection, resource allocation, or performance claim is finalized by this profile.

## Payments, shipping, and search

- **Stripe test mode** is the payment integration direction. Verify account/test-key access, signed webhooks, safe retries, reconciliation, duplicate processing, and test refunds. Do not process live money or store raw card details.
- **EasyPost test mode** plus a clearly labeled simulator is the shipping direction. Account creation was completed in October 2026. Test-key access, wallet/ship-from prerequisites, no-charge eligibility, and API calls have not been verified. Demonstrate rates, test labels, and tracking only to the extent supported by the validated test account. Test labels are not usable postage. No account identifiers or credentials are stored in this document.
- **Natural-language search** starts without a paid inference dependency. Evaluate a compact query runtime and precomputed product indexing against keyword search. The model, license, execution location, resource use, and evaluation set remain open. Optional free hosted inference is a later candidate, subject to no-charge verification.
- **Identity-provider selection** remains open. Implement the [shared access specification](../domains/access-and-identity.md): customer email/password, verification gates, email-code password recovery, staff password/authenticator sign-in, and isolated demonstration personas with a private synthetic inbox. Customer/staff views within a demonstration visit must reference the same isolated records. Concrete provider and factor-presentation choices remain pending.

## Zero-cost hosting candidates

| Check | Candidate | Required evidence |
| --- | --- | --- |
| VERIFY-001 | Cloudflare Pages for the static frontend | Partial account evidence in PQA-138: authenticated access, a current Free Workers plan, and Pages setup entry. Verify no-card deployment, Pages-specific build limits, manual-release controls, assigned hostname, public secure access, and backend-independent fallback |
| VERIFY-002 | Separate Render Free web services | Partial account evidence in PQA-139: Hobby workspace, no card on file, shared free-hour allowance, and source setup entry. Verify actual Free-instance deployment, service/resource limits, manual releases, authenticated calls, cold starts, worker recovery, and suspension behaviour |
| VERIFY-003 | Neon Free PostgreSQL | Partial account evidence in PQA-140: current Free plan, displayed allowances, and creation form. Verify no-card provisioning, service-owned data/credentials and enforced isolation, connectivity, aggregate quotas, sleep/recovery, and export/restore |
| VERIFY-004 | Upstash Free Redis | Partial account evidence in PQA-141: authenticated access, no card added, and initial setup form. Verify actual Free-plan provisioning, quotas, compatibility, isolation/expiry, and quota recovery |
| VERIFY-005 | CloudAMQP Little Lemur RabbitMQ | Partial account evidence in PQA-142: authenticated access, no card found, and available Free RabbitMQ option. Verify free provisioning/region, limits, inactivity deletion, queue delivery, and reconnect/replay |
| VERIFY-006 | EasyPost test environment | Signup reported complete; verify remaining account prerequisites, free test credentials, available carriers, labels, tracking callbacks, and simulator parity |
| VERIFY-007 | Compact semantic-search runtime | Model/license suitability, measured resource use and query latency, relevance, and honest fallback |
| VERIFY-008 | Optional free hosted inference | Free quota, account prerequisites, no paid overage, privacy, and fallback |
| VERIFY-009 | Stripe test access | Test credentials, signed webhook delivery after service wake-up, and test refunds |
| VERIFY-010 | Brevo Free: selected normal-email candidate for evaluation, not verified | No-card account/transactional activation, no-owned-domain sender eligibility and displayed identity, quotas/queue expiry, delivery/retries, proof-flow usability, and separation from synthetic inboxes |

All hosting choices remain unverified candidates. A shipping-provider account exists as recorded above; that alone does not verify test API calls or no-charge prerequisites. No NexShop hosting deployment, database, broker or paid resource has been provisioned. The budget is strictly $0 and hosting must work without adding a payment card; suspension at free limits is accepted under DEC-119 / PQA-122. Do not enable automatic billable overages. Published free allowances do not prove a usable end-to-end demo or guarantee future free access. Record actual measurements and dated provider terms before accepting a deployment.

### No-card hosting eligibility

Verify no-card signup, activation, deployment, and continued use for every hosting dependency. Exclude candidates requiring a payment card for any required step, even on a free plan. Published no-payment-method quota behavior alone does not prove that this account can activate a usable deployment without a card.

Research checked in October 2026: [Render's free-service documentation](https://render.com/docs/free) describes idle sleep after fifteen minutes, about one minute to start again, and 750 monthly free instance-hours shared per workspace. It describes free-service suspension on bandwidth exhaustion without a payment method. These are documented constraints, not account/deployment verification; their implications for multiple services and the sixty-second target still need testing.

### Basket/cache account inspection: October 2026

PQA-141 confirms an existing Upstash account provided for read-only inspection. Private account identifiers, contact details, screenshots, and credentials remain outside the repository.

| Area | Observed status | Limit of the evidence |
| --- | --- | --- |
| Account and resources | The authenticated Redis listing showed no database before and after inspection. | No current database plan or NexShop cache was available to inspect or test. |
| Payment method | Personal Billing explicitly showed "No credit card added yet." | No billing change was made; completed no-card Free-plan provisioning remains unverified. |
| Setup form | Create Database opened name/region fields, an eviction option, and a later plan-selection step. It was cancelled without entering values or advancing. | The account's Free-plan selection and actual limits were not observed; no region, eviction policy, or plan is selected by this inspection. |
| Changes and verification | No database, token, integration, or billing change was created. | Connectivity, supported commands, basket expiry/versioning, isolation, eviction/loss, and quota/recovery behaviour remain unverified under VERIFY-004. |

Research checked in October 2026: [Upstash Redis pricing](https://upstash.com/pricing/redis) lists a $0 Free plan. Its FAQ says adding a credit card upgrades a database to pay-as-you-go. Keep the no-card requirement; published pricing and an empty account do not establish a provisioned Free database or compatible basket behaviour. Do not use paid-plan budget controls as a substitute for the required $0/no-card eligibility.

### Message-broker account inspection: October 2026

PQA-142 confirms an existing CloudAMQP account provided for read-only inspection. Private identifiers, contact details, screenshots, and credentials remain outside the repository.

| Area | Observed status | Limit of the evidence |
| --- | --- | --- |
| Account and resources | The authenticated Instances list showed no instances before and after inspection. | No broker was available for connection, delivery, acknowledgement, or recovery tests. |
| Payment prerequisites | The creation form reported "No credit card found" and missing billing information, explicitly describing these as prerequisites for paid plans. Paid options were disabled. | This is initial-form evidence, not a completed no-card provisioning result. No card or billing information was entered. |
| Broker options | The plan field offered Little Lemur (Free) under RabbitMQ shared plans. Its initial default was Loyal Lemming (Free) for LavinMQ. | No selection was changed. The default does not replace the RabbitMQ candidate or establish compatibility; later region/confirmation steps were not completed. |
| Changes and verification | The form was left without submission; no instance, credentials, integration, or billing change was created. | Actual free provisioning/region eligibility, connection limits, quotas, queue durability, reconnect/replay, and quota/inactivity recovery remain unverified under VERIFY-005. |

Research checked in October 2026: [CloudAMQP plans](https://www.cloudamqp.com/plans/) lists Little Lemur as a free shared RabbitMQ plan and states no card is required to start. It describes deletion of free instances after two months without publishing or consuming messages, following a warning. Verify account-specific eligibility, actual limits, retention/deletion and recovery behaviour before adoption. Published terms and an available plan option do not prove reliable event delivery or worker recovery.

### Durable database account inspection: October 2026

PQA-140 confirms an existing Neon account made available for read-only inspection. Private organization/account identifiers, contact details, and screenshots remain outside the repository.

| Area | Observed status | Limit of the evidence |
| --- | --- | --- |
| Account and plan | The authenticated console was accessible. Billing marked Free Plan as Current plan at $0 per month. | No plan was changed. Card attachment/history was not established by this panel, and completed no-card provisioning remains unverified. |
| Displayed allowances | Billing listed 1 GB storage, 100 compute hours, autoscaling to 2 CU, and 10 branches per project. | These are displayed plan allowances, not measured NexShop capacity, connection limits, or proof of service data isolation. |
| Project list | The console showed no projects before and after inspection. | No database was available for connection, permission, sleep/recovery, or export/restore tests. |
| Creation form | New project opened fields for project name, provider/region, database settings, and optional services. Database settings displayed version 18 by default, and the free-plan summary described idle scale-to-zero. | No field was filled or selection confirmed. Defaults do not select the project's database version, region, isolation layout, or optional services. |
| Changes and provisioning | The creation form was closed without submission. No project, database, credential, integration, or billing change was created. | Actual no-card provisioning, backend connectivity, permissions, migrations, quota behaviour, and restore remain unverified under VERIFY-003. |

The observed Free plan supports further evaluation of this candidate; it is not a provisioned or verified storage solution. Apply DEC-125's service-owned database/schema and separate-credential requirements during technical design, then test cross-service access denial and export/restore preserving ownership. Do not treat database branches as proven service isolation or the shared-host permission boundary. Keep the $0/no-card gate and existing startup target.

### Backend account inspection: October 2026

PQA-139 confirms an existing Render account provided for read-only inspection. Workspace/account identifiers, private contact details, and screenshots remain outside the repository.

| Area | Observed status | Limit of the evidence |
| --- | --- | --- |
| Account and workspace | An authenticated dashboard was accessible. Billing showed Current Plan: Hobby. | A workspace plan is separate from a service's compute plan; no Free web-service deployment was completed. |
| Payment method | Billing explicitly showed "No card on file." | No card was added and no billing setting changed. This does not establish that every later activation/deployment step can be completed without a card. |
| Shared allowance | Monthly Included Usage displayed 0 of 750 free instance-hours, 0 of 25 included services, 0 of 5 GB bandwidth, and 0 of 500 pipeline minutes at inspection. | These are workspace-level, point-in-time displays, not capacity measurements. The included-services count does not establish that 25 Free instances are deployable or that worker service types are free. |
| Source setup | New Web Service opened source options for Git Provider, Public Git Repository, and Existing Image. The Git Provider panel requested a provider connection. | No provider/repository was connected, no source selected, and no compute plan or region configured. Actual account-specific free deployment eligibility remains unverified. |
| Changes and deployment | No service, credential, integration, or billing change was created. | Manual-release behaviour, multi-service communication, resource fit, sleep/recovery, and the sixty-second usable-visit target have not been tested. |

The billing page also displayed a generic statement that usage beyond included limits is charged. The published [Free-service documentation](https://render.com/docs/free) describes suspension or disabled builds when applicable allowances are exhausted without a payment method. Preserve this distinction: the account shows no card now; actual no-charge exhaustion/recovery behaviour has not been exercised, and the generic banner is not authorization for paid usage. VERIFY-002 remains open under the strict no-card/$0 requirement. No private-service or background-worker Free entitlement is inferred from a visible creation-menu option.

### Frontend account inspection: October 2026

PQA-138 records the read-only inspection of an existing Cloudflare account. No private account identifier, email address, unrelated project name, repository connection details, or account screenshot is published here.

| Area | Observed status | Limit of the evidence |
| --- | --- | --- |
| Account access | The authenticated dashboard and Workers & Pages listing were accessible. An existing unrelated project was present and left untouched. | Account access does not prove NexShop deployment or isolate account-wide quota use. |
| Current plan | Workers plans marked Free / $0 / Current plan. | This is the Workers plan panel, not a measurement of Pages-specific build/storage limits or evidence that no payment method is attached; billing history was not inspected. |
| Pages setup entry | Create an app offered a link labeled as the legacy Pages workflow. The Pages Get started screen offered Git repository import and direct asset upload. | These are visible setup options, not proof of completed no-card creation, deployment, or a recommendation to select an integration route. The label alone does not establish discontinuation. |
| Changes and deployment | No project, repository connection, credential, billing change, upload, or deployment was created during inspection. | No NexShop hostname, manual-release configuration, successful build, backend-independent fallback, or public demo was verified. |

VERIFY-001 remains open. Verify the actual Pages-specific limits and no-card eligibility through the selected setup/deployment route, keep release controls consistent with DEC-129, and test assigned-hostname access and the overview fallback without a working backend. Account setup evidence does not establish backend feasibility, startup performance, or deployment readiness.

### Normal email: Brevo feasibility

DEC-126 through DEC-127 / PQA-129 through PQA-130 record that no owned email domain is available and Brevo is the candidate for normal customer email evaluation. The website remains on its future host-provided address. Brevo is a candidate for verification/recovery and commerce notifications, not an approved or integrated delivery service. An existing account and one verified sender mailbox are confirmed by authenticated dashboard inspection (PQA-131). One authorized editor test was sent, and normal-inbox receipt was confirmed with a Brevo-managed domain in the actual From address (PQA-133 through PQA-135); application sending, transactional setup completion, and sustained no-domain delivery suitability remain unverified.

#### Account inspection evidence: October 2026

| Area | Observed status | Limit of the evidence |
| --- | --- | --- |
| Account access | An authenticated account dashboard was accessible. | No private account identifier or mailbox address is published here. |
| Plan/allowance | The Campaign usage and plan panel displayed Free plan with 300 emails remaining. | This does not establish transactional activation, actual sending, or whether a payment method was previously attached; no billing change was made. |
| Sender | The Senders page contained one verified public-mailbox sender and a sender-requirements warning. | Mailbox verification is not authenticated ownership of its public domain, proof of compliant inbox delivery, or evidence of the actual rewritten From address. |
| Sending prerequisite | After phone verification was reported complete, the dashboard no longer displayed its earlier phone-verification warning (PQA-132). | This is partial setup evidence, not transactional activation or delivery proof; no phone number or verification code is stored here. |
| Transactional setup | The initial Configuration/Verification flow displayed "Waiting for log" and a disabled "It works!" button. After the editor test, Real time still opened configuration, and the transactional Logs page showed zero logs after a manual refresh for the displayed range covering the test. | The editor test does not establish transactional setup completion, API/SMTP sending readiness, or a transactional delivery event. No key was created or configured. |
| Controlled editor test | One message to the existing verified sender mailbox was authorized. Brevo's editor displayed "Test email sent," and arrival in the normal inbox was confirmed (PQA-133 through PQA-134). | Receipt was confirmed by the mailbox holder; the mailbox result was not independently inspected. This tests one editor-to-mailbox path; other recipients, repeatability, application integration, and quota/recovery behavior remain unverified. |
| Received sender domain | A Brevo-managed domain was reported in the received message's actual From address (PQA-135). | No exact domain, full address, or headers were supplied or independently inspected. The example domain in the question is not treated as the confirmed domain; reply behavior and sustained eligibility remain unverified. |

The authorized test used subject "NexShop email delivery test" and content "This is a NexShop transactional email delivery test. No action is required." It was sent once using the Simple editor's Preview & Test / Send test email control. The template was saved and observed as Inactive; no campaign was launched, transactional template activated, API key created, or application integration configured. The editor warned that the unauthenticated sender domain would be replaced with a provider-controlled domain. The subsequent receipt confirmation supports that behavior for this message without identifying its exact received address. Mailbox addresses, technical login identifiers, and account screenshots remain outside the repository.

Next, verify exact recipient-visible sender/reply behavior during a separately authorized application/API delivery proof when private credentials and integration setup are ready. Preserve the one-message authorization boundary; the successful editor test does not authorize additional sends or credential creation. Do not treat this partial evidence as a completed integration or permanent no-domain delivery solution.

Published-source research checked in October 2026:

| Topic | Published finding | What still needs actual verification |
| --- | --- | --- |
| Free/no-card terms | Brevo lists a $0 Free plan with 300 daily sends, no card requirement, and no time limit. [Pricing-plan documentation](https://help.brevo.com/hc/en-us/articles/208589409-About-Brevo-s-pricing-plans) | Actual signup, continued free access, account restrictions, and no paid features/credits enabled. |
| Sender setup | An unauthenticated sender address can be verified using a code sent to its mailbox. This is sender-address verification, not authentication of a domain the project does not own. [Sender setup](https://help.brevo.com/hc/en-us/articles/208836149-Create-a-new-sender-From-name-and-From-email) | Control of the chosen mailbox, account-specific acceptance, displayed sender/reply behavior, and recipient delivery. |
| No-owned-domain limitation | Brevo documents replacing free-address or unauthenticated senders with a provider-controlled address and explicitly describes this as temporary. [Sender requirements](https://help.brevo.com/hc/en-us/articles/14925263522578-Comply-with-Gmail-Yahoo-and-Microsoft-s-requirements-for-email-senders) | Eligibility without a purchased domain, actual rewritten sender, delivery/spam results, and whether this route remains permitted/suitable. Do not claim permanent no-domain support. |
| Transactional activation | Transactional sending requires activation separately from account signup; support-assisted activation may be required for a new account. [Activation troubleshooting](https://help.brevo.com/hc/en-us/articles/115000188150-Troubleshooting-Issues-with-Brevo-SMTP) | Account-specific activation and restrictions; signup or a created sender is not sending proof. |
| Quotas and branding | The daily allowance resets without rollover. The Free-plan FAQ describes a transactional retry queue of up to 1,000 additional messages and provider branding. [Free-plan limits](https://help.brevo.com/hc/en-us/articles/208580669-FAQs-What-are-the-limits-of-the-Free-plan) | Queue/delay behavior, quota accounting, actual message appearance, and handling of expired verification/recovery codes. No paid quota increase is permitted. |
| Integration route | The transactional HTTPS endpoint supports sending and returns message identifiers for tracking. [API reference](https://developers.brevo.com/reference/send-transac-email) | A server-side controlled proof, actual inbox outcomes, duplicate/unknown-result handling, delivery events, and compatibility with the selected host. API acceptance is not proof of inbox delivery. |

Continue verification with an owned test mailbox and the actual account settings; record outcomes without publishing mailbox addresses, credentials, codes, or message bodies containing secrets. Account access and one successful editor delivery are evidenced above; integration credentials and application sending remain unverified. Keep keys server-side and outside source control when configuration becomes necessary.

Normal codes remain subject to their purpose and expiry even if provider queues delay mail; a late message cannot silently extend proof validity. Demonstration personas continue using only their visit's private synthetic inbox and do not consume real-email sends. Exact expiry/retry/quota handling still needs shared design. VERIFY-010 remains open until no-card eligibility, no-domain sending suitability, and real delivery/recovery evidence are recorded. If the candidate cannot meet these conditions, record the finding without buying a domain or claiming synthetic inbox operation proves normal email works.

### Shared database hosting with service-owned isolation

DEC-125 / PQA-128 permits evaluating shared database hosting with separate service-owned databases or schemas, credentials, and enforced access permissions. Services cannot directly access another service's private data; the service that owns the data exposes supported contracts. Sharing resources does not authorize shared application credentials, merged ownership, or bypassing service boundaries. The [database-per-service pattern](https://microservices.io/patterns/data/database-per-service.html) describes logical isolation on shared hosting as an architectural option, not evidence of any candidate's free-plan capabilities.

Verify the selected arrangement under VERIFY-003: runtime permission denial across services, migration ownership, aggregate storage/compute/connections, shared-host failure/recovery, and export/restore preserving permissions. Exact database-versus-schema layout, grants, resource allocation, and provider suitability remain design/verification work under the $0/no-card requirements. No database resource, permission configuration, or isolation test is established by this decision.

### Public demonstration address

DEC-122 / PQA-125 selects the chosen host's supplied address for the first public demonstration, without a domain purchase. No concrete hostname is assigned or reserved here. Confirm the actual address, public secure access, and usable entry point during deployment under VERIFY-001, then publish the verified link in recruiter instructions. This choice does not select the frontend candidate or prove the backend/dependencies are deployed.

### Provider composition

DEC-121 / PQA-124 allows hosting and data dependencies to span multiple providers. The existing candidate list remains a proposal, not an approved deployment. Verify no-card/$0 eligibility for each dependency and test the assembled combination for connectivity, transfer/operation limits, end-to-end latency, sleep/suspension recovery, and the sixty-second startup target. Several microservices may use one provider while preserving independent deployment and data ownership; a different provider per service is not required.

### Startup acceptance target: not measured

The shared DEC-118 / PQA-121 target is a usable authorized demonstration visit within sixty seconds from the visitor's startup action, with visible progress and retry if that target is exceeded. No candidate above has been deployed or measured against this target. Validate end-to-end readiness, including service wake-up and isolated sample-state initialization, under the strict $0 constraints; a frontend page alone does not prove the visit is usable.

DEC-120 / PQA-123 permits backend idle sleep while keeping that sixty-second target. Sleeping-service candidates remain eligible for investigation, but their actual wake-up, dependent-service recovery, and visit initialization must be measured together before accepting the deployment. This is permission to consider idle sleep, not verified candidate performance.

Follow the [shared startup acceptance target](../delivery/documentation-and-github-plan.md#startup-acceptance-target) and record actual conditions, timings, failures, and original/retry attempts as evidence for VERIFY-002. Exact readiness probes and repeated-run acceptance criteria remain open under OPEN-009. This target does not verify any candidate's current free limits, cold-start behavior, or suitability.

### Concurrent visitor target: not measured

DEC-123 / PQA-126 sets the initial verification target at three simultaneous independent visitors using isolated shopping and staff workflows, while checking responsiveness and the existing sixty-second startup target. Count visitors rather than personas or services. Record each visit's actual results; no deployment capacity has been measured. Exact workload, response criteria, cold/warm conditions, and repeated-run protocol remain open under OPEN-009. This target does not impose a three-visit admission cap or establish support for larger loads.

DEC-124 / PQA-127 selects a busy message and retry for new demonstration startup during detected temporary overload, without a waiting queue. Detailed detection/admission thresholds and retry reconciliation remain open. Distinguish temporary overload from exhausted quotas, outages, uncertain initialization, and commerce-action recovery; neither this decision nor the three-visitor target authorizes resetting existing visits or changing the sixty-second startup target.

### Backend-unavailable overview: not implemented

DEC-128 / PQA-136 requires the reachable frontend to retain the project overview and valid documentation/source links, clearly mark the live demo unavailable, and offer retry when the backend is unavailable. Verify that the static frontend candidate can render this fallback without successful backend calls under VERIFY-001 and VERIFY-002. Links must be accessible to their intended audience; current private repository/Project access is not public recruiter access.

Follow FR-ACC-039 and planned TV-ACC-042 through TV-ACC-043 in the [shared access specification](../domains/access-and-identity.md#backend-unavailable-overview). A visible fallback does not count as a usable visit, satisfy the sixty-second target, authorize commerce replay/reset, or promise uptime if frontend hosting fails. Status detection, retry reconciliation, and actual hosting behaviour remain unverified. No fallback or deployment has been created.

### Manual releases: not configured

DEC-129 / PQA-137 selects manual releases for this branch's future public demo. Explicitly choose a tested revision after its required checks pass; ordinary commits must not update the live demo. The [shared release policy](../delivery/documentation-and-github-plan.md#manual-releases-for-the-first-implementation) records required verification. Release tooling, check selection, component-version coordination, credentials, and rollback/data-migration procedures remain pending. No workflow or host setting has been created or changed.

DEC-130 / PQA-143 initially selects one hosted public-demo environment for this branch, with development and required checks locally or in CI. Do not allocate a separate hosted staging copy initially. The planned single environment will contain independently deployable services and service-owned data; it is not a decision to combine backend services or ownership. Verify CI eligibility/allowances and the aggregate hosting footprint under the $0/no-card requirements. After manual release, run and record deployment-specific checks rather than treating local/CI results as proof of hosted readiness. No hosted environment or workflow is provisioned, and the full scope and existing startup/concurrency targets remain in force.

Research checked in October 2026: [Cloudflare Pages branch controls](https://developers.cloudflare.com/pages/configuration/branch-build-controls/) document separate controls to disable automatic production deployments and automatic preview builds. This is a candidate configuration route, not an implemented manual-release process. Verify that host integration and release workflows deploy only the chosen revision after required checks; source pushes must not bypass the policy. The exact upload/integration route remains undecided.

[Cloudflare's Pages product page](https://www.cloudflare.com/products/pages/) advertises free entry without a credit card. Account access and a Free Workers plan are now observed under PQA-138; actual Pages deployment eligibility, assigned hostname, site-specific limits, and backend-independent fallback still require verification under VERIFY-001. Published terms and partial account inspection do not establish a working deployment or validate the other hosting dependencies.

### Publication timing: not published

DEC-131 / PQA-144 plans publication of the reviewed repository source/documentation and both Project boards alongside the first recruiter-ready working demo. Keep current visibility unchanged during preparation. Apply the [shared publication prerequisites](../delivery/documentation-and-github-plan.md#publication-prerequisites), verify release readiness and the working demo, and record actual publication/public-reader access when completed. This record changes no visibility and does not establish a deployed or recruiter-ready application.

## Provider research references

Existing research pointers, carried forward in October 2026; recheck current terms during account and deployment validation:

- [Render free service behavior](https://render.com/docs/free)
- [Cloudflare Pages limits](https://developers.cloudflare.com/pages/platform/limits/)
- [Neon plans](https://neon.com/pricing)
- [Upstash Redis pricing](https://upstash.com/pricing/redis)
- [CloudAMQP plans](https://www.cloudamqp.com/plans/)
- [Stripe testing](https://docs.stripe.com/testing)
- [EasyPost API access prerequisites](https://docs.easypost.com/docs/authentication)
- [EasyPost test environment](https://support.easypost.com/hc/en-us/articles/360044353331-Test-Environment)
- [EasyPost tracking test states](https://docs.easypost.com/docs/trackers)
- [ShipEngine free-plan requirements](https://help.shipengine.com/hc/en-us/articles/19326486755867-Free-Plan)

ShipEngine is a research alternative rather than the selected shipping direction. Earlier research identified a no-card trial limitation; account access and plan terms must be checked rather than treated as a lasting free service promise.

## Setup and verification status

There are no application startup commands yet because the application has not been scaffolded. DEC-132 / PQA-145 makes documentation and specification completion the current work; planning/executing the small deployment proof is deferred to later work. The [specification completeness review](../delivery/specification-completeness-review.md) records the eight in-progress product domains and remaining product/design work. Continue provider-independent architecture drafts while keeping provider-dependent choices provisional. Runtime/version selection and eventual free-deployment proof remain required before claiming readiness. Add accurate installation, dependency startup, build, test, and demo instructions as those steps become executable.

Required evidence includes stock concurrency, repeated checkout, payload-conflict rejection, delayed/duplicate/reordered payment callbacks, outbox and broker restart recovery, test shipping callbacks, isolated demo visitors, returns/exchanges, and measured search relevance. Cross-implementation compatibility must be assessed against shared contracts and acceptance scenarios; changing language does not relax those requirements.

Track branch-specific work in the dedicated [nexshop-react-csharp Project](https://github.com/users/tengtium-tech/projects/3). It contains the existing implementation epics with their status, priority, area, milestone, work type, implementation, and blocked fields. The [shared overview Project](https://github.com/users/tengtium-tech/projects/2) retains shared discovery and aggregate visibility. Issues can appear in both Projects without being duplicated, but Project-specific field values are maintained independently. Shared discovery work remains under `Shared baseline`.
