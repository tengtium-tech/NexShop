# Portfolio overview

Version 0.1 | October 2026 | Status: Drafted; a plain-language summary that adds no policy and reports nothing as built.

NexShop is a documentation-first portfolio project: a microservice commerce platform for a fictional tech-accessories retailer, specified in detail before any application code is written. A visitor will eventually be able to shop, check out with test payments, and follow orders through fulfillment, cancellation, returns, exchanges and refunds, while staff roles run the store. This page tells a reviewer what exists today, what is still undecided and what does not exist.

## What exists today

Everything below is a document or a data file in this repository. The [documentation index](../README.md) is the full map.

| Area | What is written | Where to start |
| --- | --- | --- |
| Product and rules | Scope, 85 business rules, a glossary, 223 recorded decisions and the money, return and cancellation policies | [Product specification](../02-business/product-specification.md), [business rules](../02-business/business-rules.md) |
| Workflows | Thirteen end-to-end journeys with activity diagrams and written verification cases | [Journey specifications](../04-workflows/journeys/README.md) |
| Architecture | Ten service boundaries, ownership, sequence views, a reliability protocol and a trust view | [Architecture index](../06-architecture/README.md) |
| Services | A specification for each of the ten services: 199 operations and 35 events | [Service specifications](../06-architecture/services/README.md) |
| Contracts | Ten OpenAPI 3.1 documents, 35 event schemas, 102 error codes, permission and event catalogs and a data dictionary | [Data and contracts](../07-data-and-contracts/README.md) |
| Experience | A permission matrix, a screen catalog, detailed screens for the demonstration path and a sixteen-step guided demo script | [Demonstration path screens](../05-experience/demo-path-screen-details.md) |
| Security and privacy | A threat model, a privacy and data lifecycle draft and the access limits | [Threat model](../09-security/threat-model.md) |
| Quality and tests | Proposed performance and recovery profiles, a test strategy and an operation-to-test coverage matrix | [Test strategy](../10-testing/test-strategy.md), [coverage matrix](../12-traceability/operation-coverage-matrix.md) |
| Sample data | 24 fictional products, five personas, seven sample orders and four cases, plus a 36-query search evaluation set | [Demonstration sample data](../02-business/demonstration-sample-data.md) |

The documents are checked by a script that runs 35 structural checks: links, identifiers, counts, order totals recomputed from the sample data, contract structure and example events validated against their schemas. Its [report](../13-delivery/validation-report.md) shows the latest result. These checks prove that the documents agree with each other. They do not prove that any design is correct.

## What is deliberately Proposed or open

The design makes choices that are still Proposed, and it says so. The contracts, the quality targets and the request budgets are Proposed. The project owner has answered all thirty-four open questions so far, for example how long quotes stay valid, how a lost sign-in response is retried and what a customer may see of a refund; the answers are in the [contract and lifecycle decisions](../02-business/contract-and-lifecycle-decisions.md). Three answers defer a choice until evidence exists, and the owner accepted them as non-blocking: the quality targets, the request budgets and the staff authenticator window. The field-level UBL notes are Proposed hints with no review required. No contract review finding remains open. The owner signed off the coding gate and waived the independent review (DEC-221), so nobody who did not write the documents has read them. The [coding gate checklist](../13-delivery/coding-gate-checklist.md) shows what the owner accepted and what the first build step, the free hosting proof, still has to show.

This is intentional. The project rule is that nothing is marked decided until the owner decides it, and nothing is marked verified until evidence exists.

## What does not exist

- No application code exists in this branch. The technology choices belong to the implementation branch and are not part of this baseline.
- No test has been executed. Verification cases are written and Planned.
- Nothing is deployed. The free hosting and provider proof is Deferred.
- No performance figure has been measured, and the documents claim none.
- No independent person has reviewed the whole baseline yet.

## Constraints that shape the design

The operating budget is strictly $0, with no payment card, so the design accepts idle sleep and suspension at free limits. All payments, shipping and email are test or simulated. The first release covers one stock location and the contiguous United States. Demonstration data is synthetic and isolated for each visit.

## How the work is organized

The business phase comes first (DEC-142), and the specifications must be complete and reviewed before application coding (DEC-150). Build order is the milestones M0 to M9 in the [delivery plan](../13-delivery/documentation-and-github-plan.md). The [readiness dashboard](../13-delivery/readiness-dashboard.md) is the one page that summarizes status, and the [changelog](documentation-changelog.md) records what changed.
