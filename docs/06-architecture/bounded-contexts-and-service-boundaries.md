# Service boundaries

Version 1.0 | December 2026 | Status: first version.

*Chapter 3 of [the story](README.md#read-it-as-a-story): who is responsible for what.*

In [chapter 2](system-components-and-deployment-view.md), five services worked on one keyboard order. Now people start asking about it, and each question has one service that knows the answer:

| Somebody asks | Who knows |
| --- | --- |
| "Is this really my order?" | **Access** knows who is asking. **Ordering** knows whose order it is |
| "How many of these keyboards are left?" | **Ordering** |
| "Why is this keyboard cheaper today?" | **Ordering**, which owns prices and offers |
| "Did my payment arrive?" | **Payments** |
| "Has my parcel left the warehouse?" | **Fulfillment** |
| "Did you send me an email about it?" | **Notifications** |

## The rule

Every fact has one owner. Only the owner can change it. Other services ask the owner, or keep a copy that they never treat as the truth.

![What each service owns. Access: accounts, sessions, saved addresses, and which shipper a courier works for. Ordering: products, offers, stock, orders, cancellations, returns and exchanges, and what is owed. Payments: payments, refunds, refund approval, disputes, the money ledger and the gateway choice. Fulfillment: delivery prices, parcels, courier steps, tracking, investigations and the usual shipper. Notifications: emails, alerts, each customer's email choice, chats, and the choice of email, text and AI service.](images/owners.png)

There are no lines in the picture because nothing is shared. Each service has its own database, and no service opens the database of another.

## Who owns which fact

| Fact | Owner | What the others do |
| --- | --- | --- |
| Who a person is, their role, and whether they are signed in | Access | Ask on every request that needs a sign-in, then decide themselves what that person may do |
| Products, options and today's prices | Ordering | The websites show them. An order keeps the price the customer agreed to |
| Sales, coupons and free delivery, and who used them | Ordering | The websites and the AI chat ask. Nobody else works out a price |
| How many items are in stock | Ordering | Nobody else counts stock |
| What the customer ordered, the price and the address | Ordering | Fulfillment and Notifications ask for what they need |
| Which units are cancelled, returned or exchanged | Ordering | Nobody else can claim a unit, so it cannot be used twice |
| What the shop owes the customer | Ordering | Payments asks for the amount. Nobody types it in |
| Whether a payment or refund really happened | Payments | Ordering waits for the event. An approved refund is not yet a completed refund |
| Every movement of money | Payments | Nobody can edit a line of the ledger, also not Payments itself |
| Who prepared a refund and who approved it | Payments | Ordering only asks if a refund is already prepared |
| Where the parcel is, and when it was packed, handed over and delivered | Fulfillment | Ordering asks before it cancels, and hears each step as an event |
| Whether a parcel problem is confirmed | Fulfillment | Ordering asks for the finding, then offers a replacement or a refund |
| Whether a customer wants order emails | Notifications | Nobody else sends order emails |
| What was asked in the AI chat | Notifications | It asks the owners for every fact in an answer, and keeps no copy of prices or orders |

The basket belongs to no service. It stays in the customer's browser, and nothing in it is reserved.

## Why the lines are here

- **Ordering is the largest service.** Products, offers, stock, orders and returns change together. When a customer orders the last item, or uses a coupon for the last time, the check and the order must be saved as one step, so nobody else can take it. One database can promise that.
- **Payments is separate.** Money needs its own checks: two people for each refund, and never more back than was paid. Only Payments talks to the payment gateways.
- **Fulfillment is separate.** It follows a real parcel, which moves at its own speed. Only Fulfillment talks to the shippers.
- **Access is separate.** Every other service needs the same answer about who is signed in.
- **Notifications is separate.** A problem with an email must never stop an order.

## Copies

A service keeps a copy when it must work without asking each time.

| Copy | Kept by | Why |
| --- | --- | --- |
| Name, address and items of a parcel | Fulfillment | The warehouse packs what was agreed, even if Ordering does not answer |
| Parcel steps | Ordering | The order page shows progress without asking Fulfillment |
| Amount and order number of a refund | Payments | The person who approves sees exactly what was prepared |
| Email address and text of an email | Notifications | The email can wait. Its text is deleted once it is sent |

## What the services share

They share a small set of agreed messages: the events, the order details one service gives another, and who the caller is. They also share technical code, such as sending events and checking keys. Two small rules are shared too: what a valid delivery address is, and the 15 minutes a customer has to pay. All other business rules, and all database tables, belong to one service.

The [domain model](../03-domains/01-domain-model.md) explains the borders in more detail, with the records inside each service.

**Next, chapter 4:** [a customer signs in, and so does the team](access-and-demonstration-collaboration.md). The three lists below are for looking things up.

## Who leads each journey

One service leads each customer journey and keeps its progress. The others do their own part.

| Journey | Leads | Also takes part |
| --- | --- | --- |
| [BW-001 Use the demonstration](../04-workflows/journeys/bw-001.md) | Notifications runs the reset | Every service resets its own sample data |
| [BW-002 Account and sign-in](../04-workflows/journeys/bw-002.md) | Access | The outside sign-in service |
| [BW-003 Staff and management](../04-workflows/journeys/bw-003.md) | Access for staff | Each service for its own settings and lists |
| [BW-004 Find a product](../04-workflows/journeys/bw-004.md) | The customer store searches the list | Ordering gives the products and the stock |
| [BW-005 Basket](../04-workflows/journeys/bw-005.md) | The customer store | Ordering checks prices and stock at checkout |
| [BW-006 Checkout and payment](../04-workflows/journeys/bw-006.md) | Ordering | Payments, Fulfillment for delivery prices |
| [BW-007 Packing and delivery](../04-workflows/journeys/bw-007.md) | Fulfillment | Ordering shows the progress |
| [BW-008 Cancellation](../04-workflows/journeys/bw-008.md) | Ordering | Fulfillment, Payments |
| [BW-009 Return](../04-workflows/journeys/bw-009.md) | Ordering | Payments, Fulfillment for the shipper that delivered it |
| [BW-010 Exchange](../04-workflows/journeys/bw-010.md) | Ordering | Payments, Fulfillment |
| [BW-011 Delivery problem](../04-workflows/journeys/bw-011.md) | Fulfillment for the finding, then Ordering | Payments |
| [BW-012 Refund](../04-workflows/journeys/bw-012.md) | Payments | Ordering gives the amount |
| [BW-013 Order emails](../04-workflows/journeys/bw-013.md) | Notifications | Ordering gives the details |

## Business areas

The business was described as twelve areas. Each area has its own words and rules, and other pages use these numbers.

| Number | Area | A difference that matters | Where it is built |
| --- | --- | --- | --- |
| BC-001 | Access and identity | Being signed in is not the same as owning an order | Access |
| BC-002 | Demonstration | Sample data uses the same rules as real data | Every service, with the reset in Notifications |
| BC-003 | Catalog | Today's price is not the price of an old order | Ordering |
| BC-004 | Discovery | A search result is not a promise of stock | Customer's browser, with the list from Ordering |
| BC-005 | Inventory | A returned item is not automatically for sale again | Ordering |
| BC-006 | Basket | Filling a basket reserves nothing | Customer's browser |
| BC-007 | Ordering | A placed order is not yet a paid order | Ordering |
| BC-008 | Promotions | A coupon that is typed in is not yet used | Ordering |
| BC-009 | Payments and refunds | An approved refund is not yet a completed one | Payments |
| BC-010 | Fulfillment and delivery | A label is not yet a handover | Fulfillment |
| BC-011 | After-sales | An accepted return is not yet a refund | Ordering |
| BC-012 | Customer notifications | A sent email proves nothing about the payment | Notifications |

## Questions about the boundaries, answered

| Number | Question | Answer in the first version |
| --- | --- | --- |
| BND-001 | How many services? | Five. Search and the basket run in the browser, and promotions are part of Ordering |
| BND-002 | Who protects a unit and the money? | Ordering protects each unit. Payments protects the total of each payment |
| BND-003 | Who leads when several services take part? | The service in the journey table above |
| BND-004 | Who starts and resets the sample data? | An administrator. Notifications passes the reset to every service |
| BND-005 | Which details were left out? | The [business rules](../02-business/04-business-rules.md) mark each one that is simpler or not included |
| BND-006 | Can the services run for free? | Yes. The [cloud views](cloud-views.md) show where they run |
