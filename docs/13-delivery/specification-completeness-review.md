# Specification completeness review

Version 0.1 | October 2026 | Status: scope established; detailed specification in progress.

## Assessment

The [whole-system coverage assessment](documentation-coverage-assessment.md) clarifies that the structured journey draft is not a complete microservices specification. The [shared documentation structure](../01-project/documentation-structure.md) and [business-area catalog](../03-domains/domain-catalog.md) now establish modular organization before the remaining detailed work. Area/service ownership is adopted at baseline level; detailed authoritative models, collaboration/failure contracts and platform/operations coverage remain unfinished.

The workflow package now includes [13 individual business specifications](../04-workflows/journeys/README.md), [11 business lifecycle models](../04-workflows/business-lifecycles.md) and a [verification matrix](../12-traceability/workflow-verification-matrix.md) preserving all 34 existing domain WF identifiers. There is one rendered activity view per journey and 39 planned workflow VC cases. The [package review](workflow-package-review.md) records actual artifact checks. Workflow writing is complete as a structured draft for review; business approval, remaining policy gates and technical/runtime evidence are not claimed complete.

NexShop follows the agreed documentation and repository structure. Discovery and the main scope are established. The [consolidated product specification](../02-business/product-specification.md) connects to the new [business rules](../02-business/business-rules.md), [workflow catalog and diagrams](../04-workflows/workflow-catalog.md) and [acceptance scenarios](../10-testing/acceptance-scenarios.md). These consolidate confirmed policies as BR-001 through BR-100, BW-001 through BW-013 and AS-001 through AS-033. Eight domain specifications retain their detailed FR/WF/TV references. The shared business draft is ready for review; technical design, remaining policy gates and executed evidence are separate unfinished work. UBL 2.4 is selected as the shared semantic reference under DEC-144; OPEN-016 retains detailed mappings/constraints, while DEC-143 keeps JSON service exchange.

This review summarizes existing records; it does not introduce new business rules, reopen confirmed decisions, claim agreement on draft designs, or report executed tests. DEC-132 / PQA-145 defers planning/executing the small deployment proof while documentation continues. Hosting and runtime acceptance remain unverified.

Open topics group remaining work; they do not each require a separate discovery decision. Separate remaining business choices from engineering design tasks, draft related sections together, and label proposed defaults for review. Technical mechanisms can remain pending without reopening already accepted product behaviour.

For current status by area and layer, see the [readiness dashboard](readiness-dashboard.md).

## Alignment with the agreed structure

The [interaction coverage](../05-experience/role-and-interaction-coverage.md), [permission matrix](../09-security/role-permission-matrix.md) and [screen catalog](../05-experience/screen-and-navigation-catalog.md) now map 57 interactions/permission records and 45 proposed screen families. They expose partially specified management, staff lifecycle, financial and UI detail, including the missing last-administrator procedure. Dedicated normal staff sign-in and one role-based staff workspace are confirmed. The coverage draft does not close OPEN-001 or establish prototype/application readiness.

| Layer | Current record | Assessment |
| --- | --- | --- |
| Project overview and discovery | Root overview, documentation index, discovery brief, Q&A, decision register | Present; confirmed scope and constraints are recorded |
| Product specification | Consolidated overview, rules, individual business workflows, lifecycles, verification matrix, acceptance scenarios and eight domain documents | Structured shared business workflow draft present for review; remaining policy gates and detailed technical transitions/coverage remain explicit |
| Technical design and contracts | Shared system context, DDD/branch architecture policy, [adopted context/service ownership map](../06-architecture/bounded-contexts-and-service-boundaries.md) and branch-specific implementation profile | Principles and context/service ownership baseline adopted; aggregate/invariant detail, contracts, coordination protocols and component architecture decisions/verification remain unfinished |
| Delivery management | Documentation plan, milestones, repository issues, shared Project, first implementation Project | Initial structure exists; detailed implementation tasks depend on completed specifications |
| Operations and evidence | Hosting verification register and partial account observations | Account evidence exists; deployment/runbooks, operational recovery, executed acceptance results, and release evidence are pending |
| Source and automated tests | Planned implementation layout | Not implemented; folder proposals are not runnable services or verified behaviour |

