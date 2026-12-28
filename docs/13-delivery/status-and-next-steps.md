# Status and next steps

Version 0.1 | October 2026 | Status: Drafted; a hand-off page that restates where the work stands and adds no policy.

This page lets anyone resume the documentation work without the history of how it got here. The [readiness dashboard](readiness-dashboard.md) remains the single summary of status; this page adds the working agreements, the order of work and the practical details that the dashboard does not hold. Update it whenever a step below is finished.

## Where the work stands

The project is documentation only. The business baseline, thirteen workflows, ten service specifications and Proposed machine-readable contracts for all ten services are written, and the owner has answered every open question. Nothing is built, nothing is deployed and no test has been executed.

| Layer | State today |
| --- | --- |
| Business rules and decisions | 100 rules (BR-001 to BR-100) and 239 decisions (DEC-001 to DEC-239). All thirty-four questions of the owner queue are answered (DEC-179 to DEC-195, DEC-197 to DEC-202, DEC-206 to DEC-211, DEC-216 to DEC-218, DEC-222 and DEC-223), DEC-196 adds seven missing actor features, DEC-203 to DEC-205 add the customer order timeline and receipt confirmation, DEC-212 and DEC-213 fix two small defaults, DEC-214 and DEC-215 settle product history and the customer case timeline, DEC-219 narrows the UBL scope, DEC-220 accepts three deferrals and DEC-221 signs off the gate, DEC-222 settles grouped returns and DEC-223 the promotion edit fields, DEC-226 opens the store overview to operations and DEC-227 has the shipper's courier accept and deliver demo parcels, DEC-228 adds the out for delivery step and the estimated delivery, DEC-229 adds the buyer drop-off or courier pickup of a return, DEC-230 adds the return warehouses the administrator keeps, DEC-231 replaces a confirmed faulty item while it is in stock, DEC-232 lets an administrator choose the payment provider, DEC-233 shows the messages exchanged with payment providers and delivery companies, DEC-234 shows the payment provider in the fulfillment list, and DEC-235 and DEC-236 add the customer section for staff |
| Service specifications | Ten services with 199 operations (191 public, 8 internal) and 35 events, all Proposed |
| Contracts | Ten OpenAPI 3.1 files, 35 event schemas, 102 error codes, permission and event catalogs, data dictionary |
| Quality, security, privacy, tests | Proposed quality profiles, a threat model, a privacy draft, a test strategy and an operation coverage matrix in which every public operation has at least one TV case |
| Screens | Demonstration-path screen details, wireframes and a guided demo script; the full screen catalog is still Partial |
| Validation | 35 structural checks, all passing; see the [validation report](validation-report.md) |

The owner signed off the gate in DEC-150 (DEC-221) and waived the independent review, so no review by someone who did not write the documents has happened. The [coding gate checklist](coding-gate-checklist.md) lists each item and what the owner accepted as non-blocking.

## Working agreements

- Changes stay uncommitted until the owner asks for a commit. Nothing has been pushed.
- Nothing is Confirmed unless the owner decides it. Proposals stay Proposed, and unanswered questions stay OPEN or go into the [owner decision queue](owner-decisions-needed.md) as the next ODN number.
- No document names an AI tool, and commit messages carry no attribution lines.
- The shared baseline names no technology, vendor or provider. Those belong to the implementation branch (DEC-152).
- Scope stays proportionate to a portfolio demonstration with a strict $0 budget. Do not add enterprise-grade material for its own sake.
- One authoritative location per fact. Link to it; do not copy it.

## How to check the work

Run the validator after every change and fix every failure before moving on. Do not weaken or remove a check.

```bash
python -I scripts/validate-docs.py --write-report
```

It must end with "Overall: PASS". The validator treats an identifier that does not exist yet as an error, so write "the next unused number" rather than a future identifier. A table with a blank line inside it or a row with the wrong column count also fails.

The contract JSON and the catalogs are maintained by hand. A contract change must update together: the OpenAPI or schema file, the matching catalog with its "Counts:" lines, the service specification table, the counts in the [services index](../06-architecture/services/README.md) and, for a new or removed public operation, the [coverage matrix](../12-traceability/operation-coverage-matrix.md). The [decision application plans](decision-application-plans.md) describe the method that was used for the seventeen answers.

## What is still open

The owner decisions are answered, but some answers defer a choice, and some work is not started.

- **Deferred by decision:** the quality profiles wait for the hosting evidence of milestone M1 (DEC-179), the request budgets wait for measurement (DEC-180), the staff authenticator window belongs to the branch security profile (DEC-190), and all three are accepted as non-blocking (DEC-220). The field-level UBL notes are Proposed hints with no review required (DEC-219).
- **Findings:** none open. The 73 [contract review findings](contract-review-findings.md) are all fixed or settled; CRF-012 was settled by the owner narrowing the UBL scope (DEC-219).
- **Open business items:** the OPEN records in the [decision register](../01-project/decisions-and-open-questions.md) that no answer closed, and GAP-EXP-001 to GAP-EXP-009 for screens beyond the demonstration path. The owner plans to have a prototype drafted for every user role, which would cover these screens; its output needs review against the repo before use.
- **Waived or not started:** the independent review of the whole baseline is waived (DEC-221). The deployment proof (milestone M1, Deferred) is the first build step and must stay free with no payment card.

## Next steps, in order

1. Start milestone M1: prove the hosting in the implementation branch (DEC-176), within the limits of DEC-225 for the backend services and free with no payment card for everything else.
2. Use the M1 evidence to adopt or amend the quality profiles and request budgets (DEC-179, DEC-180).
3. Review the drafted prototype for each user role against the repo before using it for the screens beyond the demonstration path.
4. Follow the build order of DEC-176, and record any new finding or question as a CRF or ODN row.

## Where things are

| Need | Location |
| --- | --- |
| Overall status | [Readiness dashboard](readiness-dashboard.md) |
| Gate view with blockers | [Coding gate checklist](coding-gate-checklist.md) |
| The seventeen answers | [Contract and lifecycle decisions](../02-business/contract-and-lifecycle-decisions.md) |
| The questions and options | [Owner decisions needed](owner-decisions-needed.md) |
| What an answer changes | [Decision application plans](decision-application-plans.md) |
| Contract problems found | [Contract review findings](contract-review-findings.md) |
| Operation to test trace | [Operation coverage matrix](../12-traceability/operation-coverage-matrix.md) |
| Conventions and identifiers | [Documentation standard](../01-project/documentation-standard.md) |
| History of changes | [Documentation changelog](../01-project/documentation-changelog.md) |
| Recruiter-facing summary | [Portfolio overview](../01-project/portfolio-overview.md) |
