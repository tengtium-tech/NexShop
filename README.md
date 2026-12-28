# NexShop

Version 1.0 | December 2026 | Status: first version.

NexShop is an online store for tech accessories, built as a portfolio project by one person. Customers shop, pay and follow their parcel. The team packs orders, handles returns and approves refunds. Behind the two websites are five small services that keep working together even when a message is late or arrives twice.

## Try it

| Website | What you can do |
| --- | --- |
| [Customer store](https://nexshop-store.tengtium-tech.workers.dev) | Browse and fill a basket without an account. Sign in to order, pay and track |
| [Staff site](https://nexshop-staff.tengtium-tech.workers.dev) | Pick a sample role (operations, administrator or courier) and open its workspace |

It is a demonstration store. The products and sample people are fictional, payments and parcels are tests, and no real money moves. **Please never enter a real card.** The services sleep when nobody is visiting, so the first page can take a few seconds.

## What it does

- **Shopping:** search in plain English, such as "wireless keyboards under $75", with live stock and prices in US dollars.
- **Checkout:** the store checks the price again, and holds the stock for a short time while the customer pays. It never guesses the result of a payment that got no answer.
- **Delivery:** staff pack the order and hand it to a shipper, and the customer follows each step.
- **After the sale:** cancellations, returns, exchanges, replacements and delivery problems.
- **Refunds:** one person prepares a refund and a different person approves it.
- **For the team:** a dashboard, stock and warehouses, customers, alerts, and the choice of payment gateway and shipper.

## How it is built

![Customers use the customer store; staff and couriers use the staff site. Both websites send requests to the gateway, which passes them to five services: Access, Ordering, Payments, Fulfillment and Notifications. Each service has its own database, and a message broker carries events between the services. Outside NexShop are a sign-in service, payment gateways, shippers, an email service and a text message service. All five services share a secret store, logs and a scheduler.](docs/06-architecture/images/parts.png)

- **Each service owns its data.** Access, Ordering, Payments, Fulfillment and Notifications each have their own database.
- **Messages are not lost and not handled twice.** A service saves its change and its message together, and the receiver remembers what it has already handled.
- **It is not tied to one cloud.** The same code can run on different clouds, or on a mix of them. The [cloud views](docs/06-architecture/cloud-views.md) show how, and where the store runs today at no cost.

## Read more

Start with the [architecture story](docs/06-architecture/README.md#read-it-as-a-story). It follows one customer in 13 short chapters, from the first visit to the money coming back. Short on time? Read these four:

1. [Who comes to the store, and which companies help it](docs/06-architecture/system-context.md)
2. [What runs behind the websites](docs/06-architecture/system-components-and-deployment-view.md)
3. [How a customer orders and pays](docs/06-architecture/checkout-and-payment-collaboration.md)
4. [Where the store can run, and where it runs now](docs/06-architecture/cloud-views.md)

| Also here | What it holds |
| --- | --- |
| [Business rules](docs/02-business/business-rules.md) | How the shop must work |
| [Business requirements](docs/01-project/decisions-and-open-questions.md) | What the business asked for, and what became of each request |
| [All documentation](docs/README.md) | Every section, in reading order |

This repository holds the documentation. The source code is in a separate private repository.
