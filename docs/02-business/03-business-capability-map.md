# Business capability map

Version 1.0 | December 2026 | Status: first version.

This page shows the thirteen things NexShop can do as a business, who needs each one, and where to read how it works. Each one has a number, such as CAP-004, that the tests and the other documents use.

## Selling

| Number | What the business can do | Who needs it | Workflow | Details |
| --- | --- | --- | --- | --- |
| CAP-007 | Help a customer find the right product with plain words and filters | Customer | [Discover a product](../04-workflows/journeys/bw-004.md) | [Search](../03-domains/04-search-and-discovery.md) |
| CAP-003 | Show products and their options, keep a basket, and keep the stock correct | Customer, administrator | [Prepare a basket](../04-workflows/journeys/bw-005.md), [run the store](../04-workflows/journeys/bw-003.md) | [Products and stock](../03-domains/03-catalog-and-inventory.md) |
| CAP-002 | Know who somebody is, and show them only what they may see | Everyone | [Register and sign in](../04-workflows/journeys/bw-002.md), [staff access](../04-workflows/journeys/bw-003.md) | [Access](../03-domains/02-access-and-identity.md) |
| CAP-011 | Offer discounts, flash sales, coupon codes and free delivery | Customer, administrator | [Run the store](../04-workflows/journeys/bw-003.md), [confirm and pay](../04-workflows/journeys/bw-006.md) | [Offers](../03-domains/05-checkout-and-payments.md#sales-and-flash-sales) |
| CAP-004 | Accept an order and take the payment, without selling the same unit twice | Customer | [Confirm and pay](../04-workflows/journeys/bw-006.md) | [Checkout and payments](../03-domains/05-checkout-and-payments.md) |

## Delivering and helping

| Number | What the business can do | Who needs it | Workflow | Details |
| --- | --- | --- | --- | --- |
| CAP-005 | Pack an order, hand it to a shipper and follow it to the door | Operations staff, courier, customer | [Fulfill and track](../04-workflows/journeys/bw-007.md) | [Shipping](../03-domains/06-shipping-and-fulfillment.md) |
| CAP-006 | Put things right: cancel, return, exchange, solve a delivery problem, and pay money back | Customer, operations staff, administrator | [Cancel](../04-workflows/journeys/bw-008.md), [return](../04-workflows/journeys/bw-009.md), [exchange](../04-workflows/journeys/bw-010.md), [delivery problem](../04-workflows/journeys/bw-011.md), [refund](../04-workflows/journeys/bw-012.md) | [Cancellation and refunds](../03-domains/07-cancellation-and-refunds.md), [returns and exchanges](../03-domains/08-returns-and-exchanges.md) |
| CAP-008 | Tell the customer about each important step, by email and on the order page | Customer | [Send messages](../04-workflows/journeys/bw-013.md) | [Notifications](../03-domains/09-customer-notifications.md) |
| CAP-012 | Answer questions about the store and the customer's orders at any time | Customer, staff, courier | [Discover a product](../04-workflows/journeys/bw-004.md) | [AI chat](../03-domains/09-customer-notifications.md#the-ai-chat) |
| CAP-013 | Know where the money went and why the stock changed, with records that nobody can edit | Administrator | [Run the store](../04-workflows/journeys/bw-003.md) | [Money](05-money-allocation-and-cancellation-policies.md#the-money-ledger) |

## Showing the store to visitors

| Number | What the business can do | Who needs it | Workflow | Details |
| --- | --- | --- | --- | --- |
| CAP-001 | Let a visitor try the staff website with a sample account | Visitor | [Explore the store](../04-workflows/journeys/bw-001.md) | [Signing in](../06-architecture/access-and-demonstration-collaboration.md) |
| CAP-009 | Offer a store that is already filled with sample orders, and put it back to its starting point | Visitor, administrator | [Explore the store](../04-workflows/journeys/bw-001.md) | [Sample data](07-demonstration-sample-data.md) |
| CAP-010 | Wake up when a visitor arrives, and say so while the visitor waits | Visitor | [Explore the store](../04-workflows/journeys/bw-001.md) | [Running the store](../06-architecture/operations-observability-and-quality.md) |

## Which service does the work

NexShop has five services. For each capability, one service leads and others help.

| Capability | Leads | Helps |
| --- | --- | --- |
| CAP-007, find a product | Ordering | It gives the products. The search itself runs in the customer's browser |
| CAP-003, products and stock | Ordering | |
| CAP-002, know who somebody is | Access | An outside sign-in service creates the customer accounts and sends the codes |
| CAP-011, offers | Ordering | |
| CAP-004, order and pay | Ordering | Payments takes the payment. Fulfillment gives the delivery prices |
| CAP-005, pack and deliver | Fulfillment | Ordering updates the order and the stock |
| CAP-006, put things right | Ordering | Payments sends the money back. Fulfillment checks delivery problems and sends replacements |
| CAP-008, tell the customer | Notifications | Ordering, Payments and Fulfillment say what happened |
| CAP-012, answer questions | Notifications | The other services give the facts. An outside AI service writes the answer |
| CAP-013, know where the money went | Payments for the money, Ordering for the stock | |

Access also checks who is asking each time somebody signed in uses a service. The other three capabilities, which show the store to visitors, are about the whole store.

The [services chapter](../06-architecture/bounded-contexts-and-service-boundaries.md) explains why the work is divided this way.

**Next page:** [business rules](04-business-rules.md), the rules the shop follows.
