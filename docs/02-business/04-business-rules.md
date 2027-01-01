# Business rules

Version 1.0 | December 2026 | Status: first version.

This page lists the rules of the shop in business words. The [workflows](../04-workflows/workflow-catalog.md), the services and the tests follow these rules.

Each rule has a number that never changes, so other pages can point to it. The rules are grouped by topic, so the numbers do not run in order. The last section lists what the shop does not do.

## The shop

| Rule | Business rule |
| --- | --- |
| BR-001 | Running the shop costs nothing. When a free limit is reached, the shop pauses instead of creating a bill. |
| BR-002 | One shop sells computer accessories in the United States, in US dollars. Products are made up, payments are tests, and no real parcel is sent. |
| BR-003 | The shop sells 24 products with 40 options, in six groups: keyboards, mice, headsets, webcams, USB hubs and chargers. Each option has its own code, price and stock. Items that are out of stock cannot be ordered in advance. |
| BR-004 | The business rules stay the same, whatever technology the shop runs on. |
| BR-045 | Business rules and workflows come before the technical design. |
| BR-046 | Business words such as order, item, amount and shipment follow a common trade vocabulary, UBL 2.4. The shop uses the words only, and does not exchange UBL documents. |

## Customers and staff

Details: [access and identity](../03-domains/02-access-and-identity.md) and [signing in](../06-architecture/access-and-demonstration-collaboration.md).

| Rule | Business rule |
| --- | --- |
| BR-005 | Anyone can look around, search and fill a basket. To order, a customer signs in and has a verified email address. |
| BR-007 | Customers create and recover their own account through an outside sign-in service. Visitors try the staff roles with sample accounts. |
| BR-008 | Operations staff handle parcels and returns, and prepare refunds. Administrators also manage stock and settings, and approve refunds. Couriers record deliveries. |
| BR-010 | A customer sees only their own orders. Nobody can approve a refund that they prepared. |
| BR-063 | Sessions end by themselves: customers after 30 minutes without activity or 24 hours, staff after 15 minutes without activity or 8 hours. |
| BR-074 | Repeating a sign-in step never gives access twice. |
| BR-094 | Staff see a list of customers in groups: first-time, repeat, and inactive for more than 90 days. People who signed up but never ordered are listed too. |
| BR-095 | Administrators see a customer's full email address on the page about customers. In the order lookup, everyone sees it partly hidden. Operations staff see it partly hidden. The sample accounts are public, so they always see it partly hidden. |
| BR-097 | A customer can save up to five addresses. Only the customer changes the usual one. A new account starts with a made-up address. |

## Trying the store

Details: [sample data](07-demonstration-sample-data.md).

| Rule | Business rule |
| --- | --- |
| BR-009 | A visitor can try the staff roles with sample accounts and sample orders. The staff sign-in page lists the accounts. |
| BR-011 | An administrator can put the sample store back to its starting point. This changes the store for everyone. |
| BR-044 | A visitor should be able to start within 60 seconds. This is a goal, not a promise. If the services are still starting, the page says so and tries again. |
| BR-065 | The sample data is clearly made up. A reset always brings back the same saved copy. |

## Search and basket

Details: [search and discovery](../03-domains/04-search-and-discovery.md) and [products, stock and the basket](../06-architecture/catalog-basket-and-management-collaboration.md).

| Rule | Business rule |
| --- | --- |
| BR-012 | A customer can search in plain words. The store shows the filters it understood, and never shows items that break them. The customer can remove or add filters. |
| BR-013 | Each product appears once, with an option that fits the search and the reason it matches. Results are sorted by best match or by price. |
| BR-068 | Search uses product group, price, stock and features. A word that is not in the text of a product hides that product. The cheapest option that fits is shown first, with 12 products on a page. |
| BR-014 | A basket does not hold stock. It stays in the customer's browser, also after sign-in, and does not follow the customer to another device. |
| BR-015 | If there is not enough stock, the customer is told and changes the basket. The store never swaps an item for another one. A product that is no longer sold leaves the basket without a message. |
| BR-076 | Changing a number in the basket sets the total. Adding from a product page adds to it. |
| BR-072 | The basket is emptied only after the payment. The whole basket is emptied, also items added after checkout. |

## Ordering and paying

Details: [checkout and payments](../03-domains/05-checkout-and-payments.md) and [how amounts are calculated](05-money-allocation-and-cancellation-policies.md).

