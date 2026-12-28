# Decision application plans

Version 0.1 | October 2026 | Status: Applied; the owner chose the recommended option for every question and the changes listed for those options were made. The page stays as the method for later answers.

When the owner answers a question in the [owner decision queue](owner-decisions-needed.md), the answer touches several documents that must change together. This page says, for each question and option, which records change, which files are edited and whether a contract changes. It exists so that an answer can be applied in one pass and checked by the [validator](validation-report.md). It is not a decision, a recommendation or an instruction to implement.

## Steps that follow every answer

1. **Record the decision.** Add the next free DEC to the [decision register](../01-project/decisions-and-open-questions.md), the next PQA to the [questions and answers](../01-project/questions-and-answers.md), and narrow or close the OPEN record the question belongs to. Add a business rule (next free BR in the [rule register](../02-business/business-rules.md)) only when the answer is a rule. Take the next unused number in each register.
2. **Put the canonical text in one place.** Use the policy document nearest the subject, or a new section of the [remaining business policies](../02-business/remaining-business-policy-decision-batch.md). Other documents link to it and do not copy it.
3. **Close the queue row.** In the owner decision queue change the recommendation to "Answered by DEC-nnn" and keep the row. In the [contract review findings](contract-review-findings.md) change the matching row's Fixed column to Yes only after the contract or document change is made.
4. **Change the contracts together** when a contract changes. Edit the OpenAPI or schema JSON, the service specification table, the counts in the services index, and the generated catalogs including every "Counts:" line (API, permission, error, event, data dictionary). Add or change the coverage row in the [operation coverage matrix](../12-traceability/operation-coverage-matrix.md) when an operation is added or removed.
5. **Add verification cases.** Use the next free TV number in the domain document (the families currently end at: ACC 53, CAN 10, CAT 5, CHK 38, EXC 19, INV 12, NTF 12, RET 24, RFD 10, SHP 25, SRC 26), then cite it in the matrix. A case stays Planned.
6. **Update status pages.** Update the [readiness dashboard](readiness-dashboard.md), the [coding gate checklist](coding-gate-checklist.md) and the [changelog](../01-project/documentation-changelog.md). Run `python -I scripts/validate-docs.py --write-report` and fix every failure.

A new error or operation takes the next unused number in its own service (the shared ERR-CMN series for a shared error). A new public operation raises the totals in the services index (161 operations today) and in the API and permission catalogs (153 public today).

## Quality and security

| ODN | Option | Records | Files edited, in order | Contract change | Cases affected |
| --- | --- | --- | --- | --- | --- |
| ODN-001 | A adopt the profiles | DEC; PQA; OPEN-009 narrowed | [Quality requirements](../11-operations/quality-requirements.md) status and wording; [test strategy](../10-testing/test-strategy.md); dashboard | None | NFR-DEM-001 to 012 stay Planned |
| ODN-001 | B amend named targets | As A, plus the amended values | Edit the named NFR rows first, then as A | None | The named NFR rows |
| ODN-001 | C leave OPEN | None | Keep the Proposed wording; update the queue note only | None | None |
| ODN-002 | A adopt the budgets | DEC; PQA | [Threat model](../09-security/threat-model.md) budget table; add ERR-CMN-010 to the error list of OP-DEM-001, OP-CAT-001, OP-CAT-002, OP-CAT-004 and the named mutation operations in their OpenAPI files | Error references only (the code exists; the error count stays 90) | New TV in ACC for throttling; NFR-DEM-001 spacing text |
| ODN-002 | B revise budgets | As A with the revised values | Edit the three budget rows first, then as A | As A | As A |
| ODN-002 | C defer enforcement | None | Add the measurement note; no budget is adopted | None | None |
| ODN-011 | A purpose-bound receipts | DEC; PQA; BR | Contract conventions (command rules); [access service specification](../06-architecture/services/access.md); add the Operation-Id header to OP-ACC-002, 003, 004, 010 and 011 in `access.json`; add the replay rule to each result description | Yes: parameters on five operations; result description; no new operation | New TV in ACC for lost responses; coverage rows unchanged |
| ODN-011 | B documented exceptions | DEC; PQA | Contract conventions exception text; access specification; descriptions in `access.json` | Text only | New TV in ACC |
| ODN-011 | C defer | None | Keep the finding open; the five operations stay uncodeable | None | None |
| ODN-012 | A current step only | DEC; PQA; BR | Access domain document; descriptions of `authenticator_code` in `access.json` | Description only | New TV in ACC (code reuse) |
| ODN-012 | B bounded adjacent steps | As A with the tolerance | As A | Description only | As A |
| ODN-012 | C defer to the branch | None | Keep the OPEN note | None | None |

