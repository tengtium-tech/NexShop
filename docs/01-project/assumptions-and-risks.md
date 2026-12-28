# Assumptions and risks

Version 0.1 | October 2026 | Status: drafted; assumptions and constraints are taken from confirmed records, while risks and their ratings are proposed for review.

This register records what the documentation takes as given and what could prevent the project from meeting its confirmed goals. Assumptions and constraints cite their source and add no new policy. Risks are Proposed under the [documentation standard](documentation-standard.md): the project owner has not yet reviewed the ratings or mitigations, so none is a decision.

## Constraints

Constraints are confirmed decisions. They are listed so risks can be read against them.

| Constraint | Source |
| --- | --- |
| Strict $0 recurring budget; no paid resource or automatic billable overage | DEC-001 |
| Hosting must work without adding a payment card; suspension at free limits is accepted | DEC-119 |
| Shared product baseline is technology-neutral; each implementation branch owns its stack, providers and hosting | DEC-003, DEC-152 |
| Independently deployable services with service-owned data; no direct access to another service's private data | [Architecture principles](../06-architecture/architecture-principles-and-design-approach.md) |
| Required specifications are completed and reviewed before application coding | DEC-150 |
| The complete post-purchase scope (cancellation, refund, return, exchange) must not be silently removed | [Concept and discovery](concept-and-project-discovery.md) |
| Host-provided hostname for the first public demonstration | DEC-122 |
| The store represents the US market with USD pricing, synthetic customers and addresses, and a contiguous-US and DC destination boundary | [Concept and discovery](concept-and-project-discovery.md), FR-CHK-019 |
| One retailer sells all products; there are no independent sellers or marketplace payment allocation | [Concept and discovery](concept-and-project-discovery.md) |
| One stock location and no backorders in the first release | FR-INV-001 |
| Payments and shipping run in test or simulated mode, and test labels are never presented as usable postage | [Concept and discovery](concept-and-project-discovery.md) |
| Sales tax is an illustrative test rate, not a compliance claim | FR-CHK-016 |
| JSON service exchange with UBL 2.4 semantic alignment; no external EDI file transfer | DEC-143, DEC-144 |

## Assumptions

An assumption is taken as true without evidence in this repository. Confirmed scope is not an assumption and is listed under constraints above. If an assumption proves false, review the risks that cite it.

| ID | Assumption | Source | Check |
| --- | --- | --- | --- |
| ASM-001 | One person can conceive, document, manage and build the project within its scope | [Root README](../../README.md) | Unverified; see RSK-003 |
| ASM-002 | Free provider plans will remain available without a card for the duration of the project | VERIFY-001 through VERIFY-005 | Unverified; see RSK-001 |
| ASM-003 | A recruiter will wait up to the sixty-second startup target for a usable visit | OPEN-009 | Unverified; see RSK-002 |
| ASM-004 | Three concurrent visitors is a sufficient verification load for the public demo | OPEN-009 | Unverified; three is not an automatic cap |

## Risks

Impact and likelihood use High, Medium or Low and are Proposed ratings. Likelihood is the author's judgment given the evidence in the repository; no probability is measured.

| ID | Risk | Impact | Likelihood | Mitigation | Related |
| --- | --- | --- | --- | --- | --- |
| RSK-001 | A required hosting, data or messaging service needs a payment card or changes its free terms, so the demo cannot be hosted at $0 | High | Medium | Verify each candidate individually and together before commitment; exclude any candidate needing a card; keep providers branch-owned; run the deferred deployment proof early in implementation | VERIFY-001 to VERIFY-005, DEC-119, ASM-002 |
| RSK-002 | Free-tier sleep and cold starts exceed the sixty-second startup target | High | Medium | Define readiness probes and the measurement protocol; keep the truthful fallback overview while the backend wakes | OPEN-009, VERIFY-002, ASM-003 |
| RSK-003 | The scope (13 journeys, 10 services, full post-purchase) exceeds one person's capacity | High | High | Follow the M0 to M9 build order of DEC-176; DEC-150 stays system-wide, so the documentation gate is the main schedule risk; keep the full scope documented while phasing delivery | OPEN-010, ASM-001 |
| RSK-004 | Documentation volume and repeated status documents drift and delay the start of building | Medium | High | Keep the readiness dashboard as the single status summary; run the validation script before each commit; work in bounded batches | AUD-002, [Readiness dashboard](../13-delivery/readiness-dashboard.md) |
| RSK-005 | Unanswered business decisions stall the contracts and test cases that depend on them | High | Medium | The six policy groups were decided under DEC-171 to DEC-176; close or schedule the remaining OPEN items listed in the business review | OPEN-001 to OPEN-015, [Business review](../02-business/business-review-and-open-decisions.md) |
| RSK-006 | Without machine-readable contracts, different implementation branches diverge from the shared behavior | High | Medium | Write OpenAPI, event schemas and the data dictionary on the default branch before the second implementation starts | OPEN-016, GAP-EXP-008 |
| RSK-007 | Test payment, shipping or email providers are unavailable or behave differently from the documented behavior | Medium | Medium | Define provider-neutral ports with simulators and checked sample messages so a branch can swap providers | VERIFY-006, VERIFY-009, VERIFY-010 |
| RSK-008 | Visit isolation fails and one visitor sees or changes another visitor's data | High | Low | Enforce ownership in every service; add isolation and ownership tests to the verification plan; review the trust boundaries | BR-010, AS-004, [Security and trust boundaries](../06-architecture/security-and-trust-boundaries.md) |
| RSK-009 | Free quotas run out and the public demo is suspended while a recruiter is visiting | Medium | Medium | Accepted by DEC-119; show a truthful status and overview page; document quota behavior per branch | VERIFY-001 to VERIFY-005, OPEN-009 |
| RSK-010 | The semantic search runtime does not fit the free resources | Medium | Medium | Keep the labeled keyword fallback with hard constraints preserved; evaluate against a labeled query set | VERIFY-007, VERIFY-008, OPEN-008 |
| RSK-011 | The new architecture designs contain faults because they have not been reviewed | High | Medium | Run an independent review of the architecture package and record findings before contracts are frozen | [Architecture review](../06-architecture/architecture-review-and-completion.md) |
| RSK-012 | Discount, tax, rounding or exchange amounts are wrong in cases the existing worked examples do not cover (mixed-payment refunds, repeat exchanges, partial recovery) and no executed evidence exists for any of them | Medium | Medium | Map each worked example in the [money policies](../02-business/money-allocation-and-cancellation-policies.md) to a Planned scenario; write the missing examples once their policy is decided; execute them as fixtures during implementation | DEC-159 to DEC-164, GAP-EXP-004, OPEN-006, OPEN-014 |

## Review

Review this register when a verification result arrives, when a decision changes scope, and before each documentation baseline in the [changelog](documentation-changelog.md). Record a retired risk by marking it Superseded in a new row rather than deleting it.
