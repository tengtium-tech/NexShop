# Workflow verification matrix

Version 1.0 | December 2026 | Status: first version.

This page shows what belongs together: a workflow, its rules, its test cases and its pictures. Use it when something changes. If a rule changes, look for its number here to find the workflows and test cases to read again.

## Workflows

Each row connects one [workflow](../04-workflows/journeys/README.md) to its business rules, acceptance scenarios, test cases, picture and lifecycles. The test cases describe what must be true. They are not test results. The [acceptance scenarios](../10-testing/acceptance-scenarios.md) say how each one is checked.

| Workflow | Rules | Acceptance scenarios | Test cases | Picture | Lifecycles |
| --- | --- | --- | --- | --- | --- |
| [BW-001](../04-workflows/journeys/bw-001.md) | BR-009, BR-010, BR-011, BR-044, BR-065, BR-075 | AS-001, AS-003, AS-004, AS-005, AS-029 | VC-BW-001-01, VC-BW-001-02, VC-BW-001-03, VC-BW-001-04 | [DG-BW-001](../04-workflows/images/bw-001-flow.png) | LC-001 |
| [BW-002](../04-workflows/journeys/bw-002.md) | BR-005, BR-006, BR-007, BR-010, BR-063, BR-074, BR-097 | AS-006, AS-031 | VC-BW-002-01, VC-BW-002-02, VC-BW-002-03, VC-BW-002-04 | [DG-BW-002](../04-workflows/images/bw-002-flow.png) | LC-002 |
| [BW-003](../04-workflows/journeys/bw-003.md) | BR-007, BR-008, BR-010, BR-024, BR-047, BR-048, BR-049, BR-055, BR-063, BR-080, BR-085, BR-091, BR-092, BR-094, BR-095, BR-096, BR-100, BR-102, BR-103, BR-107, BR-111, BR-112, BR-116, BR-118, BR-119 | AS-007, AS-015, AS-033, AS-034, AS-035, AS-036, AS-038 | VC-BW-003-01, VC-BW-003-02, VC-BW-003-03, VC-BW-003-04 | [DG-BW-003](../04-workflows/images/bw-003-flow.png) | LC-002, LC-012 |
| [BW-004](../04-workflows/journeys/bw-004.md) | BR-003, BR-012, BR-013, BR-014, BR-068, BR-103, BR-104, BR-105 | AS-002, AS-008, AS-034 | VC-BW-004-01, VC-BW-004-02, VC-BW-004-03, VC-BW-004-04 | [DG-BW-004](../04-workflows/images/bw-004-flow.png) | None |
| [BW-005](../04-workflows/journeys/bw-005.md) | BR-014, BR-015, BR-016, BR-072, BR-076, BR-098, BR-112 | AS-009 | VC-BW-005-01, VC-BW-005-02, VC-BW-005-03, VC-BW-005-04 | [DG-BW-005](../04-workflows/images/bw-005-flow.png) | LC-003 |
| [BW-006](../04-workflows/journeys/bw-006.md) | BR-016, BR-017, BR-018, BR-019, BR-020, BR-021, BR-022, BR-023, BR-025, BR-050, BR-051, BR-053, BR-055, BR-071, BR-072, BR-073, BR-079, BR-084, BR-091, BR-098, BR-103, BR-104, BR-105, BR-106, BR-107, BR-108, BR-109, BR-110, BR-112, BR-114, BR-115, BR-117 | AS-010, AS-011, AS-012, AS-013, AS-014, AS-015, AS-031, AS-032, AS-035 | VC-BW-006-01, VC-BW-006-02, VC-BW-006-03, VC-BW-006-04 | [DG-BW-006](../04-workflows/images/bw-006-flow.png) | LC-004, LC-005, LC-006, LC-012 |
| [BW-007](../04-workflows/journeys/bw-007.md) | BR-025, BR-026, BR-027, BR-071, BR-073, BR-078, BR-082, BR-083, BR-086, BR-087, BR-088, BR-093 | AS-016, AS-017, AS-032, AS-039 | VC-BW-007-01, VC-BW-007-02, VC-BW-007-03, VC-BW-007-04 | [DG-BW-007](../04-workflows/images/bw-007-flow.png) | LC-007 |
| [BW-008](../04-workflows/journeys/bw-008.md) | BR-027, BR-028, BR-029, BR-040, BR-050, BR-052, BR-066, BR-099, BR-106, BR-110, BR-113 | AS-017, AS-018, AS-032, AS-040 | VC-BW-008-01, VC-BW-008-02, VC-BW-008-03, VC-BW-008-04, VC-BW-008-05 | [DG-BW-008](../04-workflows/images/bw-008-flow.png) | LC-004, LC-007, LC-010 |
| [BW-009](../04-workflows/journeys/bw-009.md) | BR-030, BR-031, BR-032, BR-033, BR-034, BR-035, BR-040, BR-056, BR-057, BR-060, BR-062, BR-081, BR-089, BR-090, BR-113, BR-119 | AS-019, AS-020, AS-021, AS-022, AS-032 | VC-BW-009-01, VC-BW-009-02, VC-BW-009-03, VC-BW-009-04 | [DG-BW-009](../04-workflows/images/bw-009-flow.png) | LC-008, LC-010 |
| [BW-010](../04-workflows/journeys/bw-010.md) | BR-032, BR-036, BR-037, BR-038, BR-039, BR-040, BR-054, BR-067, BR-070, BR-113 | AS-023, AS-024, AS-025, AS-032 | VC-BW-010-01, VC-BW-010-02, VC-BW-010-03, VC-BW-010-04, VC-BW-010-05, VC-BW-010-06 | [DG-BW-010](../04-workflows/images/bw-010-flow.png) | LC-008, LC-009, LC-010 |
| [BW-011](../04-workflows/journeys/bw-011.md) | BR-040, BR-041, BR-042, BR-061, BR-062, BR-082 | AS-027, AS-032 | VC-BW-011-01, VC-BW-011-02, VC-BW-011-03, VC-BW-011-04 | [DG-BW-011](../04-workflows/images/bw-011-flow.png) | LC-007, LC-010 |
| [BW-012](../04-workflows/journeys/bw-012.md) | BR-020, BR-021, BR-029, BR-034, BR-038, BR-040, BR-042, BR-067, BR-069, BR-077, BR-079, BR-115, BR-116 | AS-018, AS-021, AS-025, AS-026, AS-027, AS-032, AS-036 | VC-BW-012-01, VC-BW-012-02, VC-BW-012-03, VC-BW-012-04 | [DG-BW-012](../04-workflows/images/bw-012-flow.png) | LC-010 |
| [BW-013](../04-workflows/journeys/bw-013.md) | BR-010, BR-043, BR-058, BR-059, BR-064, BR-092, BR-101, BR-102, BR-120, BR-121, BR-122, BR-123, BR-124 | AS-028, AS-032, AS-037, AS-038 | VC-BW-013-01, VC-BW-013-02, VC-BW-013-03, VC-BW-013-04 | [DG-BW-013](../04-workflows/images/bw-013-flow.png) | LC-011 |