| Rule | Business rule |
| --- | --- |
| BR-016 | The customer sees items, discount, delivery, tax and total before ordering. If a price changed since then, the store refuses the order and shows the new price. The order keeps the prices it was made with. |
| BR-098 | One order holds up to 20 different options, with 1 to 10 units of each. |
| BR-017 | An order is accepted only when every item is in stock. Otherwise nothing is held and nothing is charged. |
| BR-018 | An unpaid order holds its stock for 15 minutes and then closes. Opening the page again gives no extra time. If closing is late, the stock is free after 20 minutes. |
| BR-019 | No answer from the payment gateway is not a refusal. The store checks again before anyone pays twice. A declined order is closed, and the customer starts a new one. |
| BR-020 | If a payment arrives after the order closed, the store records it, and a person decides what to do. |
| BR-022 | Tax is a flat 8% of the items, after any discount, and the delivery. It is an example, not a real tax calculation. |
| BR-051 | Tax is rounded to the nearest cent for each item line and for delivery. |
| BR-071 | Delivery prices are fixed: $5 for standard and $14 for express. Standard can be free with an offer. |
| BR-073 | A message from a payment gateway or a shipper counts only when the store can prove who sent it. |
| BR-079 | The order pages never show internal payment numbers. The browser does receive one with the order. |
| BR-091 | An administrator chooses the payment gateway for new orders and gives a reason. Older payments and their refunds stay where they started. |
| BR-093 | Staff see which payment gateway each parcel was paid with, and can filter by it. |
| BR-100 | When a customer asks their bank to take a payment back, administrators see it with the order. This works for two payment gateways. |

## Offers

Only administrators start, change and end offers. Operations staff can see them. Details: [checkout and payments](../03-domains/05-checkout-and-payments.md).

### Discounts and flash sales

| Rule | Business rule |
| --- | --- |
| BR-103 | A sale takes 1% to 90% off chosen products, from a start to an end of at most one year. The store shows the sale price next to the normal price. |
| BR-104 | A flash sale can also limit the units of each product, and the units for each customer. All colors of a product count together. Without a number, there is no limit. |
| BR-105 | If two sales have the same product, the larger discount counts. They are not added together. |
| BR-106 | An order that is not paid gives its flash sale units back. A paid order that is cancelled later does not. |
| BR-107 | A sale cannot be edited, only ended. Orders that were already placed keep their price. |

### Coupon codes

| Rule | Business rule |
| --- | --- |
| BR-023 | A customer can use one coupon code for each order. It takes off a percentage or an amount, or it makes standard delivery free. A discount is never more than the price of the items. |
| BR-024 | Only an administrator makes, changes or ends a coupon. Every change is kept with the person and the time. |
| BR-108 | A coupon can have a start and an end, a minimum, chosen products, a number of uses, and a number of uses for each customer. The minimum is counted before discount, tax and delivery. |
| BR-109 | A coupon also works on a sale price. The sale counts first, and then the coupon. |
| BR-050 | The discount of a coupon is divided over the items by their price. A refund gives back what was really paid. |
| BR-053 | A percentage discount is rounded to the nearest cent. |
| BR-110 | The store checks the coupon again when the order is placed. The use is held while the customer pays. An order that closes without payment gives it back. A paid order keeps it used, also after a refund. |
| BR-055 | After a coupon is made, only its dates, its minimum, its limits and who sees it can change. A change counts for new orders only. |
| BR-111 | An administrator chooses for each coupon whether customers see it in the store. A private code works too, but the store and its AI chat never offer it. |

### Free delivery

| Rule | Business rule |
| --- | --- |
| BR-112 | Standard delivery is free from an amount that an administrator sets, with a start and an end if needed. The amount is counted before coupon, tax and delivery. Express is always paid. |
| BR-113 | Delivery stays free when a part of the order is cancelled or returned later. |
| BR-114 | A free delivery coupon counts as the one coupon of the order. It is not used up when the amount already makes delivery free. |

## Packing and delivery

Details: [shipping and fulfillment](../03-domains/06-shipping-and-fulfillment.md).

