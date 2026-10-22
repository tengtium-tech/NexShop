# Specification completeness review

Version 0.1 | October 2026 | Status: scope established; detailed specification in progress.

## Assessment

NexShop follows the agreed documentation and repository structure. Discovery and the main product scope are established. The [consolidated product specification](../product/product-specification.md) now provides a first draft covering scope, actors, main journeys, login-first sample-account entry, proposed screens/state outline and CAP-001 through CAP-010 release acceptance scenarios. Eight detailed domain specifications retain confirmed requirements, workflows and planned verification scenarios. These are working specifications, not a completed implementation-ready baseline. The decision register tracks open topics through OPEN-016, including engineering details that do not require individual discovery questions and the newly required EDI conformance profile.

This review summarizes existing records; it does not introduce new business rules, reopen confirmed decisions, claim agreement on draft designs, or report executed tests. DEC-132 / PQA-145 defers planning/executing the small deployment proof while documentation continues. Hosting and runtime acceptance remain unverified.

An open topic is not a count of questions requiring individual owner answers. Separate remaining business choices from engineering design tasks, draft related sections together, and label proposed defaults for review. Technical mechanisms can remain pending without reopening already accepted product behaviour.

## Alignment with the agreed structure

| Layer | Current record | Assessment |
| --- | --- | --- |
| Project overview and discovery | Root overview, documentation index, discovery brief, Q&A, decision register | Present; confirmed scope and constraints are recorded |
| Product specification | Consolidated first draft plus eight domain documents under `docs/product/` | Main screen/journey and acceptance outline present for review; detailed rules, transitions, and coverage remain |
| Technical design and contracts | Shared ownership principles and branch-specific implementation profile | Candidate direction; finalized service boundaries, data models, API/event contracts, and architecture decisions are still needed |
| Delivery management | Documentation plan, milestones, repository issues, shared Project, first implementation Project | Initial structure exists; detailed implementation tasks depend on completed specifications |
| Operations and evidence | Hosting verification register and partial account observations | Account evidence exists; deployment/runbooks, operational recovery, executed acceptance results, and release evidence are pending |
| Source and automated tests | Planned implementation layout | Not implemented; folder proposals are not runnable services or verified behaviour |

