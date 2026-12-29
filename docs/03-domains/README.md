# Domains

Version 1.0 | December 2026 | Status: first version.

A domain is one part of the business with its own words, records and rules. This folder starts with the model of the whole business. Then it describes the eight domains of NexShop, one page for each.

The [business rules](../02-business/04-business-rules.md) say each rule in one sentence. The domain pages add the details that a developer or a tester needs: every requirement, every step and every special case.

## Read this folder

Start with the [domain model](01-domain-model.md): the words, the borders, the records that belong together, the rules that always hold, and the patterns behind them. It covers all eight domains.

The other pages follow a purchase, from signing in to the last email. Offers have no domain of their own. They are part of checkout, because they are checked in the same step as the order.

| Page | What it is about | Services |
| --- | --- | --- |
| [Access and identity](02-access-and-identity.md) | Who somebody is, what they may see and do, and how a basket continues after sign-in | Access |
| [Catalog and inventory](03-catalog-and-inventory.md) | Products, their options, how many units can be sold, and the history of the stock | Ordering |
| [Search and discovery](04-search-and-discovery.md) | How plain words become filters, and how results are sorted | Ordering gives the products. The search runs in the browser |
| [Checkout and payments](05-checkout-and-payments.md) | How an order is accepted and paid, also when the payment is slow, late or declined. Sales, coupons, free delivery and the money ledger | Ordering, Payments |
| [Shipping and fulfillment](06-shipping-and-fulfillment.md) | Packing, the shipper, tracking, and parcels that do not arrive | Fulfillment, Ordering |
| [Cancellation and refunds](07-cancellation-and-refunds.md) | Stopping an order or a part of it, and paying money back | Ordering, Payments |
| [Returns and exchanges](08-returns-and-exchanges.md) | Items that come back, faulty items, and replacements | Ordering, Payments, Fulfillment |
| [Customer notifications](09-customer-notifications.md) | The emails to a customer, the setting to switch them off, and the AI chat | Notifications |

## Domains and services

NexShop has eight domains and five services, so a domain is not the same as a service. A domain is about the business: what must be true. A service is about the software: which program does the work and keeps the data.

Each fact has one owner. For example, only Payments decides if a payment is complete, and only Fulfillment decides if a parcel is delivered. The other services hear about it and follow. The [services chapter](../06-architecture/bounded-contexts-and-service-boundaries.md) explains who owns what.

## The numbers on these pages

| Number | What it is |
| --- | --- |
| `FR-CHK-001` | A requirement: something the store must do |
| `WF-CHK-001` | A workflow: the steps of one task inside a domain |
| `TV-CHK-001` | A test case: how to check that it works |

The letters in the middle name the domain, such as CHK for checkout. The [documentation standard](../01-project/07-documentation-standard.md#identifier-register) lists all kinds of numbers.

**Next folder:** [Workflows](../04-workflows/README.md), each task from start to end.
