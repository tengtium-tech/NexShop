# Status and next steps

Version 0.1 | October 2026 | Status: Drafted; a hand-off page that restates where the work stands and adds no policy.

This page lets anyone resume the documentation work without the history of how it got here. The [readiness dashboard](readiness-dashboard.md) remains the single summary of status; this page adds the working agreements, the order of work and the practical details that the dashboard does not hold. Update it whenever a step below is finished.

## Where the work stands

The project is documentation only. The business baseline, thirteen workflows, ten service specifications and Proposed machine-readable contracts for all ten services are written, and the owner has answered every open question. Nothing is built, nothing is deployed and no test has been executed.

| Layer | State today |
| --- | --- |
| Business rules and decisions | 85 rules (BR-001 to BR-085) and 218 decisions (DEC-001 to DEC-218). All thirty-two questions of the owner queue are answered (DEC-179 to DEC-195, DEC-197 to DEC-202, DEC-206 to DEC-211 and DEC-216 to DEC-218), DEC-196 adds seven missing actor features, DEC-203 to DEC-205 add the customer order timeline and receipt confirmation, DEC-212 and DEC-213 fix two small defaults, and DEC-214 and DEC-215 settle product history and the customer case timeline |
| Service specifications | Ten services with 175 operations (167 public, 8 internal) and 34 events, all Proposed |
| Contracts | Ten OpenAPI 3.1 files, 34 event schemas, 95 error codes, permission and event catalogs, data dictionary |
| Quality, security, privacy, tests | Proposed quality profiles, a threat model, a privacy draft, a test strategy and an operation coverage matrix in which every public operation has at least one TV case |
| Screens | Demonstration-path screen details, wireframes and a guided demo script; the full screen catalog is still Partial |
| Validation | 35 structural checks, all passing; see the [validation report](validation-report.md) |

The gate in DEC-150 (specifications complete and reviewed before coding) is **not met**. The [coding gate checklist](coding-gate-checklist.md) lists each item and its blockers.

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

The contract JSON and the catalogs are maintained by hand. A contract change must update together: the OpenAPI or schema file, the matching catalog with its "Counts:" lines, the service specification table, the counts in the [services index](../architecture/services/README.md) and, for a new or removed public operation, the [coverage matrix](../traceability/operation-coverage-matrix.md). The [decision application plans](decision-application-plans.md) describe the method that was used for the seventeen answers.

## What is still open

The owner decisions are answered, but some answers defer a choice, and some work is not started.

- **Deferred by decision:** the quality profiles wait for the hosting evidence of milestone M1 (DEC-179), the request budgets wait for measurement (DEC-180), the staff authenticator window belongs to the branch security profile (DEC-190), and the field-level UBL notes stay Proposed until they are reviewed (DEC-186).
- **Finding still open:** one of the 73 [contract review findings](contract-review-findings.md), CRF-012 (the field-level UBL review), which blocks coding and waits for the review itself.
- **Open business items:** the OPEN records in the [decision register](../project/decisions-and-open-questions.md) that no answer closed, and GAP-EXP-001 to GAP-EXP-009 for screens beyond the demonstration path.
- **Not started:** an independent review of the whole baseline, a full comparison of the field notes against the external UBL standard, and the deployment proof (milestone M1, Deferred).

## Next steps, in order

1. The owner reviews the changes, in particular the [contract and lifecycle decisions](../business/contract-and-lifecycle-decisions.md), the seven capabilities added under DEC-196, the changed contracts and the [coverage matrix](../traceability/operation-coverage-matrix.md) (its mapping from operations to test cases is a judgment).
2. An independent reviewer who did not write the documents reads the baseline and records findings. New findings become CRF rows, and new owner questions become ODN rows.
3. The owner reviews the deferred items when their evidence exists: the M1 hosting evidence for the quality profiles and request budgets, and the field-level UBL review.
4. The owner marks the gate checklist row by row. The deployment proof (milestone M1) then starts the build order of DEC-176.

## Where things are

| Need | Location |
| --- | --- |
| Overall status | [Readiness dashboard](readiness-dashboard.md) |
| Gate view with blockers | [Coding gate checklist](coding-gate-checklist.md) |
| The seventeen answers | [Contract and lifecycle decisions](../business/contract-and-lifecycle-decisions.md) |
| The questions and options | [Owner decisions needed](owner-decisions-needed.md) |
| What an answer changes | [Decision application plans](decision-application-plans.md) |
| Contract problems found | [Contract review findings](contract-review-findings.md) |
| Operation to test trace | [Operation coverage matrix](../traceability/operation-coverage-matrix.md) |
| Conventions and identifiers | [Documentation standard](../project/documentation-standard.md) |
| History of changes | [Documentation changelog](../project/documentation-changelog.md) |
| Recruiter-facing summary | [Portfolio overview](../project/portfolio-overview.md) |
