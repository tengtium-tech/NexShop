# Demo script

Version 1.0 | December 2026 | Status: first version.

A walk through the store in about 15 minutes. It shows one order from the shop to the courier, then what happens when something goes wrong, and at the end how the store is run. It needs no preparation.

All payments run in test mode, and no real parcel is sent. The store is shared, so the numbers can differ from the pictures. If the store is asleep, waking up can take about two minutes.

## Before the start

- Open the customer website in one window and the staff website in another one.
- For the first part, sign in as a customer. Creating an account takes a minute.
- On the staff website, choose a role and a person. The password is already filled in.
- Use a made-up delivery address. Other visitors can see it.

## Part 1: buy something

| Step | What to do | What to look for | Pictures |
| --- | --- | --- | --- |
| 1 | Type "wireless keyboards under $75" in the search | The words become filters that can be removed. Each card says why it matches | [Shop](store-shopping-screens.md#the-shop) |
| 2 | Open a product and add it to the basket | The old price during a sale, and the options | [Product](store-shopping-screens.md#product) |
| 3 | Ask the AI chat "Which offers are there now?" | The answer uses the offers of the store | [AI chat](store-shopping-screens.md#the-ai-chat) |
| 4 | Go to checkout, use a coupon and choose a delivery service | Every part of the total has its own line | [Checkout](store-shopping-screens.md#checkout) |
| 5 | Place the order and pay with a test card | The order page changes to paid only when the payment gateway confirms it | [One order](store-order-screens.md#one-order-from-paid-to-received) |

## Part 2: deliver it

| Step | What to do | What to look for | Pictures |
| --- | --- | --- | --- |
| 6 | Sign in as operations staff and open Fulfillment | The new order is in the list | [Fulfillment](staff-work-screens.md#fulfillment) |
| 7 | Start packing, make the label, choose a shipper and hand the parcel over | The customer sees each step. The label alone does not count as sent | [Choose the shipper](staff-work-screens.md#choose-the-shipper) |
| 8 | Sign in as the courier of this shipper. Accept the parcel, take it out and deliver it | Another courier does not see this parcel | [Courier](courier-screens.md) |
| 9 | As the customer, confirm that the order arrived | The last step is done | [Received](store-order-screens.md#received) |

## Part 3: when it does not go well

| Step | What to do | What to look for | Pictures |
| --- | --- | --- | --- |
| 10 | As the customer, ask for a return | The last day, and one form for three requests | [Return an item](store-order-screens.md#return-an-item) |
| 11 | As operations staff, authorize it. Record that it came back and that it passed the inspection | The tick that puts it back in stock is a separate choice | [Returns](staff-work-screens.md#returns-exchanges-and-faults) |
| 12 | Prepare the refund | The person who prepares it cannot approve it | [Prepare a refund](staff-work-screens.md#prepare-a-refund) |
| 13 | Sign in as an administrator and approve it | "Approved" and "refund sent" are two different states | [Refund approvals](staff-administration-screens.md#refund-approvals) |

For a shorter demo, open a sample case that already waits, and start with step 11.

## Part 4: run the store

| Step | What to do | What to look for | Pictures |
| --- | --- | --- | --- |
| 14 | Open the dashboard | Sales, open work, and what each offer sold | [Dashboard](staff-administration-screens.md#dashboard-and-menu) |
| 15 | Open the money ledger | The payment and the refund of this demo are the newest lines, and the lines match the records | [Money](staff-administration-screens.md#money) |
| 16 | Open the provider messages | What was sent to the payment gateway, and how one event went through the message broker | [Messages](staff-administration-screens.md#messages) |

## What it shows

| Moment | The idea behind it |
| --- | --- |
| Paid only after the gateway confirms it | The browser is not trusted. [Payment](../04-workflows/journeys/bw-006.md) |
| Two people for a refund | Separation of duties. [Refund](../04-workflows/journeys/bw-012.md) |
| The customer sees every step soon after it happens | Services tell each other with events. [Delivery](../04-workflows/journeys/bw-007.md) |
| The ledger only grows | Append-only, enforced by the database. [Checkout and payments](../03-domains/05-checkout-and-payments.md) |
| The chat never invents a price | Its answer is checked against the store. [Notifications](../03-domains/09-customer-notifications.md) |

**Next folder:** [Architecture](../06-architecture/README.md).
