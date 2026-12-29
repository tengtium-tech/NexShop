# Checkout and payments

Version 1.0 | December 2026 | Status: first version.

This domain turns a basket into a paid order. Two services share the work:

- [Ordering](../06-architecture/services/ordering.md) decides if the order can be accepted, and what it costs.
- [Payments](../06-architecture/services/payments.md) finds out if the money really arrived.

All payments run in the test mode of the payment gateways. No real money moves.

- [From the basket to a paid order](#from-the-basket-to-a-paid-order)
- [What the customer pays](#what-the-customer-pays)
- [Sales and flash sales](#sales-and-flash-sales), [coupons](#coupons) and [free delivery](#free-delivery)
- [The fifteen minutes](#the-fifteen-minutes)
- [Is it really paid?](#is-it-really-paid)
- [When the payment is declined](#when-the-payment-is-declined)
- [When a payment comes too late](#when-a-payment-comes-too-late)
- [Following the order](#following-the-order)
- [What staff can do](#what-staff-can-do)
- [The money ledger](#the-money-ledger)
- [The kept messages](#the-kept-messages)
- [The model](#the-model)
- [Requirements](#requirements), [workflows](#workflows) and [test cases](#test-cases)
- [What the store does not do](#what-the-store-does-not-do)

## From the basket to a paid order

The customer must be signed in, with a verified email address.

1. The customer chooses a saved address or types one.
2. The store shows the delivery services for this address, with their prices.
3. The customer can add a coupon. The page shows items, discount, delivery, tax and total, and the customer places the order.
4. Ordering checks the products, the quantities, the address and the coupon. It calculates every amount itself.
5. Ordering checks the stock, the limits of a flash sale and the coupon, and saves the order, as one step. From now on the units are held.
6. Payments starts one payment at the payment gateway.
7. The customer pays in the form or on the page of the gateway. The store never sees the card number.
8. The gateway tells Payments the result. Payments tells Ordering, and the warehouse can start.
9. The order page shows that it is paid, and the basket is emptied.

If one item is short in step 5, the whole order is refused. The page says which item it is and how many units are left. Nothing is held, nothing is charged, and the basket stays as it was.

One order has up to 20 different options, with 1 to 10 units of each. An address must be in the 48 connected states or Washington, DC. Changing the address removes the delivery prices, so the customer asks for them again.

### Pressing the button twice

The browser gives each purchase its own operation number. If the same number comes again with the same purchase, the customer gets the same order back. If it comes with a different purchase, the store refuses it.

So a double click or a lost answer never makes a second order or a second payment.

## What the customer pays

| Part | How it is calculated |
| --- | --- |
| Items | The price of the option today, with its sale, times the quantity |
| Coupon | Taken off the items, and divided over the items that it counts for |
| Delivery | $5.00 for standard, or nothing when it is free. $14.00 for express |
| Tax | 8% of each item line after the coupon, and 8% of the delivery. Each one is rounded to the nearest cent, and half a cent goes up |
| Total | Items after the coupon, delivery and tax |

An example with two products and standard delivery:

| Part | Amount | Tax |
| --- | --- | --- |
| One keyboard at $39.00 | $39.00 | $3.12 |
| Two mice at $12.00 | $24.00 | $1.92 |
| Standard delivery | $5.00 | $0.40 |
| Together | $68.00 | $5.44 |

The customer pays $73.44. With a coupon for 10%, it is $66.64. The [money policies](../02-business/05-money-allocation-and-cancellation-policies.md) show how this is calculated.

The 8% is an example and not a real tax calculation. The order page says so.

**The browser never decides an amount.** It sends products, quantities, an address, a delivery service and a coupon code. It also sends the price of the items and of the delivery that the customer saw. Ordering only compares these two with its own. If a sale ended a minute ago, the order is refused with a message, and the page shows the new total. So nobody pays a price that they did not see.

**The order keeps its amounts.** Name, price, quantity, discount, delivery, tax and address are copied into the order. A new price tomorrow changes nothing in an order from today. Refunds use the same saved amounts.

## Sales and flash sales

A **sale** takes a percentage off chosen products, from a start to an end. Every customer sees the sale price next to the normal price. An administrator makes it on the staff site.

| Setting | What is possible |
| --- | --- |
| Name | 2 to 60 characters. Customers see it |
| Discount | 1% to 90% |
| Products | One or more. All options of a product are in the sale |
| Start and end | It starts now or later, and ends within one year |

A **flash sale** can also have two limits. Both can stay empty.

| Limit | Example |
| --- | --- |
| Units of each product, from 1 to 10,000 | 20 keyboards at this price. All colors count together |
| Units of each product for one customer, from 1 to 1,000 | 2 keyboards for each customer |

- **The largest discount counts** when a product is in two sales. They are not added together.
- **When the units of a flash sale are sold out**, the normal price is back, or the price of another sale.
- **The page counts down** to the end of a flash sale and shows how many units are left.
- **An unpaid order gives its units back** when it closes. After the payment, units stay counted, also when the order is cancelled.
- **A sale cannot be edited.** An administrator can end it, and make a new one. Orders that were already placed keep their price.

## Coupons

A **coupon** is a code that the customer types at checkout. One order can have one coupon.

| Kind | What it does |
| --- | --- |
| Percentage | 1% to 100% off the items that it counts for |
| Amount | $0.01 to $1,000.00 off these items, but never more than they cost |
| Free delivery | [Standard delivery](#free-delivery) costs nothing |

An administrator can also set a start and an end, a minimum, chosen products, a number of uses in total, and a number of uses for each customer. The code has 3 to 20 letters and digits.

**When the store refuses a code**, the page says why: the code is not known, it has not started or has ended, the items cost less than the minimum, none of the items is in it, or its uses are gone.

**A coupon works on the sale price.** The sale counts first, then the coupon. The minimum is compared with the price of the items after the sale, and before the coupon, tax and delivery.

**The discount is divided over the items by their price**, to the exact cent. So a refund of one item gives back what was really paid for it.

### The life of a use

| Moment | The use |
| --- | --- |
| The customer types the code | Only checked |
| The order is placed | Checked again and held, together with the stock |
| The payment is declined, or the 15 minutes are over | Free again |
| The order is paid | Used. A cancellation or a refund does not give it back |

### Public and private codes

A tick for each coupon decides whether customers see it in the store. A private code works too, for somebody who got it in another way. The store and the AI chat never offer a private code. Only a customer who used it sees it, in the own order.

After a coupon is made, an administrator can change its dates, its minimum, its limits and who sees it. What it gives and its products stay the same. A coupon that was ended cannot start again, and its code cannot be used for a new one. Every change is kept with the person and the time.

## Free delivery

Standard delivery is free from an amount that an administrator sets. In the sample store, it is $75.00.

- The price of the items after a sale counts, before the coupon, tax and delivery. At least $1.00 for the items must be left to pay after the coupon.
- Express always costs $14.00.
- The offer can have a start and an end. Only one offer counts at a time. A new one takes over when it starts, and the old one does not come back. So after an offer with an end, delivery costs $5.00 again.
- An administrator can also switch free delivery off.
- The basket says how much is missing for free delivery.

A free delivery coupon is for smaller orders. It is the one coupon of the order. It is refused with express. If the amount already makes delivery free, the code is not needed, and its use is not taken.

The order keeps the delivery price of that moment. It stays free when a part is cancelled or returned later.

## The fifteen minutes

An unpaid order holds its units for 15 minutes. The customer can close the page and come back in this time. Nothing makes the time longer.

After 15 minutes:

1. Payments asks the gateway to cancel the payment, so nobody can pay it any more.
2. If the gateway says that the customer has just paid, the payment counts. The order goes on as paid.
3. If not, the order closes with "Closed, not paid in time", and the units are free.

If closing takes longer, for example because the gateway does not answer, the units are free after 20 minutes anyway.

## Is it really paid?

The page in the browser is not a proof. Only the gateway knows if the money arrived. Payments learns it in two ways:

| Way | How it works |
| --- | --- |
| The gateway calls | The message counts only if its signature proves who sent it |
| The store asks | About every 20 seconds in the first ten minutes, then every hour for one day. Also when the customer opens the order page |

Whichever comes first is recorded. The second one changes nothing.

Payments compares the amount and the currency with its own record. If they are different, it records nothing.

**No answer is not a "no".** A payment without an answer stays open, and the store asks again. It never starts a second payment for the same order.

## When the payment is declined

A declined payment closes the order, and the units are free. The basket stays, so the customer can check out again. That makes a new order, with the prices and the stock of that moment and with its own 15 minutes.

The store also closes the old payment at the gateway, so it cannot be paid later by mistake.

The difference of an exchange is not like this. The exchange stays open, and the customer [can pay again](08-returns-and-exchanges.md#if-the-payment-is-declined).

## When a payment comes too late

It is rare, but a gateway can report money for an order that is already closed. Payments records the payment as paid. Ordering does not accept it: the units may belong to another customer now. The order stays closed, nothing is sent, and the message is put aside for a person.

The store does not send this money back by itself. A person decides, and does it on the gateway's own site.

## Following the order

The order page and the list of orders show how far an order is.

| Step | When it is done |
| --- | --- |
| Order placed | The order was accepted |
| Payment confirmed | Payments has proof |
| Packing | The warehouse started |
| Handed to the carrier | The shipper has the parcel |
| Out for delivery | The courier recorded it |
| Delivered | The courier recorded it |
| Received | The customer confirmed it |

- If the courier delivers without recording "out for delivery", this step is left out.
- For a cancelled or closed order, the open steps say "Not needed".
- The customer can confirm that the order arrived only after the delivery is recorded. This changes no deadline.
- A replacement is a parcel of its own. It never changes the dates of the order.

### Estimated delivery

| Service | Business days |
| --- | --- |
| Standard | 3 to 5 |
| Express | 1 to 2 |

The days count from the payment, and from the handover once the shipper has the parcel. Saturdays and Sundays do not count. The estimate disappears when the order is delivered, cancelled or closed, or when a replacement is sent. It is not a promise.

## What staff can do

| Task | Operations | Administrator |
| --- | --- | --- |
| Find an order by its exact number or the complete email address | Yes | Yes |
| See which gateway took the payment of a parcel, and filter by it | Yes | Yes |
| See the list of customers and one customer's page | Yes, email partly hidden | Yes, with the full email |
| Choose the payment gateway | No | Yes |
| See all messages with the gateways and shippers | No | Yes |
| See sales, coupons and the free delivery offer | Yes | Yes |
| Start, change or end them | No | Yes |
| See and answer disputes | No | Yes |
| See the money ledger | No | Yes |

The sample accounts are public. An administrator who uses one also sees the emails partly hidden.

### Choosing the payment gateway

An administrator chooses which gateway takes new payments, and writes a reason. Only gateways that are set up can be chosen. The page shows the last 50 changes, with the person and the reason.

**A change is for new payments only.** Each payment remembers its own gateway. Checks, closing and refunds always go there, also a year later.

If the chosen gateway is no longer set up, new payments go to the one in the settings. So checkout keeps working.

### Customers

The list has everybody who ordered, and also people who only signed up. Staff search with a part of the name or with the complete email address. A part of an email finds nobody, so a hidden address cannot be guessed letter by letter.

| Group | Who is in it |
| --- | --- |
| First-time | One paid order |
| Repeat | Two or more paid orders |
| Inactive | The last order is more than 90 days ago |

A customer can be in two groups, for example Repeat and Inactive. The page of a customer shows the paid total, refunds, orders, cancellations, returns and delivery problems. Nothing can be changed there.

### Disputes

A customer can ask their bank, or the gateway, to take a payment back. Administrators see it with the order. Two of the three gateways report disputes. One sends a message, and the store asks the other one every five minutes while Payments is awake.

While a dispute waits for an answer, an administrator can choose one of these:

| Answer | What happens |
| --- | --- |
| Send the tracking number | The gateway gets the shipper and the tracking number of every parcel that a shipper has, as proof. The bank or the gateway then decides |
| Refund the customer | One administrator asks for it with a reason, and a **different** one approves it. The gateway gives the money back, and the dispute ends as lost |

- The tracking number is sent at once, without a second person, because it moves no money. Without a parcel at a shipper, there is no number to send.
- Any other proof is sent on the gateway's own site. A payment that was already refunded in part is answered there too, if the money should go back.

**When the whole payment is lost, the order stops.** Units that the shipper does not have yet are cancelled and can be sold again. The customer gets an email. A parcel that is already with the shipper goes on.

**The same money never goes back twice.** What a lost dispute gave back can no longer be refunded.

A dispute about a part of a payment, or about the difference of an exchange, does not change the order. Staff decide what to do.

## The money ledger

The store writes every movement of money in one list. Only administrators see it.

| Movement | Amount |
| --- | --- |
| A payment is confirmed | Plus |
| The gateway reports its fee | Minus |
| A refund is completed | Minus |
| A completed refund fails later | Plus |
| A dispute is lost | Minus |
| A lost dispute is won after all | Plus |

- **A line is never changed.** The database refuses to edit or delete it. A mistake is corrected with a new line. Only a reset of the sample data starts the ledger again.
- **A line is saved together with its cause.** There is no confirmed payment without its line. Each movement has a unique name, so a repeated message cannot write it twice.
- **The fee is what the gateway reports**, not a guess. It can come later than the payment. The store asks a few more times, and the page shows how many fees are missing.
- **The page checks itself.** For each gateway, it compares the sum of the lines with the payments, refunds and disputes in the store, and says if they match.
- The page shows the newest 500 lines, each with the balance after it.

The ledger does not compare itself with the balance at the gateway. It has no line for money that a bank holds while a dispute is open, for the fee of a dispute, or for a part of a fee that comes back with a refund.

## The kept messages

The store keeps the messages between it and the outside services. They show what really happened with a payment or a parcel.

- A kept message shows the company, the direction, the purpose, the result, the time it took and the company's own request number.
- **Only fields on a fixed list are kept.** Passwords, names, contact details, delivery addresses and card data are not on it.
- The web address is kept without its query, because a query can hold personal data.
- A call without an answer is kept too. An incoming message that cannot prove who sent it is kept as refused, without its content.
- The same question with the same answer is counted, and not kept again.
- The customer sees the messages of their own order, without payment numbers. Messages about a replacement parcel or the payment of an exchange are for administrators only.
- Emails, texts and questions to the AI service are recorded in the same way, for administrators. An email is kept with its subject, but without its text and address. A question to the AI service is kept without its words.
- If a message cannot be kept, the payment or the parcel goes on.
- There is no fixed time after which messages are deleted.

## The model

The [domain model](01-domain-model.md) explains the patterns. This part shows how they look in this domain.

### Two contexts, two questions

| | Ordering | Payments |
| --- | --- | --- |
| Question | What did we agree? | Did the money arrive? |
| Root | **Order** | **Payment** |
| Knows | Products, prices, address, who bought it | An order number, an amount, a gateway |
| Does not know | How a gateway works | What was bought, and by whom |

They share only the number of the order and the amount. So the same Payments also takes the price difference of an exchange, and a new gateway changes nothing in Ordering.

### Order

| Part | Kind | What it holds |
| --- | --- | --- |
| **Order** | Entity, the root | The agreed address, amounts, delivery service, and the dates of what happened |
| **Order line** | Entity inside the order | The code, name, price and quantity at the time of the order |
| **Coupon use** | Entity inside the order | The code and the whole discount |
| **Line discount** | Value of a line | The part of the coupon for this line |
| **Units in a sale** | Record of a line | Which sale, how many units, and the normal price at that time |
| **Delivery discount** | Value | What was taken off the delivery |
| **Units** | Value | Some units of one line. Cancellations and returns speak in units |
| **Receipt confirmation** | Its own small record | The customer's word that the order arrived. It is apart, because no rule may depend on it |

**The order saves facts, not a status.** It keeps the time when it was paid, packed, sent and delivered. The status is worked out from these dates each time. So the status can never disagree with the facts, and an event that comes twice sets the same date again.

### Sale, coupon and offer

| Root | What it holds | Why it is modeled this way |
| --- | --- | --- |
| **Sale** | Percentage, products, dates, limits | It is never edited, so everybody bought under the same terms |
| **Coupon** | Code, what it gives, dates, limits, and its changes | What it gives is fixed. The rest can change, and each change is kept |
| **Free delivery offer** | Amount and dates | A change is a new record. The newest one that has started counts, and the others are the history |

**The status is worked out here too.** Planned, running, used up and ended come from the dates, the limits and the orders. No program has to start or stop a sale at midnight.

**Today's price is a calculation, not a record.** One place calculates it from the list of products and the running sales. The product page, the basket, the coupon check, the AI chat and checkout all ask there. So they cannot show different prices.

**Uses are counted from the orders.** A coupon has no counter. An order that closes stops counting by itself, so nothing has to be given back, and nothing can be given back twice.

### Payment

| Part | Kind | What it holds |
| --- | --- | --- |
| **Payment** | Entity, the root | One amount for one order, its gateway, its state, and how much is set aside for refunds |
| **Refund** | Entity | One amount that goes back. [Cancellation and refunds](07-cancellation-and-refunds.md) explains it |
| **Dispute** | Entity | What the gateway reported |
| **Dispute answer** | Entity | The tracking numbers that were sent, or the refund that was asked for, with the decision about it |
| **Ledger line** | A record that is only added | One movement of money: the amount, its cause, the gateway and the time |
| **Gateway fee** | Entity | What the gateway keeps for a payment, or that it is not known yet |
| **Gateway switch** | A record that is only added | Who chose which gateway, when and why. The newest one is the choice, the others are the history |

A payment moves through few states:

| From | To | What causes it |
| --- | --- | --- |
| Pending | Verified | The gateway says that it was paid |
| Pending | Declined | The gateway refused it, or the 15 minutes are over |
| Declined | Verified | The gateway corrects itself. Ordering keeps the order closed, and a person looks at it |

**Verified is final.** A late "declined" never undoes a proven payment.

### Rules that always hold

| Rule | What protects it |
| --- | --- |
| Two customers cannot buy the last unit, or use the last coupon or the last unit of a flash sale | All checks and the save run under one lock, in one transaction |
| Nobody pays a price that they did not see | Ordering compares the prices that the page showed with its own |
| A discount is never more than the items, and its parts add up to it | The discount is capped first. The parts are cut from a running total |
| The ledger is complete and never rewritten | A line is saved with its cause and has a unique name. The database refuses to change or delete it |
| One purchase makes one order | The operation number is unique in the database. A fingerprint of the purchase shows if the content is the same |
| One order has one payment | The order number is unique among the open and paid payments. A closed order starts no new payment |
| The amount is right | Ordering calculates it. Payments compares it with the gateway's answer, and Ordering compares it again |
| A new state and its event belong together | Both are saved in one transaction. The event waits in the outbox until it is sent |
| Two results at the same time do not overwrite each other | The payment has a version. The second one reads again and sees that nothing is left to do |

### The order of saving

Payments saves its own record **before** it calls the gateway. If the answer gets lost, the record is still there, and the store can ask again with the same number. Most gateways know this number too, and answer a repeated call with the same payment. One of them does not. There, a lost answer can leave an unused payment behind. The customer never gets its link, and it ends unpaid.

The gateway decides the last moment. When the 15 minutes are over, the store does not guess. It asks the gateway to cancel, and accepts the answer.

### The border to the gateways

Each gateway has its own words, states and signatures. One **adapter** for each gateway translates them into three states and three kinds of facts: about a payment, a refund or a dispute. This is an **anti-corruption layer**. The rules above never see a word from a gateway, and a new gateway means one new adapter.

One gateway takes payments in another currency. Its adapter changes the dollars at a fixed rate, and changes them back when the answer comes. Everywhere else, an amount is in US cents.

### Events

| Event | From | What happens next |
| --- | --- | --- |
| `PurchaseAccepted` | Ordering | The customer gets an email |
| `PaymentVerified` | Payments | Ordering marks the order as paid, or sends the item of an exchange. The customer gets an email |
| `PurchaseReady` | Ordering | Fulfillment makes a parcel |
| `PaymentDeclined` | Payments | Ordering closes the order. For the difference of an [exchange](08-returns-and-exchanges.md#if-the-payment-is-declined), the customer can try again |
| `PurchaseClosedAfterDecline` | Ordering | The customer gets an email |
| `DisputeLost` | Payments | Ordering cancels what the shipper does not have yet, when the whole payment is lost |

Starting a payment is a direct call and not an event, because the customer is waiting for the payment form. The [checkout and payment](../06-architecture/checkout-and-payment-collaboration.md) chapter shows all steps in a picture.

## Requirements

### Placing an order

| Number | Requirement |
| --- | --- |
| FR-CHK-001 | A customer orders with an account and a verified email address. |
| FR-CHK-002 | Before ordering, the customer sees the options, quantities, prices, delivery, tax and total. |
| FR-CHK-003 | The store calculates every amount itself. The payment page shows the total before the customer pays. |
| FR-CHK-004 | Placing the order holds the stock. Opening the checkout page does not. |
| FR-CHK-005 | If one item is short, the whole order is refused. Nothing is held and nothing is charged. |
| FR-CHK-006 | After a refusal, the basket stays, and the page names the item. The store never orders a part by itself. |
| FR-CHK-007 | A repeated request never makes a second order or a second payment. |
| FR-CHK-008 | The order keeps its products, prices and quantities. The payment is for exactly this total. |
| FR-CHK-015 | The chosen delivery service and its price are part of the total. A new address needs new delivery prices. |
| FR-CHK-016 | Tax is 8% of the items after a discount, and of the delivery. The order page marks it as an example. |
| FR-CHK-018 | Items, discount, delivery and tax are saved apart, so refunds can use them. |
| FR-CHK-019 | The store delivers only in the 48 connected states and Washington, DC. |
| FR-CHK-030 | The address of an order cannot be changed. The customer cancels and orders again. |
| FR-CHK-032 | Tax is rounded to the nearest cent for each item line and for delivery. Half a cent goes up. |

### Offers

| Number | Requirement |
| --- | --- |
| FR-CHK-017 | An order can have one coupon. It takes off a percentage or an amount, or it makes standard delivery free. |
| FR-CHK-020 | An amount is never more than the price of the items that it counts for. It takes nothing off the delivery. |
| FR-CHK-021 | A coupon can have a start and an end, a minimum, chosen products, a number of uses, and a number of uses for each customer. |
| FR-CHK-022 | Only administrators make, change and end coupons. Every change is kept with the person and the time. |
| FR-CHK-023 | Placing the order holds the use of a coupon and the units of a flash sale. Typing a code holds nothing. |
| FR-CHK-024 | A payment uses the coupon once. An order that closes without payment gives its use back. |
| FR-CHK-025 | A paid order keeps its coupon used, also after a cancellation or a refund. |
| FR-CHK-026 | The minimum is compared with the price of the items after a sale, before the coupon, tax and delivery. |
| FR-CHK-031 | The discount of a coupon is divided over its items by their price. The parts add up to exactly the discount. |
| FR-CHK-033 | A percentage discount is rounded to the nearest cent. Half a cent goes up. |
| FR-CHK-034 | A change of a coupon is for new orders only. What it gives and its products cannot change. |
| FR-CHK-044 | An administrator makes a sale with a discount from 1% to 90%, products, a start and an end. It can be ended, but not edited. |
| FR-CHK-045 | A flash sale can limit the units of each product, and the units for each customer. The largest discount counts when sales overlap. |
| FR-CHK-046 | If the price of the items or the delivery is not the one that the customer saw, the order is refused and the page shows the new total. |
| FR-CHK-047 | Standard delivery is free from an amount that an administrator sets, with a start and an end if needed. It stays free in the order. |
| FR-CHK-048 | A free delivery coupon is for standard delivery only. It is not used up when the amount already makes delivery free. |
| FR-CHK-049 | The store shows a coupon to customers only if an administrator chose that. |

### Paying

| Number | Requirement |
| --- | --- |
| FR-CHK-009 | An unpaid order has 15 minutes. |
| FR-CHK-012 | A refund needs the approval of a different administrator. If a result is not clear, the store asks the gateway again and does not guess. |
| FR-CHK-013 | A declined payment closes the order and frees the units. The basket stays. The order takes no other payment. |
| FR-CHK-014 | A new order after a decline uses the prices and the stock of that moment, and has its own 15 minutes. |
| FR-CHK-027 | Opening the page again or repeating a request never makes the 15 minutes longer. |

### Following an order

| Number | Requirement |
| --- | --- |
| FR-CHK-037 | The customer sees the steps of an order. A step is done only when its fact is recorded. |
| FR-CHK-038 | The customer can confirm that the order arrived, after the delivery is recorded. It changes no deadline. |
| FR-CHK-039 | A paid order that is on its way shows an estimated delivery in business days. |

### For staff

| Number | Requirement |
| --- | --- |
| FR-CHK-036 | Operations and administrators find an order by its exact number or the complete email address. The email is shown partly hidden. |
| FR-CHK-040 | An administrator chooses the gateway for new payments and gives a reason. Older payments stay with their own gateway. All changes are kept. |
| FR-CHK-041 | Messages with gateways and shippers are kept, with safe fields only. Administrators see all of them, and customers see those of their own order. |
| FR-CHK-042 | Staff see which gateway took the payment of a parcel, and can filter by it. If the names cannot be read, the list still works. |
| FR-CHK-043 | Staff see a list of customers in groups, search it, and open one customer. |
| FR-CHK-050 | Administrators see the money ledger, with a line for each payment, fee, refund and lost dispute. No line can be changed or deleted. The page says if the lines match the records of the store. |

## Workflows

| Number | Workflow | Where to read it |
| --- | --- | --- |
| WF-CHK-001 | Place an order and pay | [From the basket to a paid order](#from-the-basket-to-a-paid-order) |
| WF-CHK-003 | Order again after a declined payment | [When the payment is declined](#when-the-payment-is-declined) |

## Test cases

Each line says what must be true. These are descriptions of tests, not test results.

### Placing an order

| Number | What must be true |
| --- | --- |
| TV-CHK-001 | Opening the checkout page holds no stock. Placing the order does. |
| TV-CHK-002 | With one short item among several, the order is refused. Nothing is held or charged, and the basket stays. |
| TV-CHK-003 | A changed amount in the browser has no effect. The payment is for the amount from Ordering. |
| TV-CHK-004 | A new price after the order does not change the order or its payment. |
| TV-CHK-005 | The same request twice, also at the same time, gives one order and one payment. |
| TV-CHK-007 | A customer without a verified email cannot order. |
| TV-CHK-016 | After a change of the address, the customer must ask for the delivery prices again. |
| TV-CHK-018 | Tax is calculated from the items and the delivery. The order page marks it as an example. |
| TV-CHK-019 | A refund uses the saved amounts of the order, also when the price is different today. |
| TV-CHK-020 | An address in Alaska or Hawaii is refused, also when the request does not come from the store's page. |
| TV-CHK-035 | A change in the address book does not change an order. |

### Offers

| Number | What must be true |
| --- | --- |
| TV-CHK-017 | With a coupon for 10%, the example order costs $66.64. A second code is not possible. |
| TV-CHK-021 | An amount of $20.00 on items for $12.00 takes off $12.00. The delivery is still paid. |
| TV-CHK-022 | A code that is unknown, planned, ended, used up, below its minimum or for other items is refused, with the reason. |
| TV-CHK-023 | Operations staff see the coupons, but cannot make, change or end one. |
| TV-CHK-024 | With one use left and two orders in the same moment, one order gets the coupon and the other is refused. |
| TV-CHK-025 | Typing a code holds no use. Placing the order does. |
| TV-CHK-026 | After a declined payment, the use of the coupon and the units of the flash sale are free again. |
| TV-CHK-027 | After the cancellation of a paid order, the coupon stays used. |
| TV-CHK-028 | Cancelling a part keeps the discount of the rest, also when the rest is below the minimum. |
| TV-CHK-029 | All customers share the uses of a coupon and the units of a flash sale. |
| TV-CHK-036 | The parts of a discount add up to exactly the discount, to the cent. |
| TV-CHK-037 | A coupon that was ended is refused at once. An order that was already placed keeps its discount. |
| TV-CHK-038 | If the limit is set below the uses so far, the coupon is used up. No order loses its discount. |
| TV-CHK-052 | If a sale ends while the checkout page is open, the order is refused, and the page shows the new price. |
| TV-CHK-053 | A flash sale with 5 units never sells a sixth at its price. A customer cannot get more than the limit for each customer, also with several orders. |
| TV-CHK-054 | With two sales on a product, the larger discount counts, and they are not added together. |
| TV-CHK-055 | At $75.00, standard delivery is free and express is not. At $74.99, both are paid. |
| TV-CHK-056 | A free delivery coupon with express is refused. With delivery that is already free, its use is not taken. |
| TV-CHK-057 | A private code works at checkout, and is not in the list of offers. The AI chat names it only to a customer who used it. |

### Paying

| Number | What must be true |
| --- | --- |
| TV-CHK-006 | If the answer of the gateway gets lost, the customer can try again. There is still one order and one payment. |
| TV-CHK-008 | An unpaid order closes after 15 minutes. A paid order stays, however old it is. |
| TV-CHK-011 | No reason and no label sends a refund without the approval of a different administrator. |
| TV-CHK-013 | After a decline the units are free, the basket stays, and the order cannot be paid any more. |
| TV-CHK-014 | A new order after a decline checks price, delivery and stock again. The old message a second time does not make an order. |
| TV-CHK-015 | A payment without an answer stays open. It does not count as declined. |
| TV-CHK-030 | Opening the payment again after ten minutes leaves five minutes, not fifteen. |
| TV-CHK-039 | A message without a valid signature, or with a wrong amount or currency, records no payment. |

### Following an order

| Number | What must be true |
| --- | --- |
| TV-CHK-042 | Each step is done only after its fact is recorded. A closed or cancelled order shows the open steps as "Not needed". A replacement parcel does not move the steps. |
| TV-CHK-043 | The arrival can be confirmed only after the delivery. A second time changes nothing. The order of another customer is "not found". |
| TV-CHK-046 | "Out for delivery" keeps its time after the delivery. After a failed attempt it is open again. If it was never recorded, it is left out. |
| TV-CHK-047 | An express order that was handed over on a Friday shows Monday to Tuesday, on the order page and in the list. |

### For staff

| Number | What must be true |
| --- | --- |
| TV-CHK-041 | Operations and administrators find an order, and the email is partly hidden. A customer cannot use this search. |
| TV-CHK-045 | A part of an email or of an order number is refused. There is no list without a search. |
| TV-CHK-048 | Only an administrator changes the gateway. A gateway that is not set up, a missing reason and the gateway already in use are refused. A payment that was started before still finishes at its own gateway. |
| TV-CHK-049 | A customer sees the messages of their own order, without payment numbers. The order of another customer is "not found". Operations staff cannot see the list. A message without a valid signature is kept as refused, without its content. |
| TV-CHK-050 | Staff see the gateway of a paid order. An unpaid order is left out, and no payment number is shown. A customer and a courier are refused. |
| TV-CHK-051 | Two paid orders show Repeat. A last order 91 days ago adds Inactive, and one 89 days ago does not. A person who only signed up is listed once, with zero totals. A part of an email finds nobody. |
| TV-CHK-058 | Every payment, reported fee, completed refund and lost dispute has one line in the ledger, also when its message comes twice. The database refuses to change or delete a line. Operations staff cannot see the page. |

## What the store does not do

These numbers stay in the list, so that nobody looks for something that is not there.

### Bringing back an order that was paid too late

| Number | What is true |
| --- | --- |
| FR-CHK-010 | A late payment does not open the order again and does not take the units back. |
| FR-CHK-011 | The store does not send a late payment back by itself. |
| FR-CHK-028 | After a late payment, the store takes back no stock, no use of a coupon and no unit of a flash sale. |
| WF-CHK-002 | A person decides what happens with a late payment. |
| TV-CHK-009 | The order stays closed after a late payment. |
| TV-CHK-010 | No refund starts by itself. |
| TV-CHK-012 | A late payment is never sent as a parcel and refunded by the store. |
| TV-CHK-031 | The same late message a second time changes nothing. |
| TV-CHK-032 | The store does not free or hold anything for a late payment. |

### Other limits of the offers

- An order has one coupon, and coupons cannot be put together.
- A sale takes off a percentage, not an amount.
- Units that are cancelled after the payment do not go back to a flash sale.
- The sale price is for customers of the store only. There are no prices for groups of customers.

### Free orders and receipts

| Number | What is true |
| --- | --- |
| FR-CHK-029 | There are no free orders. Every order needs a payment, also with a coupon for 100% or free delivery. |
| WF-CHK-004 | There is no way to order without paying. |
| TV-CHK-033 | A payment of zero is refused. |
| TV-CHK-034 | A request from the browser cannot make an order free. |
| FR-CHK-035 | There is no separate receipt. The order page shows the same amounts, cancellations and refunds. |
| TV-CHK-040 | The order page marks the tax as an example. It is not a tax invoice. |
| TV-CHK-044 | An unpaid order has an order page too. It says that the payment is missing. |

There is also no guest checkout. See [access and identity](02-access-and-identity.md).

**Next page:** [Shipping and fulfillment](06-shipping-and-fulfillment.md), from the paid order to the customer's door.
