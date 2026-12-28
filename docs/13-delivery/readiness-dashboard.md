# Readiness dashboard

Version 0.1 | October 2026 | Status: single summary of documentation readiness by area and layer; summarizes each source document's own declared status and adds no new policy.

## How to use this page

This is the one place that summarizes overall status. The [coverage assessment](documentation-coverage-assessment.md), [completeness review](specification-completeness-review.md), [workflow package review](workflow-package-review.md), [architecture review](../06-architecture/architecture-review-and-completion.md) and [business review](../02-business/business-review-and-open-decisions.md) keep their own scope and should link here rather than restate totals. Update this page in the same change that alters a status. The [audit](documentation-audit-and-completion-plan.md) explains why each missing item matters.

Nothing here reports an executed test, a built service or a verified deployment. Application code does not exist yet.

| Status | Meaning |
| --- | --- |
| Drafted | Written to the intended scope and awaiting review |
| Partial | Written, with named open decisions or gaps that change behavior |
| Not started | No substantive document exists |

## Readiness gate

DEC-150 requires the required specifications to be complete and reviewed before application coding. **The owner signed the gate off without an independent review (DEC-221).** The items shown below that are not Reviewed are accepted as non-blocking for the demonstration, and the hosting proof of milestone M1 is the first build step.

## By business area

| Area (service) | Business policy | Workflows | Domain specification | Architecture | Contracts | Planned test cases | Open items |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Access and demonstration (SVC-001, SVC-002) | Partial | Drafted: [BW-001](../04-workflows/journeys/bw-001.md), [BW-002](../04-workflows/journeys/bw-002.md), [BW-003](../04-workflows/journeys/bw-003.md) | Partial: [access and identity](../03-domains/access-and-identity.md) | Drafted: [access and demonstration](../06-architecture/access-and-demonstration-collaboration.md) | Specification Drafted; operations and events Proposed; contracts Proposed | 74 (TV-ACC) | OPEN-001, 002, 011, 012; GAP-EXP-002, 005, 007 |
| Catalog and discovery (SVC-003) | Partial | Drafted: [BW-003](../04-workflows/journeys/bw-003.md), [BW-004](../04-workflows/journeys/bw-004.md) | Partial: [catalog](../03-domains/catalog-and-inventory.md), [search](../03-domains/search-and-discovery.md) | Drafted: [catalog, basket and management](../06-architecture/catalog-basket-and-management-collaboration.md) | Specification Drafted; operations and events Proposed; contracts Proposed | 6 (TV-CAT), 27 (TV-SRC) | OPEN-003, 008; GAP-EXP-001, 009 |
| Inventory (SVC-004) | Partial | Drafted: [BW-006](../04-workflows/journeys/bw-006.md), [BW-009](../04-workflows/journeys/bw-009.md), [BW-010](../04-workflows/journeys/bw-010.md) | Partial: [catalog and inventory](../03-domains/catalog-and-inventory.md) | Drafted: [domain model](../06-architecture/domain-model-and-consistency-boundaries.md) | Specification Drafted; operations and events Proposed; contracts Proposed | 18 (TV-INV) | OPEN-003, 004, 006; GAP-EXP-001, 003 |
| Basket (SVC-005) | Drafted | Drafted: [BW-005](../04-workflows/journeys/bw-005.md) | Partial: [access and identity](../03-domains/access-and-identity.md) | Drafted: [catalog, basket and management](../06-architecture/catalog-basket-and-management-collaboration.md) | Specification Drafted; operations and events Proposed; contracts Proposed | Within TV-ACC | OPEN-013 |
| Ordering and checkout (SVC-006) | Partial | Drafted: [BW-006](../04-workflows/journeys/bw-006.md), [BW-008](../04-workflows/journeys/bw-008.md) | Partial: [checkout and payments](../03-domains/checkout-and-payments.md) | Drafted: [checkout and payment](../06-architecture/checkout-and-payment-collaboration.md) | Specification Drafted; operations and events Proposed; contracts Proposed | 51 (TV-CHK) | OPEN-004, 005, 014; GAP-EXP-004 |
| Promotions (SVC-006) | Partial | Drafted: [BW-003](../04-workflows/journeys/bw-003.md), [BW-006](../04-workflows/journeys/bw-006.md) | Partial: [checkout and payments](../03-domains/checkout-and-payments.md) | Drafted: [checkout and payment](../06-architecture/checkout-and-payment-collaboration.md) | Specification Drafted; operations and events Proposed; contracts Proposed | Within TV-CHK | OPEN-014; GAP-EXP-001 |
| Payments and refunds (SVC-007) | Partial | Drafted: [BW-006](../04-workflows/journeys/bw-006.md), [BW-012](../04-workflows/journeys/bw-012.md) | Partial: [cancellation and refunds](../03-domains/cancellation-and-refunds.md) | Drafted: [refund and notification](../06-architecture/refund-and-notification-collaboration.md) | Specification Drafted; operations and events Proposed; contracts Proposed | 10 (TV-CAN), 11 (TV-RFD) | OPEN-004, 005, 006, 014; GAP-EXP-004 |
| Fulfillment and delivery (SVC-008) | Partial | Drafted: [BW-007](../04-workflows/journeys/bw-007.md), [BW-011](../04-workflows/journeys/bw-011.md) | Partial: [shipping and fulfillment](../03-domains/shipping-and-fulfillment.md) | Drafted: [fulfillment and cancellation](../06-architecture/fulfillment-and-cancellation-collaboration.md) | Specification Drafted; operations and events Proposed; contracts Proposed | 31 (TV-SHP) | OPEN-001, 007; GAP-EXP-003 |
| Returns and exchanges (SVC-009) | Partial | Drafted: [BW-009](../04-workflows/journeys/bw-009.md), [BW-010](../04-workflows/journeys/bw-010.md) | Partial: [returns and exchanges](../03-domains/returns-and-exchanges.md) | Drafted: [returns, exchanges and delivery](../06-architecture/returns-exchanges-and-delivery-collaboration.md) | Specification Drafted; operations and events Proposed; contracts Proposed | 30 (TV-RET), 21 (TV-EXC) | OPEN-006, 014; GAP-EXP-003 |
| Customer notifications (SVC-010) | Partial | Drafted: [BW-013](../04-workflows/journeys/bw-013.md) | Partial: [customer notifications](../03-domains/customer-notifications.md) | Drafted: [refund and notification](../06-architecture/refund-and-notification-collaboration.md) | Specification Drafted; operations and events Proposed; contracts Proposed | 13 (TV-NTF) | OPEN-015; GAP-EXP-009 |