## Privacy and data lifecycle

| ODN | Option | Records | Files edited, in order | Contract change | Cases affected |
| --- | --- | --- | --- | --- | --- |
| ODN-003 | A adopt the clock and history package | DEC; PQA; BR; OPEN record if one applies | [Privacy and data lifecycle](../09-security/privacy-and-data-lifecycle.md); canonical policy text; retire and reconcile wording in the Access, Demonstration and owner specifications | None | New TV for purge eligibility |
| ODN-003 | B amend named clocks | As A with the new values | Edit the named clocks first, then as A | None | As A |
| ODN-003 | C defer protected history | None | Keep protected-record deletion blocked | None | None |
| ODN-004 | A controlled request procedure | DEC; PQA | Privacy document; Access domain document | None (no erase operation) | New TV in ACC |
| ODN-004 | B automatic inactivity retirement | DEC; PQA; BR; a chosen period | Privacy document; Access specification; a new internal Access operation (listed in the services index and the API catalog as internal) | Yes: one internal operation, so totals change | New TV; no public matrix row |
| ODN-004 | C leave unavailable | DEC; PQA | Privacy document; Access domain document | None | None |

## Contract inputs

| ODN | Option | Records | Files edited, in order | Contract change | Cases affected |
| --- | --- | --- | --- | --- | --- |
| ODN-005 | A fifteen minutes | DEC; PQA; BR; OPEN-006 narrowed | [Returns and exchanges](../03-domains/returns-and-exchanges.md); [open-input proposals](../07-data-and-contracts/open-input-proposals.md); `ExchangeQuote.valid_until` in `after-sales.json` (make it required and non-null); an expiry error only if ERR-AFT-007 does not cover it | Yes: field shape and description; the data dictionary field count is unchanged unless a field is added | New TV in EXC for quote expiry; screen SCR-015 |
| ODN-005 | B thirty minutes | As A with the value | As A | As A | As A |
| ODN-005 | C reprice at every acceptance | DEC; PQA | Same documents; keep the field nullable and state that null means no promised lifetime | Description only | New TV in EXC |
| ODN-006 | A ten minutes or source expiry | DEC; PQA; BR; OPEN-007 narrowed | [Shipping and fulfillment](../03-domains/shipping-and-fulfillment.md); add a validity timestamp to the delivery quote schema in `fulfillment.json` and the checkout terms in `ordering-and-promotions.json`; service tables | Yes: new field in two documents; field counts change in the data dictionary | New TV in SHP; SCR-008 |
| ODN-006 | B fifteen minutes | As A with the value | As A | As A | As A |
| ODN-006 | C fresh quote at confirmation | DEC; PQA | Same documents; OP-ORD-003 always revalidates; no new field | Description only | New TV in SHP and CHK |
| ODN-007 | A clear at readiness, unchanged revision only | DEC; PQA; BR | Basket and checkout domain documents; add the basket revision to `BasketReleaseRequest` in `basket.json`; ordering specification | Yes: one request field; data dictionary count changes | New TV in ACC and CHK |
| ODN-007 | B subtract quantities | As A | As A, but the request carries the accepted quantities instead | Yes: request shape | As A |
| ODN-007 | C keep the basket | DEC; PQA | Remove OP-BSK-008 or reduce it to an explicit clear; update the basket specification | Yes: operation removed or changed; totals and matrix change | New TV; matrix row removed |
| ODN-013 | A baseline browsing then visit context | DEC; PQA; BR | Access and catalog specifications; make security optional on OP-CAT-001, 002, 004 in `catalog-and-discovery.json`; conventions text on visit binding | Yes: security metadata | New TV in ACC and SRC |
| ODN-013 | B visit before all reads | As A | As A, with required visitor security | Yes: security metadata | As A |
| ODN-013 | C separate immutable public catalog | DEC; PQA; BR | Catalog specification; add the baseline description; no security change | Description only | New TV in CAT |
| ODN-014 | A set the total | DEC; PQA | Basket specification and screen details; summaries in `basket.json` | Description only | New TV in ACC |
| ODN-014 | B interpret as an increment | DEC; PQA | As A, and rename the request field to a delta | Yes: request field renamed | As A |
| ODN-014 | C separate add and set commands | DEC; PQA | Add a new Basket operation; services index; catalogs; matrix | Yes: one public operation, so totals change | New TV; new matrix row |
| ODN-016 | A move committed to shipped once | DEC; PQA; BR | [Inventory specification](../06-architecture/services/inventory.md) balance equation; `ProgressionRequest` and `StockView` in `inventory.json` | Yes: stock view fields | New TV in INV and SHP |
| ODN-016 | B separate physical balance | As A with a new balance | As A | Yes: new fields | As A |
| ODN-016 | C defer | None | Keep the OPEN item; M6 cannot start | None | None |
| ODN-017 | A add the service caller | DEC; PQA | Fulfillment specification caller column; add `serviceAuth` to OP-FUL-001 in `fulfillment.json`; permission metadata | Yes: security metadata | New TV in SHP |
| ODN-017 | B visitor only | DEC; PQA | Fulfillment specification text only | None | None |
| ODN-017 | C separate service operation | DEC; PQA | Add a new Fulfillment operation, specification, catalogs and matrix | Yes: one public operation | New TV; new matrix row |

