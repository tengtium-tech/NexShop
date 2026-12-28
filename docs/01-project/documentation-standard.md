# Documentation standard

Version 0.1 | October 2026 | Status: adopted conventions that consolidate existing practice; the identifier register, status vocabulary and automated validation are new.

This is the one place that defines how NexShop documents are written, identified and checked. The [documentation structure](documentation-structure.md) defines where documents live. Other documents link here rather than restating these rules.

## Principles

1. **Written text is authoritative.** A diagram illustrates a specification and adds no rule. Every rule exists in a business rule or a workflow specification.
2. **One authoritative location.** Each fact has one canonical document; others link to it.
3. **Unanswered stays visible.** Mark an unanswered product rule as OPEN. Do not choose it silently.
4. **Proposal, decision, implementation.** A proposal becomes a decision only when accepted. An implemented capability needs code and evidence. A planned test is not an executed test.
5. **Nothing is claimed that is not shown.** No document reports a performance result, an approval, a conformance, a deployment or a passed test without linked evidence.
6. **The shared baseline is technology-neutral.** Languages, frameworks, providers and hosting belong to the implementation branch (DEC-152).
7. **Substantive files only.** Create a document when it has substantive content. No empty folders and no template stubs.
8. **Tone.** Neutral and professional, with explicit actors (customer, staff, service). Dates are month and year only.

## Document header

The first lines after the title carry one header line:

`Version <number> | <Month> <year> | Status: <status and scope>`

A revision history is not kept per file. Git history records revisions, the [decision register](decisions-and-open-questions.md) records policy changes with their reasons, and the [documentation changelog](documentation-changelog.md) records each documentation baseline.

## Status vocabulary

Use these words in status lines, dashboards and reviews. Do not invent new ones.

| Word | Applies to | Meaning |
| --- | --- | --- |
| Not started | Documents, layers | No substantive document exists |
| In progress | Documents | Being written; scope or content incomplete |
| Drafted | Documents, layers | Written to the intended scope and awaiting review |
| Partial | Documents, layers | Written, with named open decisions or gaps that change behavior |
| Reviewed | Documents | A named review found no open finding at the stated scope |
| Deferred | Work | Deliberately postponed by a recorded decision |
| Confirmed | Decisions, policies | Chosen by the project owner and recorded as DEC |
| Proposed | Design rules, defaults | Added by a specification or review and not yet accepted |
| OPEN | Questions | Not yet decided; recorded as OPEN |
| Superseded | Decisions, rules | Replaced; the replacement is named |
| Planned | Verification cases | Specified and not executed |
| Executed | Verification cases | Run, with linked evidence of the result |
| Verified | Provider and hosting facts | Confirmed by linked evidence from an actual account or deployment |
| Unverified | Provider and hosting facts | Stated without evidence |

As of this baseline no case is Executed and no provider fact is fully Verified. Existing documents use free-text status wording; apply this vocabulary when a document is next changed.

## Identifier register

Identifiers are stable. Do not renumber, reuse or delete one; supersede it and name the replacement. In forms below, `nnn` is three digits, `nn` is two digits and `AAA` is an area code of two to six capital letters.

The validation script reads this table. A prefix that is used but not registered here fails validation, and so does a referenced identifier that is not defined in its canonical location.

