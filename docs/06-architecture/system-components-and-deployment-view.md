# Components

Version 1.0 | December 2026 | Status: first version.

*Chapter 2 of [the story](README.md#read-it-as-a-story): what runs behind the websites, and who asks whom.*

In [chapter 1](system-context.md), a customer bought a keyboard. This is what happened behind the website:

1. The customer presses the order button. The website sends the order through the **gateway** to **Ordering**.
2. Ordering asks **Access** who the customer is, asks **Fulfillment** for the delivery price, checks the stock and saves the order. Then it asks **Payments** to start the payment.
3. The customer pays. The payment gateway tells Payments, and Payments announces it as an event.
4. Two services hear that event. **Notifications** emails the customer that the payment arrived. Ordering marks the order as paid and announces that it is ready.
5. Fulfillment hears that the order is ready and creates the packing work.

In steps 1 and 2, somebody waits for each answer. From step 3 on, the services tell each other with events and nobody waits, so a slow email never holds up an order.

## The parts that run

Eight parts are our own. The rest are products they run on.

| Part | How many | Keeps data |
| --- | --- | --- |
| Websites: customer store and staff site | 2 | No. The basket stays in the customer's browser |
| Gateway | 1 | No |
| Services: Access, Ordering, Payments, Fulfillment, Notifications | 5 | Yes, each in its own database |

The products it runs on are the databases, the message broker, the secret store, the logs and, where services sleep, a scheduler.

All the code is in one repository. Each service is still its own program with its own address, settings and database. An online release takes one version of the code, checks that its tests passed, and puts out all the parts together.

## How a request gets in

1. A visitor opens a website. Free hosting puts idle services to sleep, so the website first asks the gateway to wake them all at once.
2. The website sends each request to the gateway, which checks the gateway key and passes the request on. Where the website's own host can do this, it sends the request straight to the service with the same key.
3. The service checks the key, asks Access who is signed in, and then checks what that person may do.
4. Payment gateways and shippers call back through the same way in. Their message counts only when its proof is valid.

The gateway makes no business choices. The services decide who may do what.

## Which service asks which

![Notifications asks Payments and Fulfillment if they have problems, and asks Ordering for order details. For the AI chat, Notifications also reads from all three. Ordering asks Payments to start a payment, and Payments asks Ordering what is owed back. Payments asks Fulfillment for tracking numbers. Ordering asks Fulfillment for delivery prices, and Fulfillment asks Ordering for the address and items. Payments, Ordering, Fulfillment and Notifications all ask Access who is signed in.](images/asks.png)

These are direct requests: the service that asks waits for the answer. The picture shows the main question on each line. The table has all of them.

| Who asks | Who answers | What for |
| --- | --- | --- |
| Ordering, Payments, Fulfillment, Notifications | Access | Who is signed in, and what is their role? |
| Ordering | Access | Names of customers, for the staff customer list |
| Ordering | Payments | Start a payment, finish checking late payments, which payment gateway was used, is a refund already prepared? |
| Ordering | Fulfillment | Delivery prices, can these items still be cancelled, which shipper was used, what did an investigation find? |
| Payments | Ordering | What does the shop owe the customer, and which order does a payment, a dispute or a line of the money ledger belong to? |
| Payments | Fulfillment | The tracking numbers of an order, as proof for a dispute |
| Fulfillment | Ordering | The address and items of an order or a replacement |
| Notifications | Ordering | Order details for an email |
| Notifications | Ordering, Payments, Fulfillment | Facts for the AI chat: products, offers, the customer's own orders and parcels, or the open work of staff |
| Notifications | All four others | Do you have a problem? This runs only when alerts are switched on. Also: reset your sample data |
| Access | Notifications | Send a sign-in code. Used only on a developer's computer, because online customers use the outside sign-in service |

Every one of these requests carries the service key. Browsers never see that key, and a request without it is refused.

Facts that others only need to hear about travel as events instead. The [architecture index](README.md#how-the-parts-work-together) lists them.

## Work that nobody waits for

| Work | Service | What it does |
| --- | --- | --- |
| Send saved events | Ordering, Payments, Fulfillment | Sends each saved event to the broker, and tries again if that fails |
| Check waiting payments | Payments | Asks the payment gateway about results that never arrived, closes unpaid payments, sends refunds again, and asks what fee the gateway kept and if there are new disputes |
| Send emails and texts | Notifications | Sends waiting messages with one worker for emails and one for texts, and tries each message again for about a day |
| Watch for problems | Notifications | Every five minutes, asks each service for problems and tells the team. Off until someone sets where alerts go. Runs on time only where Notifications stays on |

One setting decides when the first three run. They run all the time where a service stays on. Where a service sleeps, they run after a request that changes something and when the hourly scheduler wakes the service. Checking payments takes longer, so there it waits for the scheduler or for Ordering to ask.

## When a part stops

| What stops | What happens |
| --- | --- |
| A service that is asked directly | The visitor sees "Part of the store is not available right now" and can try again |
| A service that receives events | Its events wait in the broker and are handled when it is back |
| The message broker | Events stay saved in the sender's database and are sent later |
| Access or Ordering | A new visitor sees "The demo store is waking up", and the page opens by itself when both answer. In a page that is already open, anything that needs a sign-in fails until Access is back |
| A payment gateway | The payment stays waiting, and Payments asks again |
| The AI service | The chat says that it cannot answer now. Everything else works, and an administrator can choose another AI service |
| The email service | Emails wait and are tried again for about a day. An administrator can choose another service or send a failed email again |

**Next, chapter 3:** [who is responsible for what](bounded-contexts-and-service-boundaries.md). The two lists below are for looking things up.

## What is inside each service

| Service | Main parts |
| --- | --- |
| Access | Accounts, saved addresses, sessions, sign-in, staff members |
| Ordering | Products, sales, coupons, free delivery, stock and its history, purchases, cancellations, returns and exchanges, what the customer gets back, order progress, staff lists |
| Payments | Payments, messages from payment gateways, the choice of payment gateway, refund proposals, disputes, the money ledger, checks for missed results |
| Fulfillment | Delivery prices, parcels, courier steps, tracking, cancellations before packing, investigations |
| Notifications | Order emails, email choices, sending, alerts, the AI chat, the choice of email, text and AI service, sample data reset |

Shared code holds only what every service needs, such as sending events, checking who is signed in, and reading settings. Business rules stay inside their own service.

## Service numbers used in other pages

The business was first planned as ten service areas. Five services were built, because some areas belong together. Other pages still use the numbers of the ten areas.

| Number | Area | Where it is built |
| --- | --- | --- |
| SVC-001 | Access | Access |
| SVC-002 | Demonstration | No own service. Each service holds its sample data, and Notifications runs the reset |
| SVC-003 | Catalog and discovery | Ordering |
| SVC-004 | Inventory | Ordering |
| SVC-005 | Basket | The customer's browser |
| SVC-006 | Ordering and promotions | Ordering. Promotions are the sales, coupons and free delivery |
| SVC-007 | Payments | Payments |
| SVC-008 | Fulfillment | Fulfillment |
| SVC-009 | After-sales | Ordering |
| SVC-010 | Notifications | Notifications |