## Callbacks, errors and sharing

| ODN | Option | Records | Files edited, in order | Contract change | Cases affected |
| --- | --- | --- | --- | --- | --- |
| ODN-009 | A authenticated adapter handoff | DEC; PQA; BR | [Integration ports](../07-data-and-contracts/integration-ports.md); contract conventions security section (a fifth scheme); security entries of OP-PAY-004, OP-FUL-008 and OP-NTF-008 | Yes: security scheme and three operations | New TV for forged handoff |
| ODN-009 | B service verifies the original signature | DEC; PQA; BR | Ports; add the raw signature evidence to the three callback request schemas | Yes: three request shapes; field counts change | As A |
| ODN-009 | C defer callbacks | None | Keep the finding open; the three operations cannot be coded | None | None |
| ODN-010 | A shared invalid-callback error | DEC; PQA | Error catalog (the next unused shared error number); change the error lists of OP-FUL-008 and OP-NTF-008 | Yes: one error, so the error count rises | New TV |
| ODN-010 | B broaden ERR-PAY-009 | DEC; PQA | Error catalog meaning and rule reference | Text only | None |
| ODN-010 | C service-specific errors | DEC; PQA | Error catalog (the next unused Fulfillment and Notifications error numbers); the two operations | Yes: two errors | New TV |
| ODN-015 | A customer outcome projection | DEC; PQA; BR | Payments specification; a new schema and either a new operation or a split of OP-PAY-012 in `payments.json`; PERM-029 trace | Yes: new schema, possibly a new operation | New TV in RFD |
| ODN-015 | B field-level access table | DEC; PQA | Payments specification table; field annotations | Annotations only | New TV |
| ODN-015 | C progress through the order page only | DEC; PQA | Remove customer access from OP-PAY-012; customer progress comes from the order and case reads | Yes: security metadata | None |

## Mapping

| ODN | Option | Records | Files edited, in order | Contract change | Cases affected |
| --- | --- | --- | --- | --- | --- |
| ODN-008 | A retain notes and review | DEC; PQA; OPEN-016 narrowed | [UBL mapping review](../07-data-and-contracts/ubl-mapping-review.md) status and dispositions | None | AS-030 and TV-DAT-001 stay Planned |
| ODN-008 | B revise named mappings | As A | Edit the `x-ubl` notes in the named JSON files, then the data dictionary text by hand; counts stay the same | Annotations only | As A |
| ODN-008 | C narrow the scope | DEC; PQA | Product specification requirement text (owner approval needed), data dictionary note, mapping review | None | AS-030 and TV-DAT-001 wording |

## Cross-cutting checks after any answer

