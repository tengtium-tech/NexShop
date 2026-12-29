# Service specifications

Version 1.0 | December 2026 | Status: first version.

NexShop has five services. Each one has a page here, for the person who builds or changes it. The [chapters of the story](../README.md#read-it-as-a-story) show how the services work together. These pages show what is inside each one.

| Service | Its job in one sentence | People who use it |
| --- | --- | --- |
| [Access](access.md) | Knows who is signed in, and in which role | Everybody who signs in |
| [Ordering](ordering.md) | Decides what is sold, for how much, and what a customer gets back | Visitors, customers, staff, couriers |
| [Payments](payments.md) | Knows if money really arrived or really went back | Staff; customers pay through Ordering |
| [Fulfillment](fulfillment.md) | Knows where each parcel is | Customers, staff, couriers |
| [Notifications](notifications.md) | Tells people what happened, and answers questions | Visitors, customers, staff, couriers |

## How to read a page

Every page has the same parts:

- **What it decides**, and what it leaves to others
- **What it keeps:** the records in its own database
- **What it can be asked:** every request, and who may make it
- **Events** that it sends and receives
- **What it always protects:** the rules that hold even when two things happen at once
- **Work in the background**
- **When something fails**
- **Limits** of the first version

The business rules themselves are in the [domains](../../03-domains/README.md). A page here links to them and does not repeat them.

## Who may make a request

The tables use these words:

| Word | Meaning |
| --- | --- |
| Everybody | No sign-in is needed |
| Customer | A signed-in customer, and only for their own orders |
| Staff | Operations staff and administrators |
| Administrator | Only administrators |
| Courier | A signed-in courier, and only for the shipper they work for |
| Service | Another NexShop service, with the service key |
| Outside company | A payment gateway or shipper, with proof that the message is really from them |

The service checks this itself on every request. It asks Access who holds the session, and it does not trust the page.

## What every service has

These requests are the same in each service, so the five pages do not list them again:

| Request | What it does | Who | In |
| --- | --- | --- | --- |
| `GET /problems` | Lists what a person should look at: events that wait too long, messages that were set aside, and the service's own problems | Service | All but Notifications, which collects them |
| `GET /sample-copy`, `PUT /sample-copy`, `POST /sample-copy` | Shows, saves and brings back the [sample data](../access-and-demonstration-collaboration.md#sample-data) of this service | Service | All |
| `POST /background-runs` | Does the waiting background work now | Service | All, where services sleep when nobody uses them |
| `GET /service-messages` | Shows the events that this service sent and handled | Administrator | All but Access |
| `GET /provider-calls` | Shows the messages to and from outside companies, without secrets | Administrator | Payments, Fulfillment, Notifications |
| `GET /orders/{orderId}/provider-calls` | Shows a customer the messages about their own order | Customer | Payments, Fulfillment, Notifications |

On a developer's computer there are also a few requests that start with `/demo`. They pause a receiver or repeat an event, to show how the store recovers. They do not exist online.

## Events

| Sent by | Event | Ordering | Fulfillment | Notifications |
| --- | --- | --- | --- | --- |
| Ordering | PurchaseAccepted | | | Writes an email |
| Ordering | PurchaseReady | | Creates the parcel | |
| Ordering | PurchaseClosedAfterDecline | | | Writes an email |
| Ordering | CancellationCommitted | | | Writes an email |
| Ordering | ReplacementReady | | Creates the parcel | |
| Payments | PaymentVerified | Marks the order as paid | | Writes an email |
| Payments | PaymentDeclined | Closes the order | | |
| Payments | RefundCompleted | Adds the refund to the order | | Writes an email |
| Payments | RefundFailed | Shows that it failed | | |
| Payments | DisputeLost | Cancels what is not sent yet | | |
| Fulfillment | PackingStarted | Shows the progress | | |
| Fulfillment | ParcelHandedOver | Takes the units out of stock | | Writes an email |
| Fulfillment | CourierStepRecorded | Shows the progress | | |
| Fulfillment | DeliveryRecorded | Marks the order as delivered | | Writes an email |

Access sends no events and receives none. The other services ask it directly, because they need the answer at that moment.

[Messaging and recovery](../messaging-reliability-and-recovery.md) explains how an event is saved, sent, repeated and set aside.

**Next page:** [Access](access.md).
