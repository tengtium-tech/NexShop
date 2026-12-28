# NexShop: concept and project discovery

Version 0.1 | October 2026 | Status: confirmed discovery baseline, detailed product rules pending.

## Purpose and audience

NexShop is a portfolio project designed to demonstrate full-stack development, backend engineering, microservices, and search relevance engineering through an end-to-end online store. Recruiters and hiring engineers should be able to open a public link from LinkedIn or a resume, try the product, and inspect its source, architecture, delivery board, and engineering evidence.

The product is one retailer selling physical tech accessories such as keyboards, headphones, webcams, and hubs. It represents a US store with USD pricing. Multiple independent sellers and marketplace payment allocation are outside this baseline.

## Business workflows

Open the [workflow map](../04-workflows/README.md#workflow-map) for direct links to all thirteen journey specifications and their diagrams. The [workflow catalog](../04-workflows/workflow-catalog.md) presents the connected steps and diagrams on one page; the [individual specifications](../04-workflows/journeys/README.md) include actors, normal steps, alternatives, deadlines, permissions and planned verification.

For example, [checkout and payment](../04-workflows/journeys/bw-006.md) documents purchase confirmation and payment resolution, with its [activity diagram](../04-workflows/diagrams/bw-006.svg). These are business specifications drafted for review; service-level orchestration remains later design.

## Confirmed product scope

| Capability | Discovery baseline |
| --- | --- |
| Customer storefront | Shopping experience for product discovery, basket, checkout, orders, and shipment tracking |
| Staff operations | Separate staff-facing dashboard for catalog, stock, orders, fulfillment, and tracking |
| Customer access | Public browsing and basket preparation, guest checkout, signed-in checkout, registration, sign-in, and account recovery |
| Recruiter access | Optional pre-created customer and staff demonstration identities, with data separated by visitor session |
| Staff roles | Operations staff for fulfillment/post-purchase work; store administrators additionally manage catalog, prices, stock, and staff access; detailed permissions pending |
| Product configurations | Selectable variants on one product page; each variant has its own identifier, price, and stock |
| Inventory | One stock location, limited variant stock, checkout reservations, overselling prevention, and release after failed or expired payment; out-of-stock items remain visible but cannot be ordered; no backorders |
| Payments | Test-mode payments, refunds, and reliable payment-lifecycle processing |
| Shipping | A test-mode provider adapter plus an explicitly labeled simulator; provider access must remain free |
| Post-purchase | Tracking, cancellation, refunds, returns, and exchanges are all in the requested project scope |
| Search | Natural-language product search; no paid inference dependency first, optional free hosted inference later |

The complete post-purchase scope is required. Delivery may be phased, but returns and exchanges must not be silently removed from the documented product. Baseline eligibility, refund components, exchange rules, and proposed milestones are documented in the product specifications and delivery plan; detailed state transitions, allocations, exceptions, and recovery remain in progress.

## Demo experience

The product supports normal customer journeys as well as optional demonstration access. Customers can browse and prepare a basket without signing in, then choose guest or signed-in checkout. Registration and account recovery are part of the specification. The public portfolio entry point is a login page with visible default or suggested sample credentials, plus Browse as guest, Guided demo and About this project links under DEC-139. Demonstration identities use only the current visit's synthetic data. The staff view should make operational behavior visible. Within an isolated demonstration visit, customer and staff views must be able to inspect that visit's purchase journey without exposing or changing another visitor's data.

Shared credentials are the accepted optional demonstration access model, alongside normal customer account and guest journeys. Separate demonstration-session data is also accepted. Confirmed rules include two-hour idle and one-day maximum visit lifetime, confirmed own-visit reset, email-code guest-order proof, optional linking to a verified account, and account-only access after linking. The technical mechanism connecting personas and isolated visits, detailed cleanup, recovery, and cross-device continuity remain open. See the [access and identity specification](../03-domains/access-and-identity.md).

Use synthetic data, test payments, and test shipping in the recruiter demo. Test labels must not be described as usable postage. A clearly labeled simulator should support repeatable shipping demonstrations when provider-backed testing is unavailable.

## Architecture and budget constraints

The [system-context draft](../06-architecture/system-context.md) shows NexShop's users, logical system boundary and external integrations. Individual service responsibilities and collaboration contracts remain later architecture work.

Use microservices from the start with independently runnable services and explicit data ownership. The product baseline is language-neutral. Separate implementation branches may use different technology stacks while preserving product behavior, service contracts, security requirements, and acceptance scenarios. Each variant must document its own setup and verification. Exact service count, identity platform, framework versions, and persistence contracts remain technical-design decisions.

Shared database hosting may be evaluated under DEC-125 / PQA-128, with separate service-owned databases/schemas, credentials, and enforced permissions. Services cannot directly access another service's private data; independent deployment and ownership remain required. Exact isolation, resource fit, shared-host recovery, and provider eligibility still need design and verification.

The recurring budget is strictly $0. Do not select paid resources, automatic billable overages, or a short-lived credit offer as the long-term operating foundation. Hosting must work without adding a payment card (DEC-119 / PQA-122); suspension when free limits are reached is accepted. Verify actual no-card signup/activation, deployment, continued-use eligibility, quota exhaustion, test access, and hosting limits before commitment. This does not establish that any candidate can deliver the full public demonstration or meet its startup target.

Hosting and data services may use multiple providers (DEC-121 / PQA-124), while every dependency remains subject to the same $0/no-card gate and the combined deployment to the sixty-second startup target. This allows more candidate combinations without selecting a provider or changing microservice deployment/data ownership requirements.

Use a host-provided address for the first public demonstration, without a domain purchase (DEC-122 / PQA-125). The actual hostname and public usability still require deployment verification.

A public complete demo is the target. Free-tier sleeping, cold starts, quotas, and delayed background processing must be evaluated against recruiter usability. A usable visit within sixty seconds is the confirmed startup target; actual deployment performance and availability have not been measured, and no production availability guarantee is established.

Each implementation branch owns its hosting and provider candidates. Refer to the first [implementation profile](https://github.com/tengtium-tech/NexShop/blob/nexshop-react-csharp/docs/implementation/implementation-profile.md) for concrete choices. No hosting arrangement is verified or guaranteed to fit the free limits until its deployment proof succeeds. Validate resource use for each implementation variant. See the [decision register](decisions-and-open-questions.md) for shared feasibility requirements.

## Evidence and success criteria

- A recruiter can use the public customer and staff demo without installing tools.
- Visitor-session data and staff permissions are enforced by the backend.
- The complete documented commerce scope is delivered through explicit milestones.
- Critical failure behavior is demonstrated: competing stock requests, repeated checkout, duplicate/delayed webhooks, broker interruption, and process restart.
- Natural-language search has an evaluation set and a comparison against keyword search; no relevance or performance results are claimed before measurement.
- Source, documentation, tasks, tests, and implementation evidence can be reached from the GitHub project entry point.
- Deployment uses only verified free resources, with documented quota and degradation behavior.

These are intended acceptance outcomes. Detailed thresholds and scenario specifications remain to be agreed and tested.

## Next discovery topics

Complete the remaining permission matrix, session/proof and cleanup details, exact sample catalog, order/payment/stock and post-purchase state transitions, monetary allocations, shipping evidence/quote rules, notification behaviour, and search evaluation criteria. Preserve already confirmed variant, reservation, eligibility, and refund policies. Resolve or explicitly gate the remaining details before treating the product baseline as implementation-ready. See the [specification completeness review](../13-delivery/specification-completeness-review.md) for coverage and the documentation backlog.

Related records: [Q&A](questions-and-answers.md), [decisions and open questions](decisions-and-open-questions.md), and [delivery plan](../13-delivery/documentation-and-github-plan.md).
