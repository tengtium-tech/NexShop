# Returns and exchanges

Version 1.0 | December 2026 | Status: first version.

The parcel arrived, but something should go back. This domain takes care of it, from the request of the customer to the refund or the new item. The [Ordering](../06-architecture/services/ordering.md) service does this work, because it knows what was bought and for how much.

- [Three kinds of requests](#three-kinds-of-requests)
- [The way of a request](#the-way-of-a-request)
- [How the item comes back](#how-the-item-comes-back)
- [The inspection](#the-inspection)
- [A return](#a-return)
- [A faulty item](#a-faulty-item)
- [An exchange](#an-exchange)
- [Can the item be sold again?](#can-the-item-be-sold-again)
- [The model](#the-model)
- [Requirements](#requirements), [workflows](#workflows) and [test cases](#test-cases)
- [What the store does not do](#what-the-store-does-not-do)

## Three kinds of requests

| The customer says | Kind | What it leads to |
| --- | --- | --- |
| I do not want it any more | Return | The money for the item |
| I want another color or version | Exchange | Another option of the same product |
| It does not work, it arrived damaged, or it is the wrong item | Fault | A free new one, or the money if none is in stock |

All three have the same rules at the start:

- The customer can ask until **30 days after the delivery**. A day is 24 hours, so the time zone does not matter. Exactly 30 days is still in time.
- Only the request must be in time. The parcel, the inspection and the refund can be later.
- Nobody can make an exception, also not an administrator.
- The customer chooses the item and how many units. For a fault, a description is needed. Photos are not needed.
- A unit can be in one request only. If staff do not authorize a request, its units are free again. The customer can then ask in another way, for example as a fault.

A parcel that did not arrive, or that has missing units, is a [delivery problem](06-shipping-and-fulfillment.md#when-a-parcel-does-not-arrive) and not a return.

## The way of a request

| Step | Who | What is needed | If the answer is no |
| --- | --- | --- | --- |
| Request | Customer | The item, the units, the reason | |
| Authorize | Staff | The way back | Not authorized, with a reason for the customer |
| Send back | Customer or courier | A proof, within 14 days | |
| Receive | Staff | | |
| Inspect | Staff | What they found, in words | Failed, with a reason for the customer |

Staff means operations staff or an administrator. Every step keeps the person and the time. The customer sees the state and the notes that are written for customers. What staff write down as evidence stays with staff.

**No step sends money.** A passed inspection only says that something is owed.

## How the item comes back

Staff choose the way when they authorize the request.

| Way | What happens | What proves it |
| --- | --- | --- |
| **Drop-off** | The customer sends it with any carrier, to the warehouse that staff chose | The receipt number that the customer enters. Staff confirm it |
| **Pickup** | The courier of the shipper that brought the order collects it at the customer's address | The record of the courier |

- The customer has **14 days** after the authorization. The day on which the customer enters the receipt number counts. If staff check it later, it is still in time.
- A label alone proves nothing.
- Without a choice, it is a drop-off. Staff must then choose a warehouse, and the customer sees its name and address.
- Staff can change the warehouse until the customer enters a receipt number.
- A pickup is possible only if the store knows which shipper brought the order. No other courier sees it, and staff cannot record it. It stays on the courier's page until the warehouse has received the item.
- Staff can turn a pickup into a drop-off. The 14 days do not start again.

The warehouses are addresses for returns. An [administrator keeps the list](03-catalog-and-inventory.md#warehouses), and one always stays. A request keeps its own copy of the address, so a later change does not send a parcel to the wrong place.

## The inspection

Staff look at the item and write down what they found.

- **An opened item can pass.** A customer may open and try it. It should not be damaged, and everything that belongs to it should be there.
- **A faulty item is allowed to be broken.** For a fault, staff check if the problem is real.

If the inspection fails, there is no refund and no new item. The customer sees the reason.

When a return or an exchange passes, staff can also [put the item back in stock](#can-the-item-be-sold-again) in the same step.

## A return

After a passed inspection, the customer gets the price of the item and its tax, as it was paid, after a sale and a coupon. The first delivery is not refunded, also if everything is returned.

The refund needs [two people](07-cancellation-and-refunds.md#two-people-for-every-refund), and goes back the way it was paid. There is no store credit.

The customer pays the postage to send the item back, and arranges it with the carrier. The store does not take it off the refund.

## A faulty item

A new item is better than a refund, for the customer and for the shop. So the stock decides, not a person:

| When | The item is in stock | The item is out of stock |
| --- | --- | --- |
| Staff authorize the request | A replacement is planned. A refund cannot be chosen | A refund is planned. A replacement cannot be chosen |
| The inspection passes, and a replacement was planned | The new parcel is made at once, for free | The customer gets a refund |

The stock is checked twice, because it can change while the item travels. Nothing is held in between. If the refund was planned, it stays a refund, but staff can still send a new item when stock is back.

A case never ends with both. Before a replacement is sent, the store checks that no refund is prepared. An administrator must decline a prepared refund first.

Several units in one request are replaced together or refunded together. The customer can follow the new parcel: packing, with the carrier, out for delivery, delivered.

The refund for a fault has the item and its tax. The first delivery is not refunded.

## An exchange

An exchange stays inside one product. The customer can choose another option, or the same one again. One request has one item.

1. The returned item passes the inspection.
2. The customer asks for the price. The option must be in stock at this moment.
3. The price is valid for **15 minutes**. Asking again does not make it longer. After that, there is a new price.
4. The customer accepts it.

### The price

The store compares two amounts:

- **Credit:** what the customer paid for the old item, with its tax.
- **Cost:** today's normal price of the new option, minus the discount that the customer had, with 8% tax. The same option again costs exactly the credit, and so does another option with the same normal price.

So the customer pays or gets only the difference between the two options. The discount stays, also if the sale is over: the same percentage of the sale, and the same part of a coupon. A sale that runs only now does not count.

| Result | Example | What happens |
| --- | --- | --- |
| The same | A black keyboard for the same black one, or for a white one at the same normal price | The new parcel is made at once |
| More | A black one ($39.00) for a silver one ($42.00) | The customer pays $3.24. Then the parcel is made |
| Less | A silver one for a black one | The parcel is made at once. The refund of $3.24 waits for approval |

An example with a sale: the customer bought the black one with 15% off, for $33.15, and paid $35.80 with tax. The silver one also gets 15% off. It costs $35.70, and $38.56 with tax. The customer pays $2.76.

The delivery of the new item is free. The credit counts only in this exchange. The [money page](../02-business/05-money-allocation-and-cancellation-policies.md#the-price-of-an-exchange) has the full calculation.

The difference is a payment of its own, so the payment of the first order is never changed. If this payment arrives late, the new item is still sent.

### If the payment is declined

The customer is not charged, and the exchange stays open. The order page says so and has a button to try again, for the price that the customer already accepted.

Each try is a new payment, and the declined one stays in the history. Two things make sure that nobody pays twice:

1. **The old payment is closed first.** If the gateway says that it was paid after all, that payment counts and no new one starts. If the gateway gives no clear answer, no new one starts either, and the customer tries again later.
2. **The database allows only one.** An exchange can have many declined payments, but only one that is open or paid. So two tabs that try at the same moment get the same payment.

**The new item is not held.** The stock is checked when the price is made, and not again. When the last unit is sold in between, staff see it when they pack.

## Can the item be sold again?

This is another question than the refund. An opened mouse can be a good return, but not a new mouse to sell.

- The inspection has a tick, "Put back in stock". It is off, so nobody adds an item without thinking about it.
- With the tick, the units go back to the [stock](03-catalog-and-inventory.md#returned-items) in the same step as the inspection. The stock history keeps the person, the time and the order.
- Without it, the stock does not change. The note of the inspection stays with the request.
- The tick is only for a passed return or exchange. For a fault, the store refuses it. When the inspection fails, it has no effect.
- Operations staff and administrators can use it. The refund does not depend on it.

## The model

The [domain model](01-domain-model.md) explains the patterns. This part shows how they look in this domain.

### The case is a root of its own

A request is called a **case** in the code. It belongs to an order, but it has its own life: it starts after the delivery, and it can take weeks. So it is an **aggregate** of its own, with its own steps.

| Record | Kind | What it holds |
| --- | --- | --- |
| **Case** | Entity, the root | Kind, units, reason, deadline and state |
| **Step** | Entity inside the case | One thing that staff or a courier recorded: who, when, evidence, note |
| **Way back** | Entity inside the case | Drop-off or pickup, the address, the receipt number, and the plan for a fault |
| **Units** | Value | Which line of the order, and how many |
| **Remedy** | Entity, a root of its own | What the customer gets: a new item, a refund, or an exchange with its price |
| **Warehouse** | Entity, a root of its own | A name and an address for returns |

The units are the same value that a cancellation uses. So "two of the three mice" means the same everywhere.

### One table for all steps

The case is a **state machine**. One small table says which state each step needs, and where it leads:

| Step | Needs | Yes | No |
| --- | --- | --- | --- |
| Authorization | Requested | Authorized | Not authorized |
| Handover | Authorized | Sent back | |
| Receipt | Sent back | Received | |
| Inspection | Received | Inspection passed | Inspection failed |

All three kinds use the same table. A step that does not fit is refused. When the refund of a return or a fault is completed, the case becomes *Refunded*. The [picture](01-domain-model.md) of this life is in the domain model.

### The case and the remedy

A case says what went wrong. A **remedy** says what the customer gets for it. They are two records for two reasons:

- A delivery problem has a remedy too, but no case, because nothing comes back.
- An exchange price can be made again and again. The case does not change by that.

Each remedy names what it is for: `case:`, `exchange:` or `delivery:` with a number. This name is unique, so one problem never gets two parcels.

### What is saved and what is worked out

| Worked out | From |
| --- | --- |
| Units that can still go back | Bought units, minus cancelled ones, minus units in other requests |
| The end of the 14 days | The time of the authorization |
| What a return is worth | The prices in the order |

The end of the 30 days is saved in the case. So everybody can see later which date was used.

### Rules that always hold

| Rule | What protects it |
| --- | --- |
| A unit is never in two requests | The requests of an order have a running number, which is unique. Two at the same time cannot both be saved |
| A step is recorded once | Each step is unique in its case |
| A deadline cannot be moved | The service compares the times. There is no field to change them |
| An exchange stays in the product | The catalog says which options belong together, not the browser |
| A case never gets a replacement and a refund | A replaced case is not owed any money. Payments asks Ordering again before the money moves |
| A returned item is counted once | The units go back in the same step as the inspection, and a case has only one inspection |
| An old exchange price is never accepted | The time of the price is checked when the customer accepts |
| The difference is never paid twice | The declined payment is closed at the gateway before a new one starts, and the database allows only one open or paid payment |

### Who works together

| With | How |
| --- | --- |
| Fulfillment | Ordering asks which shipper brought the order. `ReplacementReady` tells Fulfillment to make the new parcel |
| Payments | It takes the difference of an exchange. `PaymentVerified` sends the parcel, `PaymentDeclined` lets the customer try again, and `RefundCompleted` closes the case |
| Stock | It is asked if a new item can be promised. A passed inspection can put the returned units back |

The [architecture chapter](../06-architecture/returns-exchanges-and-delivery-collaboration.md) tells the same story from the view of the services.

## Requirements

### Returns and faults

| Number | Requirement |
| --- | --- |
| FR-RET-001 | A customer can ask for a return until exactly 30 times 24 hours after the recorded delivery. |
| FR-RET-002 | Only the time of the request counts. Slow work by staff does not make it late. |
| FR-RET-003 | An opened and tried item can pass, if it is not damaged and complete. |
| FR-RET-004 | The result of the inspection is recorded before a refund can be prepared. Two people are needed for the refund. |
| FR-RET-005 | Only the owner of the order can make a request and see it. |
| FR-RET-006 | Request, receipt, inspection, refund and stock are different facts. One never proves another. |
| FR-RET-007 | The customer pays the postage of a normal return. For a confirmed fault, the shop pays it. |
| FR-RET-008 | A refund goes back to the original payment. There is no store credit. |
| FR-RET-009 | A return refunds the items with their tax, but not the first delivery. |
| FR-RET-010 | A returned item goes back in stock only if staff choose it when they record a passed inspection. It is a separate choice from the refund. |
| FR-RET-011 | Operations staff and administrators authorize requests and record inspections. This gives no right to send money or to change a rule. |
| FR-RET-012 | A customer can return some units of an item. A unit cannot be in two requests. |
| FR-RET-013 | A fault can be reported until exactly 30 times 24 hours after the recorded delivery. |
| FR-RET-014 | The item must be handed over within 14 days after the authorization. It can arrive later. |
| FR-RET-015 | A refund for a fault has the item and its tax, but not the first delivery. |
| FR-RET-016 | The customer chooses the reason, the items and the units. A fault needs a description. No photo is needed. |
| FR-RET-017 | Nobody can make an exception to a deadline. |
| FR-RET-018 | A faulty item, or an item that cannot be sold again, is not added to the stock. The note of the inspection is kept. |
| FR-RET-019 | The customer sees the state of each request, the notes for customers, and each step of a replacement. |
| FR-RET-020 | Staff choose a drop-off or a pickup. A pickup goes to the shipper that brought the order. Staff can turn it into a drop-off, and no deadline changes. |
| FR-RET-021 | An administrator keeps the list of warehouses for returns. Names are unique, and one always stays. A request keeps its own copy of the address. |
| FR-RET-022 | A confirmed fault gets a free replacement while the item is in stock, and a refund only when it is not. Never both. |

### Exchanges

| Number | Requirement |
| --- | --- |
| FR-EXC-001 | An exchange is for the same option or another option of the same product. |
| FR-EXC-002 | The store checks the option with its own catalog. Choosing it does not hold stock and does not fix a price. |
| FR-EXC-004 | The same option, or one with the same normal price, costs nothing. For another option, the customer pays or gets only the difference. |
| FR-EXC-005 | A new item is sent only after a passed inspection, an accepted price, and the payment of a difference. |
| FR-EXC-006 | If the new option is cheaper, the parcel does not wait for the refund. |
| FR-EXC-011 | The delivery of the new item is free, whatever the reason. |
| FR-EXC-012 | The credit is the price paid, with its tax. Another option is counted with today's normal price, minus the discount of the first order, and 8% tax. |

## Workflows

| Number | Workflow | Where to read it |
| --- | --- | --- |
| WF-RET-001 | Ask for a return, send the item back, and get the money | [The way of a request](#the-way-of-a-request) and [a return](#a-return) |
| WF-EXC-001 | Choose another option of the same product | [An exchange](#an-exchange) |
| WF-EXC-002 | Accept the price, pay the difference, and get the new item | [The price](#the-price) |
| WF-EXC-003 | The difference of an exchange is paid late | [The price](#the-price) |

## Test cases

Each line says what must be true. These are descriptions of tests, not test results.

### The request

| Number | What must be true |
| --- | --- |
| TV-RET-001 | The recorded delivery decides, not a date from the customer. |
| TV-RET-002 | A request exactly 30 days after the delivery is in time. One second later is too late, in every time zone. |
| TV-RET-005 | Another customer cannot see or change a request. |
| TV-RET-006 | Sending a request twice makes one request, one refund and one stock change. |
| TV-RET-015 | Some units can go back while the others stay. Nobody can ask for more units than are left. |
| TV-RET-016 | Each request for an exchange stays inside the product of its own item. |
| TV-RET-017 | A damaged item is not refused because it is damaged, if the customer reports a fault. |
| TV-RET-018 | Without a recorded delivery, a return cannot be asked for. |
| TV-RET-019 | A fault has the same 30 days as a return. |
| TV-RET-022 | A request without items or units is refused, and a fault without a description too. No photo is asked for. |
| TV-RET-023 | No role can go past a deadline. |
| TV-RET-025 | The day on which the customer confirms the receipt of the order does not change the 30 days. |

### The way back

| Number | What must be true |
| --- | --- |
| TV-RET-008 | The page says who pays the postage before the request is sent. No real label is bought. |
| TV-RET-020 | A handover within 14 days is in time, also if the item arrives later. A label alone is no handover. |
| TV-RET-026 | The page shows only what is recorded. It never changes a deadline. |
| TV-RET-027 | Without a choice, it is a drop-off. A receipt number that was entered in time counts, also if staff confirm it after the 14 days. After that, it cannot be changed. |
| TV-RET-028 | A pickup goes to the shipper that brought the order. Other couriers do not see it, and staff cannot record it. The deadline stays the same if it becomes a drop-off. |
| TV-RET-029 | Only an administrator changes the warehouses. Two cannot have the same name, and the last one cannot be removed. A change later does not change a request. |

### The inspection and the result

| Number | What must be true |
| --- | --- |
| TV-RET-003 | An opened item can pass. |
| TV-RET-004 | An inspection without a finding is refused. |
| TV-RET-007 | A received item is not a passed one, not a refunded one, and not one in stock. |
| TV-RET-009 | Choosing a fault as the reason does not prove the fault. |
| TV-RET-010 | A refund goes back to the original payment. |
| TV-RET-011 | A return never refunds the first delivery. |
| TV-RET-012 | Operations staff can put a returned item back in stock only with a passed inspection. They cannot change the count in another way. |
| TV-RET-013 | Putting an item back in stock adds one line to the stock history, with the person, the time, the units and the order. |
| TV-RET-014 | Customers cannot authorize or inspect. Staff who do it cannot skip the two people for a refund. |
| TV-RET-021 | A refund for a fault never has the first delivery in it. |
| TV-RET-024 | Without the tick, a returned item does not go into the stock, also after the refund. For a fault, the tick is refused. |
| TV-RET-030 | A faulty item that is in stock cannot be refunded, and one that is out of stock cannot be replaced. Passing makes one parcel or one refund. After a prepared refund is declined and stock is back, a replacement is possible. |

### Exchanges

| Number | What must be true |
| --- | --- |
| TV-EXC-001 | Another product is refused, also if the request was changed by hand. |
| TV-EXC-002 | Choosing an option holds nothing and sends nothing. Another option is never sent instead. |
| TV-EXC-003 | A repeated request does not make a second parcel. The first order still shows what was bought. |
| TV-EXC-005 | The same option costs nothing, also after a price change or after the sale. |
| TV-EXC-006 | A new price must be accepted again. The credit is used once. |
| TV-EXC-007 | Without a verified payment of the difference, no parcel is made. |
| TV-EXC-008 | A cheaper option is sent while its refund is still open. |
| TV-EXC-009 | Repeated messages about a payment, a refund or a parcel change nothing. |
| TV-EXC-013 | A late payment of the difference sends exactly the accepted option, without a second payment. |
| TV-EXC-017 | The price never has a delivery in it. |
| TV-EXC-018 | The first delivery, the postage and the new delivery are three different things. None of them changes the credit. |
| TV-EXC-019 | The examples on this page give exactly these amounts, also the one with a sale. |
| TV-EXC-020 | A price older than 15 minutes is refused. |
| TV-EXC-021 | The customer sees the credit, the cost and the difference, but no numbers of the payment gateway. |
| TV-EXC-022 | After a declined payment, the customer can pay the same difference again. The declined payment stays closed, and two tries at the same time make one new payment. |

## What the store does not do

Some limits to know:

- **The postage is not paid in the store.** The customer pays the carrier. For a confirmed fault, the shop would pay it back outside the store.
- **A request does not close by itself.** If the item is not sent within 14 days, the request stays open, and its units cannot be in a new one.
- **A failed item is not sent back in the store.** Its units stay in the request too.
- **A replacement cannot be returned or exchanged again.** Requests are only for the items of the first order.
- **An exchange does not become a refund.** If the option is out of stock, the customer tries again later.
- **An accepted difference has no deadline.** The exchange waits until it is paid.
- **The extra payment of an exchange cannot be refunded in the store.**
- **There is no email** about the steps of a request. The order page shows them. There are emails when the difference of an exchange is paid, when the new parcel leaves and arrives, and when a refund is complete.

These numbers stay in the list, so that nobody looks for something that is not there.

| Number | What is true |
| --- | --- |
| FR-EXC-003 | The stock is checked when the price is made. The new item is not held. |
| FR-EXC-007 | Nothing is held for 15 minutes. Only the price has this limit. |
| FR-EXC-008 | If the option is out of stock, the page says so. There is no other offer. |
| FR-EXC-009 | A late payment is not given back by the store. The new item is sent. |
| FR-EXC-010 | Nothing is held for 24 hours while a refund waits. |
| TV-EXC-004 | A customer can pay the difference for an item that another customer buys at the same moment. |
| TV-EXC-010 | An exchange that is not paid stays open, and no stock is released. |
| TV-EXC-011 | There is no old message that could release the stock of an exchange. |
| TV-EXC-012 | A missing option gives a message, not a refund. |
| TV-EXC-014 | A late payment starts no refund. |
| TV-EXC-015 | A cheaper option does not wait for the approval of the refund. |
| TV-EXC-016 | A payment and a refund of an exchange cannot meet, because an exchange has only one of them. |

**Next page:** [Customer notifications](09-customer-notifications.md), the emails on this way.
