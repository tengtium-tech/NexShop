# Product specification

Version 1.0 | December 2026 | Status: first version.

This page describes what people can do in NexShop, page by page. The store has a website for customers, a website for staff, and one page for couriers. The [business rules](04-business-rules.md) say what is allowed on these pages.

## The customer website

Anyone can look around and fill a basket. A customer signs in to order.

| Page | What the customer can do |
| --- | --- |
| Shop | Search in plain words, such as "wireless keyboards under $75". Filter by group, price, feature and stock, and sort by best match or price. See the products on sale, the coupon codes, and the amount for free delivery |
| Product | Compare the options of a product, see the price, the old price during a sale, and the stock, and add it to the basket |
| Basket | Change the number of units, and see when there is not enough stock |
| Sign in | Create an account, sign in, or recover a password |
| Checkout | Choose an address and a delivery speed, enter a coupon code, see the items, discount, delivery, tax and total, and place the order |
| Purchases | See all orders, sorted by what happens next: to pay, to ship, to receive, completed, cancelled, or return and refund |
| Order | Pay, follow each step, cancel items, confirm that the order arrived, and ask for help |
| Parcel tracking | See where the parcel is, as the shipper reports it |
| Ask us | Ask the AI chat about products, offers, delivery and own orders. It opens on every page. "Ask AI" next to the search starts it with the words of the search |
| Account | Change the profile, the saved addresses, the order emails, and what happens when an item runs out |

On the order page, a customer can ask for four kinds of help after delivery:

- **Return:** send an item back and get the money.
- **Exchange:** get another option of the same product.
- **Fault:** report an item that is broken, damaged or wrong.
- **Delivery problem:** report a parcel that did not arrive, or that has missing items. This is also possible before a delivery is recorded.

## The staff website

Operations staff and administrators use the same website. Each person sees only the pages for their role.

| Page | What staff can do | Who |
| --- | --- | --- |
| Dashboard | See the orders and parcels of a chosen period, the open work, what each offer sold, and what is low in stock | Both |
| Fulfillment | Pack an order, make a label and hand the parcel to a shipper | Both |
| Order lookup | Find an order by its number or the customer's full email address | Both |
| Customers | See the customers, and the orders and requests of each one | Both |
| AI chat | Read the questions of customers and the answers they got | Both |
| Cancellation requests | Approve or refuse a request that came after packing started | Both |
| Delivery cases | Check a missing or incomplete parcel and record the finding | Both |
| Returns and exchanges | Approve a request, choose how the item comes back, and record the inspection. A tick puts a returned item back in stock | Both |
| Refunds | Prepare a refund. Only an administrator approves it, and never their own | Both |
| Disputes | See when a customer asks their bank to take a payment back, and answer it | Administrator |
| Money ledger | See every payment, gateway fee, refund and lost dispute, and whether the list matches the store | Administrator |
| Payment gateway | Choose the payment gateway for new orders | Administrator |
| Catalog | Look at the products and their options. Prices and products are not changed here | Administrator |
| Stock | Add stock, correct a count and see the history of every change | Administrator |
| Sales | See the discounts and flash sales. Only an administrator starts or ends one | Both |
| Coupons | See the coupon codes, their history and the free delivery offer. Only an administrator changes them | Both |
| Warehouses | Keep the addresses that returns go to | Administrator |
| Staff access | See who has access. People are not added here | Administrator |
| Email and text | Choose the email service and the text service, and send a failed message again | Administrator |
| AI service | Choose the AI service for the chat, and give a reason | Administrator |
| Provider messages | Read the messages exchanged with payment gateways, shippers, and email, text and AI services | Administrator |
| Audit history | See who decided what, when and why | Administrator |
| Sample data | Put the sample store back to its starting point | Administrator |

Staff and couriers also have an AI chat of their own. It tells them which work is waiting, and gives a link to it. This chat is not saved.

## The courier page

Each courier works for one shipper and sees only the parcels of that shipper. The page is made for a phone. A courier can:

- accept a parcel that staff handed over;
- record that it is out for delivery, that a delivery failed and why, that it goes back to the warehouse, or that it is delivered;
- collect a return from the customer;
- read the questions that customers asked the AI chat about these parcels.

## How work moves forward

These are the steps that people see on the pages.

| What | Steps |
| --- | --- |
| Order | Accepted, paid, packing, handed over, out for delivery, delivered, received |
| Return, exchange or fault | Requested, authorized, sent back, received, inspection passed |
| Refund | Waiting for approval, approved, sending to the bank, refund sent |

Not everything goes well. An unpaid order closes, an order can be cancelled, staff can refuse a request, an inspection can fail, and a refund can fail or be declined. The [business lifecycles](../04-workflows/business-lifecycles.md) explain every state.

## Trying the store

- The staff website offers sample accounts for operations staff, administrators and couriers. A visitor chooses a role and a person, and signs in.
- Customers create their own account, or sign in with one they have. Order emails go to its address.
- All visitors share one store, so a visitor can see changes that other people made.
- All payments run in test mode. No real money moves, and no real parcel is sent.

## The words the store uses

Business words such as order, item, quantity, amount and shipment follow a public standard for trade documents, [UBL 2.4](https://docs.oasis-open.org/ubl/os-UBL-2.4/UBL-2.4.html). This way, a word means the same on every page and in every service.

- **FR-DAT-001:** The shared business words of the store follow the meanings in UBL 2.4. The services exchange their data as JSON.
- **TV-DAT-001:** To check this, a person compares the fields for identifiers, quantities, units and amounts with their meanings in UBL 2.4. No automatic test does this.

The store does not read or send UBL documents, and it does not claim to conform to the standard. The [comparison of standards](../14-reference/edi-standards-evaluation.md) explains why this one was chosen.

**Next page:** [business glossary](02-business-glossary.md), what the business words mean.
