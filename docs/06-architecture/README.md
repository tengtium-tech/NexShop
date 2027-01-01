# Architecture

Version 1.0 | December 2026 | Status: first version.

NexShop is an online store for tech accessories. It is made of two websites, one gateway, five services and a message broker. This folder explains what the parts are, what each one owns and how they work together. It follows the [business rules](../02-business/04-business-rules.md), which say how the shop must work.

The architecture does not depend on where the store runs. The same code runs on one computer, on any of the large cloud platforms, or on a mix of them. The [cloud views](cloud-views.md) show how it looks on each cloud and on a mix.

## Read it as a story

The pages follow one customer, from the first visit to the money coming back. Read this page first, then the chapters in order.

| Chapter | The story | Page |
| --- | --- | --- |
| | **Meet the store** | |
| 1 | Who comes to the store, and which outside companies help it | [System context](system-context.md) |
| 2 | What runs behind the websites, and who asks whom | [Components](system-components-and-deployment-view.md) |
| 3 | Who is responsible for what | [Service boundaries](bounded-contexts-and-service-boundaries.md) |
| | **Follow an order** | |
| 4 | A customer signs in, and so does the team | [Sign-in and sample accounts](access-and-demonstration-collaboration.md) |
| 5 | The customer finds a product, or asks the AI chat, and fills a basket | [Products, stock and basket](catalog-basket-and-management-collaboration.md) |
| 6 | The customer orders and pays | [Checkout and payment](checkout-and-payment-collaboration.md) |
| 7 | The parcel is packed and travels, or the customer cancels | [Packing, delivery and cancellation](fulfillment-and-cancellation-collaboration.md) |
| 8 | Something is wrong, or the customer wants something else | [Returns, exchanges and delivery problems](returns-exchanges-and-delivery-collaboration.md) |
| 9 | The money goes back, and the customer gets an email | [Refunds and notifications](refund-and-notification-collaboration.md) |
| | **Behind the scenes** | |
| 10 | A message gets lost or arrives twice, and nothing breaks | [Messaging and recovery](messaging-reliability-and-recovery.md) |
| 11 | How the store keeps strangers out | [Security](security-and-trust-boundaries.md) |
| 12 | How the team notices a problem | [Operations and quality](operations-observability-and-quality.md) |
| 13 | Where the store can run, and where it runs now | [Cloud views](cloud-views.md) |

Short on time? Read chapters 1, 2, 6 and 13.

## The parts

![Customers use the customer store; staff and couriers use the staff site. Both websites send requests to the gateway, which passes them to five services: Access, Ordering, Payments, Fulfillment and Notifications. Each service has its own database, and the services also ask each other directly. A message broker carries every event: Ordering sends and receives order events, Payments sends payment and refund events, Fulfillment sends and receives parcel events, and Notifications receives the events that become emails. Outside NexShop, Access uses a sign-in service, Payments uses payment gateways, Fulfillment uses shippers, and Notifications uses an email service, a text message service and an AI service. Results come back from the payment gateways and the shippers. All five services share a secret store, logs and a scheduler.](images/parts.png)

Solid lines are direct requests and dashed lines are events. The gray boxes under "Outside NexShop" are other companies. The payment gateways and shippers also call NexShop back with results, such as "payment succeeded" or "parcel delivered". The [system context](system-context.md) explains what each one does, and the [cloud views](cloud-views.md) name them.

