# Workflows

Version 1.0 | December 2026 | Status: first version.

This folder follows each task from start to end: who does what, in which order, and what happens when something goes wrong. The [domain pages](../03-domains/README.md) explain the rules of one part of the business. The workflows go through several parts, as a customer does.

## The story of one order

| Moment | Workflow |
| --- | --- |
| A customer looks for a keyboard | [Find a product and choose an option](journeys/bw-004.md) |
| It goes in the basket | [Fill a basket](journeys/bw-005.md) |
| The customer needs an account | [Create an account and sign in](journeys/bw-002.md) |
| The customer orders and pays | [Place an order and pay](journeys/bw-006.md) |
| The warehouse and the courier do their work | [Pack and deliver an order](journeys/bw-007.md) |
| Emails tell the customer how far it is, and the AI chat answers questions | [Keep the customer informed](journeys/bw-013.md) |

And when it does not go well:

| Moment | Workflow |
| --- | --- |
| The customer does not want it any more | [Cancel an order or a part of it](journeys/bw-008.md) |
| It arrived, but it should go back | [Return an item](journeys/bw-009.md), or [exchange an item](journeys/bw-010.md) |
| It never arrived | [Report a parcel that did not arrive](journeys/bw-011.md) |
| Money goes back | [Give money back](journeys/bw-012.md) |

Two more look at the shop itself: [try the store and the staff roles](journeys/bw-001.md), and [work as staff and run the store](journeys/bw-003.md).

## Pages in this folder

| Page | What it answers |
| --- | --- |
| [Workflow catalog](workflow-catalog.md) | Which workflows are there, in a few lines each? |
| [The thirteen workflows](journeys/README.md) | How does each one work, step by step? |
| [Business lifecycles](business-lifecycles.md) | In which states can an order, a payment, a parcel or a refund be? |

## The numbers on these pages

| Number | What it is |
| --- | --- |
| `BW-006` | A workflow from start to end |
| `WF-CHK-001` | A smaller workflow inside one domain. It is explained on the [domain page](../03-domains/README.md) |
| `LC-004` | The states of one thing, such as an order |
| `VC-BW-006-01` | A test case of a workflow |
| `DG-BW-006` | A picture |

The [verification matrix](../12-traceability/workflow-verification-matrix.md) shows which rules and test cases belong to each workflow.

**Next page:** [Workflow catalog](workflow-catalog.md), all workflows in short.
