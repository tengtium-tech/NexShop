# Business rules

Version 1.0 | December 2026 | Status: first version.

This page lists the rules the store runs on, in business words. NexShop started as a business idea: a small shop that sells computer accessories in the United States. The rules were agreed first, and the store was built from them.

The last column compares each rule with the store that was built:

| In the store | Meaning |
| --- | --- |
| **Built** | The store works this way |
| **Built, simpler** | The main idea works. The text says what is different |
| **Not included** | Part of the business idea, but not in the first version |

The numbers never change, so other pages can point to a rule. See also the [workflows](../04-workflows/workflow-catalog.md) and the [product overview](product-specification.md).

## The shop

| Rule | Business rule | In the store |
| --- | --- | --- |
| BR-001 | Running the shop costs nothing. When a free limit is reached, the shop pauses instead of creating a bill. | **Built.** It runs on free plans |
| BR-002 | One shop sells computer accessories in the United States, in US dollars. Products are made up, payments are tests, and no real parcel is sent. | **Built** |
| BR-003 | The shop sells 24 products in six groups: keyboards, mice, headsets, webcams, USB hubs and chargers. Each option has its own code, price and stock. Items that are out of stock cannot be ordered in advance. | **Built**, with 40 options |
| BR-004 | The business rules stay the same, whatever technology the shop runs on. | **Built** |

## Customers and accounts

Details: [access and identity](../03-domains/access-and-identity.md) and [signing in](../06-architecture/access-and-demonstration-collaboration.md).

| Rule | Business rule | In the store |
| --- | --- | --- |
| BR-005 | Anyone can look around, search and fill a basket. A customer needs a verified email address to order with an account. | **Built, simpler.** Every buyer signs in to order. There is no guest checkout |
| BR-006 | A guest opens an order with a short code sent by email, and can later add that order to an account. | **Not included**, because there is no guest checkout |
| BR-007 | Customers can create an account and recover it. Staff are invited, and prove who they are in two ways. | **Built, simpler.** An outside sign-in service handles customer accounts. Visitors use sample staff accounts with a password only. Work accounts with two proofs are built but switched off |
| BR-008 | Operations staff handle parcels, returns and refund preparation. Administrators also manage stock, settings and refund approval. | **Built.** Couriers are a third role |
| BR-009 | A visitor can try the staff roles with sample accounts and sample orders. | **Built.** The staff sign-in page lists the accounts |
| BR-010 | A customer sees only their own orders. Nobody can approve a refund that they prepared. | **Built.** Visitors share one store and one set of orders |
| BR-011 | The sample store can be put back to its starting point. | **Built, simpler.** An administrator resets the store for everyone. There is no separate copy for each visitor |

## Search, basket and checkout

Details: [search and discovery](../03-domains/search-and-discovery.md), [products, stock and the basket](../06-architecture/catalog-basket-and-management-collaboration.md) and [checkout and payments](../03-domains/checkout-and-payments.md).

| Rule | Business rule | In the store |
| --- | --- | --- |
| BR-012 | A customer can search in plain words. The store shows the filters it understood, and never shows items that break them. | **Built.** The customer can remove or add filters |
| BR-013 | Each product appears once, with an option that fits the search and the reason it matches. Results are sorted by best match or by price. | **Built** |
| BR-014 | A basket does not hold stock. The basket from before sign-in is kept and joined with the saved one. | **Built, simpler.** The basket stays in the browser and is still there after sign-in. It does not follow the customer to another device |
| BR-015 | If there is not enough stock, the customer is told and changes the basket. The store never swaps an item for another one. | **Built, simpler.** Products that are no longer sold leave the basket without a message |
| BR-016 | The customer sees items, delivery, tax and total before ordering. The order keeps the prices it was made with. | **Built** |
| BR-017 | An order is accepted only when every item is in stock. Otherwise nothing is held and nothing is charged. | **Built** |
| BR-018 | An unpaid order holds its stock for 15 minutes. Opening the page again gives no extra time. | **Built.** If closing is late, the stock is free after 20 minutes |
| BR-019 | No answer from the payment company is not a refusal. The store checks again before anyone pays twice. A declined order is closed, and the customer starts a new one. | **Built** |
| BR-020 | If a payment arrives after the order closed, the customer gets the items when they are still in stock, or the money back. | **Built, simpler.** The payment is recorded, and a person must check it |
| BR-021 | An order that costs nothing is accepted without a payment. | **Not included.** There are no discount codes, so every order has a price |
| BR-022 | Tax is a flat 8% of the items and the delivery. It is an example, not a real tax calculation. | **Built** |
| BR-023 | A customer can use one discount code for each order. | **Not included** |
| BR-024 | Only administrators manage discount codes. | **Not included** |

