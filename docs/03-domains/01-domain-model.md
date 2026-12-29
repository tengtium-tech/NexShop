# Domain model

Version 1.0 | December 2026 | Status: first version.

A domain model describes the business in a form that software can follow: the words, the records, and the rules that must always hold. NexShop is modeled with domain-driven design. This page explains the model, and why each pattern is there. The other pages of this folder describe one domain each.

The page goes from large to small:

1. [One language](#one-language)
2. [Which parts matter most](#which-parts-matter-most)
3. [Borders between the parts](#borders-between-the-parts)
4. [How the parts relate](#how-the-parts-relate)
5. [What belongs together](#what-belongs-together)
6. [Entities and values](#entities-and-values)
7. [The rules that always hold](#the-rules-that-always-hold)
8. [The life of a record](#the-life-of-a-record)
9. [Domain events](#domain-events)
10. [Where the code lives](#where-the-code-lives)
11. [One case through the model](#one-case-through-the-model)
12. [Patterns that are used, and patterns that are not](#patterns-that-are-used)

## One language

*Pattern: ubiquitous language.*

The business, these pages, the staff website and the code use the same words. The [glossary](../02-business/02-business-glossary.md) holds them. Some words are kept apart on purpose, because mixing them up costs money:

| Not the same | Why it matters |
| --- | --- |
| **On hand** and **saleable** | Four keyboards on the shelf, three of them sold but not yet sent: only one can be sold |
| **Approved refund** and **completed refund** | After the approval, the payment gateway still has to send the money |
| **Request** and **case step** | The customer asks. Staff authorize, receive and inspect |
| **Label** and **handover** | A printed label proves nothing. The parcel has left when the shipper has it |
| **Case** and **remedy** | A case is the problem. A remedy is what the customer gets for it |
| **Sale** and **coupon** | A sale changes the price that everybody sees. A coupon is a code that one customer uses for one order |
| **Normal price** and **price paid** | A refund gives back the price paid. An exchange compares normal prices, so a customer who bought in a sale keeps the discount |

The same thing can have a different name in another part of the business. Ordering says "order". Fulfillment says "parcel" for the same purchase, because it thinks about a box, an address and a shipper, and not about prices.

## Which parts matter most

*Pattern: subdomains.*

Not every part deserves the same effort. The most careful model is where the shop has its own, difficult rules.

| Kind | Parts | What that means here |
| --- | --- | --- |
| **Core** | Orders, what a customer pays after all discounts, cancellations, returns, exchanges, and what is owed | This is where a shop wins or loses trust. It has the richest model and its own layers of code |
| **Supporting** | Products and stock, search, parcels, control of payments and refunds, the money ledger, accounts, customer emails, the AI chat | Needed, and made for this shop, but with simpler rules |
| **Generic** | Checking a customer's sign-in, charging a card, moving a parcel, delivering an email, putting an answer into words | Every shop needs it in the same way. Outside services do it |

## Borders between the parts

*Pattern: bounded contexts.*

Inside a border, each word has one meaning and each record has one owner. NexShop has five borders in software, one for each service, and each has its own database.

| Bounded context | What it decides | What it leaves to others |
| --- | --- | --- |
| **Ordering** | What a product costs today with its sale, what a coupon gives, what was agreed, which units are still free to cancel or return, what the shop owes, how much is in stock | If money arrived, and where the parcel is |
| **Payments** | If a payment or refund really happened, and that no payment is refunded for more than was paid. It keeps the money ledger | How much is owed, and why |
| **Fulfillment** | If a parcel is packed, handed over or delivered, and if a parcel problem is real | What the customer gets for a problem |
| **Access** | Who somebody is, and their role | What that person may do with one order |
| **Notifications** | If a customer gets an email, and its words. If an answer of the AI chat may be shown | If the event in the email is true. It believes the sender. For the chat, it asks the owner of each fact |

Orders, returns and stock share one context on purpose. When a customer buys the last keyboard, the stock check and the order must be saved as one step. A border between them would make that promise much harder to keep.

Sales, coupons and free delivery are there for the same reason. The last use of a coupon and the last unit of a flash sale are promises like the last keyboard. They are checked and saved in the same step as the order.

The [services chapter](../06-architecture/bounded-contexts-and-service-boundaries.md) lists who owns each fact.

## How the parts relate

*Pattern: context map.*

![How the contexts relate. Ordering is the core. Access tells it who is asking. Payments and Fulfillment are partners of Ordering. Notifications hears events. The sign-in service, the payment gateways, the shippers, and the email, text and AI services are outside, and their words are translated at the border.](images/context-map.png)

| Between | Relationship | How it works |
| --- | --- | --- |
| Ordering and Payments, Ordering and Fulfillment | **Partnership** | Each needs the other. Payments asks Ordering what is owed. Ordering asks Fulfillment if a unit can still come out of the parcel. A change to one is planned with the other |
| Access and all others | **Open host service** | Every service asks the same question, "who is this?", and gets the same kind of answer. The picture shows only Ordering |
| Notifications and the senders of events | **Conformist** | It takes the events as they are and asks for no special ones |
| All five | **Published language** | Events and answers have an agreed form, written down in the [data and contracts](../07-data-and-contracts/README.md) folder |
| All five | **Shared kernel** | A very small common part: the form of events, who the caller is, what a valid delivery address is, and the 15 minutes to pay. Changing it touches everybody, so it stays small |
| NexShop and outside services | **Anti-corruption layer** | See below |

### Outside words stop at the border

Every payment gateway has its own names for "paid". Every shipper has its own list of parcel steps. If those words came in, the model would change each time a gateway changes.

So each outside service sits behind one adapter, and the adapter translates. For the rest of Payments, a payment is only *pending*, *declined* or *succeeded*. A new gateway means one new adapter, and the rules stay the same.

Fulfillment goes one step further. It saves the shipper's tracking status, but this status never makes a parcel "delivered". Only a delivery recorded by a courier or by staff does.

Access recognizes a customer by the permanent number that the sign-in service gives, never by the email address. An email address can change or move to another person.

The AI service gets the strictest border. It can only ask the store a few fixed questions, such as "find products" or "read this order". It cannot change anything, and an order is read with the customer's own sign-in. Before an answer is shown, the store compares its prices, stock numbers, order numbers and coupon codes with the facts that it gave.

## What belongs together

*Pattern: aggregates.*

An aggregate is a group of records that must be right together. One of them is the root. Other parts of the model point to the root by its number.

![Seven groups in Ordering. Order holds order lines, discounts, cancellations and decisions. Case holds steps and the way back. Remedy holds the exchange price. Stock level has its stock movements. Coupon holds its changes. Sale and free delivery stand alone.](images/aggregates.png)

### In Ordering

| Root | Holds | What it protects |
| --- | --- | --- |
| **Order** | Lines with their discount, the coupon used, the delivery discount, cancellations, and the decision on each cancellation | Nobody can cancel more units than were bought. The agreed price and address never change |
| **Case** | Its steps and the way back to the shop | Each step happens once, in order, with a name and the evidence |
| **Remedy** | The units to send, and the price of an exchange | One problem has one solution: never a replacement and a refund for the same thing |
| **Stock level** | One count for each option, with a movement for every change | Two people who count at the same time cannot overwrite each other. The movements add up to the count |
| **Sale** | The percentage, the products, the dates and the limits of a flash sale | It cannot be edited, only ended. So everybody who bought in it had the same terms |
| **Coupon** | The code, what it gives, its dates and limits, and a record of each change | A code is never used again for another coupon. What it gives never changes |
| **Free delivery offer** | The amount and the dates | A change is a new record. One offer counts at a time, and the older ones are the history |

**Why a case is not simply a part of the order.** A case can take weeks, and warehouse staff work on it while the customer opens a second one. So staff load and change the case alone. But a case is *created* through its order, because only the order knows which units are still free.

**Why a remedy is separate from a case.** A remedy can also come from a lost parcel, where there is no case at all. It has its own parcel and sometimes its own payment. It keeps one key that says what it is for, such as "exchange for this case", and that key can exist only once.

**Why the uses of a coupon are not a list inside the coupon.** Then every order with the same code would have to change the same record. Instead, each order keeps its own use, and the store counts them. An order that closes without payment stops counting, and nobody has to give the use back. The units of a flash sale work the same way.

### In the other services

| Service | Root | What it protects |
| --- | --- | --- |
| Payments | **Payment**, with its refunds | All refunds together are never more than the payment, also when two are sent at the same time |
| Payments | **Refund proposal** | The person who prepares a refund cannot approve it. Each cancellation or case has one proposal |
| Payments | **Dispute**, with its answers | What the gateway reported, and what administrators answered. The person who asks for a refund cannot approve it |
| Payments | **Ledger line** | Each movement of money is written once, together with the change that caused it, and is never changed |
| Fulfillment | **Parcel**, with tracking and courier steps | An order has one original parcel. A step cannot be skipped or done twice |
| Fulfillment | **Investigation**, with its finding | A report proves nothing until staff record what they found, once |
| Access | **Account**, with its outside sign-ins and saved addresses | A role never changes by signing in |
| Access | **Session** | Only a fingerprint of the key is saved, so a stolen copy of the data cannot be used to sign in |
| Notifications | **Email** | It is saved before it is sent, so a problem with the email service does not lose it |
| Notifications | **Chat**, with its questions and answers | A question is saved also when there is no answer. Only its owner can continue it |

## Entities and values

*Patterns: entities, value objects, snapshots.*

An **entity** has an identity and a life. Order NX-000123 stays the same order when it is paid, packed and delivered.

A **value** has no identity. Only its content counts, and it does not change. If the content is different, it is another value.

| Value | What it holds |
| --- | --- |
| Units of a line | Which line, which option, how many. Cancellations, cases and remedies all use it, so "two of the three mice" means the same everywhere |
| Address | Street, city, state and ZIP code. The rule for a valid address belongs to it |
| Discount of a line | The part of the coupon that belongs to one order line |
| Delivery price | The service, its price and the expected days |
| Money | A whole number of cents. Cents avoid the small errors of decimal fractions |

A **snapshot** is a copy that is right because it does not follow the original. An order keeps the product name, the price, the discount and the address from the moment of purchase. If a sale ends or a price changes tomorrow, yesterday's order still says what the customer agreed to.

Some facts are **worked out and never saved**, because a saved copy could become wrong:

| Fact | Worked out from |
| --- | --- |
| Status of an order | Its dates (paid, packing, shipped, delivered, closed) and its cancelled units. So the status cannot disagree with them |
| Saleable stock | Units on hand, minus what open orders and replacements still need |
| Price today | The normal price, and the largest discount of the sales that run now |
| Status of a sale or coupon (planned, running, used up, ended) | Its dates, its limits and the orders that count. So a sale starts and ends on time without a program that switches it |
| Units that can still be returned | Units bought, minus cancelled units, minus units in another case |
| Total of an order | Items after the discount, delivery and tax |

## The rules that always hold

*Pattern: invariants.*

An invariant is a rule that is true at every moment, also when two people click at the same time. For each one, the model names the record that protects it, and the database has the last word.

| Rule | What could break it | What protects it |
| --- | --- | --- |
| Two orders never get the same unit | Two customers buy the last keyboard in the same second | Checkouts wait for each other. The stock check and the new order are saved together |
| The last use of a coupon and the last unit of a flash sale are given once | Two customers use the last one in the same second | They are checked again while the checkout waits its turn, together with the stock |
| Nobody pays a price they did not see | A sale ends while the checkout page is open | The page sends the amounts that it showed. If they are different now, the order is refused with the new price. They are only compared, never charged |
| The parts of a discount are exactly the discount | A discount of $10.00 on three items | The parts are cut from a running total, so no cent is lost or added |
| The same click never counts twice | The customer presses "Place order" again on a slow phone | Each attempt has its own number. A repeat gets the first order back |
| Nobody claims more units than they bought | Two cancellations or two returns at the same moment | Requests of one order are numbered. Two cannot get the same number, so one of them must look again |
| A refund is never more than the payment | Two refunds at the same moment | The amount is reserved first, on the payment. The second refund then sees what is left |
| One problem has one solution | Staff send a replacement while a refund is prepared | Each remedy and each proposal has one key. Payments asks Ordering again just before the money moves |
| A step is recorded once | Two staff members inspect the same item | Each case can hold each step once. The second person sees who was first |
| A paid order never closes by mistake | A late "declined" message arrives after "paid" | The order ignores it |
| History is never rewritten | Somebody edits a line of the money ledger or the stock history | The database refuses to change or delete it. A mistake is corrected with a new line. Only a reset of the sample data starts again |
| The paid amount is the agreed amount | A payment with another amount | The order refuses it, and a person must look |

Two ways of handling these clashes are used:

- **Wait your turn.** Only checkout does this, because the check covers the stock, the sales and the coupons of all open orders.
- **Try, and notice.** All others save first and find out if somebody else was faster. Clashes are rare there, so waiting would only make the store slower.

## The life of a record

*Pattern: state machine.*

A case moves through fixed steps. The model holds one small table that says which step is allowed from which status. Everything else is refused.

![The life of a case. Requested becomes Authorized or Not authorized. Authorized becomes Sent back, then Received. After the inspection it is Passed or Failed. A passed case ends with a refund or with a new item.](images/case-life.png)

| Step | Needs | Leads to |
| --- | --- | --- |
| Authorize | Requested | Authorized, or not authorized |
| Record the way back | Authorized, within 14 days | Sent back |
| Receive | Sent back | Received |
| Inspect | Received | Passed, or failed |
| Refund | Passed | Refunded, when the money has really gone back |

After a passed inspection, a return gives the money back. An exchange sends the other option. A fault sends the same item again, or gives the money back if it is out of stock.

A request that was not authorized gives its units back, so the customer can ask again, for example as a fault.

**Late messages never move a record back.** Messages can arrive in the wrong order. When "out for delivery" comes before "packing started", the replacement stays "out for delivery".

## Domain events

*Patterns: domain events, outbox, inbox, eventual consistency.*

A domain event is something that happened and that others care about. Its name is in the past tense, and nobody can refuse it.

| Event | Sent by | Meaning |
| --- | --- | --- |
| `PurchaseAccepted` | Ordering | The customer placed an order |
| `PurchaseReady` | Ordering | It is paid, so the warehouse can start |
| `PurchaseClosedAfterDecline` | Ordering | It was not paid, so it closed |
| `CancellationCommitted` | Ordering | Units are cancelled for good, by the customer, by staff, because a count found too few, or because the payment was lost in a dispute |
| `ReplacementReady` | Ordering | A free or exchanged item must be sent |
| `PaymentVerified`, `PaymentDeclined` | Payments | The result of a payment, for an order or for the difference of an exchange |
| `RefundCompleted`, `RefundFailed` | Payments | The result of a refund |
| `DisputeLost` | Payments | The customer got the money back through a dispute |
| `PackingStarted`, `ParcelHandedOver`, `CourierStepRecorded`, `DeliveryRecorded` | Fulfillment | Where the parcel is |

Three rules keep them reliable:

1. **The event is saved together with the change**, in the sender's own database (outbox). There is never a paid order without its event.
2. **The receiver remembers what it handled** (inbox). The same event a second time changes nothing.
3. **An event carries no customer name, address or email.** It says which order. Who needs more asks the owner.

This means the services do not agree at every second. After a payment, the order may say "Waiting for payment" for a moment longer. The business accepts that. What must agree at once, such as stock and orders, stays inside one context.

No central program directs the steps. Each service reacts to events and knows its own next step. The [chapter about messages](../06-architecture/messaging-reliability-and-recovery.md) follows one event from start to end.

## Where the code lives

*Patterns: layers, ports and adapters, domain service, unit of work.*

Ordering has the core rules, so it has four layers. Each layer only knows the ones closer to the middle.

| Layer | What is in it | Example |
| --- | --- | --- |
| **Domain** | Records and rules. No database, no web, no broker | How much a cancellation refunds |
| **Application** | One use case for each thing a person can do. It loads the records, asks other services, lets the domain decide, and saves | "Cancel these units" |
| **Infrastructure** | The database and the calls to other services | Asking Fulfillment about a parcel |
| **Web** | Addresses that the websites call | Receiving the request |

- **Ports.** The application layer says what it needs in business words, such as "can these units still come out of the parcel?". Infrastructure gives the answer. So the core does not know how another service is called.
- **Domain service.** Some rules belong to no single record. The tax calculation is one: orders, cancellations and exchanges all use it. The price of today is another, because it needs the list of products and all running sales.
- **Unit of work.** A use case changes several records and saves them once, with its event. All of it happens, or none.

The other four services keep their records and rules in one project, sorted by feature. Their rules are fewer, and four layers would add files without adding safety.

## One case through the model

A customer bought a black keyboard for $39 and wants the silver one, which costs $42.

1. **The order** checks that the keyboard was delivered, that the 30 days are not over, and that the unit is not in another case.
2. **A case** starts, with the kind "exchange". Staff authorize it, receive the keyboard and inspect it. Four steps are saved, from the approval to the inspection, each with the name of the person.
3. **A remedy** is made with a price. The customer gets credit for what was paid, $42.12 with tax. The silver one costs $45.36 with tax. The difference is $3.24, and this price stays open for 15 minutes. (In a sale with 15% off, the same 15% would come off the silver one too, and the difference would be $2.76.)
4. The customer accepts. **A second payment** starts for $3.24. The first payment is not touched.
5. `PaymentVerified` arrives. The remedy sends `ReplacementReady`.
6. **Fulfillment** makes a new parcel. The original parcel stays as it was.
7. `DeliveryRecorded` arrives, and the remedy is complete.

No step reads the database of another service, and each number has one owner.

## Patterns that are used

| Pattern | Where to see it |
| --- | --- |
| Ubiquitous language | The glossary, the staff website and the names in the code |
| Subdomains, bounded contexts, context map | Five services, with the core in Ordering |
| Aggregate, entity, value object | Order, case, remedy, payment, parcel; units, address |
| Snapshot | Price, discount, product name and address on an order |
| Invariant | Units, stock, limits of a coupon or flash sale, refund total |
| Append-only record | Money ledger, stock history, free delivery offers, changes of the payment gateway |
| State machine | Cases and parcels |
| Domain event, outbox, inbox | Every message between services |
| Anti-corruption layer, ports and adapters | Payment gateways, shippers, sign-in, calls between services |
| Domain service, use case, unit of work | Tax, today's prices, "cancel these units", one save |
| Repeat-safe operations | Checkout, cancellation, refund, every event |

### Patterns that are not used

| Pattern | Why not |
| --- | --- |
| Saving every change as an event and rebuilding records from it (event sourcing) | Money and stock have a history that cannot be changed, and decisions and case steps keep theirs. The count and the payment are still saved as they are now, so nothing has to be rebuilt |
| Separate models for reading and writing (CQRS) | The lists are small enough to read from the same records |
| A central program that directs every step (orchestrated saga) | The chains are short, and each service knows its next step |
| One general storage class for every record (generic repository) | Use cases ask the questions they need through one port |

### Where the model is simple on purpose

- **Some rules sit in the use case and not inside the record.** A cancellation needs an answer from Fulfillment first, so the use case asks, checks and then changes the order. The records do not block a wrong change by themselves.
- **Two aggregates are sometimes saved together.** When a parcel leaves, the order and the stock count change in one step. When a returned item passes the inspection and staff put it back in stock, the case and the stock count do. When a fault passes, the case and its remedy do. They share one database, and a gap between them would be worse.
- **A cancelled unit stays used in a flash sale.** After the payment, it does not go back to the sale, so a sale that is sold out stays sold out.
- **The ledger has one line for each movement**, with a plus or a minus. It is not bookkeeping with two accounts for each amount.
- **There is one currency**, so money is a plain number of cents without a currency name.
- **Checkout is the only place that locks the stock.** Two replacements that are approved at the same moment can both count on the last unit. Staff see this when they pack.
- **An exchange price does not hold the item.** It can sell out during the 15 minutes.
- **A parcel problem and a return are checked apart.** If a customer reports both for the same unit, the staff member who approves the money sees both.

**Next page:** [Access and identity](02-access-and-identity.md), who somebody is and what they may do.
