# Documentation standard

Version 1.0 | December 2026 | Status: first version.

This page says how a NexShop document is written, numbered and checked. The [documentation structure](06-documentation-structure.md) says which folder it belongs in.

## How to write a page

- **Write it as the reference.** Say how NexShop works, in the present tense. A developer must be able to build from it.
- **Say only what is true.** When the store cannot do something, the page says so in a plain sentence.
- **Use simple English.** Short sentences and everyday words. Explain a technical word the first time.
- **Say who does it.** Write "the customer", "operations staff" or "the Payments service", not "the user" or "the system".
- **Use the same word every time.** A payment gateway is always a "payment gateway", and a shipper is always a "shipper". The [glossary](../02-business/02-business-glossary.md) explains the business words.
- **Write each fact once.** Other pages link to it.
- **Do not name products.** Only the [cloud views](../06-architecture/cloud-views.md) name companies and products.

## The parts of a page

| Part | How it looks |
| --- | --- |
| Title | One title, in plain words |
| Header line | The version, the date and the status. Dates have a month and a year, but no day |
| Opening | Two or three sentences that say what the reader will learn |
| Body | Short sections, with tables for facts that belong together |
| Last line | **Next page**, or **Next folder** at the end of a folder |

The header line looks like this:

```text
Version 1.0 | December 2026 | Status: first version.
```

File names start with a number that shows the reading order. The `README.md` of a folder has no number. Git keeps the history of every page, and the [changelog](08-documentation-changelog.md) says what each version holds.

## Identifier register

Requirements, rules, workflows and other items have a fixed number, such as `BR-018`, so that pages and tests can point to them. A number never changes, and it is never used again for something else.

In the table, `nnn` is a number with three digits, `nn` is a number with two digits, and `AAA` is a short code for an area or a service. Each item is defined in one place.

| Prefix | Form | Meaning | Defined in |
| --- | --- | --- | --- |
| `DEC` | DEC-nnn | Business requirement | [Business requirements](03-decisions-and-open-questions.md) |
| `PQA` | PQA-nnn | Question about the shop, with its answer | [Questions and answers](02-questions-and-answers.md) |
| `OPEN` | OPEN-nnn | Big question, with a short answer | [Business requirements](03-decisions-and-open-questions.md) |
| `VERIFY` | VERIFY-nnn | Outside service that must be checked before use | [Business requirements](03-decisions-and-open-questions.md) |
| `ASM` | ASM-nnn | Assumption | [Assumptions and risks](04-assumptions-and-risks.md) |
| `RSK` | RSK-nnn | Risk | [Assumptions and risks](04-assumptions-and-risks.md) |
| `BR` | BR-nnn | Business rule | [Business rules](../02-business/04-business-rules.md) |
| `CAP` | CAP-nnn | Something the business can do | [Capability map](../02-business/03-business-capability-map.md) |
| `FR` | FR-AAA-nnn | Detailed requirement of one business area | [Domain specifications](../03-domains/README.md), [product specification](../02-business/01-product-specification.md) |
| `MSG` | MSG-nnn | Message to a customer | [Message catalog](../02-business/06-notification-message-catalog.md) |
| `BW` | BW-nnn | Business workflow | [Workflow catalog](../04-workflows/workflow-catalog.md) |
| `WF` | WF-AAA-nnn | Workflow inside one business area | [Domain specifications](../03-domains/README.md) |
| `LC` | LC-nnn | The states of one thing, such as an order | [Business lifecycles](../04-workflows/business-lifecycles.md) |
| `DG` | DG-AAA-nnn | Diagram of a workflow | [Verification matrix](../12-traceability/workflow-verification-matrix.md) |
| `INT` | INT-nnn | Something a role can do | [Role and interaction coverage](../05-experience/role-and-interaction-coverage.md) |
| `SCR` | SCR-nnn | Group of screens | [Screen and navigation catalog](../05-experience/screen-and-navigation-catalog.md) |
| `GAP-EXP` | GAP-EXP-nnn | Missing detail of a screen | [Role and interaction coverage](../05-experience/role-and-interaction-coverage.md) |
| `BC` | BC-nnn | Business area with one owner | [Bounded contexts](../06-architecture/bounded-contexts-and-service-boundaries.md) |
| `SVC` | SVC-nnn | Responsibility of a service | [Components and deployment](../06-architecture/system-components-and-deployment-view.md) |
| `BND` | BND-nnn | Question about a border between areas | [Bounded contexts](../06-architecture/bounded-contexts-and-service-boundaries.md) |
| `ARC` | ARC-nnn | Architecture principle | [Architecture principles](../06-architecture/architecture-principles-and-design-approach.md) |
| `SEQ` | SEQ-AAA-nnn | Order of steps between services | [Architecture](../06-architecture/README.md) |
| `OP` | OP-AAA-nnn | Request that a service accepts | [API catalog](../07-data-and-contracts/api-catalog.md) |
| `EVT` | EVT-AAA-nnn | Event that a service sends | [Event catalog](../07-data-and-contracts/event-catalog.md) |
| `ERR` | ERR-AAA-nnn | Error code | [Error catalog](../07-data-and-contracts/error-catalog.md) |
| `PERM` | PERM-nnn | Permission, with the same number as its INT | [Role-permission matrix](../09-security/role-permission-matrix.md) |
| `VC-BW` | VC-BW-nnn-nn | Test case of a business workflow | [Journey specifications](../04-workflows/journeys/README.md) |
| `AS` | AS-nnn | Example that shows a rule at work | [Acceptance scenarios](../10-testing/acceptance-scenarios.md) |
| `TV` | TV-AAA-nnn | Test case of one business area | [Domain specifications](../03-domains/README.md), [product specification](../02-business/01-product-specification.md) |
| `NFR` | NFR-AAA-nnn | Quality goal, such as speed | [Quality requirements](../11-operations/quality-requirements.md) |
| `ODN` | ODN-nnn | Choice for the owner of the project | [Owner decisions](../13-delivery/owner-decisions-needed.md) |
| `CRF` | CRF-nnn | Finding from a review of the contracts | [Contract review](../13-delivery/contract-review-findings.md) |
| `AUD` | AUD-nnn | Finding from a review of the documents | [Audit](../13-delivery/documentation-audit-and-completion-plan.md) |

A new kind of number must be added to this table first. The checking script reads the table, and it reports a number that is not defined.

## How to describe a workflow

Every [business workflow](../04-workflows/journeys/README.md) has the same 16 sections, so a reader always knows where to look:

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

Every workflow has at least two test cases.

## Pictures

- **Architecture and domain pages** use a picture file from the `images` folder. Every picture has a description in words, for people who cannot see it.
- **Workflow pages** use a diagram that is kept as text (`.mmd`), with a picture (`.svg`) made from it.
- **The text is the reference.** A picture helps to understand the text, and never adds a rule of its own.

## How the documents are checked

The script [`validate-docs.py`](../../scripts/validate-docs.py) checks all documents. Run it before every commit:

```bash
python -I scripts/validate-docs.py
```

It looks for broken links, numbers that are not defined, wrong header lines, product names in the wrong place, and counts that do not match. It also calculates the sample orders again, and compares the service descriptions with each other. Add `--write-report` to save the result as the [validation report](../13-delivery/validation-report.md).

The script checks that the documents agree with each other. It cannot check that they agree with the store. A person compares each page with the code.

**Next page:** [documentation changelog](08-documentation-changelog.md), what each version of the documents holds.
