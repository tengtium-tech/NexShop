# NexShop

Version 1.0 | December 2026 | Status: first version.

NexShop is an online store for tech accessories, built as a portfolio project by one person. Customers shop, pay, follow their parcel and can ask an AI chat for help. The team packs orders, handles returns, runs sales and approves refunds. Behind the two websites are five small services that keep working together even when a message is late or arrives twice.

## Try it

| Website | What you can do |
| --- | --- |
| [Customer store](https://nexshop-store.tengtium-tech.workers.dev) | Browse and fill a basket without an account. Sign in to order, pay and track |
| [Staff site](https://nexshop-staff.tengtium-tech.workers.dev) | Pick a sample role (operations, administrator or courier) and open its workspace |

It is a demonstration store. The products and sample people are fictional, payments and parcels are tests, and no real money moves. **Please never enter a real card.** The services sleep when nobody is visiting, so the first page can take a few seconds.

## What it does

- **Shopping:** search in plain English, such as "wireless keyboards under $75", with live stock and prices in US dollars.
- **Offers:** discounts, flash sales with limits, coupon codes, and free delivery from an amount.
- **AI chat:** customers ask about products, delivery and their own orders. Staff ask what is waiting for them. The chat looks up every price, stock number and order in the store, and an answer that does not match is not shown.
- **Checkout:** the store checks the price again, and holds the stock for a short time while the customer pays. It never guesses the result of a payment that got no answer.
- **Delivery:** staff pack the order and hand it to a shipper, and the customer follows each step.
- **After the sale:** cancellations, returns, exchanges, replacements and delivery problems.
- **Refunds:** one person prepares a refund and a different person approves it.
- **Records that only grow:** a money ledger with every payment, gateway fee, refund and lost dispute, and a history of every stock change. The database refuses to change or delete a line.
- **For the team:** a dashboard, stock and warehouses, customers, and alerts. An administrator chooses the payment gateway and the email, text and AI service. The messages exchanged with these companies and the shippers can be read on the staff site.

## How it is built

![Customers use the customer store; staff and couriers use the staff site. Both websites send requests to the gateway, which passes them to five services: Access, Ordering, Payments, Fulfillment and Notifications. Each service has its own database, and a message broker carries the events between them: order events, payment and refund events, and parcel events. Notifications turns events into emails. Outside NexShop are a sign-in service, payment gateways, shippers, an email service, a text message service and an AI service. All five services share a secret store, logs and a scheduler.](docs/06-architecture/images/parts.png)

- **Each service owns its data.** Access, Ordering, Payments, Fulfillment and Notifications each have their own database.
- **Messages are not lost and not handled twice.** A service saves its change and its message together, and the receiver remembers what it has already handled.
- **An AI answer is checked before anyone sees it.** The AI can only look things up, with the rights of the person who asks. It cannot buy, cancel or refund.
- **It is not tied to one cloud.** The same code can run on different clouds, or on a mix of them. The [cloud views](docs/06-architecture/cloud-views.md) show how, and where the store runs today at no cost.

### One payment, many steps

When a payment is confirmed, several things must happen, and one of them can fail. So Payments does not call the others one by one. It gives one event to the **message broker**, and each service does its own step when it is ready:

| Step | Who does it | If it fails |
| --- | --- | --- |
| Write the payment in the money ledger | Payments, in the same save as the payment | Neither is saved, and the store asks the payment gateway again |
| Mark the order as paid | Ordering, when the event arrives | The event comes again |
| Email the customer | Notifications, when the event arrives | The email is saved first, and tried again for about a day |
| Start the packing | Fulfillment, after Ordering says that the order is ready | The event comes again |

A slow email never holds up the parcel, and an event that comes twice counts once.

## How the project is managed

The documents come first. They become a plan, and the plan becomes the store. The **[project board](https://github.com/users/tengtium-tech/projects/11)** shows that plan: 23 epics, 130 stories with their tasks, and what comes next. No account is needed to read it. [How we work](docs/13-delivery/how-we-work.md) explains it on one page.

## Read more

Start with the [architecture story](docs/06-architecture/README.md#read-it-as-a-story). It follows one customer in 13 short chapters, from the first visit to the money coming back. Short on time? Read these four:

1. [Who comes to the store, and which companies help it](docs/06-architecture/system-context.md)
2. [What runs behind the websites](docs/06-architecture/system-components-and-deployment-view.md)
3. [How a customer orders and pays](docs/06-architecture/checkout-and-payment-collaboration.md)
4. [Where the store can run, and where it runs now](docs/06-architecture/cloud-views.md)

| Also here | What it holds |
| --- | --- |
| [Business rules](docs/02-business/04-business-rules.md) | How the shop must work |
| [Business requirements](docs/01-project/03-decisions-and-open-questions.md) | What the business needs from the shop |
| [All documentation](docs/README.md) | Every section, in reading order |

This repository holds the documentation. The source code is in a separate private repository.