- Every identifier referenced exists, and every sequence is still contiguous (validator V03 and V05).
- Operation and event counts agree across the specifications, OpenAPI files and catalogs (V19, V27 to V31).
- The coverage matrix lists each public operation once (V34).
- Queue rows still have lettered options and a recommendation, and findings still name their severity (V33).
- No table has a blank line or a column mismatch (V32).

## What was applied

The owner answered all seventeen questions with the recommended option, so the rows for those options were carried out. A few details differ from the plan above:

- **Exchange quote validity (DEC-183):** the existing "quote no longer valid" error now also covers an expired quote, so no new error was added. `valid_until` became required.
- **Delivery choice validity (DEC-184):** the delivery quote already carried a validity timestamp. The checkout choice gained one, and the choice validation result reports the validity and whether it has expired.
- **Callbacks (DEC-187, DEC-188):** the new security scheme replaced the provider signature scheme on the three callback operations, because the provider signature is checked by the adapter. One shared error, ERR-CMN-011, was added.
- **Lost responses (DEC-189):** the five commands gained an operation identity and a recorded-outcome response that never repeats a secret.
- **Refund outcome view (DEC-193):** a new operation, OP-PAY-019, serves the customer; OP-PAY-012 became staff-only.
- **Deferred answers (DEC-179, DEC-180, DEC-186, DEC-190):** only the decision records and status text changed. DEC-219 and DEC-220 later narrowed the UBL scope and accepted three of these deferrals as non-blocking.

## Follow-up answers (ODN-018 to ODN-023)

An independent contract comparison raised six more questions. The owner chose the recommended option for each, and the changes were made the same way:

- **Customer funding detail (DEC-197):** the exchange quote no longer carries payment identifiers or funding lines.
- **Lost activation response (DEC-198):** a repeat activation returns a redacted outcome, and the recovery next step offers factor recovery.
- **Allocation results (DEC-199):** wording only; allocation lines stay the original intent and the stock view carries shipped totals.
- **Product-page add (DEC-200):** wording only; the page computes the total and submits it with the revision.
- **Fulfillment identity (DEC-201):** the fulfillment order gained its own identifier, kind and case, and the queue, packing and shipment operations use it.
- **Returned non-saleable units (DEC-202):** stock adjustments gained a return-receipt kind and an on-hand change, and a non-saleable hold points to its receipt entry.

## Second independent review (ODN-024 to ODN-029)

A second independent review raised six more questions. The owner chose the recommended option for five and a different option for the receipt question (ODN-027), and the changes were made the same way:

- **Repeat sign-out (DEC-206):** the operation no longer promises a second success response; the not-signed-in answer counts as signed out.
- **Persona sign-out (DEC-207):** the visit now reports whether a persona session is active, separately from the visit grant.
- **Saved address updates (DEC-208):** saved addresses gained a revision, and one new guarded update operation (OP-ACC-026) was added; removal is guarded too.
- **Receipt availability (DEC-209):** the receipt has its own not-available error and lists only committed and completed facts.
- **Staff order lookup (DEC-210):** the status filter was removed, and exactly one of reference or email is required.
- **Store overview counting (DEC-211):** descriptions only; the counts are UTC acceptance cohorts with current states.

## Two small defaults (DEC-212 and DEC-213)

The owner settled two defaults in conversation: no saved address is ever the default automatically (DEC-212), and the low-stock warning starts at five saleable units (DEC-213). Only descriptions changed in the contracts, and one test case was added.

## Last should-fix findings (DEC-214 and DEC-215)

The owner chose to narrow the catalog management promise (DEC-214) and to add a case timeline (DEC-215). The timeline is a new field on the case result, and the case also reports its inspection result. Three other findings were wording fixes: the stock read is not anonymous, the visit token wording now covers normal accounts, and the Access specification names the controlled account-retirement procedure.

## Third review (DEC-216 and DEC-217)

A third review found nine issues (CRF-065 to CRF-073). Seven were fixed without a decision: the screens, wireframes and journeys now cover the added capabilities, stale counts were corrected and are now checked, the missing not-found error and the empty address update were closed, and the packing and delivery events now name the parcel kind. The owner settled the other two: keep the receipt names and add a glossary entry (DEC-216), and add a closed step and a held state to the order timeline (DEC-217).
