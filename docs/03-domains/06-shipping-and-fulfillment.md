# Shipping and fulfillment

Version 1.0 | December 2026 | Status: first version.

This domain brings a paid order to the customer's door. It answers one question: where is the parcel? The [Fulfillment service](../06-architecture/services/fulfillment.md) does this work.

The shippers' test systems are used. No real parcel is sent, and no real label is bought.

- [Choosing the delivery](#choosing-the-delivery)
- [The address](#the-address)
- [From the shelf to the door](#from-the-shelf-to-the-door)
- [In the warehouse](#in-the-warehouse)
- [With the courier](#with-the-courier)
- [Following a parcel](#following-a-parcel)
- [When a parcel does not arrive](#when-a-parcel-does-not-arrive)
- [The model](#the-model)
- [Requirements](#requirements), [workflows](#workflows) and [test cases](#test-cases)
- [What the store does not do](#what-the-store-does-not-do)

## Choosing the delivery

| Service | Price | Estimate |
| --- | --- | --- |
| Standard | $5.00 | 3 to 5 business days |
| Express | $14.00 | 1 to 2 business days |

The customer types an address or chooses a saved one, and then sees both services. The [tax](05-checkout-and-payments.md#what-the-customer-pays) on the delivery is 8%, as for the items.

The prices are the store's own and are the same for every address. They do not come from a shipper. When the order is placed, Ordering asks Fulfillment for the price again, so the browser cannot change it.

**Standard delivery can be free**, from an amount that an administrator sets or with a coupon. Ordering decides this, not Fulfillment. Express always costs $14.00. See [free delivery](05-checkout-and-payments.md#free-delivery).

The customer does not choose the shipper. Staff do that later, when the parcel is ready.

## The address

The store delivers in the 48 connected states and Washington, DC. An address needs a street, a city, a state and a ZIP code of five digits. The store does not check if the street really exists.

**The address of an order cannot be changed**, not by the customer and not by staff. For a different address, the customer cancels the order and orders again, with the prices and the stock of that moment. A change in the address book is only for new orders.

## From the shelf to the door

| Step | Who does it | The parcel is |
| --- | --- | --- |
| The order is paid | Ordering tells Fulfillment | Waiting to be packed |
| Start packing | Staff | Being packed |
| Make the label | Staff | Ready for handover |
| Hand it over | Staff choose the shipper | With the shipper |
| Accept it | The courier of this shipper | With the courier |
| Take it out | The courier | Out for delivery |
| Deliver it | The courier | Delivered |

The steps happen in this order. Only "Take it out" can be left out. If two people record the same step, the second one is told that it is already done.

**One order travels in one parcel.** It has everything that the customer still wants. Units that were cancelled before are not in it. If everything was cancelled, there is no parcel.

A replacement travels in a parcel of its own, with its own number. NX-000123 is the parcel of the order, and NX-000123-P1 is the first replacement.

## In the warehouse

Operations staff and administrators work with the same list. Open parcels come first, the newest at the top.

- **Packing** ends the time in which a customer can cancel alone. After that, staff decide about a [cancellation](07-cancellation-and-refunds.md).
- **A label is not a shipment.** The customer sees "Handed to the carrier" only after the handover.
- **The handover** is the moment when the units leave the [stock count](03-catalog-and-inventory.md). This happens once.

### Choosing the shipper

Staff choose the shipper at the handover. An administrator sets the usual one. Only shippers that are set up can be chosen.

The store first tells the shipper, and gets a tracking number. Then it saves the handover. If the shipper does not answer, the parcel stays ready, and staff try again.

One shipper only follows parcels that another company carries. For this one, staff can type the tracking number of the other company.

## With the courier

Each shipper has its own courier. A courier signs in and sees only the parcels that were handed to this shipper. A parcel of another shipper looks as if it does not exist.

The courier must accept a parcel first. Then the courier can record:

| Record | What happens |
| --- | --- |
| Out for delivery | The customer sees it, with the time |
| Delivered | The order is delivered. The time to return or report something starts |
| Not delivered, try again | A reason is needed. The parcel stays with the courier |
| Not delivered, back to the warehouse | A reason is needed. The parcel is ready for handover again, to the same shipper or to another one |

After a second handover, the courier must accept the parcel again.

**Only the courier's record makes a parcel delivered.** The shippers also send their own tracking updates. The store keeps them, but they never change the order. The reason is that most test systems answer with fixed examples, which say nothing about this parcel.

## Following a parcel

The order page shows the shipper and the tracking number of each parcel. The number opens a page with the steps that the shipper knows.

- The store asks the shipper when the page is opened. The answer is used again for one minute.
- If a test system answers with a fixed trip, the page says so.
- If the shipper does not answer, the page says that too. The order page still shows the steps that the store knows.

The [estimated delivery](05-checkout-and-payments.md#estimated-delivery) is counted by the store, not by the shipper.

## When a parcel does not arrive

1. The customer opens the order and reports the problem, in words.
2. Staff look into it and write down what they checked.
3. Staff confirm the problem, or say why not. The customer sees the answer, but not the evidence.
4. If it is confirmed, the customer chooses a free replacement or a refund.

### What can be reported, and until when

| The parcel is | The customer can report | Until |
| --- | --- | --- |
| Handed over, not delivered | It has not arrived | 60 days after the handover |
| Delivered | It says delivered, but I did not get it | 30 days after the delivery |
| Delivered | Some units are missing | 30 days after the delivery |

A day is 24 hours, so the time zone of the customer does not matter. Only the report must be in time. Staff can finish later.

The store never guesses a date. Without a recorded delivery, the 30 days cannot start.

There is one report for a whole parcel. Missing units can be reported in several reports, but never the same unit twice. If nothing at all arrived, it is a report for the whole parcel.

### What the customer gets

| The problem | Replacement | Refund |
| --- | --- | --- |
| The whole parcel is lost | All units, for free | All units with their tax, and the delivery with its tax |
| Some units are missing | The missing units, for free | The missing units with their tax. The delivery is not refunded |

- A replacement is possible only if every unit is in stock. If not, the customer can choose the refund. The store never sends a different option.
- The customer chooses once. The choice cannot be changed.
- Confirming a problem sends no money. The refund still needs to be prepared by one person and [approved by another](07-cancellation-and-refunds.md).
- Nobody has to send back what never arrived.

An example: an order has a keyboard for $40.00 and a mouse for $20.00, with delivery for $5.00. With tax, the customer paid $70.20. Only the mouse is missing. The refund is $20.00 and $1.60 tax, so $21.60. The shop keeps $48.60 for the keyboard and the delivery.

## The model

The [domain model](01-domain-model.md) explains the patterns. This part shows how they look in this domain.

### The same purchase, another meaning

Ordering has an order. Fulfillment has a **parcel**. Both come from one purchase, but they answer different questions.

| | Order, in Ordering | Parcel, in Fulfillment |
| --- | --- | --- |
| Is about | What was agreed | A box with an address |
| Has prices | Yes | No |
| Has cancelled units | Yes, as history | No, only what must go into the box |
| Ends | After the time for returns | At the door |

When an order is paid, Fulfillment makes its own copy of the units, the name and the address. So the warehouse can work when Ordering does not answer. The copy cannot get old, because the address of an order never changes. Only the units can change, and there Ordering tells Fulfillment.

### The records

| Record | Kind | What it holds |
| --- | --- | --- |
| **Parcel** | Entity, the root | Units, name, address, and the dates of packing, handover and delivery |
| **Address, units** | Values | They have no life of their own. They are saved inside the parcel |
| **Tracking** | Belongs to one parcel | The shipper, the tracking number, and what the shipper said last |
| **Courier progress** | Belongs to one parcel | What the courier recorded. It starts again after a new handover |
| **Delivery report** | Entity, a root of its own | What the customer reported, and its deadline |
| **Finding** | Entity inside the report | What staff found out. One for each report |
| **Usual shipper** | One row | The choice of the administrator |

**The state of a parcel is not saved.** It is worked out from what happened: packing started, a label exists, it was handed over, it was delivered. So the state always agrees with the dates.

**What the courier says and what the shipper says are kept apart.** They are different facts from different people. Only the first one can move the order.

### Rules that always hold

| Rule | What protects it |
| --- | --- |
| An order never has two original parcels | The order number is unique in Fulfillment |
| Steps happen in order | Each step names the state that it needs. In any other state it is refused |
| Two people cannot record the same step | The parcel has a version. The second save fails |
| A unit cannot be packed and cancelled at the same moment | Ordering asks Fulfillment before it cancels. Both change the same parcel, so only one can win |
| A courier works only the parcels of the own shipper | The shipper of the courier's account is compared on every request |
| A unit is reported missing only once | Reports of an order have a running number, which is unique. Two at the same time cannot both be saved |
| A problem has one answer | One finding for each report, and one remedy for each finding |

### Who decides about the last moment

A customer cancels in the same second in which staff start packing. Only Fulfillment knows what really happens at the packing table. So Ordering does not look at its own copy. It asks, and Fulfillment answers *not started*, *applied*, *packing started* or *shipped*.

The question names the units that should **stay**, not the units to remove. So the same question twice gives the same result.

### The border to the shippers

Each shipper has one **adapter**, an **anti-corruption layer**. It does three things: hand over a parcel, ask where it is, and read an update. The rest of Fulfillment never sees a word from a shipper. An update counts only if the shipper can prove that it sent it.

### Events

| Event | From | What happens next |
| --- | --- | --- |
| `PurchaseReady` | Ordering | Fulfillment makes the parcel |
| `ReplacementReady` | Ordering | Fulfillment makes a parcel for the replacement |
| `PackingStarted` | Fulfillment | The order page shows it |
| `ParcelHandedOver` | Fulfillment | Ordering lowers the stock. The customer gets an email |
| `CourierStepRecorded` | Fulfillment | The order page shows it |
| `DeliveryRecorded` | Fulfillment | The order is delivered. The customer gets an email |

An event has no name and no address in it. Fulfillment asks Ordering for them when it makes the parcel. The [fulfillment and cancellation](../06-architecture/fulfillment-and-cancellation-collaboration.md) chapter shows the steps in a picture.

## Requirements

### Delivery and address

| Number | Requirement |
| --- | --- |
| FR-SHP-001 | Before ordering, the customer sees the delivery services and their prices, and chooses one. |
| FR-SHP-003 | The chosen service and its price are saved in the order. If delivery was free, the order also keeps how much was taken off. |
| FR-SHP-004 | Only test systems are used. No real label is bought and no real parcel is sent. |
| FR-SHP-007 | The delivery of an exchange item is free for the customer, whatever the reason. |
| FR-SHP-008 | The store delivers only in the 48 connected states and Washington, DC. |
| FR-SHP-018 | The address of an order cannot be changed by anybody. |

### Packing and delivery

| Number | Requirement |
| --- | --- |
| FR-SHP-006 | Packing and handover decide if a customer can still cancel. An old page in the browser does not. |
| FR-SHP-009 | All units of an order that were not cancelled travel in one parcel. A replacement has its own parcel. |
| FR-SHP-010 | An order counts as sent at the handover, not when the label is made. |
| FR-SHP-020 | The courier of the shipper accepts a parcel, and then records out for delivery, a failed attempt or the delivery. Only this record makes the parcel delivered. The customer sees each step. |

### Delivery problems

| Number | Requirement |
| --- | --- |
| FR-SHP-011 | After staff confirm that a parcel is lost, the customer chooses the same items again, if they are in stock, or a refund. |
| FR-SHP-012 | A refund for a lost parcel has all its units, the delivery and the tax of both. |
| FR-SHP-013 | A replacement after a delivery problem costs the customer nothing. |
| FR-SHP-014 | "Delivered, but not received" can be reported until 30 days after the delivery. |
| FR-SHP-015 | "Not arrived" can be reported until 60 days after the handover. |
| FR-SHP-016 | Operations staff or an administrator confirm the problem and write down the evidence. This does not approve a refund. |
| FR-SHP-019 | For missing units, the customer chooses the same units again or their price and tax. The delivery is not refunded. |

## Workflows

| Number | Workflow | Where to read it |
| --- | --- | --- |
| WF-SHP-001 | Choose the delivery | [Choosing the delivery](#choosing-the-delivery) |
| WF-SHP-002 | Pack, hand over and deliver a parcel | [From the shelf to the door](#from-the-shelf-to-the-door) |
| WF-SHP-003 | Report a parcel that did not arrive, and solve it | [When a parcel does not arrive](#when-a-parcel-does-not-arrive) |

## Test cases

Each line says what must be true. These are descriptions of tests, not test results.

### Delivery and address

| Number | What must be true |
| --- | --- |
| TV-SHP-001 | The total before the order has the chosen service and its price. |
| TV-SHP-003 | After a change of the address, the services must be asked for again. The price in an order stays. |
| TV-SHP-004 | Nothing in the store can buy a real label. |
| TV-SHP-007 | The price of an exchange never has a delivery in it. |
| TV-SHP-010 | An address outside the 48 states and Washington, DC is refused everywhere. An accepted state does not prove that the street exists. |
| TV-SHP-023 | A change in the address book, and any role of staff, cannot change the address of an order. |
| TV-SHP-028 | Ordering gets the delivery price from Fulfillment, not from the browser. |

### Packing and delivery

| Number | What must be true |
| --- | --- |
| TV-SHP-006 | If packing and a cancellation happen at the same moment, only one of them counts. |
| TV-SHP-011 | All units that were not cancelled are in one parcel. If all were cancelled, there is no parcel to pack. |
| TV-SHP-012 | A label or packing alone does not make an order sent. A second handover of the same parcel is refused, and the stock goes down once. |
| TV-SHP-027 | An update that cannot prove who sent it is refused and changes nothing. |
| TV-SHP-029 | An order and its replacement are two parcels. A step for one never changes the other. |
| TV-SHP-030 | A courier must accept a parcel before anything else, and only once. A courier of another shipper cannot see it. An update that says "delivered" does not deliver it. |
| TV-SHP-031 | After a failed attempt, the courier can try again. A parcel that came back leaves the courier's list, can be handed over again, and must be accepted again. The customer sees the steps and the reason. |

### Delivery problems

| Number | What must be true |
| --- | --- |
| TV-SHP-008 | A missing parcel and a faulty item have different reports and different deadlines. |
| TV-SHP-009 | A return counts as sent when its handover is recorded. A handover within 14 days is in time, also if the item arrives later. |
| TV-SHP-013 | A report alone gives nothing. Staff must confirm it. A record of the delivery alone does not end it. |
| TV-SHP-014 | A confirmed loss offers the same items or a refund, never a different option. |
| TV-SHP-015 | The same report or choice a second time does not make a second replacement or refund. |
| TV-SHP-016 | The refund for a lost parcel uses the prices of the order, once, also when prices are different today. |
| TV-SHP-017 | A replacement has the same options and costs nothing. If one is out of stock, only the refund is possible. |
| TV-SHP-018 | A report exactly 30 days after the delivery is in time. One second later is too late. |
| TV-SHP-019 | Without a recorded delivery, no delivery date is invented. |
| TV-SHP-020 | A report exactly 60 days after the handover is in time. A new label or a tracking update does not change this date. |
| TV-SHP-021 | A customer or a courier cannot confirm a problem. |
| TV-SHP-024 | In the example, the refund is $21.60, and $48.60 stays with the shop. |
| TV-SHP-025 | Nobody can report more missing units than the parcel had. The missing units do not go back into the stock. |

## What the store does not do

Some limits to know:

- **A problem with a replacement cannot be reported in the store.** Reports are for the parcel of the order.
- **One report for a whole parcel, also if staff did not confirm it.** The customer cannot report the same parcel again. After a report about missing units, the whole parcel cannot be reported either.
- **Units in a return are not taken off a delivery problem.** Staff see both and check them before they approve money.
- **After a parcel came back to the warehouse**, the 60 days start again at the new handover.
- **There is no email** when a customer reports a problem or when staff answer. The order page shows it.

These numbers stay in the list, so that nobody looks for something that is not there.

| Number | What is true |
| --- | --- |
| FR-SHP-002 | Delivery prices do not come from a shipper, so no other price is needed when a shipper does not answer. |
| TV-SHP-002 | The page shows the same two prices every time. |
| TV-SHP-026 | A delivery price does not expire. The store reads it again when the order is placed. |
| FR-SHP-005 | Visitors do not get parcels of their own. They share one store. |
| TV-SHP-005 | Staff see the parcels of all visitors in one list. |
| FR-SHP-017 | If a lost parcel arrives after all, there is no page to record it. A replacement or a refund that was started goes on. |
| WF-SHP-004 | A person decides what to do about a parcel that arrived late. |
| TV-SHP-022 | A late delivery never charges the customer, and never stops a refund by itself. |

**Next page:** [Cancellation and refunds](07-cancellation-and-refunds.md), when a customer does not want the order any more.