`main` remains the technology-neutral owner of shared product requirements and accepted contracts. The first [implementation branch](https://github.com/tengtium-tech/NexShop/tree/nexshop-react-csharp) owns technology/provider choices and future source. Its separate Project tracks implementation delivery; the shared Project retains common discovery and overall visibility.

The proposed `docs/technical/`, `docs/adr/`, `docs/operations/`, `docs/evidence/`, `docs/design-journal/`, source, test, and deployment areas should grow when substantive material exists. Their absence on the shared branch is not a reason to create empty placeholders. See the [agreed layout](documentation-and-github-plan.md#local-working-directories).

## Product coverage and remaining detail

| Specification | Confirmed coverage | Work still needed |
| --- | --- | --- |
| [Access and identity](../product/access-and-identity.md) | Customer/guest journeys, basket quantity/availability rules and save-once/guest-retirement boundary, staff roles and factors, refund approval split, demo personas/isolation/lifetime/reset, guide and sample inbox | Complete action permissions, invitation/proof/session limits, owner recovery, linking/concurrent-merge recovery details, and demo initialization/cleanup; OPEN-001, OPEN-002, OPEN-011 through OPEN-013 |
| [Catalog and inventory](../product/catalog-and-inventory.md) | Fictional 24-product/six-category catalog, variants, one location, no backorders, reservation and resale-restocking direction | Exact products/assets/stock, adjustment and consumption rules, and competing reservation/recovery transitions; OPEN-003 and related commerce topics |
| [Checkout and payments](../product/checkout-and-payments.md) | Reviewed prices, stock/promotion admission, fixed holds, late-payment compensation, illustrative tax, promotions, zero-total orders | Complete state models, races and uncertain outcomes, quote/rule changes, and exact money/discount/tax allocations; OPEN-004 and OPEN-014 |
| [Shipping and fulfillment](../product/shipping-and-fulfillment.md) | Destination/parcel scope, fixed accepted address, dispatch at handover, non-delivery deadlines/remedies and staff review | Origin, parcel/address constraints, quote validity, tracking/evidence corrections, and detailed missing-content/replacement/late-arrival handling; OPEN-007 |
| [Cancellation and refunds](../product/cancellation-and-refunds.md) | Whole/partial cancellation, packing cutoff, approval separation, refund destination and component rules | Quantity/money allocation, prior/pending adjustments, staff review details, stock release, and uncertain payment/refund transitions; OPEN-005 and related commerce topics |
| [Returns and exchanges](../product/returns-and-exchanges.md) | Request/handover windows, standard/fault policies, exchange price/stock/dispatch rules, partial quantities | Receipt/inspection outcomes, evidence/exception handling, disposition, quote/tax allocation, and complete recovery transitions; OPEN-006 |
| [Search and discovery](../product/search-and-discovery.md) | Visible hard filters, clarification, fallback, matching variants, explanations, and sorting | Vocabulary/negation, variant ties/pagination, query judgments, relevance/latency thresholds, and evaluation scenarios; OPEN-008 |
| [Customer notifications](../product/customer-notifications.md) | In-app/email channels, milestone groups, commerce-email muting, private synthetic demo messages | Event/recipient/preference mappings, templates, ordering/deduplication, retry/failure behaviour, retention, and unmute backlog; OPEN-015 |

Startup/readiness measurement and recovery detail remain under OPEN-009. Release capability boundaries remain under OPEN-010. These do not erase the confirmed sixty-second startup target, three-visitor verification target, complete post-purchase scope, or $0/no-card constraint.

## Documentation work order

DEC-140 / PQA-153 requires EDI conformance. Select the standard/profile and supported exchange scope under OPEN-016 before fixing EDI mappings and validation contracts. FR-DAT-001 and planned TV-DAT-001 in the [consolidated draft](../product/product-specification.md#edi-conformance-requirement) track the requirement. No message conformance or $0 licensing feasibility is verified.

Review the consolidated draft as one coherent outline. Its login-first entry is confirmed by DEC-139 / PQA-152; the proposed layout, guide sequence and state vocabulary are clearly labeled for grouped review. Use the following as design work areas rather than a sequence of individual user questions.

1. Complete customer/staff permissions, account/session/proof rules, and the isolated demo lifecycle.
2. Write connected order, payment, stock, shipment, cancellation, return, exchange, and refund state models, with allowed actors, guards, timers, failures, and recovery.
3. Resolve shared quantity and monetary allocation rules so checkout, promotions, partial cancellations, refunds, and exchanges agree.
4. Complete catalog content, shipping rules, search evaluation, notification mappings, and the customer/staff screen and journey coverage needed to demonstrate them.
5. Consolidate acceptance coverage and trace each applicable requirement and workflow to scenarios and delivery issues. Resolve or explicitly gate implementation-affecting open decisions.
6. Develop architecture diagrams, service/data ownership, data models, API/event contracts, reliability/security/observability design, and draft operations documentation. Keep implementation choices on their branch and provider-dependent decisions provisional until later verification.

Maintain the existing documents rather than replacing confirmed policies with another discovery exercise. Use diagrams to explain written rules; a diagram alone must not introduce a new requirement. Keep unresolved choices explicit.

## Completion criteria

Treat the product specification as implementation-ready when:

- Every in-scope journey has actors, preconditions, normal and alternative paths, relevant states/timers, authorization, errors, and recovery rules.
- Connected commerce workflows agree on quantities, stock, money, deadlines, and ordinary versus technical-compensation authority.
- Open decisions affecting the planned implementation are resolved or explicitly gated with their consequences recorded.
- Acceptance scenarios cover normal, unauthorized, expired, duplicate/concurrent, failed, and uncertain outcomes where applicable, with links to requirements and issues.
- The permitted release scope and recruiter experience are explicit, and document summaries agree with the detailed specifications.

Specification completion, technical-design completion, implemented code, passed tests, verified free hosting, and public release are separate milestones. No completion percentage or deployed capability is claimed by this review.

## Tracking

Continue under [product specification and acceptance catalog](https://github.com/tengtium-tech/NexShop/issues/5), supported by [access/demo behaviour](https://github.com/tengtium-tech/NexShop/issues/2), [commerce rules](https://github.com/tengtium-tech/NexShop/issues/3), and [search/shipping workflows](https://github.com/tengtium-tech/NexShop/issues/4). The [deployment proof](https://github.com/tengtium-tech/NexShop/issues/7) remains required later; deferral is not a completed check or a failed provider test.