## Packing, delivery and cancellation

Details: [shipping and fulfillment](../03-domains/shipping-and-fulfillment.md), [cancellation and refunds](../03-domains/cancellation-and-refunds.md) and [packing, delivery and cancellation](../06-architecture/fulfillment-and-cancellation-collaboration.md).

| Rule | Business rule | In the store |
| --- | --- | --- |
| BR-025 | The shop delivers in the 48 connected states and Washington, DC. The address of an order cannot be changed. The customer cancels and orders again. | **Built** |
| BR-026 | An order travels in one parcel. It counts as sent when the delivery company takes it, not when the label is made. | **Built** |
| BR-027 | A customer can cancel until packing starts. After that, staff decide. After handover, the customer returns the item instead. | **Built** |
| BR-028 | A customer can cancel the whole order, one item or some units. The same unit is never cancelled or refunded twice. | **Built** |
| BR-029 | Cancelling everything refunds everything, including delivery. Cancelling a part refunds those items and their tax. | **Built** |

## Returns, exchanges and refunds

Details: [returns and exchanges](../03-domains/returns-and-exchanges.md), [returns, exchanges and delivery problems](../06-architecture/returns-exchanges-and-delivery-collaboration.md) and [refund approval](../06-architecture/refund-and-notification-collaboration.md#refund-approval).

| Rule | Business rule | In the store |
| --- | --- | --- |
| BR-030 | A customer can ask for a return or report a fault within 30 days after delivery. | **Built** |
| BR-031 | A customer may open and try an item. The refund depends on the inspection. | **Built** |
| BR-032 | A customer can return a whole order, one item or some units. The same unit cannot be in two requests. | **Built** |
| BR-033 | Staff approve the request, and the customer sends the item within 14 days. Staff then record the inspection. | **Built** |
| BR-034 | For a change of mind, the refund covers the items and their tax, not the first delivery. For a fault, the shop also refunds the delivery when every item was faulty. | **Built, simpler.** The first delivery is not refunded for a fault. Return postage is not charged |
| BR-035 | A returned item is sold again only after a check. | **Built, simpler.** An administrator adds it to the stock by hand |
| BR-036 | An exchange stays within the same product. The same option costs nothing extra. Another option uses today's price. | **Built, simpler.** The customer is not charged for delivery of the new item |
| BR-037 | The new item is kept for the customer while they pay the difference. | **Not included.** Stock is checked when the price is given, but not held |
| BR-038 | The new item is sent only after the inspection and any extra payment. | **Built, simpler.** If the option is out of stock, the customer tries again later |
| BR-039 | If the extra payment arrives too late, the customer still gets the item or the money back. | **Built, simpler.** The new item is sent when the payment arrives. The store does not check the stock again |
| BR-040 | One person prepares a refund and a different administrator approves it. The money goes back the way it was paid. There is no store credit. | **Built** |

## Delivery problems and messages

Details: [shipping and fulfillment](../03-domains/shipping-and-fulfillment.md), [customer notifications](../03-domains/customer-notifications.md) and [emails to customers](../06-architecture/refund-and-notification-collaboration.md#emails-to-customers).

| Rule | Business rule | In the store |
| --- | --- | --- |
| BR-041 | A customer can report a missing parcel within 30 days after delivery, or 60 days after handover when no delivery is recorded. Staff check it first. | **Built** |
| BR-042 | After staff confirm the problem, the customer chooses a free replacement or a refund. | **Built** |
| BR-043 | The order page always shows the true state. Emails tell the customer about important steps. A failed email never changes an order. | **Built** |
| BR-044 | A visitor should be able to start within 60 seconds. If the services are still starting, the page says so. | **Built, simpler.** The page waits and tries again. The 60 seconds are a goal, not a promise |
| BR-045 | Business rules and workflows come before technical design. | **Built.** The store was made from these rules |
| BR-046 | Business words such as order, item, amount and shipment follow a common trade vocabulary, UBL 2.4. | **Built, simpler.** It guided the words only. The store does not exchange UBL documents |

## Products, stock and money

Details: [administration and stock](administration-and-stock-policies.md) and [how money is divided](money-allocation-and-cancellation-policies.md).

| Rule | Business rule | In the store |
| --- | --- | --- |
| BR-047 | A product is prepared, sold and later retired. It is never deleted. | **Not included.** The product list changes with a new release |
| BR-048 | Only an administrator changes the stock. Every change is kept with the person and the time, and a corrected count needs a reason. | **Built** |
| BR-049 | Administrators invite staff and change their roles. The last administrator cannot be removed. | **Not included.** The staff list is a setting of the store |
| BR-050 | A discount is divided fairly over the items. | **Not included.** There are no discount codes |
| BR-051 | Tax is rounded to the nearest cent for each item line and for delivery. | **Built** |
| BR-052 | A customer can ask to cancel while the payment is still unclear. | **Not included.** An unpaid order closes by itself after 15 minutes |
| BR-053 | A percentage discount is rounded to the nearest cent. | **Not included.** There are no discount codes |
| BR-054 | In an exchange, the old item counts for what the customer paid, including tax. The new option counts at today's price with tax. | **Built** |
| BR-055 | A change to a discount code affects new orders only. | **Not included.** There are no discount codes |

## Evidence, privacy and limits

Details: [return evidence](return-evidence-and-eligibility-policy.md), [staff and message policies](remaining-business-policy-decision-batch.md) and [customer notifications](../03-domains/customer-notifications.md).

| Rule | Business rule | In the store |
| --- | --- | --- |
| BR-056 | The customer describes the problem in words. Photos are not needed. Staff write down what they found. | **Built** |
| BR-057 | Staff cannot make exceptions to the return deadlines. | **Built.** The store checks the dates |
| BR-058 | A customer can switch order emails off. Staff cannot change this. | **Built** |
| BR-059 | Emails that were skipped are not sent later. | **Built** |
| BR-060 | A returned item that cannot be sold again is kept apart from the stock. | **Built, simpler.** It is simply not added to the stock |
| BR-061 | If only some units are missing from a parcel, the customer gets those units or their price and tax. The delivery price is not refunded. | **Built** |
| BR-062 | A mistake in the return or delivery record is corrected by a second person, and the old record stays. | **Not included.** Records cannot be edited |
| BR-063 | Sessions end by themselves: customers after 30 minutes without activity or 24 hours, staff after 15 minutes or 8 hours. | **Built.** The sign-in service handles codes and passwords |
| BR-064 | Order emails go to the address used for the order. Message texts are not kept longer than needed. | **Built.** The text is deleted once the email is sent |
| BR-065 | Sample data is always the same and is clearly made up. | **Built, simpler.** The administrator puts back one saved copy |
| BR-066 | If the shop cannot send a paid order, it cancels the missing items and refunds them. | **Built.** This happens when a stock count finds too few units |
| BR-067 | A refund goes back only to the payment it came from, and never more than was paid. | **Built, simpler.** The extra payment of an exchange stays separate and cannot be refunded in the store |

## Finer points

Details: [time limits and record keeping](contract-and-lifecycle-decisions.md).

| Rule | Business rule | In the store |
| --- | --- | --- |
| BR-068 | Search uses product group, price, stock and features. The cheapest option that fits is shown first, with 12 products on a page. | **Built, simpler.** A word that is not in the product's text also hides the product |
| BR-069 | Records about money and approvals are kept longer than messages. | **Built, simpler.** They are kept until the sample data is reset. There is no fixed period |
| BR-070 | The price of an exchange is valid for 15 minutes. | **Built** |
| BR-071 | A delivery price is valid for a short time. | **Not included.** Delivery prices are fixed: $5 standard, $14 express |
| BR-072 | The basket is emptied only after the payment. | **Built, simpler.** The whole basket is emptied, also items added after checkout |
| BR-073 | A message from a payment or delivery company counts only when the store can prove who sent it. | **Built** |
| BR-074 | Repeating a sign-in step never gives access twice. | **Built, simpler.** The sign-in service takes care of it |
| BR-075 | Each visitor sees only the products of their own visit. | **Not included.** Visitors share one store |
| BR-076 | Changing a number in the basket sets the total. Adding from a product page adds to it. | **Built** |
| BR-077 | A customer sees the amount and state of a refund, but not which staff member handled it. | **Built** |
| BR-078 | Units leave the stock count once, when the parcel is handed over. | **Built** |
| BR-079 | Customers never see internal payment numbers. | **Built, simpler.** The order pages do not show them, but the browser receives one with the order |
| BR-080 | Backup codes for staff are shown only once. | **Not included.** The store has no backup codes of its own |
| BR-081 | Returned items that cannot be sold are written down separately. | **Not included.** The inspection note is kept with the return |
| BR-082 | Every parcel has its own reference, also a replacement. | **Built** |
| BR-083 | A customer can confirm that the order arrived, but only after the delivery is recorded. This does not change any deadline. | **Built** |
| BR-084 | A customer can get a receipt for a paid order. | **Not included.** The order page shows the same details |
| BR-085 | Staff find an order by its exact number or the customer's full email address. | **Built** |

## Rules added while building

These rules came from using the store and seeing what the business still needed.

| Rule | Business rule | In the store |
| --- | --- | --- |
| BR-086 | A customer can follow the order step by step: accepted, paid, packing, handed over, out for delivery, delivered and received. | **Built** |
| BR-087 | The customer sees an estimated delivery: 3 to 5 business days for standard, 1 to 2 for express. It is not a guarantee. | **Built** |
| BR-088 | Each delivery company has a courier. Only the courier's record makes an order delivered. A failed attempt is tried again, or the parcel goes back to the warehouse. | **Built** |
| BR-089 | Staff choose how a return comes back: the customer drops it off for a chosen warehouse, or the delivery company that brought the order collects it. Warehouses are return addresses only. | **Built** |
| BR-090 | A confirmed fault gets a free replacement while the item is in stock, and a refund only when it is not. A refund costs the shop more. | **Built** |
| BR-091 | An administrator chooses the payment company for new orders and gives a reason. Older payments and their refunds stay where they started. | **Built** |
| BR-092 | The shop keeps the messages exchanged with payment and delivery companies as evidence. Administrators see all of them, and a customer sees those of their own order. Passwords and card details are never kept. | **Built** |
| BR-093 | Staff see which payment company each parcel was paid with, and can filter by it. | **Built** |
| BR-094 | Staff see a list of customers in groups: first-time, repeat, and inactive for more than 90 days. People who signed up but never ordered are listed too. | **Built** |
| BR-095 | Administrators see a customer's full email address. Operations staff see it partly hidden. | **Built.** Sample staff accounts are public, so they always see it partly hidden |
| BR-096 | Operations and administrators share one dashboard. It compares a period with the one before it, shows parcels for each delivery company, and warns when five units or fewer are left. | **Built** |
| BR-097 | A customer can save up to five addresses. Only the customer changes the usual one. | **Built.** A new account starts with a made-up address |
| BR-098 | One order holds up to 20 different products, with 1 to 10 units of each. | **Built** |
| BR-099 | If a stock count finds too few units, the oldest paid orders come first. For the others, the customer's own setting decides: send the rest, or cancel the order. | **Built** |
| BR-100 | When a customer asks their bank to take a payment back, administrators see it with the order. | **Built** for one payment company |