| Part | What it does | What it owns |
| --- | --- | --- |
| Customer store | Browsing, search, basket, checkout, order tracking, cancellations, returns and exchanges | The basket, kept in the customer's browser |
| Staff site | Work screens for operations staff, administrators and couriers | Nothing; it shows what the services return |
| Gateway | Passes each request from the websites to the right service, wakes sleeping services, and can limit how many requests one visitor makes. In some places the website's host passes the requests on instead | Nothing |
| Access | Customer accounts, staff accounts and sign-in sessions | Accounts, sessions, saved addresses, and which shipper a courier works for. Customer passwords stay with an outside sign-in service |
| Ordering | Products, stock, offers, orders, cancellations, returns, exchanges and replacements | Products, sales, coupons, the free delivery offer, orders, stock and its history, warehouses, return cases and what the customer gets back |
| Payments | Test payments, refunds, refund approval and payment disputes | Payments, refunds, refund proposals, disputes, the money ledger and the chosen payment gateway |
| Fulfillment | Packing, handover, courier steps, delivery tracking and delivery problems | Parcels, tracking, courier progress, delivery investigations and the usual shipper |
| Notifications | Order emails, alerts to the team, and the AI chat | Emails, alerts, chats, each customer's email choice, and the chosen email, text and AI service |
| Message broker | Carries events from one service to the others, and keeps them until the receiver is ready | Nothing; the events are copies of facts that a service owns |
| Secret store | Keeps settings, keys and passwords outside the code. The gateway and the services read them when they start | The secret settings |
| Logs | Collect what happened and what went wrong in the gateway and the services | The log records |
| Scheduler | Wakes the five services once an hour to finish waiting work. It is needed only where services sleep when nobody uses them | Nothing |

## How the parts work together

**Each service owns its data.** There are five services and five databases. No service reads another service's database.

**A question is a direct request.** When a service needs an answer now, it asks the owner. For example, Ordering asks Payments to start a payment, and every service asks Access who is signed in.

**A fact is an event.** When something has happened, the service that owns it announces it, and the others react in their own time.

| Announced by | Events | Received by |
| --- | --- | --- |
| Ordering | Order placed, order ready to pack, order closed unpaid, items cancelled, replacement ready | Fulfillment, Notifications |
| Payments | Payment verified, payment declined, refund completed, refund failed, dispute lost | Ordering, Notifications |
| Fulfillment | Packing started, parcel handed over, courier step recorded, delivery recorded | Ordering, Notifications |

A receiver uses only the events it needs. Fulfillment, for example, acts on "order ready to pack" and "replacement ready".

## Rules the design keeps

| Rule | How it works |
| --- | --- |
| No event is lost | An event is saved together with the change it reports, and sent afterwards. If sending fails, it is sent again |
| A repeated event has no second effect | Each service records the events it has handled and ignores a repeat |
| A failed event does not disappear | After several failed tries, the broker sets it aside and keeps it for a person. An alert tells the team, when alerts are on |
| Two changes at once cannot overwrite each other | Orders, stock, payments and parcels carry a version; a change based on an old version is refused |
| The last unit is sold once | Stock, flash sale units and coupon uses are checked and saved with the order in one step |
| Money and stock can be explained later | The money ledger and the stock history only grow. The database refuses to change a line |
| Pressing a button twice orders once | The website sends the same operation number again, and the service returns the first result |
| A missed payment result is found | Payments asks the payment gateway about payments and refunds that are still waiting |
| One person cannot refund alone | One staff member prepares a refund and a different administrator approves it |
| Services do not trust a stranger | Online, a service answers only a caller with the gateway key or the service key, or a message with valid proof of its sender |

## Inside the services

The style follows the size of the service. Ordering has the most rules, so it is split into layers: business rules, use cases, database and web. The other four are small and are organized by feature. The [architecture principles](architecture-principles-and-design-approach.md) explain why, and the [service specifications](services/README.md) have one page for each service: its records, its requests and its events.

## What can be replaced

These parts sit behind one setting each, so the store can run in different places without a code change:

- the database product
- the message broker that carries events
- the payment gateway
- the shipper
- the email service, the text service and the AI service
- where settings and secrets are kept
- whether background work runs all the time or only while a service is awake

## Not in the first version

These are the main ones. The [business rules](../02-business/04-business-rules.md) mark every rule that is not included.

- Checkout without an account; customers sign in to order
- A private copy of the sample data for each visitor; everyone shares it, and an administrator can reset it
- Pages to change products, normal prices or staff accounts
- A staff action to send a set-aside event again