Planned test cases are written cases, none executed. Fifty-four workflow cases (VC) and thirty-three acceptance scenarios (AS) sit across these areas in the [verification matrix](../12-traceability/workflow-verification-matrix.md) and [acceptance scenarios](../10-testing/acceptance-scenarios.md).

## Cross-cutting layers

| Layer | Status | Source and what is missing |
| --- | --- | --- |
| Business rules and glossary | Drafted | [Rules BR-001 to BR-100](../02-business/business-rules.md), [glossary](../02-business/business-glossary.md); remaining policy groups are in the [business review](../02-business/business-review-and-open-decisions.md) |
| Role, permission and screen coverage | Partial | [Existing catalog](../05-experience/screen-and-navigation-catalog.md), [demo-path details](../05-experience/demo-path-screen-details.md) and [wireframes](../05-experience/demo-path-wireframes.md) cover the selected scenario tasks. Other families, policy gates and design review remain; no application prototype |
| Shared architecture views | Drafted | [Architecture index](../06-architecture/README.md); review of the new engineering designs is unchecked |
| Data dictionary and UBL 2.4 mapping | Partial | [Dictionary](../07-data-and-contracts/data-dictionary.md) and [local review](../07-data-and-contracts/ubl-mapping-review.md); DEC-186 and DEC-219 keep the field-level notes as Proposed hints with no review required before coding. No adopted mapping claim |
| API, event and error contracts | Partial | All ten Proposed contracts are static-reviewed ([findings](contract-review-findings.md)). The owner's answers (DEC-179 to DEC-195) and the added capabilities (DEC-196) are applied: 191 public operations, 35 events, 102 errors. One finding remains open and blocks coding (CRF-012, the field-level UBL review); the six follow-up questions are answered (DEC-197 to DEC-202). No contract test has run |
| Service specifications | Drafted | [Ten specifications](../06-architecture/services/README.md) retain 199 Proposed operations and 35 Proposed events, updated for the owner's answers. Implementation review remains |
| Quality requirements with numbers | Proposed | [Demonstration quality profile](../11-operations/quality-requirements.md): latency, concurrency/startup measurement, controlled workload availability, data volume and recovery. DEC-179 keeps the new targets Proposed until the hosting evidence of milestone M1 is reviewed; existing Confirmed thresholds are unchanged; nothing is measured |
| Security parameters and threat model | Drafted | [Threat model](../09-security/threat-model.md) maps assets, boundaries and abuse checks to BR/PERM and service operations. DEC-172 supplies Confirmed access limits; DEC-180 defers the additional request budgets; DEC-190 leaves the authenticator window to the branch; security review and execution remain |
| Privacy and data lifecycle | Drafted | [Lifecycle draft](../09-security/privacy-and-data-lifecycle.md) classifies records and applies DEC-173/174 with the clocks of DEC-181 and the account procedure of DEC-182; branch storage and backup behavior remains |
| Platform foundation | Partial | [Reliability protocol](../06-architecture/messaging-reliability-and-recovery.md); [platform foundation](../08-platform-foundation/README.md) is an index only |
| Test strategy | Drafted | [Strategy](../10-testing/test-strategy.md) maps AS, VC-BW and TV sources to Planned owner/contract/collaboration/task/operational levels and M0 through M9 exits. No application tests Executed |
| Operation-to-test traceability | Partial | [Coverage matrix](../12-traceability/operation-coverage-matrix.md): all 191 public operations tied to journeys and TV cases. A derived judgment, Planned, not evidence |
| Coding gate checklist | Drafted | [Checklist](coding-gate-checklist.md) lists each DEC-150 item with its blockers and reviewer; the owner signed off the gate (DEC-221) without an independent review |
| Decision application plans | Drafted | [Plans](decision-application-plans.md) record the method used to apply the seventeen answers and what each option would have changed |
| Guided demo script | Proposed | [Script](../05-experience/guided-demo-script.md): sixteen steps from entry to reset using the sample personas, orders and cases. Nothing has been run |
| Portfolio overview | Drafted | [Overview](../01-project/portfolio-overview.md) summarizes what exists, what is open and what is not built |
| Seed data and search evaluation set | Drafted | [Demonstration sample data](../02-business/demonstration-sample-data.md), [search evaluation set](../10-testing/search-evaluation-set.md); Proposed content, with totals and expected results recomputed by the validator |
| Hosting and provider verification | Deferred | VERIFY-001 to VERIFY-010; see [decisions](../01-project/decisions-and-open-questions.md) |
| Identifier register, status vocabulary and changelog | Drafted | [Documentation standard](../01-project/documentation-standard.md), [changelog](../01-project/documentation-changelog.md); existing documents adopt the status vocabulary when next changed |
| Automated validation script and report | Drafted | `scripts/validate-docs.py` (35 checks, including table shape, queue shape and coverage-matrix agreement) and the generated [validation report](validation-report.md); structural checks only |
| Domain event and command/query catalogs | Drafted | Per-service operation and event tables and an [event flow](../06-architecture/services/README.md#event-flow); not a separate catalog |
| Provider-neutral integration ports (payment, shipping, email) | Proposed | [Ports](../07-data-and-contracts/integration-ports.md) map existing operations and normalized callbacks without vendors; the adapter handoff and error are decided (DEC-187, DEC-188); branch capability evidence remains |
| Notification message catalog | Drafted | [Message catalog](../02-business/notification-message-catalog.md); Proposed wording, exact event mapping stays OPEN-015 |
| Architecture decision records | Not started | Decisions are in the DEC register, not in ADR form |
| Exchange, refund and search policies | Confirmed | DEC-177 (unit funding, repeat exchanges, per-payment refunds) and DEC-178 (search defaults); [money policy](../02-business/money-allocation-and-cancellation-policies.md) |
| Risk and assumption register | Drafted | [Assumptions and risks](../01-project/assumptions-and-risks.md); ratings are proposed and unreviewed |
| Business-policy decision batch | Confirmed | [Six groups answered](../02-business/remaining-business-policy-decision-batch.md) as DEC-171 to DEC-176; per-screen detail and the remaining OPEN items are not closed, and DEC-150 is unchanged |
| Added actor capabilities | Proposed | DEC-196 adds sign-out, password change, saved addresses, an order receipt, staff order lookup, an administrator store overview with low-stock warnings and an audit history view: FR-ACC-050 to FR-ACC-054, FR-CHK-035, FR-CHK-036, FR-INV-017, FR-INV-018, PERM-042 to PERM-048, SCR-036 to SCR-040, eleven operations and nine TV cases. The capability is Confirmed; the details are Proposed |
| Contract and lifecycle decisions | Confirmed | [Seventeen answers](../02-business/contract-and-lifecycle-decisions.md) as DEC-179 to DEC-195 and DEC-197 to DEC-220, with BR-069 to BR-085. Three answers defer a choice that the owner accepted as non-blocking: DEC-179, DEC-180 and DEC-190 |
| Release slicing | Drafted | DEC-176: milestones M0 to M9 are the build order; accurate scope labels for earlier releases remain required (OPEN-010) |
| Application code and executed tests | Not started | None |