`main` remains the technology-neutral owner of shared product requirements and accepted contracts. The first [implementation branch](https://github.com/tengtium-tech/NexShop/tree/nexshop-react-csharp) owns technology/provider choices and future source. Its separate Project tracks implementation delivery; the shared Project retains common discovery and overall visibility.

The named shared sections should grow when substantive material exists. Architecture decisions belong under `docs/06-architecture/`, shared operational requirements under `docs/11-operations/`, and verification evidence under `docs/10-testing/`. Concrete implementation profiles and provider/runtime evidence belong on the relevant implementation branch. Source, automated-test and deployment areas remain planned; unwritten content does not require empty placeholders. See the [agreed layout](documentation-and-github-plan.md#local-working-directories).

## Product coverage and remaining detail

| Specification | Confirmed coverage | Work still needed |
| --- | --- | --- |
| [Access and identity](../03-domains/access-and-identity.md) | Customer/guest journeys, basket quantity/availability rules and save-once/guest-retirement boundary, staff roles and factors, refund approval split, demo personas/isolation/lifetime/reset, guide and sample inbox | Complete action permissions, invitation/proof/session limits, owner recovery, linking/concurrent-merge recovery details, and demo initialization/cleanup; OPEN-001, OPEN-002, OPEN-011 through OPEN-013 |
| [Catalog and inventory](../03-domains/catalog-and-inventory.md) | Fictional 24-product/six-category catalog, variants, one location, no backorders, reservation and resale-restocking direction | Exact products/assets/stock, adjustment and consumption rules, and competing reservation/recovery transitions; OPEN-003 and related commerce topics |
| [Checkout and payments](../03-domains/checkout-and-payments.md) | Reviewed prices, stock/promotion admission, fixed holds, late-payment compensation, illustrative tax, promotions, zero-total orders | Complete state models, races and uncertain outcomes, quote/rule changes, and exact money/discount/tax allocations; OPEN-004 and OPEN-014 |
| [Shipping and fulfillment](../03-domains/shipping-and-fulfillment.md) | Destination/parcel scope, fixed accepted address, dispatch at handover, non-delivery deadlines/remedies and staff review | Origin, parcel/address constraints, quote validity, tracking/evidence corrections, and detailed missing-content/replacement/late-arrival handling; OPEN-007 |
| [Cancellation and refunds](../03-domains/cancellation-and-refunds.md) | Whole/partial cancellation, packing cutoff, approval separation, refund destination and component rules | Quantity/money allocation, prior/pending adjustments, staff review details, stock release, and uncertain payment/refund transitions; OPEN-005 and related commerce topics |
| [Returns and exchanges](../03-domains/returns-and-exchanges.md) | Request/handover windows, standard/fault policies, exchange price/stock/dispatch rules, partial quantities | Receipt/inspection outcomes, evidence/exception handling, disposition, quote/tax allocation, and complete recovery transitions; OPEN-006 |
| [Search and discovery](../03-domains/search-and-discovery.md) | Visible hard filters, clarification, fallback, matching variants, explanations, and sorting | Vocabulary/negation, variant ties/pagination, query judgments, relevance/latency thresholds, and evaluation scenarios; OPEN-008 |
| [Customer notifications](../03-domains/customer-notifications.md) | In-app/email channels, milestone groups, commerce-email muting, private synthetic demo messages | DEC-167/168 select preference scope and pre-send/no-backlog policy. Event/recipient mappings, contact changes, templates, concurrent handoff, ordering/deduplication, retries and retention remain; OPEN-015 |

Startup/readiness measurement and recovery detail remain under OPEN-009. Release capability boundaries remain under OPEN-010. These do not erase the confirmed sixty-second startup target, three-visitor verification target, complete post-purchase scope, or $0/no-card constraint.

The [checkout/payment collaboration draft](../06-architecture/checkout-and-payment-collaboration.md) advances BW-006 service handoffs with three sequence views and planned owner-level evidence. Companion architecture drafts now cover all principal journeys and cross-cutting views. Existing policy gaps, detailed contracts, design review and executed tests remain open.

The [complete first architecture package](../06-architecture/README.md) and [coverage review](../06-architecture/architecture-review-and-completion.md) provide the scoped shared views without claiming whole-project readiness. Complete the explicit business/security/data/screen contracts, review designs and record branch/execution evidence next.

The [business review register](../02-business/business-review-and-open-decisions.md) now tracks completion of the business phase. DEC-156 through DEC-178 resolve twenty-three business-policy choices with canonical policies and BR-047 through BR-068; the remaining OPEN items are listed there.

## Documentation work order

DEC-142 / PQA-155 prioritizes reviewing the shared business catalogs before architecture and data contracts. They reuse confirmed policies rather than reopening discovery. The diagrams illustrate written rules; AS scenarios link rules, journeys, release coverage and delivery issues without claiming execution.

DEC-143 / PQA-156 clarifies JSON service exchange alongside EDI-aligned domain-model business properties/meanings. DEC-144 / PQA-157 selects UBL 2.4 as the semantic reference; that standard choice is resolved. OPEN-016 retains detailed field mappings/constraints and evidence. FR-DAT-001 and planned TV-DAT-001 are clarified in the [product requirement](../02-business/product-specification.md#edi-conformance-requirement). No external EDI file-transfer scope, tested semantic alignment or JSON-to-UBL document conformance is established.

Review the consolidated draft as one coherent outline. Its login-first entry is confirmed by DEC-139 / PQA-152; the proposed layout, guide sequence and state vocabulary are clearly labeled for grouped review. Use the following as design work areas rather than a sequence of individual user questions.

1. Review the shared business rules, individual workflow specifications/activity views, business lifecycles and verification matrix as one coherent package. The writing/diagram/traceability task is drafted; review and approval are separate.
2. Resolve material policy gaps only when they affect the next implementation work; keep detailed identity limits, money allocation and exceptions explicit rather than inventing defaults.
3. Draft shared domain concepts, EDI semantic mappings and service/data ownership after business review; keep format, business meaning and internal storage distinct.
4. Develop detailed state/contract/recovery designs and complete sample content, search evaluation and notification mappings as their work areas are designed.
5. Extend traceability to applicable detailed verification cases and record actual results during implementation; deployment proof and measurements remain deferred.
6. Keep framework/provider-specific architecture, setup and operations on implementation branches, with unresolved hosting assumptions provisional until verified.

Maintain the existing documents rather than replacing confirmed policies with another discovery exercise. Use diagrams to explain written rules; a diagram alone must not introduce a new requirement. Keep unresolved choices explicit.

## Completion criteria

DEC-150 makes completion and review of required specifications a prerequisite for application coding. Finish the affected workflow/screen details before prototype design, use the reviewed workflows as its basis, and incorporate prototype findings into the specifications. Required technical contracts and cross-cutting specifications remain part of the later documentation work; no coding or hosting proof is authorized by a completed coverage table alone.

Treat the product specification as implementation-ready when:

- Every in-scope journey has actors, preconditions, normal and alternative paths, relevant states/timers, authorization, errors, and recovery rules.
- Connected commerce workflows agree on quantities, stock, money, deadlines, and ordinary versus technical-compensation authority.
- Open decisions affecting the planned implementation are resolved or explicitly gated with their consequences recorded.
- Acceptance scenarios cover normal, unauthorized, expired, duplicate/concurrent, failed, and uncertain outcomes where applicable, with links to requirements and issues.
- The permitted release scope and recruiter experience are explicit, and document summaries agree with the detailed specifications.

Specification completion, technical-design completion, implemented code, passed tests, verified free hosting, and public release are separate milestones. No completion percentage or deployed capability is claimed by this review.

## Tracking

Continue under [product specification and acceptance catalog](https://github.com/tengtium-tech/NexShop/issues/5), supported by [access/demo behaviour](https://github.com/tengtium-tech/NexShop/issues/2), [commerce rules](https://github.com/tengtium-tech/NexShop/issues/3), and [search/shipping workflows](https://github.com/tengtium-tech/NexShop/issues/4). The [deployment proof](https://github.com/tengtium-tech/NexShop/issues/7) remains required later; deferral is not a completed check or a failed provider test.
