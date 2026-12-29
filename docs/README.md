# NexShop documentation

Version 1.0 | December 2026 | Status: first version.

NexShop is an online store for tech accessories, built as a portfolio project by one developer. It has a customer store, a staff site, one gateway and five services. It is online, and everything in it is a test: the products are fictional, payments use test mode, and nothing is really shipped.

## Try it

| Site | What you can do |
| --- | --- |
| [Customer store](https://nexshop-store.tengtium-tech.workers.dev) | Browse, search and fill a basket without an account. Sign in to order, pay with a test payment, follow the parcel, cancel or return |
| [Staff site](https://nexshop-staff.tengtium-tech.workers.dev) | Choose a sample account on the sign-in page and work as operations staff, administrator or courier |

The store runs on free plans, so the first page can take longer to open. Please use only test payment details.

## Start here

If you have only a few minutes, read these in order:

1. [Architecture](06-architecture/README.md): the parts, what each one owns and how they work together.
2. [Checkout and payment](06-architecture/checkout-and-payment-collaboration.md): one purchase from start to finish, including what happens when something fails.
3. [Refunds and notifications](06-architecture/refund-and-notification-collaboration.md): how two people must agree before money goes back.
4. [Cloud views](06-architecture/cloud-views.md): how the same store fits on three large clouds or a mix of them, and what runs today at zero cost.

## What the store does

| Area | Read more |
| --- | --- |
| Signing in, staff roles and sample accounts | [Signing in and sample accounts](06-architecture/access-and-demonstration-collaboration.md) |
| Products, search, stock and the basket | [Products, stock and the basket](06-architecture/catalog-basket-and-management-collaboration.md) |
| Sales, flash sales, coupon codes and free delivery | [Offers](03-domains/05-checkout-and-payments.md#sales-and-flash-sales) |
| Orders and test payments | [Checkout and payment](06-architecture/checkout-and-payment-collaboration.md) |
| Packing, couriers, tracking and cancelling | [Packing, delivery and cancellation](06-architecture/fulfillment-and-cancellation-collaboration.md) |
| Returns, exchanges, faults and lost parcels | [Returns, exchanges and delivery problems](06-architecture/returns-exchanges-and-delivery-collaboration.md) |
| Refund approval, emails and alerts | [Refunds and notifications](06-architecture/refund-and-notification-collaboration.md) |
| Every movement of money, and every change of the stock | [Money ledger](03-domains/05-checkout-and-payments.md#the-money-ledger) and [stock history](03-domains/03-catalog-and-inventory.md#what-administrators-do) |
| Questions to the AI chat | [AI chat](03-domains/09-customer-notifications.md#the-ai-chat) |

## All sections

The folders are numbered in reading order: the idea first, then how the shop works, how it is built, and how it is checked and run.

| No. | Section | Contents |
| --- | --- | --- |
| 01 | [Project](01-project/README.md) | Purpose, scope and how the documents are written |
| 02 | [Business](02-business/README.md) | Business rules, words used in the store, how money is calculated and customer messages |
| 03 | [Domains](03-domains/README.md) | Detailed rules for each business area |
| 04 | [Workflows](04-workflows/README.md) | Step-by-step journeys with diagrams |
| 05 | [Experience](05-experience/README.md) | Screens and navigation for customers and staff |
| 06 | [Architecture](06-architecture/README.md) | The parts of the store and how they work together, on any cloud |
| 07 | [Data and contracts](07-data-and-contracts/README.md) | Requests, events, stored records, and the messages to outside companies |
| 08 | [Platform foundation](08-platform-foundation/README.md) | Behavior that all services share |
| 09 | [Security](09-security/README.md) | Roles, permissions, privacy and threats |
| 10 | [Testing](10-testing/README.md) | Which tests there are, what they cover, and what the search finds |
| 11 | [Operations](11-operations/README.md) | What to do when something goes wrong, and the goals for speed and reliability |
| 12 | [Traceability](12-traceability/README.md) | Which rule, journey and test belong together |
| 13 | [Delivery](13-delivery/README.md) | How the work is planned, how a change gets online, and what works today |
| 14 | [Reference](14-reference/README.md) | Outside sources, and where the business words come from |

Where two pages differ, the [business rules](02-business/04-business-rules.md) and the [domain pages](03-domains/README.md) are right.

Return to the [project overview](../README.md).