## Rules for the whole store

Five rules belong to no single workflow, because they are true everywhere.

| Rule | What it says |
| --- | --- |
| BR-001 | Running the store costs nothing |
| BR-002 | One store, made-up products and test payments |
| BR-004 | The rules stay the same with any technology |
| BR-045 | The rules and workflows come before the technical design |
| BR-046 | Business words have one meaning everywhere |

## Tasks in the domain pages

The [domain pages](../03-domains/README.md) describe smaller tasks. This table shows the workflow that each one belongs to.

| Task | What happens | Workflow | Domain page |
| --- | --- | --- | --- |
| WF-ACC-006 | Try the staff roles | [BW-001](../04-workflows/journeys/bw-001.md) | [Access and identity](../03-domains/02-access-and-identity.md) |
| WF-ACC-003 | Register and sign in as a customer | [BW-002](../04-workflows/journeys/bw-002.md) | [Access and identity](../03-domains/02-access-and-identity.md) |
| WF-ACC-004 | Get back into an account | [BW-002](../04-workflows/journeys/bw-002.md) | [Access and identity](../03-domains/02-access-and-identity.md) |
| WF-ACC-007 | Work as staff, each in their role | [BW-003](../04-workflows/journeys/bw-003.md) | [Access and identity](../03-domains/02-access-and-identity.md) |
| WF-ACC-008 | Give somebody staff access | [BW-003](../04-workflows/journeys/bw-003.md) | [Access and identity](../03-domains/02-access-and-identity.md) |
| WF-CAT-001 | Look at a product and choose an option | [BW-004](../04-workflows/journeys/bw-004.md) | [Catalog and inventory](../03-domains/03-catalog-and-inventory.md) |
| WF-INV-001 | See how many units can be sold | [BW-004](../04-workflows/journeys/bw-004.md) | [Catalog and inventory](../03-domains/03-catalog-and-inventory.md) |
| WF-SRC-001 | Search with a sentence and filters | [BW-004](../04-workflows/journeys/bw-004.md) | [Search](../03-domains/04-search-and-discovery.md) |
| WF-SRC-003 | Nothing matches | [BW-004](../04-workflows/journeys/bw-004.md) | [Search](../03-domains/04-search-and-discovery.md) |
| WF-ACC-001 | Look around and fill a basket | [BW-005](../04-workflows/journeys/bw-005.md) | [Access and identity](../03-domains/02-access-and-identity.md) |
| WF-CHK-001 | Place an order and pay | [BW-006](../04-workflows/journeys/bw-006.md) | [Checkout and payments](../03-domains/05-checkout-and-payments.md) |
| WF-CHK-003 | Order again after a declined payment | [BW-006](../04-workflows/journeys/bw-006.md) | [Checkout and payments](../03-domains/05-checkout-and-payments.md) |
| WF-INV-002 | Hold units for an order | [BW-006](../04-workflows/journeys/bw-006.md) | [Catalog and inventory](../03-domains/03-catalog-and-inventory.md) |
| WF-INV-003 | Free the units, or take them off the count | [BW-006](../04-workflows/journeys/bw-006.md) | [Catalog and inventory](../03-domains/03-catalog-and-inventory.md) |
| WF-SHP-001 | Choose the delivery | [BW-006](../04-workflows/journeys/bw-006.md) | [Shipping and fulfillment](../03-domains/06-shipping-and-fulfillment.md) |
| WF-SHP-002 | Pack, hand over and deliver a parcel | [BW-007](../04-workflows/journeys/bw-007.md) | [Shipping and fulfillment](../03-domains/06-shipping-and-fulfillment.md) |
| WF-CAN-001 | Cancel before packing | [BW-008](../04-workflows/journeys/bw-008.md) | [Cancellation and refunds](../03-domains/07-cancellation-and-refunds.md) |
| WF-CAN-002 | Ask to cancel after packing started | [BW-008](../04-workflows/journeys/bw-008.md) | [Cancellation and refunds](../03-domains/07-cancellation-and-refunds.md) |
| WF-RET-001 | Ask for a return, send the item back, and get the money | [BW-009](../04-workflows/journeys/bw-009.md) | [Returns and exchanges](../03-domains/08-returns-and-exchanges.md) |
| WF-EXC-001 | Choose another option of the same product | [BW-010](../04-workflows/journeys/bw-010.md) | [Returns and exchanges](../03-domains/08-returns-and-exchanges.md) |
| WF-EXC-002 | Accept the price, pay the difference, and get the new item | [BW-010](../04-workflows/journeys/bw-010.md) | [Returns and exchanges](../03-domains/08-returns-and-exchanges.md) |
| WF-EXC-003 | The difference of an exchange is paid late | [BW-010](../04-workflows/journeys/bw-010.md) | [Returns and exchanges](../03-domains/08-returns-and-exchanges.md) |
| WF-SHP-003 | Report a parcel that did not arrive, and solve it | [BW-011](../04-workflows/journeys/bw-011.md) | [Shipping and fulfillment](../03-domains/06-shipping-and-fulfillment.md) |
| WF-NTF-001 | Tell a customer about an important moment | [BW-013](../04-workflows/journeys/bw-013.md) | [Customer notifications](../03-domains/09-customer-notifications.md) |
| WF-NTF-002 | Switch the order emails off or on | [BW-013](../04-workflows/journeys/bw-013.md) | [Customer notifications](../03-domains/09-customer-notifications.md) |
| WF-NTF-003 | Ask the AI chat | [BW-013](../04-workflows/journeys/bw-013.md) | [Customer notifications](../03-domains/09-customer-notifications.md) |

