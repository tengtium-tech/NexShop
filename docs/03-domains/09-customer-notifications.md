# Customer notifications

Version 1.0 | December 2026 | Status: first version.

A customer wants to know what happens with an order, without looking at the store all day. This domain writes the emails. It also has the AI chat, which answers questions at any time. The [Notifications](../06-architecture/services/notifications.md) service does this work.

- [When the customer gets an email](#when-the-customer-gets-an-email)
- [From an event to an email](#from-an-event-to-an-email)
- [When an email cannot be sent](#when-an-email-cannot-be-sent)
- [Choosing the email service](#choosing-the-email-service)
- [Switching the emails off](#switching-the-emails-off)
- [The address and the text](#the-address-and-the-text)
- [The AI chat](#the-ai-chat)
- [The model](#the-model)
- [Requirements](#requirements), [workflows](#workflows) and [test cases](#test-cases)
- [What the store does not do](#what-the-store-does-not-do)

One rule is above all others for the emails: **an email only reports what has already happened.** The order page shows the true state. If an email is late or lost, the order, the parcel and the refund go on as before.

## When the customer gets an email

| Moment | What the email must not say |
| --- | --- |
| The order is accepted | That it is paid |
| The payment is confirmed | That the parcel is on its way |
| The order is closed, because the payment was declined or too late | That money was taken |
| The shipper has the parcel | That it has arrived |
| The parcel is delivered | |
| A cancellation is final | That the refund is complete |
| A refund is complete | |

A replacement parcel has its own emails when the shipper takes it and when it is delivered. When the customer pays the difference of an exchange, there is an email for this payment too.

The email about an accepted order also names the coupon and the free delivery, if the order has them. The email about a cancellation says so when the store ran out of stock.

These are the moments that matter most to a customer. Other steps, such as packing or the inspection of a return, are only on the order page. The [message list](../02-business/06-notification-message-catalog.md) has the words of every email.

## From an event to an email

This is what happens when the shipper takes a parcel:

1. Fulfillment records the handover and sends the event `ParcelHandedOver`. The event has the number of the order, but no name and no address.
2. Notifications receives it, and checks if it has seen this event before.
3. It asks Ordering for the customer's name, email address and items.
4. It checks if the customer wants order emails.
5. It writes the email and **saves** it.
6. A separate worker sends the saved email, through the email service in use at that moment.

Writing and sending are two steps on purpose. If the email service does not answer, the email is not lost, and the event does not have to come again.

## When an email cannot be sent

The store keeps trying for **about a day**. After the first try it waits 10 seconds, and then twice as long each time, up to one hour. So a short problem costs seconds, and a long one does not flood the email service. After 33 tries it stops.

| Result | What happens |
| --- | --- |
| The email service took it | The time is saved. The text is deleted |
| It did not work | The number of tries and the time of the next one are saved |
| The last try did not work either | The email is in the list of failed messages. An administrator can press **Send again**, and the tries start from the beginning |

When [alerts to staff](../06-architecture/refund-and-notification-collaboration.md#alerts-to-staff) are on, the team hears about a failed message.

"Sent" means that the email service took the email. The store does not know if it arrived or if somebody read it, and it does not claim that.

A new try only sends the saved email. It never pays, refunds or ships anything again.

If Ordering does not answer when the email is written, the event comes again later. An event that still cannot be handled is [kept for a person](../06-architecture/messaging-reliability-and-recovery.md).

## Choosing the email service

The store can have more than one email service, and one of them is in use. An administrator can change it on the staff site, for example when a service has a problem for hours.

- Only a service that is set up can be chosen. Its keys are settings of the store, and nobody types them on the page.
- The administrator gives a reason. The page shows who changed it, when and why.
- Emails that wait are tried again at once, through the new service.
- The store never changes the service by itself. When a service does not answer in time, it may still have taken the email, and a second service would send it twice.

Texts to staff about alerts work the same way, with their own service and their own worker. So a problem with texts never holds up an email.

## Switching the emails off

Order emails are on at the start. A customer can switch them off on the account page, under Notifications.

- The setting is for the **whole account**, not for one order.
- Only the customer can change it. Staff cannot.
- The order page still shows every step.
- Emails from the time when they were off are not sent later, also not as a summary.
- Codes for signing in come from the outside sign-in service. This setting does not stop them.

For example: a customer switches the emails off, and two parcels are handed over. No email is sent. The customer switches them on again, and the parcels are delivered. Now two emails come, only about the delivery.

The setting is checked when the email is written. An email that is already saved is still sent, even if the customer switches them off a second later.

## The address and the text

- **The address** is the one that the customer had when the order was placed. It is saved with the order.
- **The text** is deleted when the email is sent. The customer has it then. The address, the subject and the time stay until the sample data is reset.
- **Sample addresses** are never used for sending. They end in names that are reserved for examples, so nobody can receive them.
- An email never has a password, card details or the data of another customer.

## The AI chat

A customer can ask a question in normal words, such as "which wireless keyboard is under $75?" or "where is my order?". The chat is on every page of the store. An outside AI service writes the answer, and the store decides what it may know and what may be shown.

| Who asks | What the chat can answer |
| --- | --- |
| A visitor | Products, prices, stock, sales, public coupons, delivery, and how the store works |
| A signed-in customer | Also questions about their own orders |
| Staff | Their open work and how the staff site works, with links to the pages |
| A courier | The parcels of their own shipper |

**The chat only answers.** It cannot order, cancel, refund or change anything. It does not answer questions that are not about the store.

### From a question to an answer

1. The customer writes a question of 2 to 500 characters.
2. Notifications sends it to the AI service, with a short list of things that the AI may look up: products, public offers, the payment gateway in use, the customer's orders, and one order.
3. The AI asks for what it needs, up to four times. Notifications gets it from the service that owns it. For orders and parcels, it uses the customer's own sign-in, so a customer can never reach the order of somebody else.
4. The AI writes an answer.
5. The store checks it. Product names, prices, stock numbers, order numbers and coupon codes must be in the facts from step 3. If something is wrong, the AI can try once more. Then a second question to the AI checks that the answer is about the store.
6. A good answer is shown, with links to the products or orders. An answer that fails the check is replaced by a fixed sentence, such as "I could not check that for sure". If there is no answer after 40 seconds, the chat says that it cannot answer now.

These checks find wrong numbers and codes. They cannot prove that every sentence is right.

### Limits

The AI service is shared by all visitors. So one visitor can ask 30 questions a day in the store and 30 on the staff site, and 5 in a minute. A refused question does not count. The store counts by internet address, but it keeps only a fingerprint of the address.

### What is saved

| Chat | Saved | Who can read it |
| --- | --- | --- |
| Of a customer or visitor | Yes, also the questions without an answer | Operations staff and administrators. A courier sees only questions about parcels of their own shipper |
| Of staff and couriers | No. Only the number of questions is counted | Nobody else |

A chat goes on for one day after the last question. After that, a new one starts.

### Choosing the AI service

An administrator chooses the AI service on the staff site, with a reason, in the same way as the email service. The page shows who changed it, when and why. The store also keeps a record of each call, but without the words.

## The model

The [domain model](01-domain-model.md) explains the patterns. This part shows how they look in this domain.

This is a **supporting** domain. The shop needs its own words and its own moments. Moving an email from one computer to another is **generic**, so an outside email service does that. For the chat, it is the same: the facts and the checks are the store's own, and putting them into words is generic.

### The records

| Record | Kind | What it holds |
| --- | --- | --- |
| **Email** | Entity, a root of its own | Address, subject, text, number of tries, next try, and the time it was sent |
| **Email setting** | Entity, a root of its own | On or off for one account, and when it was changed |
| **Handled event** | Entity | The number of an event that was already used |
| **Chat** | Entity, a root of its own | Who it belongs to, and the time of the last question |
| **Question** | Entity inside the chat | The question, the answer or the reason why there is none, and the orders that were read |
| **Change of service** | Entity, never edited | The kind (email, text or AI), the service before and after, the reason, who and when |
| **Text message** | Entity, a root of its own | A text to staff about an alert, with the same tries as an email |

The service in use is not stored as a value of its own. It is the newest **change of service**, so the choice and its history can never disagree.

Each outside service sits behind an **adapter**. The worker only knows "sent" or "not sent", so a new service means one new adapter and no change to the tries.

The model is small, because the domain decides only a few things: does this moment need an email, does this customer want it, and may this answer be shown? It has no order, no payment and no parcel. It only has the numbers of the orders in the events and questions.

A customer without a saved setting has the emails on. So a new account needs no record here.

### It listens, and nobody waits

Notifications is a **conformist**. It takes the events as Ordering, Payments and Fulfillment send them, and asks for no special ones. No other service calls it to send an order email.

| Event | From | Email |
| --- | --- | --- |
| `PurchaseAccepted` | Ordering | The order is accepted |
| `PaymentVerified` | Payments | The payment is confirmed, for an order or for the difference of an exchange |
| `PurchaseClosedAfterDecline` | Ordering | The order is closed |
| `CancellationCommitted` | Ordering | A cancellation is final |
| `ParcelHandedOver` | Fulfillment | The shipper has the parcel |
| `DeliveryRecorded` | Fulfillment | The parcel is delivered |
| `RefundCompleted` | Payments | A refund is complete |

Two details show why the choice of the event matters:

- The email about a declined payment waits for Ordering, not for Payments. Payments knows that the money did not come. Only Ordering knows that the order is closed.
- Events carry no personal data, so many services can read them safely. Notifications asks the owner of the data when it needs a name.

### Rules that always hold

| Rule | What protects it |
| --- | --- |
| One event writes one email | The email and the number of the event are saved together. If the event comes again, it is ignored |
| An email is not lost before it is sent | It is saved first |
| Two copies of the service do not send the same email | Only one copy sends at a time |
| A customer changes only their own setting | The account comes from the sign-in, not from the request |
| A failed email can start again only once | "Send again" works only for an email in the failed list. A second press finds it no longer there |
| A customer reads only their own orders in the chat | Orders are read with the customer's own sign-in, and the service that owns them checks it |
| A visitor cannot continue the chat of another | A visitor's chat belongs to a secret in the browser. Only its fingerprint is saved |
| Questions at the same moment cannot pass the limit | A question is counted before the AI service gets it |
| An email or a chat changes no order | Notifications has no way to change an order, a payment or a parcel |

The saved email works like an **outbox**: the work is written down in the database first, and a worker does it after that.

The [architecture chapter](../06-architecture/refund-and-notification-collaboration.md#emails-to-customers) tells the same story from the view of the services. The same service also sends [alerts to staff](../06-architecture/refund-and-notification-collaboration.md#alerts-to-staff), but these are about the software and not about a customer.

## Requirements

| Number | Requirement |
| --- | --- |
| FR-NTF-001 | The order page shows the true state. Emails tell the customer about the important moments. |
| FR-NTF-003 | An email says only what is recorded. Writing or sending it completes nothing. |
| FR-NTF-004 | An email goes only to the customer of the order. To see the order, the customer must sign in. |
| FR-NTF-005 | A failed email changes nothing in the order. Trying again does not repeat a payment, a refund or a parcel. |
| FR-NTF-006 | The store knows if the email service took an email. It does not claim that somebody received or read it. |
| FR-NTF-007 | There are emails for an accepted order, the result of the payment, the handover, the delivery, a final cancellation and a completed refund. |
| FR-NTF-008 | Order emails are on at the start, and the customer can switch them off. The order page and the codes for signing in are not affected. |
| FR-NTF-009 | The setting is checked for every order email when it is written. |
| FR-NTF-010 | Only the signed-in customer can change the setting. It is for the whole account. |
| FR-NTF-011 | Emails that were skipped are not sent later. Only new moments are reported. |
| FR-NTF-012 | A message that cannot be sent is tried again for about a day. After that, an administrator can send it again. |
| FR-NTF-013 | An administrator chooses the email service, the text service and the AI service, with a reason. Waiting messages go through the new one. |
| FR-NTF-014 | Everybody can ask the AI chat about products, offers and delivery. A signed-in customer can also ask about their own orders. |
| FR-NTF-015 | The chat only answers. It changes nothing in the store. |
| FR-NTF-016 | An answer with a price, a stock number, an order number or a coupon code that does not match the store is not shown. |
| FR-NTF-017 | A visitor can ask up to 30 questions a day and 5 in a minute. |
| FR-NTF-018 | Questions of customers are saved, and operations staff and administrators can read them. A courier sees only questions about parcels of their own shipper. |
| FR-NTF-019 | Staff and couriers can ask the chat about their open work. These chats are not saved. |

## Workflows

| Number | Workflow | Where to read it |
| --- | --- | --- |
| WF-NTF-001 | Tell a customer about an important moment | [From an event to an email](#from-an-event-to-an-email) |
| WF-NTF-002 | Switch the order emails off or on | [Switching the emails off](#switching-the-emails-off) |
| WF-NTF-003 | Ask the AI chat | [From a question to an answer](#from-a-question-to-an-answer) |

## Test cases

Each line says what must be true. These are descriptions of tests, not test results.

| Number | What must be true |
| --- | --- |
| TV-NTF-001 | Each moment in the list writes its email, and the order page shows the same state. |
| TV-NTF-003 | No email says that something is paid, sent or refunded before it is recorded. A late email changes nothing on the order page. |
| TV-NTF-004 | If the email service does not answer, the order goes on. A new try makes no second payment, refund or parcel. |
| TV-NTF-005 | The number of an order is not enough to see it. Another customer cannot open it. |
| TV-NTF-006 | An email that waits is not shown as sent. |
| TV-NTF-007 | Packing, the inspection of a return and the approval of a refund write no email. |
| TV-NTF-008 | A new customer gets order emails and can switch them off. Another customer cannot change this. |
| TV-NTF-009 | The setting stops the email, but not the work behind it. |
| TV-NTF-010 | The setting works for all orders of the customer. Staff cannot change it. |
| TV-NTF-011 | After switching on again, no old email and no summary is sent. The next moment writes an email. |
| TV-NTF-012 | An email that was saved before the change can still arrive. |
| TV-NTF-014 | An email that the first service refuses goes out once through the second, after an administrator changes the service. |
| TV-NTF-015 | Only an administrator can change a service or send a failed message again. A change without a reason is refused. |
| TV-NTF-016 | A visitor who is not signed in gets no order in the chat. A customer cannot get the order of another customer, also with its number. |
| TV-NTF-017 | An answer with a wrong price or an unknown coupon code is not shown. A private code is named only to a customer who used it. |
| TV-NTF-018 | A request to cancel or refund something changes nothing. |
| TV-NTF-019 | The sixth question in one minute is refused, and so is the one after 30 in a day. |
| TV-NTF-020 | A courier sees no question about a parcel of another shipper. |

## What the store does not do

Some limits to know:

- **A failed email waits for a person.** After about a day the tries stop, and an administrator has to press "Send again". The customer still sees everything on the order page.
- **The list of failed messages does not show the address.** It shows the subject, which has the number of the order.
- **Where the service sleeps when idle, the tries are less regular.** It tries the waiting emails when something wakes it.
- **An email can come twice in a rare case.** This happens if the email service takes an email, but the service stops before it can save that.
- **The chat can be wrong or slow.** The store checks numbers and codes, not every sentence. The order page is the true state.
- **There is no email** about the steps of a return or an exchange, a refused cancellation or a failed refund. The order page shows the state.
- **There are no text messages** to customers, and no advertising.
- **A customer cannot choose** which order emails to get. All are on, or all are off.

These numbers stay in the list, so that nobody looks for something that is not there.

| Number | What is true |
| --- | --- |
| FR-NTF-002 | There is no inbox inside the store. Emails to sample addresses are saved, but not sent. |
| TV-NTF-002 | Only a developer can see the emails to sample addresses, on the developer's own computer. |
| TV-NTF-013 | The email service sends no report back, so the store accepts none. |

**Next folder:** [Workflows](../04-workflows/README.md), each task from start to end.
