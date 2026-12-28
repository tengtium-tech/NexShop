# Coding gate checklist

Version 0.1 | October 2026 | Status: Drafted; records the owner sign-off of DEC-221 and reports no executed test.

DEC-150 requires the required specifications to be complete and reviewed before application coding. DEC-176 keeps that gate and orders the build as milestones M0 to M9. This page lists each required item, what "complete" means for it, what blocks it today and who must review it. The [readiness dashboard](readiness-dashboard.md) remains the single summary of status; this page adds the gate view and the dependencies.

**The gate is signed off by the owner (DEC-221), without an independent review.** The sign-off is the owner's decision. It does not make any item Reviewed by someone who did not write it. All thirty-four owner questions are answered (DEC-179 to DEC-195, DEC-197 to DEC-202, DEC-206 to DEC-211, DEC-216 to DEC-218, DEC-222 and DEC-223), and the owner closed the last review finding and accepted the three deferrals (DEC-219, DEC-220), so the blockers named in the rows are accepted by the owner as non-blocking for the demonstration. The deployment proof (milestone M1) is the first build step. Nothing here reports an executed test, a built service or a verified deployment.

## How to read the table

Status uses the [documentation standard](../01-project/documentation-standard.md) vocabulary and describes the document, not the software. "Complete" is the single test an independent reviewer would apply. Blocking identifiers are the OPEN records, deferred decisions and [contract review findings](contract-review-findings.md) that must be answered or closed before the row can be called complete. A row can have no blocker and still need review.

## Gate items

| Item | Status | Blocking identifiers | Complete means | Reviewer |
| --- | --- | --- | --- | --- |
| Business policy and rules | Partial | OPEN-001 to OPEN-015, several already narrowed by DEC-181 to DEC-195 | Every rule needed by a workflow is decided; no behavior-changing question stays OPEN; the rule register and the glossary agree | Owner |
| Workflows and verification cases | Drafted | Business review pending for BW-001 to BW-013 | Each journey is reviewed against the rules, and each has at least three Planned cases | Owner |
| Domain specifications | Partial | GAP-EXP-001 to GAP-EXP-009; OPEN items of each domain | Each domain states its requirements without an unresolved behavior-changing question | Owner |
| Service specifications | Drafted | Awaiting review; operations and events are Proposed | Boundary, records, operations, events, permissions and recovery agree with the contracts and the rules | Owner and implementation lead |
| API, event and error contracts | Proposed | None open; CRF-012 was settled by DEC-219 | No blocking finding remains open, an independent reviewer has read the contracts, and the catalogs agree with the OpenAPI and event files | Owner and implementation lead |
| Data dictionary and UBL mapping | Reviewed | DEC-186; DEC-219; OPEN-016 | The owner narrowed the scope in writing (DEC-219): semantic reference only, field notes are Proposed hints | Owner |
| Integration ports (payment, shipping, email) | Proposed | VERIFY-006, VERIFY-009, VERIFY-010; adapter algorithms are branch design (DEC-187) | The branch has verified what each free plan supports and has documented the adapter handoff | Owner and implementation lead |
| Security parameters and threat model | Drafted | OPEN-012; the request budgets (DEC-180) and the authenticator window (DEC-190) are deferred | Budgets and the authenticator window are decided where the baseline needs them, and a security reviewer has read the model | Owner and security reviewer |
| Privacy and data lifecycle | Drafted | Branch storage and backup behavior | The branch states how it meets the clocks of DEC-181 and the account procedure of DEC-182 | Owner |
| Quality requirements | Proposed | DEC-179 (adopt or amend after the M1 evidence); OPEN-009 | The numeric profiles are adopted or amended, with a measurement plan | Owner |
| Test strategy and traceability | Drafted | None known; every public operation has at least one TV case in the [coverage matrix](../12-traceability/operation-coverage-matrix.md), and none is executed | The mapping is reviewed by someone who did not write it | Owner and test lead |
| Screens and navigation | Partial | GAP-EXP-001 to GAP-EXP-009 | The screens for every journey have inputs, states and permissions; the full catalog is not required for the demo path | Owner and design reviewer |
| Sample data and search evaluation set | Drafted | None known | The seed data and search expectations are reviewed; the validator recomputes totals and expected results | Owner |
| Hosting and provider proof | Deferred | VERIFY-001 to VERIFY-010; milestone M1 | Real free-tier evidence for hosting, storage, messaging, the test providers and sleep behavior | Owner and implementation lead |
| Independent review of the whole baseline | Deferred | All rows above | Waived by the owner (DEC-221); not performed. A reviewer who did not write the documents has not read them | Owner |

## Order of work

1. The owner signed off the gate and waived the independent review (DEC-221).
2. Milestone M1 starts with the hosting proof on free plans with no payment card. Its evidence settles the deferred quality profiles and request budgets (DEC-179, DEC-180). The staff authenticator window is set by the branch (DEC-190).
3. Any later review finding becomes a review row, and any new question goes into the [owner decision queue](owner-decisions-needed.md).

## What this page does not do

It does not set a date, choose a technology, close an OPEN record or report an executed test. When a row changes, change the dashboard in the same edit.