BW-012, giving money back, has no task of its own here. It is the last part of a cancellation, a return, an exchange or a delivery problem.

These numbers are for things that this version does not do:

| Number | How it is instead | Workflow | Domain page |
| --- | --- | --- | --- |
| WF-ACC-002 | There is no guest checkout. | [BW-002](../04-workflows/journeys/bw-002.md) | [Access and identity](../03-domains/02-access-and-identity.md) |
| WF-ACC-005 | There is no page to add guest orders to an account. | [BW-002](../04-workflows/journeys/bw-002.md) | [Access and identity](../03-domains/02-access-and-identity.md) |
| WF-ACC-009 | There is no page to replace a lost second step. | [BW-003](../04-workflows/journeys/bw-003.md) | [Access and identity](../03-domains/02-access-and-identity.md) |
| WF-CAT-002 | Products change only with a new release of the store. | [BW-003](../04-workflows/journeys/bw-003.md) | [Catalog and inventory](../03-domains/03-catalog-and-inventory.md) |
| WF-SRC-002 | There is no step that changes to a simpler search. | [BW-004](../04-workflows/journeys/bw-004.md) | [Search](../03-domains/04-search-and-discovery.md) |
| WF-SRC-004 | There is no step to explain a word. The customer changes the sentence. | [BW-004](../04-workflows/journeys/bw-004.md) | [Search](../03-domains/04-search-and-discovery.md) |
| WF-CHK-002 | A person decides what happens with a late payment. | [BW-006](../04-workflows/journeys/bw-006.md) | [Checkout and payments](../03-domains/05-checkout-and-payments.md) |
| WF-CHK-004 | There is no way to order without paying. | [BW-006](../04-workflows/journeys/bw-006.md) | [Checkout and payments](../03-domains/05-checkout-and-payments.md) |
| WF-SHP-004 | A person decides what to do about a parcel that arrived late. | [BW-011](../04-workflows/journeys/bw-011.md) | [Shipping and fulfillment](../03-domains/06-shipping-and-fulfillment.md) |

