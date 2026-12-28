# NexShop documentation

Version 1.0 | December 2026 | Status: first version, as built.

NexShop is an online store for tech accessories, built as a portfolio project by one developer. It has a customer store, a staff site, one gateway and five services. It is online, and everything in it is a test: the products are fictional, payments use test mode, and nothing is really shipped.

## Try it

| Site | What you can do |
| --- | --- |
| [Customer store](https://nexshop-store.tengtium-tech.workers.dev) | Browse, search and fill a basket without an account. Sign in to order, pay with a test payment, follow the parcel, cancel or return |
| [Staff site](https://nexshop-staff.tengtium-tech.workers.dev) | Choose a sample account on the sign-in page and work as operations staff, administrator or courier |

The store runs on free plans, so the first page can take longer to open. Please use only test payment details.

## Start here

If you have only a few minutes, read these in order:

1. [Architecture](architecture/README.md): the parts, what each one owns and how they work together.
2. [Checkout and payment](architecture/checkout-and-payment-collaboration.md): one purchase from start to finish, including what happens when something fails.
3. [Refunds and notifications](architecture/refund-and-notification-collaboration.md): how two people must agree before money goes back.
4. [Cloud views](architecture/cloud-views.md): how the same store fits on three large clouds or a mix of them, and what runs today at zero cost.

## What the store does

| Area | Read more |
| --- | --- |
| Signing in, staff roles and sample accounts | [Signing in and sample accounts](architecture/access-and-demonstration-collaboration.md) |
| Products, search, stock and the basket | [Products, stock and the basket](architecture/catalog-basket-and-management-collaboration.md) |
| Orders and test payments | [Checkout and payment](architecture/checkout-and-payment-collaboration.md) |
| Packing, couriers, tracking and cancelling | [Packing, delivery and cancellation](architecture/fulfillment-and-cancellation-collaboration.md) |
| Returns, exchanges, faults and lost parcels | [Returns, exchanges and delivery problems](architecture/returns-exchanges-and-delivery-collaboration.md) |
| Refund approval, emails and alerts | [Refunds and notifications](architecture/refund-and-notification-collaboration.md) |

## All sections

| Section | Contents |
| --- | --- |
| [Architecture](architecture/README.md) | The parts of the store and how they work together, on any cloud |
| [Business](business/README.md) | Business rules, words used in the store, policies and customer messages |
| [Workflows](workflows/README.md) | Step-by-step journeys with diagrams |
| [Domains](domains/README.md) | Detailed rules for each business area |
| [Data and contracts](data-and-contracts/README.md) | Fields, service requests, events, errors and permissions |
| [Experience](experience/README.md) | Screens and navigation for customers and staff |
| [Security](security/README.md) | Roles, permissions, privacy and threats |
| [Testing](testing/README.md) | Test approach and acceptance scenarios |
| [Operations](operations/README.md) | Quality, availability and outside services |
| [Platform foundation](platform-foundation/README.md) | Behavior that all services share |
| [Traceability](traceability/README.md) | Which rule, journey and test belong together |
| [Reference](reference/README.md) | Standards the project looked at |
| [Project](project/README.md) | Purpose, scope and how the documents are written |
| [Delivery](delivery/README.md) | Planning and review records |

Most sections were written before the store was built, and they are being updated one by one. Where a page differs from the architecture pages listed above, the architecture pages are right.

Return to the [project overview](../README.md).
