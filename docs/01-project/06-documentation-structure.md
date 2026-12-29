# Documentation structure

Version 1.0 | December 2026 | Status: first version.

These documents are the reference for building NexShop. They are in 14 numbered folders, and the numbers show the reading order: first the idea, then how the shop works, then how it is built, checked and run. This page says what each folder holds, and where new information belongs.

## The folders

Each folder answers one question.

| Folder | The question it answers |
| --- | --- |
| **The idea** | |
| [01-project](README.md) | What is NexShop, who is it for, and what are its limits? |
| **How the shop works** | |
| [02-business](../02-business/README.md) | Which rules does the shop follow, and what do its words mean? |
| [03-domains](../03-domains/README.md) | What are the detailed rules of each business area, such as payments or returns? |
| [04-workflows](../04-workflows/README.md) | What happens step by step, and who does it? |
| [05-experience](../05-experience/README.md) | What do customers and staff see on the screen? |
| **How it is built** | |
| [06-architecture](../06-architecture/README.md) | What are the parts, and how do they work together? |
| [07-data-and-contracts](../07-data-and-contracts/README.md) | Which data and messages do the parts exchange? |
| [08-platform-foundation](../08-platform-foundation/README.md) | What must every service do in the same way? |
| [09-security](../09-security/README.md) | Who may do what, and how is data protected? |
| **How it is checked and run** | |
| [10-testing](../10-testing/README.md) | How do we know that it works? |
| [11-operations](../11-operations/README.md) | How is the store kept healthy while it is online? |
| [12-traceability](../12-traceability/README.md) | Which rule, journey and test belong together? |
| **Records** | |
| [13-delivery](../13-delivery/README.md) | How is the work planned, how does a change get online, and what works today? |
| [14-reference](../14-reference/README.md) | Which outside sources does the project use? |

## Build something from the documents

Suppose a developer must build "return an item". They read the folders in this order:

| Step | Read | To learn |
| --- | --- | --- |
| 1 | Business and domains | The rules: 30 days to ask, 14 days to send, and an inspection before the refund |
| 2 | Workflows | The steps, from the request to the money coming back |
| 3 | Experience | The screens for the customer and for staff |
| 4 | Architecture | Which service owns the return, and which services it asks |
| 5 | Data and contracts, foundation, security | The data to send, and who may do each step |
| 6 | Testing | The cases that must work before it is finished |

## Where new information belongs

- **One home for each fact.** A rule is written in full on one page. Other pages link to it instead of repeating it.
- **Rules come first.** A new rule goes into the business folder. Then the workflow, the screen and the architecture follow it.
- **No product names.** The documents say "payment gateway", "shipper" or "message broker". Only the [cloud views](../06-architecture/cloud-views.md) name companies and products, so the store can move without changing the other pages.
- **The code lives somewhere else.** This repository holds the documents. The source code has its own repository.
- **Documents and store change together.** When the store works in a new way, its page changes too.

Every folder has a `README.md` that introduces its pages. The page names start with a number too, so the list follows the reading order. The [documentation standard](07-documentation-standard.md) says how to write a page.

**Next page:** [documentation standard](07-documentation-standard.md), how the pages are written and numbered.
