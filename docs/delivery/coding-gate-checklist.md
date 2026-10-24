# Coding gate checklist

Version 0.1 | October 2026 | Status: Drafted; a status page that reviews, approves and confirms nothing.

DEC-150 requires the required specifications to be complete and reviewed before application coding. DEC-176 keeps that gate and orders the build as milestones M0 to M9. This page lists each required item, what "complete" means for it, what blocks it today and who must review it. The [readiness dashboard](readiness-dashboard.md) remains the single summary of status; this page adds the gate view and the dependencies.

**The gate is not met.** No item below is Reviewed. All thirty-two owner questions are answered (DEC-179 to DEC-195, DEC-197 to DEC-202, DEC-206 to DEC-211 and DEC-216 to DEC-218), so the remaining blockers are the open items and deferred choices named in each row, and the independent review. Nothing here reports an executed test, a built service or a verified deployment.

## How to read the table

Status uses the [documentation standard](../project/documentation-standard.md) vocabulary and describes the document, not the software. "Complete" is the single test an independent reviewer would apply. Blocking identifiers are the OPEN records, deferred decisions and [contract review findings](contract-review-findings.md) that must be answered or closed before the row can be called complete. A row can have no blocker and still need review.

## Gate items

| Item | Status | Blocking identifiers | Complete means | Reviewer |
| --- | --- | --- | --- | --- |
| Business policy and rules | Partial | OPEN-001 to OPEN-015, several already narrowed by DEC-181 to DEC-195 | Every rule needed by a workflow is decided; no behavior-changing question stays OPEN; the rule register and the glossary agree | Owner |
| Workflows and verification cases | Drafted | Business review pending for BW-001 to BW-013 | Each journey is reviewed against the rules, and each has at least three Planned cases | Owner |
| Domain specifications | Partial | GAP-EXP-001 to GAP-EXP-009; OPEN items of each domain | Each domain states its requirements without an unresolved behavior-changing question | Owner |
| Service specifications | Drafted | Awaiting review; operations and events are Proposed | Boundary, records, operations, events, permissions and recovery agree with the contracts and the rules | Owner and implementation lead |
| API, event and error contracts | Proposed | CRF-012 (blocking) | No blocking finding remains open, an independent reviewer has read the contracts, and the catalogs agree with the OpenAPI and event files | Owner and implementation lead |
| Data dictionary and UBL mapping | Partial | DEC-186; OPEN-016; CRF-012 | The field-level notes were reviewed and a semantic profile adopted, or the owner narrows the scope in writing | Owner |
| Integration ports (payment, shipping, email) | Proposed | VERIFY-006, VERIFY-009, VERIFY-010; adapter algorithms are branch design (DEC-187) | The branch has verified what each free plan supports and has documented the adapter handoff | Owner and implementation lead |
| Security parameters and threat model | Drafted | OPEN-012; the request budgets (DEC-180) and the authenticator window (DEC-190) are deferred | Budgets and the authenticator window are decided where the baseline needs them, and a security reviewer has read the model | Owner and security reviewer |
| Privacy and data lifecycle | Drafted | Branch storage and backup behavior | The branch states how it meets the clocks of DEC-181 and the account procedure of DEC-182 | Owner |
| Quality requirements | Proposed | DEC-179 (adopt or amend after the M1 evidence); OPEN-009 | The numeric profiles are adopted or amended, with a measurement plan | Owner |
| Test strategy and traceability | Drafted | None known; every public operation has at least one TV case in the [coverage matrix](../traceability/operation-coverage-matrix.md), and none is executed | The mapping is reviewed by someone who did not write it | Owner and test lead |
| Screens and navigation | Partial | GAP-EXP-001 to GAP-EXP-009 | The screens for every journey have inputs, states and permissions; the full catalog is not required for the demo path | Owner and design reviewer |
| Sample data and search evaluation set | Drafted | None known | The seed data and search expectations are reviewed; the validator recomputes totals and expected results | Owner |
| Hosting and provider proof | Deferred | VERIFY-001 to VERIFY-010; milestone M1 | Real free-tier evidence for hosting, storage, messaging, the test providers and sleep behavior | Owner and implementation lead |
| Independent review of the whole baseline | Not started | All rows above | A reviewer who did not write the documents has read them and recorded findings | Owner |

## Order of work

1. The owner reviews the changes, in particular the [contract and lifecycle decisions](../business/contract-and-lifecycle-decisions.md).
2. An independent reviewer reads the baseline and records findings. New findings become review rows, and new questions go into the [owner decision queue](owner-decisions-needed.md).
3. The deferred choices are settled when their evidence exists: the M1 hosting evidence, the request measurements and the field-level UBL review.
4. The owner marks the gate row by row. M1 then starts with the deployment proof.

## What this page does not do

It does not set a date, approve any row, choose a technology or close an OPEN record. When a row changes, change the dashboard in the same edit.
