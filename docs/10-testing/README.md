# Testing and verification

Version 0.1 | October 2026 | Status: shared documentation section and coverage index.

Trace expected business behavior to implementation evidence without equating document validation with application tests.

## Current NexShop records

| Record | Shared coverage |
| --- | --- |
| [Operation coverage matrix](../12-traceability/operation-coverage-matrix.md) | Derived Planned trace from every public operation to journeys, TV cases, level and milestone |
| [Demonstration test strategy](test-strategy.md) | Planned verification levels, contract/fixture/isolation approach, source-case mapping and M0 through M9 exit criteria |
| [Architecture coverage and verification gates](../06-architecture/architecture-review-and-completion.md) | All-view/all-journey writing coverage, planned concurrency/recovery/isolation/restore checks and explicit absence of executed application evidence |
| [Checkout and payment, when it does not go well](../06-architecture/checkout-and-payment-collaboration.md#when-it-does-not-go-well) | What the store does when stock is short, a payment is declined, late or reported twice, or a service does not answer |
| [Planned prototype review checklist](../05-experience/screen-and-navigation-catalog.md#prototype-review-checklist) | Role/task walkthroughs, important feedback, ownership/approval restrictions and explicit gaps; not executed tests |
| [Search evaluation set](search-evaluation-set.md) | Proposed judged query set with machine-readable [queries](fixtures/search-queries.json); results are recomputed from the sample catalog |
| [Shared acceptance scenarios](acceptance-scenarios.md) | Release/business outcomes planned across variants |
| [Workflow cases and mapping](../12-traceability/workflow-verification-matrix.md) | Planned workflow cases and existing domain verification sources |
| [Workflow package checks](../13-delivery/workflow-package-review.md) | Actual link, structure and diagram checks |

## Work still needed

Contract, integration, isolation, competing-request, recovery and deployed acceptance tests still need implementation/execution. The future 60-second/three-visitor targets remain unmeasured.

Use the [documentation structure](../01-project/documentation-structure.md) for the common writing standard, current-versus-planned status and separation of shared/implementation material. Each linked document is maintained in its section as the authoritative record for that topic.