| Rule | Business rule |
| --- | --- |
| BR-025 | The shop delivers in the 48 connected states and Washington, DC. The address of an order cannot be changed. The customer cancels and orders again. |
| BR-026 | An order travels in one parcel. It counts as sent when the shipper takes it, not when the label is made. |
| BR-082 | Every parcel has its own reference, also a replacement. |
| BR-086 | A customer can follow the order step by step: accepted, paid, packing, handed over, out for delivery, delivered and received. |
| BR-087 | The customer sees an estimated delivery: 3 to 5 business days for standard, 1 to 2 for express. It is not a guarantee. |
| BR-088 | Each shipper has a courier. Only the courier's record makes an order delivered. A failed attempt is tried again, or the parcel goes back to the warehouse. |
| BR-083 | A customer can confirm that the order arrived, but only after the delivery is recorded. This does not change any deadline. |
| BR-085 | Staff find an order by its exact number or the customer's full email address. |
| BR-096 | Operations staff and administrators share one dashboard. It compares a period with the one before it, shows the parcels of each shipper, and warns when five units or fewer are left. |

## Cancellation

Details: [cancellation and refunds](../03-domains/07-cancellation-and-refunds.md).

| Rule | Business rule |
| --- | --- |
| BR-027 | A customer can cancel until packing starts. After that, staff decide. After handover, the customer returns the item instead. |
| BR-028 | A customer can cancel the whole order, one item or some units. The same unit is never cancelled or refunded twice. |
| BR-029 | Cancelling everything refunds everything, including delivery. Cancelling a part refunds those items and their tax. |

## Returns and faults

Details: [returns and exchanges](../03-domains/08-returns-and-exchanges.md).

| Rule | Business rule |
| --- | --- |
| BR-030 | A customer can ask for a return or report a fault within 30 days after delivery. |
| BR-057 | Staff cannot make exceptions to the return deadlines. |
| BR-032 | A customer can return a whole order, one item or some units. The same unit cannot be in two requests. |
| BR-056 | The customer describes the problem in words. Photos are not needed. Staff write down what they found. |
| BR-033 | Staff approve the request, and the customer sends the item within 14 days. Staff then record the inspection. |
| BR-089 | Staff choose how a return comes back: the customer drops it off for a chosen warehouse, or the shipper that brought the order collects it. Warehouses are return addresses only. |
| BR-031 | A customer may open and try an item. The refund depends on the inspection. |
| BR-034 | A refund for a return covers the items and their tax, not the first delivery. The customer pays the return postage, and the store does not take it off the refund. For a confirmed fault, the shop pays the postage. |
| BR-090 | A confirmed fault gets a free replacement while the item is in stock, and a refund only when it is not. A refund costs the shop more. |
| BR-035 | A returned item is sold again only after a check. At the inspection, staff can tick "Put back in stock". The tick is off at first, and it is not possible for a faulty item. |
| BR-060 | A returned item that cannot be sold again is not added to the stock. |
| BR-081 | The inspection note, also for an item that cannot be sold, is kept with the return. |

## Exchanges

Details: [returns and exchanges](../03-domains/08-returns-and-exchanges.md).

| Rule | Business rule |
| --- | --- |
| BR-036 | An exchange stays within the same product. The same option costs nothing extra. Another option with the same normal price costs nothing extra either. For an option with another price, the customer pays or gets only the difference. The delivery of the new item is free. |
| BR-054 | The old item counts for what the customer paid, including tax. The new option counts at today's price with tax, minus the same sale and coupon discount that the customer had. |
| BR-070 | The price of an exchange is valid for 15 minutes. |
| BR-037 | The stock is checked when the price is given. The new item is not held while the customer pays the difference. |
| BR-038 | The new item is sent only after the inspection and any extra payment. If the option is out of stock, the customer tries again later. |
| BR-039 | If the extra payment arrives late, the new item is still sent. The stock is not checked again. |

## Refunds