## Pictures

The pictures are in the `images` folder of the workflows. They show what the text says, and add no rules.

| Number | Kind | Picture | Text |
| --- | --- | --- | --- |
| DG-BW-001 | Flowchart | [Picture](../04-workflows/images/bw-001-flow.png) | [BW-001](../04-workflows/journeys/bw-001.md) |
| DG-BW-002 | Flowchart | [Picture](../04-workflows/images/bw-002-flow.png) | [BW-002](../04-workflows/journeys/bw-002.md) |
| DG-BW-003 | Flowchart | [Picture](../04-workflows/images/bw-003-flow.png) | [BW-003](../04-workflows/journeys/bw-003.md) |
| DG-BW-004 | Flowchart | [Picture](../04-workflows/images/bw-004-flow.png) | [BW-004](../04-workflows/journeys/bw-004.md) |
| DG-BW-005 | Flowchart | [Picture](../04-workflows/images/bw-005-flow.png) | [BW-005](../04-workflows/journeys/bw-005.md) |
| DG-BW-006 | Flowchart | [Picture](../04-workflows/images/bw-006-flow.png) | [BW-006](../04-workflows/journeys/bw-006.md) |
| DG-BW-007 | Flowchart | [Picture](../04-workflows/images/bw-007-flow.png) | [BW-007](../04-workflows/journeys/bw-007.md) |
| DG-BW-008 | Flowchart | [Picture](../04-workflows/images/bw-008-flow.png) | [BW-008](../04-workflows/journeys/bw-008.md) |
| DG-BW-009 | Flowchart | [Picture](../04-workflows/images/bw-009-flow.png) | [BW-009](../04-workflows/journeys/bw-009.md) |
| DG-BW-010 | Flowchart | [Picture](../04-workflows/images/bw-010-flow.png) | [BW-010](../04-workflows/journeys/bw-010.md) |
| DG-BW-011 | Flowchart | [Picture](../04-workflows/images/bw-011-flow.png) | [BW-011](../04-workflows/journeys/bw-011.md) |
| DG-BW-012 | Flowchart | [Picture](../04-workflows/images/bw-012-flow.png) | [BW-012](../04-workflows/journeys/bw-012.md) |
| DG-BW-013 | Flowchart | [Picture](../04-workflows/images/bw-013-flow.png) | [BW-013](../04-workflows/journeys/bw-013.md) |
| DG-BW-013-CHAT | Flowchart | [Picture](../04-workflows/images/bw-013-chat-flow.png) | [BW-013](../04-workflows/journeys/bw-013.md) |
| DG-BW-006-SEQ | Sequence diagram | [Picture](../04-workflows/images/bw-006-sequence.png) | [BW-006](../04-workflows/journeys/bw-006.md) |
| DG-BW-007-SEQ | Sequence diagram | [Picture](../04-workflows/images/bw-007-sequence.png) | [BW-007](../04-workflows/journeys/bw-007.md) |
| DG-BW-008-SEQ | Sequence diagram | [Picture](../04-workflows/images/bw-008-sequence.png) | [BW-008](../04-workflows/journeys/bw-008.md) |
| DG-BW-010-SEQ | Sequence diagram | [Picture](../04-workflows/images/bw-010-sequence.png) | [BW-010](../04-workflows/journeys/bw-010.md) |
| DG-BW-012-SEQ | Sequence diagram | [Picture](../04-workflows/images/bw-012-sequence.png) | [BW-012](../04-workflows/journeys/bw-012.md) |
| DG-BW-013-SEQ | Sequence diagram | [Picture](../04-workflows/images/bw-013-sequence.png) | [BW-013](../04-workflows/journeys/bw-013.md) |
| DG-LC-001 | State diagram | [Picture](../04-workflows/images/lc-001.png) | [LC-001](../04-workflows/business-lifecycles.md#lc-001) |
| DG-LC-002 | State diagram | [Picture](../04-workflows/images/lc-002.png) | [LC-002](../04-workflows/business-lifecycles.md#lc-002) |
| DG-LC-003 | State diagram | [Picture](../04-workflows/images/lc-003.png) | [LC-003](../04-workflows/business-lifecycles.md#lc-003) |
| DG-LC-004 | State diagram | [Picture](../04-workflows/images/lc-004.png) | [LC-004](../04-workflows/business-lifecycles.md#lc-004) |
| DG-LC-005 | State diagram | [Picture](../04-workflows/images/lc-005.png) | [LC-005](../04-workflows/business-lifecycles.md#lc-005) |
| DG-LC-006 | State diagram | [Picture](../04-workflows/images/lc-006.png) | [LC-006](../04-workflows/business-lifecycles.md#lc-006) |
| DG-LC-007 | State diagram | [Picture](../04-workflows/images/lc-007.png) | [LC-007](../04-workflows/business-lifecycles.md#lc-007) |
| DG-LC-008 | State diagram | [Picture](../04-workflows/images/lc-008.png) | [LC-008](../04-workflows/business-lifecycles.md#lc-008) |
| DG-LC-009 | State diagram | [Picture](../04-workflows/images/lc-009.png) | [LC-009](../04-workflows/business-lifecycles.md#lc-009) |
| DG-LC-010 | State diagram | [Picture](../04-workflows/images/lc-010.png) | [LC-010](../04-workflows/business-lifecycles.md#lc-010) |
| DG-LC-011 | State diagram | [Picture](../04-workflows/images/lc-011.png) | [LC-011](../04-workflows/business-lifecycles.md#lc-011) |
| DG-LC-012 | State diagram | [Picture](../04-workflows/images/lc-012.png) | [LC-012](../04-workflows/business-lifecycles.md#lc-012) |

**Next page:** [Request coverage](operation-coverage-matrix.md).
