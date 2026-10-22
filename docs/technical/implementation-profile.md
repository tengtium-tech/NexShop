# NexShop — React / C# implementation profile

Branch: `nexshop-react-csharp` | Created October 2026 | Status: documentation and planning only.

## Selected implementation

| Area | Selection | Status |
| --- | --- | --- |
| Customer storefront | React | Selected; code and framework/build-tool versions pending |
| Staff operations dashboard | React | Selected; code and hosting arrangement pending |
| Backend services | C# | Selected; code pending |
| Backend framework/runtime | ASP.NET Core on .NET | Proposed implementation framework; runtime and package versions must be pinned during the foundation milestone |
| Frontend supporting tools | TypeScript and a static frontend build | Candidates; exact tooling and versions pending |

The selected frontend/backend pairing defines this branch. The product scope is the same as the [shared baseline on main](https://github.com/tengtium-tech/NexShop/tree/main). Branch existence does not mean runnable services, application tests, deployment, or public demo availability.

## Ownership and shared behavior

`main` owns shared product requirements, decision identifiers, business workflows, and accepted service contracts. This branch implements those requirements and keeps its technology, configuration, provider research, and measured results here. Bring applicable shared changes into this branch and record compatibility gaps. Do not merge branch-specific technology decisions into the shared baseline.

Candidate service boundaries are Catalog, Basket, Orders, and Payments, with a gateway and supporting background processing. Inventory, shipping, and search ownership still require detailed design. Services own their data; another service must not access it directly. Use explicit contracts for immediate calls and versioned messages for asynchronous business workflows.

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
- **EasyPost test mode** plus a clearly labeled simulator is the shipping direction. Account signup was reported complete in October 2026. Test-key access, wallet/ship-from prerequisites, no-charge eligibility, and API calls have not been verified. Demonstrate rates, test labels, and tracking only to the extent supported by the validated test account. Test labels are not usable postage. No account identifiers or credentials are stored in this document.
- **Natural-language search** starts without a paid inference dependency. Evaluate a compact query runtime and precomputed product indexing against keyword search. The model, license, execution location, resource use, and evaluation set remain open. Optional free hosted inference is a later candidate, subject to no-charge verification.
- **Identity-provider selection** remains open. Implement the [shared access specification](../product/access-and-identity.md): customer email/password, verification gates, email-code password recovery, staff password/authenticator sign-in, and isolated demonstration personas with a private synthetic inbox. Customer/staff views within a demonstration visit must reference the same isolated records. Concrete provider and factor-presentation choices remain pending.

## Zero-cost hosting candidates

| Check | Candidate | Required evidence |
| --- | --- | --- |
| VERIFY-001 | Cloudflare Pages for the static frontend | No-card eligibility, build limits, deployment, assigned host-provided hostname, public secure access, and a usable entry point without domain purchase |
| VERIFY-002 | Separate Render Free web services | Account service limits, shared running-hour allowance, memory, cold starts, authenticated service calls, worker wake/catch-up, and suspension behavior without payment method |
| VERIFY-003 | Neon Free PostgreSQL | Storage/compute/transfer quotas, separate service-owned databases/schemas and credentials, enforced cross-service access denial, aggregate connection/capacity limits, sleep/shared-host recovery, and export/restore preserving ownership |
| VERIFY-004 | Upstash Free Redis | Free account access, operation/bandwidth/storage quotas, compatibility, expiry, and quota-exhaustion behavior |
| VERIFY-005 | CloudAMQP Little Lemur RabbitMQ | Free account access, connections, capacity, inactivity deletion, queue behavior, and reconnect/replay |
| VERIFY-006 | EasyPost test environment | Signup reported complete; verify remaining account prerequisites, free test credentials, available carriers, labels, tracking callbacks, and simulator parity |
| VERIFY-007 | Compact semantic-search runtime | Model/license suitability, measured resource use and query latency, relevance, and honest fallback |
| VERIFY-008 | Optional free hosted inference | Free quota, account prerequisites, no paid overage, privacy, and fallback |
| VERIFY-009 | Stripe test access | Test credentials, signed webhook delivery after service wake-up, and test refunds |
| VERIFY-010 | Normal customer email delivery; provider not selected | Free access, sender activation, quotas, delivery/retries, verification/recovery usability, and separation from synthetic inboxes |

All hosting choices remain unverified candidates. A shipping-provider account has been created externally as reported above; no test API calls or no-charge prerequisites are verified by that report. No hosting deployment, database, broker, or paid resource has been provisioned by this documentation. The budget is strictly $0 and hosting must work without adding a payment card; suspension at free limits is accepted under DEC-119 / PQA-122. Do not enable automatic billable overages. Published free allowances do not prove a usable end-to-end demo or guarantee future free access. Record actual measurements and dated provider terms before accepting a deployment.

### No-card hosting eligibility

Verify no-card signup, activation, deployment, and continued use for every hosting dependency. Exclude candidates requiring a payment card for any required step, even on a free plan. Published no-payment-method quota behavior alone does not prove that this account can activate a usable deployment without a card.

Research checked in October 2026: [Render's free-service documentation](https://render.com/docs/free) describes idle sleep after fifteen minutes, about one minute to start again, and 750 monthly free instance-hours shared per workspace. It describes free-service suspension on bandwidth exhaustion without a payment method. These are documented constraints, not account/deployment verification; their implications for multiple services and the sixty-second target still need testing.

### Shared database hosting with service-owned isolation

DEC-125 / PQA-128 permits evaluating shared database hosting with separate service-owned databases or schemas, credentials, and enforced access permissions. Services cannot directly access another service's private data; the owner exposes supported contracts. Sharing resources does not authorize shared application credentials, merged ownership, or bypassing service boundaries. The [database-per-service pattern](https://microservices.io/patterns/data/database-per-service.html) describes logical isolation on shared hosting as an architectural option, not evidence of any candidate's free-plan capabilities.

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

There are no application startup commands yet because the application has not been scaffolded. The next work is product-rule completion, branch-specific technical design, runtime/version selection, and a minimal free-deployment proof. Add accurate installation, dependency startup, build, test, and demo instructions as those steps become executable.

Required evidence includes stock concurrency, repeated checkout, payload-conflict rejection, delayed/duplicate/reordered payment callbacks, outbox and broker restart recovery, test shipping callbacks, isolated demo visitors, returns/exchanges, and measured search relevance. Cross-implementation compatibility must be assessed against shared contracts and acceptance scenarios; changing language does not relax those requirements.

Track branch-specific work in the dedicated [nexshop-react-csharp Project](https://github.com/users/tengtium-tech/projects/3). It contains the existing implementation epics with their status, priority, area, milestone, work type, implementation, and blocked fields. The [shared overview Project](https://github.com/users/tengtium-tech/projects/2) retains shared discovery and aggregate visibility. Issues can appear in both Projects without being duplicated, but Project-specific field values are maintained independently. Shared discovery work remains under `Shared baseline`.
