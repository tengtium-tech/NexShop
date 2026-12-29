# Acceptance scenarios

Version 1.0 | December 2026 | Status: first version.

An acceptance scenario describes a situation and what the store must do. If all of them are true, the store does its job. They bring the [business rules](../02-business/04-business-rules.md) together with the [workflows](../04-workflows/workflow-catalog.md).

## How it is checked

| Word | Meaning |
| --- | --- |
| **Full** | A full test goes through it with the real services |
| **Small** | A small test checks the calculation or the decision |
| **Partly** | A test checks a part. The rest is checked by hand |
| **By hand** | No automatic test. A person looks at it in the store or in the code |

The [test strategy](test-strategy.md) explains these tests.

## Trying the store and finding products

| Number | What must be true | Rules | Main workflow | Checked |
| --- | --- | --- | --- | --- |
| AS-001 | The store has the same rules on every host. It uses made-up products and test payments, and causes no bill | BR-001, BR-002, BR-004, BR-045 | [BW-001](../04-workflows/journeys/bw-001.md) | By hand |
| AS-002 | The store shows 24 products with 40 options in six groups. A sold-out option can be seen, but not ordered | BR-003, BR-047 | [BW-004](../04-workflows/journeys/bw-004.md) | Partly |
| AS-003 | A visitor opens the staff website, chooses a sample account and works in that role, without registration | BR-009 | [BW-001](../04-workflows/journeys/bw-001.md) | Partly |
| AS-004 | A customer asks for the order of another customer. The answer is "Order not found" | BR-010, BR-075 | [BW-001](../04-workflows/journeys/bw-001.md) | Full |
| AS-005 | An administrator resets the store, and the saved sample data is back for everybody. Nobody else can do it | BR-011, BR-065 | [BW-001](../04-workflows/journeys/bw-001.md) | Partly |
| AS-008 | A search shows only products that fit every filter it understood. Each product has one card, with a reason. If nothing fits, the page says so | BR-012, BR-013, BR-068 | [BW-004](../04-workflows/journeys/bw-004.md) | By hand |
| AS-009 | The basket stays when the visitor signs in, and nothing is added twice. If there is not enough stock, the customer changes it | BR-014, BR-015, BR-076, BR-098 | [BW-005](../04-workflows/journeys/bw-005.md) | By hand |
| AS-029 | A visitor can start within 60 seconds. While the services start, the page says so and tries again | BR-044 | [BW-001](../04-workflows/journeys/bw-001.md) | Partly |
| AS-030 | Words such as order, item and shipment have the same meaning on every page and in every service | BR-046 | [Shared business words](../04-workflows/workflow-catalog.md#shared-business-words) | By hand |

## Accounts and roles

| Number | What must be true | Rules | Main workflow | Checked |
| --- | --- | --- | --- | --- |
| AS-006 | Everybody can look around. To order, a customer signs in and has a verified email address. A used email address does not open a second account | BR-005, BR-006, BR-007, BR-074 | [BW-002](../04-workflows/journeys/bw-002.md) | Full |
| AS-007 | A staff member can do only what the role allows. The role comes from the staff list of the store, and nobody can change it on a page | BR-008, BR-049, BR-080 | [BW-003](../04-workflows/journeys/bw-003.md) | Full |
| AS-031 | Signing out ends the session in every service. A customer keeps up to five addresses, and changing one never changes an order | BR-063, BR-097 | [BW-002](../04-workflows/journeys/bw-002.md) | Partly |
| AS-033 | Staff find an order only by its whole number or whole email address. They see customers in groups and one dashboard. Only administrators can see a whole email address | BR-085, BR-094, BR-095, BR-096 | [BW-003](../04-workflows/journeys/bw-003.md) | Full |

## Orders and payments

| Number | What must be true | Rules | Main workflow | Checked |
| --- | --- | --- | --- | --- |
| AS-010 | The customer sees items, discount, delivery, tax and total before ordering, and pays exactly this total. An address outside the delivery area is refused | BR-016, BR-022, BR-025, BR-051, BR-053, BR-071 | [BW-006](../04-workflows/journeys/bw-006.md) | Partly |
| AS-011 | If one item is not in stock, nothing is held and nothing is charged. Of four customers who buy the last unit at once, one gets it | BR-017, BR-072 | [BW-006](../04-workflows/journeys/bw-006.md) | Partly |
| AS-012 | An unpaid order closes and gives its units back. A declined payment closes the order. If the gateway does not answer, the store asks again before anybody pays twice | BR-018, BR-019, BR-052, BR-073 | [BW-006](../04-workflows/journeys/bw-006.md) | Full |
| AS-013 | A payment arrives after the order closed. It is recorded, nothing is sent, and a person decides | BR-020 | [BW-006](../04-workflows/journeys/bw-006.md) | By hand |
| AS-014 | A coupon and free delivery together never make an order that costs nothing | BR-021 | [BW-006](../04-workflows/journeys/bw-006.md) | Small |
| AS-032 | The order page shows each step when it is recorded, and no step before. The delivery date is only an estimate. Confirming the receipt changes no deadline | BR-083, BR-084, BR-086, BR-087 | [BW-007](../04-workflows/journeys/bw-007.md) | Full |

## Offers

| Number | What must be true | Rules | Main workflow | Checked |
| --- | --- | --- | --- | --- |
| AS-015 | A coupon works only within its dates, minimum, products and limits. An unpaid order gives the use back. Only an administrator makes or changes a coupon, and a private code is never offered | BR-023, BR-024, BR-050, BR-055, BR-108, BR-109, BR-110, BR-111 | [BW-003](../04-workflows/journeys/bw-003.md), [BW-006](../04-workflows/journeys/bw-006.md) | Partly |
| AS-034 | A sale lowers only its own products, from its start to its end. If two sales have the same product, the larger one counts. A flash sale stops at its number of units | BR-103, BR-104, BR-105, BR-106, BR-107 | [BW-003](../04-workflows/journeys/bw-003.md), [BW-004](../04-workflows/journeys/bw-004.md) | Partly |
| AS-035 | Standard delivery is free from the amount that an administrator set. The amount is counted before the coupon. Delivery stays free after a later return | BR-112, BR-113, BR-114 | [BW-003](../04-workflows/journeys/bw-003.md), [BW-006](../04-workflows/journeys/bw-006.md) | Partly |

## Delivery

| Number | What must be true | Rules | Main workflow | Checked |
| --- | --- | --- | --- | --- |
| AS-016 | An order travels in one parcel. It counts as sent at the handover, not when the label is made, and then the units leave the stock | BR-026, BR-078, BR-082 | [BW-007](../04-workflows/journeys/bw-007.md) | Full |
| AS-039 | A courier sees only the parcels of the own shipper, and accepts a parcel first. Only the courier's record makes it delivered. After a failed attempt, it is tried again or goes back | BR-088 | [BW-007](../04-workflows/journeys/bw-007.md) | Full |
| AS-027 | A lost parcel or missing units are checked by staff first. Then the customer chooses a replacement or a refund, and never gets both | BR-041, BR-042, BR-061, BR-062 | [BW-011](../04-workflows/journeys/bw-011.md) | Partly |

## Cancellations, returns and exchanges

| Number | What must be true | Rules | Main workflow | Checked |
| --- | --- | --- | --- | --- |
| AS-017 | Before packing, a cancellation works at once. After that, staff decide. After the handover, it is refused | BR-027 | [BW-008](../04-workflows/journeys/bw-008.md) | Full |
| AS-018 | A customer cancels one unit, and later the rest. Together the refunds are exactly what was paid, and the delivery comes with the last items | BR-028, BR-029 | [BW-008](../04-workflows/journeys/bw-008.md) | Full |
| AS-040 | A count finds too few units. The orders that were paid last are short, and the setting of each customer decides: send the rest, or cancel the order | BR-066, BR-099 | [BW-008](../04-workflows/journeys/bw-008.md) | Full |
| AS-019 | A return can be asked for until 30 days after the delivery, and sent back within 14 days. Staff cannot make an exception | BR-030, BR-033, BR-057 | [BW-009](../04-workflows/journeys/bw-009.md) | By hand |
| AS-020 | A return goes through its steps in order. The same unit cannot be in two requests, and staff write down what they found | BR-031, BR-032, BR-056, BR-089 | [BW-009](../04-workflows/journeys/bw-009.md) | Full |
| AS-021 | A refund for a return covers the item and its tax, not the first delivery. A faulty item is replaced while it is in stock, and refunded only when it is not | BR-034, BR-090 | [BW-009](../04-workflows/journeys/bw-009.md) | Partly |
| AS-022 | A returned item goes back in stock only when staff tick it at the inspection, and only once. A faulty item never does | BR-035, BR-060, BR-081 | [BW-009](../04-workflows/journeys/bw-009.md) | Partly |
| AS-023 | An exchange stays within the same product. The customer pays or gets only the difference, and keeps the discount of the first order | BR-036, BR-054 | [BW-010](../04-workflows/journeys/bw-010.md) | Partly |
| AS-024 | The price of an exchange is valid for 15 minutes, and asking again does not make it longer. If the payment for it arrives late, the new item is still sent | BR-037, BR-039, BR-070 | [BW-010](../04-workflows/journeys/bw-010.md) | Partly |
| AS-025 | The new item is sent only after the inspection and the payment of the difference | BR-038 | [BW-010](../04-workflows/journeys/bw-010.md) | Full |

## Money back and records

| Number | What must be true | Rules | Main workflow | Checked |
| --- | --- | --- | --- | --- |
| AS-026 | One person prepares a refund, and a different administrator approves it. It goes back to the payment it came from, and is never more than was paid | BR-040, BR-067, BR-069, BR-077 | [BW-012](../04-workflows/journeys/bw-012.md) | Full |
| AS-036 | Every payment, fee, refund and lost dispute has one line in the money ledger, and every change of the stock has one in the stock history. The database refuses to change or delete a line | BR-048, BR-100, BR-115, BR-116, BR-117, BR-118, BR-119 | [BW-003](../04-workflows/journeys/bw-003.md), [BW-012](../04-workflows/journeys/bw-012.md) | Full |

## Messages, the AI chat and outside companies

| Number | What must be true | Rules | Main workflow | Checked |
| --- | --- | --- | --- | --- |
| AS-028 | The customer gets an email for each important step, once. With the emails off, none is sent, and none comes later. A failed email never changes an order | BR-043, BR-058, BR-059, BR-064, BR-101 | [BW-013](../04-workflows/journeys/bw-013.md) | Partly |
| AS-037 | The AI chat answers about products, offers and the customer's own orders. It changes nothing. An answer with a price or number that the store did not give is not shown | BR-120, BR-121, BR-122, BR-123, BR-124 | [BW-013](../04-workflows/journeys/bw-013.md) | Partly |
| AS-038 | An administrator changes the payment gateway, the email, text or AI service, with a reason. Older payments stay where they started. The saved messages have no words of a customer, and no keys | BR-079, BR-091, BR-092, BR-093, BR-102 | [BW-003](../04-workflows/journeys/bw-003.md), [BW-013](../04-workflows/journeys/bw-013.md) | Partly |

The [domain pages](../03-domains/README.md) have more detailed test cases for each part of the store. Their numbers start with TV.

**Next page:** [Search examples](search-evaluation-set.md).
