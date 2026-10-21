# NexShop decisions and open questions

Version 0.1 | 21 October 2026. Confirmed requirements, proposals, and verification tasks are explicitly separate.

## Confirmed decisions

| ID | Decision | Source |
| --- | --- | --- |
| DEC-001 | Strict $0 budget; no paid resources or automatic billable overages; prefer no payment method | PQA-001 |
| DEC-002 | Complete public recruiter demo linked from LinkedIn/resume | PQA-002 |
| DEC-003 | Language-neutral microservices from the start; technology selection belongs to each implementation branch | PQA-003, PQA-019 |
| DEC-004 | Demonstrate full-stack, backend, and search relevance engineering | PQA-005 |
| DEC-005 | Single physical-product retailer selling tech accessories | PQA-006, PQA-008 |
| DEC-006 | Shared demo credentials with data separated per visitor session | PQA-007, PQA-014 |
| DEC-007 | Natural-language product search is the initial search capability | PQA-009 |
| DEC-008 | Customer storefront and staff operations dashboard | PQA-012 |
| DEC-009 | US market, USD, synthetic addresses and test operations | PQA-013 |
| DEC-010 | Limited stock with reservations, concurrency protection, and release on failed/expired payment | PQA-015 |
| DEC-011 | Stripe test-mode payments | Product baseline |
| DEC-012 | EasyPost test adapter plus explicitly labeled simulator, subject to free access | PQA-010, PQA-011 |
| DEC-013 | Tracking, cancellation, refunds, returns, and exchanges all remain in product scope | PQA-016 |
| DEC-014 | No paid inference dependency first; optionally add verified free hosted inference later | PQA-017 |
| DEC-015 | Maintain discovery, Q&A, workflows, specifications, decisions, and a design journal; deliver documentation/source/tasks on GitHub | PQA-004 |
| DEC-016 | Maintain documentation and future source in the NexShop repository | PQA-018 |
| DEC-017 | Keep the shared product baseline and root overview technology-neutral; implementation branches specify their stack, setup, and verified capabilities | PQA-019 |

## Proposed technical direction, not finalized

Candidate business services: Catalog, Basket, Orders, and Payments, with a gateway and supporting workers. Shipping, inventory, search, and staff UI boundaries require technical design. Do not infer a fixed service count from the proposed repository layout.

Candidate supporting stack: PostgreSQL, Redis, RabbitMQ, Docker Compose, transactional outbox, idempotent consumers, and OpenTelemetry. Exact versions, libraries, credentials, and contracts remain unspecified.

GitHub organization: one monorepo, Markdown/Mermaid documents, Issues, and a Project board. Owner: `tengtium-tech`; repository: `NexShop`; initial visibility: private. Delivery is tracked in the private [NexShop Project](https://github.com/users/tengtium-tech/projects/2), with Board and Backlog views.

## Hosting and external-provider verification

| ID | Candidate | Required verification before commitment |
| --- | --- | --- |
| VERIFY-001 | Cloudflare Pages for a static frontend | Free account eligibility, build limits, static deployment, and usable public entry point |
| VERIFY-002 | Separate Render Free web services | Number of services allowed for the account, shared running-hour budget, memory, cold starts, HTTPS calls, suspension behavior without payment method, and worker wake/recovery |
| VERIFY-003 | Neon Free PostgreSQL | Current storage/compute/transfer limits, roles and service-owned databases, sleep behavior, connection budget, and export/restore |
| VERIFY-004 | Upstash Free Redis | Account access, command/bandwidth/storage quotas, compatibility, expiry, and quota-exhaustion behavior |
| VERIFY-005 | CloudAMQP Little Lemur RabbitMQ | Free account access, connections, message/storage limits, inactive-resource deletion, queue behavior, and reconnection |
| VERIFY-006 | EasyPost test environment | Account/wallet/verification prerequisites, test keys at $0, available test carriers, labels, tracking webhooks, and simulator parity |
| VERIFY-007 | semantic search runtime | Compact model licensing, resource use, query latency, deployment fit, relevance evaluation, and truthful keyword fallback |
| VERIFY-008 | Optional free hosted inference | Current free quota, account prerequisites, no paid overage, privacy, and fallback behavior |
| VERIFY-009 | Stripe test access | Account eligibility, usable test credentials, signed webhook delivery after cold start, and test refund behavior |

The providers above are candidates, not provisioned resources. Published quotas alone do not establish deployment feasibility or guarantee future free access. Record dated official sources and actual deployment results when verification occurs. Do not copy unverified limits into service acceptance promises.

Provider documentation reviewed on 21 October 2026:

- [Render free service behavior](https://render.com/docs/free)
- [EasyPost API-key prerequisites](https://support.easypost.com/hc/en-us/articles/360004588571-API-Keys)
- [EasyPost test environment](https://support.easypost.com/hc/en-us/articles/360044353331-Test-Environment)
- [EasyPost tracking test states](https://docs.easypost.com/docs/trackers)
- [ShipEngine free-plan requirements](https://help.shipengine.com/hc/en-us/articles/19326486755867-Free-Plan)

EasyPost is the selected test-integration direction, with verification still required. ShipEngine is not the selected baseline; its published no-card trial limitation was a reason to prefer EasyPost for investigation.

## Open product decisions

| ID | Question | Why it matters |
| --- | --- | --- |
| OPEN-001 | What are customer, demo-staff, and project-owner permissions? | Define which changes public demo users may make |
| OPEN-002 | How are isolated sessions created, linked across customer/staff views, expired, and reset? | Shared credentials must not expose or corrupt another visit's records |
| OPEN-003 | What products, variants, stock units, and initial quantities are seeded? | Shapes catalog, basket, stock, and search behavior |
| OPEN-004 | What are reservation expiry, price confirmation, payment timeout, and late-success rules? | Prevent inconsistent paid orders and stock allocations |
| OPEN-005 | When can orders be cancelled; what amounts and partial refunds are allowed? | Defines money and order-state invariants |
| OPEN-006 | What are return eligibility, inspection, refund timing, and exchange rules? | Full post-purchase scope needs explicit lifecycle behavior |
| OPEN-007 | What shipping origin, service selection, fees, parcel assumptions, and tracking transitions are used? | Defines EasyPost/test-simulator contracts and customer expectations |
| OPEN-008 | What queries and relevance criteria evaluate semantic search? | Makes search relevance engineering measurable |
| OPEN-009 | What startup delay and unavailable-provider behavior are acceptable for recruiters? | Determines deployment acceptance rather than merely successful provisioning |
| OPEN-010 | Which completed capabilities define each public release? | Keeps phased delivery honest while preserving the full requested scope |

## Open implementation and publication decisions

Select identity provider/mechanism, framework versions, service/data boundaries, search runtime, observability storage, and notification approach during technical design. Technology choices belong to implementation branches; their contracts and accepted business behavior must remain consistent with the shared baseline. Repository owner: `tengtium-tech`; repository: `NexShop`. Repository and Project visibility are private. Future visibility changes and implementation-branch selection remain open. Record actual resources and URLs only after creation.

## History

21 October 2026: Saved discovery v0.1. Reconciled the earlier delivery draft with stock reservations, the operations dashboard, natural-language search, EasyPost plus simulator, session isolation, and the complete post-purchase scope.

21 October 2026: Revised the shared baseline to be technology-neutral and support multiple implementation branches (DEC-017). Stack choices are now variant-specific.

Related: [Q&A](questions-and-answers.md), [discovery brief](concept-and-project-discovery.md), [delivery plan](../delivery/documentation-and-github-plan.md).
