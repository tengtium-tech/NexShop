# What works today

Version 1.0 | December 2026 | Status: first version.

The whole store is built, and it is online. This page shows each part, how it was checked, and what is missing.

## The parts of the store

| Part | What works | Service | Workflows | Test cases |
| --- | --- | --- | --- | --- |
| [Accounts and roles](../03-domains/02-access-and-identity.md) | Customer sign-in, saved addresses, sample staff accounts, roles, the basket | Access | [BW-001](../04-workflows/journeys/bw-001.md), [BW-002](../04-workflows/journeys/bw-002.md), [BW-003](../04-workflows/journeys/bw-003.md), [BW-005](../04-workflows/journeys/bw-005.md) | 74 (TV-ACC) |
| [Products and stock](../03-domains/03-catalog-and-inventory.md) | 24 products with 40 options, units held for open orders, stock counts with a history | Ordering | [BW-003](../04-workflows/journeys/bw-003.md), [BW-004](../04-workflows/journeys/bw-004.md) | 6 (TV-CAT), 18 (TV-INV) |
| [Search](../03-domains/04-search-and-discovery.md) | A search with a sentence and filters | Customer website | [BW-004](../04-workflows/journeys/bw-004.md) | 28 (TV-SRC) |
| [Orders, offers and payments](../03-domains/05-checkout-and-payments.md) | Checkout, sales, flash sales, coupons, free delivery, three payment gateways, disputes, the money ledger | Ordering, Payments | [BW-006](../04-workflows/journeys/bw-006.md) | 58 (TV-CHK) |
| [Parcels](../03-domains/06-shipping-and-fulfillment.md) | Packing, labels, couriers, tracking, lost parcels and missing units | Fulfillment | [BW-007](../04-workflows/journeys/bw-007.md), [BW-011](../04-workflows/journeys/bw-011.md) | 31 (TV-SHP) |
| [Cancellations and refunds](../03-domains/07-cancellation-and-refunds.md) | A part or the whole order, and refunds with two people | Ordering, Payments | [BW-008](../04-workflows/journeys/bw-008.md), [BW-012](../04-workflows/journeys/bw-012.md) | 10 (TV-CAN), 11 (TV-RFD) |
| [Returns and exchanges](../03-domains/08-returns-and-exchanges.md) | Returns, exchanges with a price difference, and faulty items | Ordering | [BW-009](../04-workflows/journeys/bw-009.md), [BW-010](../04-workflows/journeys/bw-010.md) | 30 (TV-RET), 21 (TV-EXC) |
| [Messages and the AI chat](../03-domains/09-customer-notifications.md) | Emails, texts and alerts for the team, and a chat for customers and staff | Notifications | [BW-013](../04-workflows/journeys/bw-013.md) | 20 (TV-NTF) |

A test case says what must be true. It is not a test result.

## How it was checked

| Way | What it shows |
| --- | --- |
| **About 140 automatic checks** | They run with every change to the main code, and all of them must pass before a release. The [test strategy](../10-testing/test-strategy.md) says what they do |
| **40 scenarios** | Each of the [acceptance scenarios](../10-testing/acceptance-scenarios.md) says if a test checks it, or only a person |
| **Orders in the online store** | A person ordered with the test mode of all three payment gateways. Parcels were delivered with two shippers. A cancellation, a return and a replacement of a faulty item went through all their steps |
| **Measured times** | The [quality goals](../11-operations/quality-requirements.md) show what was measured in the online store |

Not every combination was tried online. For example, the price difference of an exchange was not paid with each gateway, not every shipper delivered a parcel there, and the test mode of one gateway has not confirmed a refund yet.

## What is missing

| Subject | What is true today |
| --- | --- |
| Browser tests | No automatic test opens a page and clicks. A person does this |
| Many visitors | The store was not tested with many visitors at once |
| Payment after the order closed | It is recorded, and a person decides what to do |
| Exchange with a price difference | If the gateway declines the payment, the customer cannot pay again. A person has to help |
| Products | They change only with a new release. There is no page to edit them |
| Search | It does not understand opinions, or a number without a comparison, such as "hub with 7 ports". The [search examples](../10-testing/search-evaluation-set.md) show this |
| Accounts | There is no page to delete an account |
| Failed messages | There is no button to send a failed message between services again |
| Backups | The store makes none. An administrator can put back the sample data |
| Alerts for the team | They work, but they are off until somebody sets where they go |
| Security | No outside expert has tested it |

These are limits of a sample store, not hidden problems. The pages of each folder say more about them.

**Back to:** [Delivery](README.md).
