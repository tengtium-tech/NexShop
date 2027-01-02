# Catalog and inventory

Version 1.0 | December 2026 | Status: first version.

This domain answers two questions: what does the shop sell, and how many can it still sell? The first answer almost never changes. The second one changes with every order.

The [Ordering service](../06-architecture/services/ordering.md) does the work for both. Finding a product is a separate topic, in [search and discovery](04-search-and-discovery.md).

- [The products](#the-products)
- [How stock is counted](#how-stock-is-counted)
- [When units are held and released](#when-units-are-held-and-released)
- [Two customers and the last unit](#two-customers-and-the-last-unit)
- [What administrators do](#what-administrators-do)
- [When a count finds too few units](#when-a-count-finds-too-few-units)
- [Returned items](#returned-items)
- [Warehouses](#warehouses)
- [The model](#the-model)
- [Requirements](#requirements), [workflows](#workflows) and [test cases](#test-cases)
- [What the store does not do](#what-the-store-does-not-do)

## The products

A **product** is what the customer looks at, such as the Northkey Quiet 75 keyboard. An **option** is what the customer buys, such as the sage one. Each option has its own code, price and stock.

| Option | Code | Price | First count |
| --- | --- | --- | --- |
| Northkey Quiet 75, Black | KEY-01-BLK | $79.00 | 12 |
| Northkey Quiet 75, White | KEY-01-WHT | $79.00 | 8 |
| Northkey Quiet 75, Sage | KEY-01-SGE | $84.00 | 0 |

A product has no price or stock of its own. When the customer chooses another option, the price and the stock on the page change with it. The basket and the order keep the code of the option, so nobody gets the wrong color.

The shop sells 24 products with 40 options, four products in each of six groups: keyboards, mice, headsets, webcams, USB hubs and chargers. All brands and products are invented, and the pictures are drawings. The [sample data](../02-business/07-demonstration-sample-data.md#products) lists them all.

The price in this list is the **normal price**. A [sale](05-checkout-and-payments.md#sales-and-flash-sales) lowers it for some time, for all options of a product. The page then shows the sale price, with the normal price crossed out. The list itself does not change.

**The list of products is a file that comes with the store.** It changes only with a new release. An order keeps its own copy of the name and the price, so an old order still reads right after a change.

An option that is sold out stays visible, marked as unavailable. It cannot be added to the basket. The shop takes no orders in advance.

## How stock is counted

There is one count for each option, and one place where the stock is.

| Word | What it means |
| --- | --- |
| **On hand** | Units on the shelf |
| **Held** | Units that open orders and replacements still need |
| **Saleable** | On hand minus held, and never less than zero. This is what the customer sees |

An example with a white keyboard:

| What happens | On hand | Held | Saleable |
| --- | --- | --- | --- |
| Start of the day | 8 | 0 | 8 |
| A customer orders 2 and has not paid yet | 8 | 2 | 6 |
| The customer pays | 8 | 2 | 6 |
| Another customer orders 1 and does not pay. The order closes | 8 | 2 | 6 |
| The parcel with 2 goes to the shipper | 6 | 0 | 6 |
| A delivery of 10 arrives | 16 | 0 | 16 |

Only *on hand* is saved. *Held* and *saleable* are worked out from the open orders each time. So the two can never disagree with the orders.

## When units are held and released

| Moment | What happens to the units |
| --- | --- |
| In the basket | Nothing. A basket holds no stock |
| The checkout page is open | Nothing |
| The customer places the order | Held |
| The customer pays | Still held, now without a time limit |
| The payment is declined, or 15 minutes pass | The order closes and the units are free |
| The order should close but the message is late | Free after 20 minutes in any case |
| Units are cancelled | Free |
| A cancellation waits for a decision by staff | Still held |
| A replacement or an exchange item is being prepared | Held |
| The parcel is handed to the shipper | They leave the count, once |

Opening the payment page again gives no extra time. The 15 minutes start when the order is placed.

### Why the order holds the item, and not the payment

The first order that is placed gets the last unit, also when somebody else could pay faster. A customer should never pay and then hear that the item is gone.

| | The order holds the item | The first payment gets the item |
| --- | --- | --- |
| Two customers want the last unit | One can pay. The other one reads "out of stock" before paying | Both can pay, and one of them needs a refund |
| A customer orders and does not pay | The item is blocked for a short time | Nothing is blocked |

NexShop works as in the first column. The weak side is the blocked item, and the limit of 15 minutes keeps it small. The second column fits a very busy sale better, where many people order and never pay.

A paid order keeps its units, and a new order cannot take them. Payment time matters only when [a count finds too few units](#when-a-count-finds-too-few-units).

## Two customers and the last unit

One white keyboard is left. Two customers press "Place order" in the same second.

1. The first order goes in. The second one waits at the door.
2. The store checks the stock for the first order, saves the order and opens the door.
3. The store checks the stock for the second order. The first order already holds the keyboard.
4. The second customer reads that the item is out of stock, and can change the basket.

Checking and saving are one step. An order goes in as a whole, or not at all. If one of three items is short, nothing is held and nothing is charged.

If the customer presses the button twice, or the answer gets lost and the page sends the order again, there is still one order, and the units are held once.

## What administrators do

| Task | What the administrator enters | What happens |
| --- | --- | --- |
| Record a delivery | How many units arrived, from 1 to 10,000. A note is optional | The count goes up by this number |
| Correct the count | How many units are on the shelf, from 0 to 100,000, and why the count is different | The count becomes this number |

**The stock history has a line for every change**, not only for these two tasks:

| Kind of line | When it is written |
| --- | --- |
| Start count | Once for each option, when its history begins |
| Delivery | An administrator records new units |
| Correction | An administrator corrects the count |
| Return | Staff put a returned item back when it passes the inspection |
| Shipped | A parcel is handed to the shipper |

Each line has the change, the new count, the person, the time and the reason, such as the number of the order. The lines of an option always add up to its units on hand. Nobody can change or delete a line, because the database refuses it. Only a reset of the sample data starts the history again. The stock page shows the newest 100 lines.

If two administrators change the same count at the same moment, the second one is told to refresh and try again.

**Low stock.** The dashboard lists the options with five saleable units or fewer, the lowest first. It is only a warning. It holds nothing.

Operations staff see the low stock list, but only administrators open the stock page and change a count.

## When a count finds too few units

An order holds its units before the customer pays. So a paid order can be short only if the shelf holds less than the count says, for example after damage. An administrator corrects the count, and the store settles the orders at once:

1. Replacements that customers already wait for come first.
2. Then the orders get their units, the oldest payment first.
3. For an order that gets too few, the customer's own setting decides: send the rest, or cancel the whole order.
4. The store cancels the missing units. Their refund waits for the approval of an administrator, like every refund.

"Send the rest" is the setting until the customer chooses something else. The customer finds it in the account.

## Returned items

A returned item does not go back into the stock by itself. "Received" only means that a parcel arrived. Somebody has to look at the item first.

Staff decide it when they record the inspection of a return or an exchange. The form has a tick for it, "Put back in stock", and it is off until somebody chooses it. With the tick, the units go up in the same step, and the stock history names the order. Without it, the stock does not change.

A faulty item can never go back in this way. If it was only the wrong item and nothing is broken, an administrator can still correct the count, with a reason.

The refund and the stock are separate. A customer gets the money for a passed return, whether the item can be sold again or not.

## Warehouses

A warehouse is an **address that returns go to**. The stock count is not divided over the warehouses.

- An administrator adds, changes and removes them. Each name is used once, and at least one always stays.
- Staff choose one when they approve a return that the customer drops off.
- The return keeps its own copy of the address. A later change does not send a parcel to the wrong place.

## The model

The [domain model](01-domain-model.md) explains the patterns. This part shows how they look in this domain.

### Records that belong together

| Root | Holds | Rule that it protects |
| --- | --- | --- |
| **Stock level** | The code of the option and the units on hand | Two people cannot overwrite each other's count |
| **Stock movement** | One line of the history: the kind, the change, the new count, the person, the time and the reason | It is never changed after it is saved, and the lines add up to the count |
| **Warehouse** | Name and address | Each name is used once |

The stock level and its movement are always saved together. So no change is without a record, whether a person made it or a parcel left.

**Why there is a count, and not only the history.** The count could be worked out from the lines each time. Checkout asks for it all day, so it is saved. The history is there to explain the count, and to check it.

**Why each option has its own record.** Somebody who counts keyboards does not block somebody who counts mice.

### Reference data and values

| Part | Why it is modeled this way |
| --- | --- |
| **Catalog** (products, options, groups) | It is read, never changed, while the store runs. So it needs no database, no history and no rules for editing |
| **Order line** | A **snapshot** of the option: code, name, price and quantity as the customer bought them |
| **Saleable stock** | A **calculated value**. It is not saved, because a saved copy could be wrong |

### Rules that always hold

| Rule | What protects it |
| --- | --- |
| Two orders never get the same last unit | Checkouts wait for each other, and the check and the order are saved in one step |
| Units leave the count once | The order remembers that it was handed over. A repeated message changes nothing |
| The time limit works without a clean-up job | An unpaid order older than 20 minutes is simply not counted |
| Every change of a count has a record | Both are saved in one step |
| The history is never rewritten | The database refuses to change or delete a line |

### Why stock belongs to Ordering

Stock could be a service of its own. Then "is there one left?" and "save the order" would be in two places, and a message would have to connect them. Between the two, somebody else could buy the last unit.

In one service they are one step. The price is that Ordering is bigger. In this shop, a correct answer about the last unit is worth more.

### How it relates to the others

- **Fulfillment** tells Ordering that a parcel was handed over (`EVT-FUL-002`). Ordering then takes the units off the count. Fulfillment itself knows no stock.
- **Returns** can put units back, in the same step as the inspection. See [returns and exchanges](08-returns-and-exchanges.md#can-the-item-be-sold-again).
- **Payments** tells Ordering that a payment was made or declined. Ordering decides what this means for the units.
- **Search** reads the products and the saleable units, and changes nothing.

Changes of the stock are not announced to other services. None of them needs to know.

### Where the model is simple on purpose

- **Only checkout waits in line.** Two replacements that are approved in the same moment can both count on the last unit. Staff see this when they pack.
- **Held units are counted from all open orders each time.** This is fast enough for thousands of open orders. A bigger shop would keep a running number.
- **Recording the same delivery twice adds it twice.** The store cannot know that both entries mean one delivery. The administrator corrects the count.

## Requirements

### Products

| Number | Requirement |
| --- | --- |
| FR-CAT-001 | A product page shows all options of a product, and the customer chooses one. |
| FR-CAT-002 | Each option has its own code, price and stock. |
| FR-CAT-003 | The basket and the order keep the chosen option. |
| FR-CAT-004 | The store itself decides the price when the order is placed. A price sent by the browser is not used. |
| FR-CAT-005 | The shop has 24 invented products in six groups. Options are not counted as products. |
| FR-CAT-006 | Name, price, details and picture of an option are the same on every page. The product page marks the picture as an illustration. |

### Stock

| Number | Requirement |
| --- | --- |
| FR-INV-001 | There is one stock location, with one count for each option. |
| FR-INV-002 | Placing the order holds the units, before the payment. Two orders cannot hold the same unit. |
| FR-INV-003 | A declined payment or the end of the 15 minutes frees the units. A paid order keeps them. |
| FR-INV-004 | A sold-out option stays visible and cannot be bought. There are no orders in advance. |
| FR-INV-005 | A basket holds no stock. The stock is checked when the order is placed. |
| FR-INV-007 | If one item is short, the whole order is refused, nothing is charged and the basket stays. |
| FR-INV-008 | The 15 minutes start when the order is placed and are never extended. Late closing cannot hold the units longer than 20 minutes. |
| FR-INV-010 | After a declined payment, the customer places a new order, and the stock is checked again. |
| FR-INV-012 | A returned item goes back in stock only when staff choose it at a passed inspection. It is counted once. |
| FR-INV-014 | An order with a discount holds its units like every other order. Its coupon and its flash sale units are held for the same time. |
| FR-INV-015 | Only administrators record deliveries and correct the count. A correction needs a reason. |
| FR-INV-016 | A faulty item, or an item that cannot be sold again, is not added to the stock. This has no effect on the refund. |
| FR-INV-017 | The dashboard warns about options with five saleable units or fewer. The warning holds nothing. |
| FR-INV-018 | Administrators can read the history of every change of the stock, with the reason and the person. Nobody can change or delete a line. |

## Workflows

| Number | Workflow | Where to read it |
| --- | --- | --- |
| WF-CAT-001 | Look at a product and choose an option | [The products](#the-products) |
| WF-INV-001 | See how many units can be sold | [How stock is counted](#how-stock-is-counted) |
| WF-INV-002 | Hold units for an order | [Two customers and the last unit](#two-customers-and-the-last-unit) |
| WF-INV-003 | Free the units, or take them off the count | [When units are held and released](#when-units-are-held-and-released) |

## Test cases

Each line says what must be true. These are descriptions of tests, not test results.

### Products

| Number | What must be true |
| --- | --- |
| TV-CAT-001 | Choosing another option shows its code, price and stock. |
| TV-CAT-002 | An order with an unknown code is refused. An order for one option never takes the stock of another. |
| TV-CAT-003 | The order uses the price of the store, also if the browser sends something else. |
| TV-CAT-004 | The shop has 24 products, four in each of the six groups. |
| TV-CAT-005 | The list, the product page and the basket show the same name, price and picture for an option. |

### Holding and freeing units

| Number | What must be true |
| --- | --- |
| TV-INV-001 | With one unit left and two orders in the same moment, one order goes in and the other is refused. |
| TV-INV-002 | An order for more than the saleable units is refused. No quantity and no option is changed. |
| TV-INV-003 | After a declined payment, the units are free. The same message a second time changes nothing. |
| TV-INV-005 | An old stock number on the page does not matter. The check uses the stock of that moment. |
| TV-INV-006 | Opening the checkout page holds nothing. Placing the order does. |
| TV-INV-007 | If one of several items is short, no item is held and nothing is charged. The basket stays. |
| TV-INV-008 | An unpaid order holds nothing after 20 minutes, also if the message to close it never came. |
| TV-INV-009 | A paid order keeps its units, however old it is. |
| TV-INV-013 | Handing over a parcel lowers the units on hand and the held units by the same number. Saleable stays the same. A repeated message changes nothing. |

### Deliveries and corrections

| Number | What must be true |
| --- | --- |
| TV-INV-012 | Receiving or passing a return does not change the stock without the tick. With it, the units go up once. For a fault, the tick is refused. |
| TV-INV-014 | Operations staff cannot record a delivery or correct a count. A correction without a reason is refused, and a count cannot be below zero. |
| TV-INV-015 | The low stock list shows options with five saleable units or fewer, the lowest first. |
| TV-INV-016 | Only administrators see the history. It shows the newest first, with the person and the reason. The lines of an option add up to its count, and the database refuses to change or delete one. |

## What the store does not do

These numbers stay in the list, so that nobody looks for something that is not there.

| Number | What is true |
| --- | --- |
| FR-CAT-007 | There is no page to add, change or retire a product. |
| WF-CAT-002 | Products change only with a new release of the store. |
| TV-CAT-006 | The catalog page for administrators is for reading only. |
| FR-INV-006 | Visitors do not get a stock of their own. They share one. |
| TV-INV-004 | An order of one visitor lowers the saleable units for everybody. |
| FR-INV-009 | A payment that arrives after the order closed does not take the units back. A person reviews it. |
| TV-INV-010 | A late payment holds no units and sends no parcel by itself. |
| FR-INV-011 | An exchange item is not held while the customer pays the difference. |
| TV-INV-011 | Another customer can buy the last unit in this time. |
| FR-INV-013 | There is no time limit of a day for an exchange. If the new option is cheaper, it is sent at once and does not wait for the refund. |
| TV-INV-017 | An order leaves in one parcel. No part of it stays held after that. |
| TV-INV-018 | There is no separate count for returned items that cannot be sold. |

**Next page:** [Search and discovery](04-search-and-discovery.md), how a customer finds the right product.