Details: [refund approval](../06-architecture/refund-and-notification-collaboration.md#refund-approval).

| Rule | Business rule |
| --- | --- |
| BR-040 | One person prepares a refund and a different administrator approves it. The money goes back the way it was paid. There is no store credit. |
| BR-067 | A refund goes back only to the payment it came from, and never more than was paid. The extra payment of an exchange stays separate and cannot be refunded in the store. |
| BR-077 | A customer sees the amount and state of a refund, but not which staff member handled it. |

## Money records

Details: [checkout and payments](../03-domains/05-checkout-and-payments.md).

| Rule | Business rule |
| --- | --- |
| BR-115 | The money ledger has one line for each payment, gateway fee, refund and lost dispute. Money that comes in is positive, and money that goes out is negative. |
| BR-116 | A line in the money ledger or the stock history cannot be changed or deleted. The database refuses it. Only a reset of the sample data starts them again. |
| BR-117 | The fee of a payment is the amount that the payment gateway reports. Until the gateway reports it, the ledger shows how many fees are missing. |
| BR-118 | Only administrators see the money ledger. It compares its lines with the payments and refunds of the store, and shows whether they match. |

## Delivery problems

Details: [shipping and fulfillment](../03-domains/06-shipping-and-fulfillment.md).

| Rule | Business rule |
| --- | --- |
| BR-041 | A customer can report a missing parcel within 30 days after delivery, or 60 days after handover when no delivery is recorded. Staff check it first. |
| BR-042 | After staff confirm the problem, the customer chooses a free replacement or a refund. If an item is out of stock, only the refund is possible. |
| BR-061 | If only some units are missing from a parcel, the customer gets those units or their price and tax. The delivery price is not refunded. |

## Products and stock

Details: [products and stock](../03-domains/03-catalog-and-inventory.md).

| Rule | Business rule |
| --- | --- |
| BR-047 | The list of products changes only with a new release of the store. There is no page to add, change or retire a product. |
| BR-048 | Only an administrator changes the stock. A returned item is the exception, because operations staff can put it back at the inspection. Every change is kept with the person and the time, and a corrected count needs a reason. |
| BR-078 | Units leave the stock count once, when the parcel is handed over. |
| BR-119 | The stock history has a line for every change: a start count, new stock, a correction, a returned item and a sent parcel. The lines of an option add up to its count. |
| BR-066 | If the shop cannot send a paid order, it cancels the missing items. Their refund needs an approval, like every refund. This happens when a stock count finds too few units. |
| BR-099 | If a stock count finds too few units, replacements that were already promised come first, and then the orders that were paid first. For the others, the customer's own setting decides: send the rest, or cancel the order. |

## Messages and records

Details: [customer notifications](../03-domains/09-customer-notifications.md) and [emails to customers](../06-architecture/refund-and-notification-collaboration.md#emails-to-customers).

| Rule | Business rule |
| --- | --- |
| BR-043 | The order page always shows the true state. Emails tell the customer about important steps. A failed email never changes an order. |
| BR-058 | A customer can switch order emails off. Staff cannot change this. |
| BR-059 | Emails that were skipped are not sent later. |
| BR-101 | An email or text that cannot be sent is tried again for about a day. After that, an administrator can send it again. |
| BR-102 | An administrator chooses the email service, the text service and the AI service, and gives a reason. Waiting messages go through the new one. |
| BR-064 | Order emails go to the address used for the order. The text of an email is deleted once it is sent. |
| BR-069 | Records about money and approvals are kept until the sample data is reset. |
| BR-092 | The shop keeps the messages exchanged with payment gateways, shippers, and email, text and AI services as evidence. The words of an email or a chat are not part of it. Administrators see all of them, and a customer sees those of their own order. Passwords and card details are never kept. |

## AI chat

Details: [customer notifications](../03-domains/09-customer-notifications.md).

| Rule | Business rule |
| --- | --- |
| BR-120 | Everyone can ask the AI chat about products, offers and delivery. A signed-in customer can also ask about their own orders. Staff and couriers ask about their open work and get links to it. |
| BR-121 | The chat only answers. It cannot order, cancel, refund or change anything, and it does not answer questions that are not about the store. |
| BR-122 | The store checks the prices, stock numbers, order numbers and coupon codes in an answer. If one does not match, the answer is not shown. |
| BR-123 | One visitor can ask up to 30 questions a day and 5 in a minute. |
| BR-124 | Questions and answers of customers are saved. Operations staff and administrators can read them. A courier sees only questions about parcels of their own shipper. Chats of staff are not saved. |

## What the shop does not do

| Rule | Business rule |
| --- | --- |
| BR-006 | There is no guest checkout. Every order belongs to an account. |
| BR-021 | There are no free orders. Every order has a price and needs a payment, also with a coupon and free delivery. |
| BR-049 | There is no page to invite staff or change their roles. The list of staff is a setting of the store. |
| BR-052 | A customer cannot cancel before the payment is clear. An unpaid order closes by itself. |
| BR-062 | The record of a return or a delivery cannot be edited. |
| BR-075 | Visitors do not get a store of their own. They share one store and one set of orders. |
| BR-080 | There are no backup codes for staff. |
| BR-084 | There is no separate receipt. The order page shows the same details. |

**Next page:** [money, refunds and exchanges](05-money-allocation-and-cancellation-policies.md), how every amount is calculated.