| Prefix | Form | Meaning | Defined in |
| --- | --- | --- | --- |
| `DEC` | DEC-nnn | Confirmed decision | [Decisions](decisions-and-open-questions.md) |
| `PQA` | PQA-nnn | Answered discovery question | [Questions and answers](questions-and-answers.md) |
| `OPEN` | OPEN-nnn | Open product decision | [Decisions](decisions-and-open-questions.md) |
| `VERIFY` | VERIFY-nnn | Hosting or provider verification task | [Decisions](decisions-and-open-questions.md) |
| `ASM` | ASM-nnn | Assumption | [Assumptions and risks](assumptions-and-risks.md) |
| `RSK` | RSK-nnn | Project risk | [Assumptions and risks](assumptions-and-risks.md) |
| `BR` | BR-nnn | Business rule | [Business rules](../02-business/business-rules.md) |
| `CAP` | CAP-nnn | Business capability | [Capability map](../02-business/business-capability-map.md) |
| `BW` | BW-nnn | Business workflow | [Workflow catalog](../04-workflows/workflow-catalog.md) |
| `LC` | LC-nnn | Business lifecycle | [Business lifecycles](../04-workflows/business-lifecycles.md) |
| `VC-BW` | VC-BW-nnn-nn | Planned workflow verification case | [Journey specifications](../04-workflows/journeys/README.md) |
| `AS` | AS-nnn | Planned acceptance scenario | [Acceptance scenarios](../10-testing/acceptance-scenarios.md) |
| `DG` | DG-AAA-nnn | Diagram registry entry (BW or LC) | [Verification matrix](../12-traceability/workflow-verification-matrix.md) |
| `FR` | FR-AAA-nnn | Functional requirement of a business area (FR-DAT-001 is in the product specification) | [Domain specifications](../03-domains/README.md), [product specification](../02-business/product-specification.md) |
| `WF` | WF-AAA-nnn | Domain workflow | [Domain specifications](../03-domains/README.md) |
| `TV` | TV-AAA-nnn | Planned domain verification case (TV-DAT-001 is in the product specification) | [Domain specifications](../03-domains/README.md), [product specification](../02-business/product-specification.md) |
| `INT` | INT-nnn | Role interaction | [Role and interaction coverage](../05-experience/role-and-interaction-coverage.md) |
| `GAP-EXP` | GAP-EXP-nnn | Experience specification gap | [Role and interaction coverage](../05-experience/role-and-interaction-coverage.md) |
| `SCR` | SCR-nnn | Proposed screen family | [Screen and navigation catalog](../05-experience/screen-and-navigation-catalog.md) |
| `PERM` | PERM-nnn | Permission record, same number as its INT | [Role-permission matrix](../09-security/role-permission-matrix.md) |
| `BC` | BC-nnn | Bounded context | [Bounded contexts](../06-architecture/bounded-contexts-and-service-boundaries.md) |
| `SVC` | SVC-nnn | Service responsibility | [Components and deployment](../06-architecture/system-components-and-deployment-view.md) |
| `BND` | BND-nnn | Boundary question | [Bounded contexts](../06-architecture/bounded-contexts-and-service-boundaries.md) |
| `ARC` | ARC-nnn | Architecture principle | [Architecture principles](../06-architecture/architecture-principles-and-design-approach.md) |
| `SEQ` | SEQ-AAA-nnn | Sequence view | [Architecture](../06-architecture/README.md) |
| `OP` | OP-AAA-nnn | Service operation: command, query, internal or integration (AAA is the service code) | [Service specifications](../06-architecture/services/README.md) |
| `EVT` | EVT-AAA-nnn | Event published by a service | [Service specifications](../06-architecture/services/README.md) |
| `MSG` | MSG-nnn | Notification message catalog entry | [Message catalog](../02-business/notification-message-catalog.md) |
| `ERR` | ERR-AAA-nnn | Error code (AAA is the service code, or CMN for shared codes) | [Error catalog](../07-data-and-contracts/error-catalog.md) |
| `NFR` | NFR-AAA-nnn | Proposed nonfunctional quality profile (AAA names the profile scope) | [Quality requirements](../11-operations/quality-requirements.md) |
| `ODN` | ODN-nnn | Unanswered owner choice with Proposed options | [Owner decisions](../13-delivery/owner-decisions-needed.md) |
| `CRF` | CRF-nnn | Static contract review finding | [Contract review](../13-delivery/contract-review-findings.md) |
| `AUD` | AUD-nnn | Documentation audit finding | [Audit](../13-delivery/documentation-audit-and-completion-plan.md) |

NFR-AAA-nnn is now registered for quality profiles. NFR-DEM identifies the demonstration profile; its new numerical targets remain Proposed. Existing Confirmed thresholds are referenced rather than replaced. Permission codes are names of the form `<service>.<operation>` in the [permission catalog](../07-data-and-contracts/permission-catalog.md), not numbered identifiers.

## Workflow specification template

Each business workflow (BW) specification in [journeys](../04-workflows/journeys/README.md) has these sections, numbered, in this order:

1. Purpose and scope
2. Actors
3. Preconditions
4. Trigger
5. Normal business flow
6. Decisions and alternative paths
7. Failure and recovery paths
8. Timers and deadlines
9. Manual-review points
10. Authorization and data exposure
11. Consistency and audit requirements
12. Resulting outcomes and handoffs
13. Notifications
14. Rules and verification cases
15. Business activity diagram
16. Review status and remaining design

Each journey has at least two planned verification cases, and every business rule is cited by at least one acceptance scenario. The validation report lists any that are not.

## Diagrams

| View | Used for | Mermaid type |
| --- | --- | --- |
| Activity | Every business workflow | flowchart |
| Sequence | Cross-service collaboration | sequenceDiagram |
| State | Business lifecycles | stateDiagram-v2 |

Each diagram under `04-workflows/diagrams` is a `.mmd` source with a rendered `.svg` beside it and a diagram identifier in the verification matrix. Architecture sequence views are embedded in their documents. A diagram that does not render is a defect.

## Validation

[`scripts/validate-docs.py`](../../scripts/validate-docs.py) checks the documentation set using only the Python standard library. Run it before committing documentation changes:

```bash
python -I scripts/validate-docs.py --write-report
```

It exits with an error when any structural check fails and rewrites the [validation report](../13-delivery/validation-report.md). Checks cover links and anchors, identifier definitions and sequences, stated counts, workflow package completeness, diagram pairs, headers, placeholders, stubs, orphan documents, month-only dates, technology neutrality and readiness-dashboard counts. Completeness gaps against this standard are reported separately and do not fail the run.

These are document checks. A passing report does not show that the rules are right, that the design is reviewed, or that any software works.
