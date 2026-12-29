# Assumptions and risks

Version 1.0 | December 2026 | Status: first version.

NexShop is built on a few assumptions, and some things can go wrong. This page lists both, and says how NexShop handles each one. The [limits](01-concept-and-project-discovery.md#the-limits) of the project are on the discovery page.

## Assumptions

| ID | NexShop assumes that | What this means for the store |
| --- | --- | --- |
| ASM-001 | One person plans, documents and builds it | The store is built in steps, and five services cover all the business areas |
| ASM-002 | Free plans are enough to run it | No part may create a bill. A payment card is accepted only when the expected cost stays zero |
| ASM-003 | A recruiter waits up to 60 seconds for the store to open | The page says when the services are not ready, and tries again by itself |
| ASM-004 | Three visitors at once is a normal busy moment | The store is made for a few visitors at a time. It must be measured before many people are invited |

## Risks while building

| ID | Risk | How NexShop handles it |
| --- | --- | --- |
| RSK-001 | A service that the store needs is not free | The business rules do not depend on any company, so a part can move to another one. The [cloud views](../06-architecture/cloud-views.md) show the choices |
| RSK-003 | The store is too much work for one person | The complete order journey comes first. Guest checkout is not in the first version |
| RSK-004 | The documents and the store no longer match | These documents are the reference. When the store changes, its page changes too. A script checks the numbers and links |
| RSK-005 | Open business questions hold up the work | The [questions and answers](02-questions-and-answers.md) settle the details before coding |
| RSK-006 | The store follows different rules in each cloud | There is one set of rules and one build. Settings adapt it to each cloud |
| RSK-010 | Smart search needs a paid service | Search compares words and filters in the browser, so it needs no service |
| RSK-011 | The design has mistakes that nobody notices | Tests check the difficult parts, such as repeated messages and many orders at once |

## Risks while the store is online

| ID | Risk | How NexShop handles it |
| --- | --- | --- |
| RSK-002 | The services sleep, and need time to wake up | The website wakes them all at once, and tells the visitor when they are not ready |
| RSK-007 | A payment gateway or shipper does not answer | There are several of each. An administrator chooses the payment gateway, and staff choose the shipper for each parcel. A missing payment answer is checked again |
| RSK-008 | One visitor sees or changes the data of another | Every service checks the role and the owner, so customers reach only their own orders. Visitors do share the sample staff accounts. Customer emails are partly hidden there, and an administrator can reset the sample data |
| RSK-009 | A free limit is reached while a recruiter is visiting | The number of requests from one visitor is limited. When a free limit is reached, the store pauses instead of creating a bill |
| RSK-012 | A refund or an exchange has a wrong amount | A refund is never more than the payment, and a different administrator approves it. The extra payment of an exchange is not refunded in the store |
| RSK-013 | The AI chat gives a wrong answer | The chat looks things up in the store, and the store checks the prices, stock numbers, order numbers and coupon codes in the answer. If one does not match, the answer is not shown. Other sentences can still be wrong. The AI can only read, so a mistake never changes an order |
| RSK-014 | The free AI plan is used up, or the AI does not answer | One visitor can ask up to 30 questions a day. If no answer comes, the chat says so, and the rest of the store keeps working. An administrator can choose another AI service |

**Next page:** [portfolio overview](05-portfolio-overview.md), the project on one page.
