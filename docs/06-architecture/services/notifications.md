# Notifications service

Version 1.0 | December 2026 | Status: first version.

Notifications tells people what happened: customers by email, and the team by alerts. It also answers questions in the AI chat. It never changes an order, a payment or a parcel.

The business rules are in [customer notifications](../../03-domains/09-customer-notifications.md).

## What it decides

| Notifications decides | It leaves to others |
| --- | --- |
| Which email goes out for an event, and its words | If the thing really happened. The other services decide that |
| Which email, text and AI service is used | The facts in an answer of the AI chat. They come from the service that owns them |
| Who may read which chat | Which parcels a courier's shipper has. Fulfillment knows that |
| When the team gets an alert | The problems themselves. Each service reports its own |

It also starts the reset of the sample data, because it already talks to every other service.

## What it keeps

| Record | What it is |
| --- | --- |
| Email, text message | A message that waits, or that was sent. The text is deleted once it is sent |
| Email choice | If a customer wants emails about orders |
| Service switch | Who changed the email, text or AI service, when and why |
| Chat, question and answer | What a visitor or customer asked, the answer, and the orders that it was about |
| Count of questions | How many questions came from one place, for the limits. Without the words |
| Alert | A problem that the team knows about and that is not solved yet |
| Outside message | A message to or from an email, text or AI service, without secrets |

## What it can be asked

**AI chat**

| Request | What it does | Who |
| --- | --- | --- |
| `GET /chat` | Shows the chat that is still open in this browser or account | Everybody |
| `POST /chat/questions` | Answers a question about products and offers, and about the customer's own orders after sign-in | Everybody |
| `POST /staff-chat/questions` | Answers a question about open work. The chat is not saved | Staff, courier |
| `GET /chats`, `GET /chats/{id}` | Shows the newest 200 customer chats, or one of them | Staff |
| `GET /courier/chat-questions` | Shows the newest 100 questions about parcels of this shipper | Courier |

**Emails and services**

| Request | What it does | Who |
| --- | --- | --- |
| `GET /commerce-preference`, `PUT /commerce-preference` | Shows or changes if the customer gets order emails | Customer |
| `GET /message-services` | Shows the email, text and AI services, and the messages that were not sent | Administrator |
| `POST /message-services/switches` | Chooses another service | Administrator |
| `POST /message-services/{kind}/{id}/tries` | Tries a failed message again | Administrator |
| `GET /sample-data`, `POST /sample-data/resets` | Shows when the sample data was saved, and brings it back in all services | Administrator |

**For the other services**

| Request | What it does | Who |
| --- | --- | --- |
| `POST /confidential-deliveries` | Sends a code to prove an email address. Used only on a developer's computer | Service |

## Events

Notifications sends no events. It receives those of the other services and writes an email for some of them:

| Receives | Email |
| --- | --- |
| PurchaseAccepted | We recorded your order |
| PaymentVerified | The payment is confirmed, or the payment for an exchange |
| PurchaseClosedAfterDecline | The order is closed, and why |
| CancellationCommitted | These items are cancelled |
| ParcelHandedOver | The shipper has your parcel, or your replacement |
| DeliveryRecorded | Your parcel or your replacement is delivered |
| RefundCompleted | Your refund is complete |

An event has no name and no email address. Notifications asks Ordering for them at that moment.

## How the AI chat gets its facts

The AI service does not know the store. It can ask Notifications to look something up, up to four times for one question. Notifications then asks the service that owns the fact:

| Question about | Asked from |
| --- | --- |
| Products, prices, stock, coupons, free delivery | Ordering |
| The customer's orders | Ordering, with the customer's own session |
| Where a parcel is | Fulfillment, with the customer's own session |
| The payment gateway in use, and how a payment stands | Payments |
| Open work of staff and couriers | All three, with the session of that person |

So the chat can never show more than the person could see on the pages.

## What it always protects

- **One event, one email.** The number of the event is saved together with the email.
- **An email is saved before it is sent.** A problem at the email service delays it and does not lose it.
- **A customer's choice counts.** With order emails off, none is written, and none comes later.
- **The AI chat only reads.** It has no way to place an order, change it or give money back.
- **Questions have a limit:** 30 a day for the store, 30 for the staff site, and 5 a minute together, from one place.
- **A private coupon stays private.** The AI service only gets the coupons that everybody can see.

## Work in the background

| Job | How often |
| --- | --- |
| Send the emails and texts that wait | Every second. A failed one is tried again for about a day, up to 33 times |
| Ask every service for problems, and tell the team what is new or solved | Every five minutes, when alerts are on |

Alerts are a setting. In the online sample store they are off, and they are switched on for a demonstration.

## When something fails

| What happens | What Notifications does |
| --- | --- |
| The email service does not answer | The email waits. An administrator can choose another service, and the waiting emails go there |
| Ordering does not answer when an email is written | The event comes again later |
| The AI service does not answer in 40 seconds | The chat says that it cannot answer now. The question is saved, so staff can see it |
| One service does not answer the check for problems | This is an alert of its own |
| One service cannot reset its sample data | Nothing is reset if this is known before the start. If it fails halfway, the administrator runs it again |

## Limits

- The order page does not depend on an email. "Sent" only means that the email service took it.
- Chats are kept without an end date.
- Customers get emails only. Texts go to the team.

**Back to:** [service specifications](README.md) or the [architecture](../README.md).
