# Role and interaction coverage

Version 1.0 | December 2026 | Status: first version.

This page lists everything that a person can do in NexShop. Each line has the screen, the rule behind it and the workflow. So a reader can go from a button to its rule, and a tester can see if something is missing.

The [role-permission matrix](../09-security/role-permission-matrix.md) says who may do it. INT-001 there is PERM-001, and so on for every number.

## Who uses NexShop

| Person | What they do |
| --- | --- |
| Visitor | Looks around, fills a basket and asks the AI chat, without an account |
| Customer | Orders, pays, follows the own orders and asks for help |
| Operations staff | Pack parcels, check requests and prepare refunds |
| Administrator | Everything that operations staff do. Also approves refunds and runs the store |
| Courier | Delivers the parcels of one shipper and collects returns |

## Shopping and the account

| Number | What the person does | What the store does | Screen | Rules and workflow |
| --- | --- | --- | --- | --- |
| INT-001 | Look at products | Shows the products with their price and stock. Holds nothing | SCR-005 | FR-CAT-001, [BW-004](../04-workflows/journeys/bw-004.md) |
| INT-002 | Search, filter and sort | Turns the words into filters and says why a product matches | SCR-005 | FR-SRC-002, [BW-004](../04-workflows/journeys/bw-004.md) |
| INT-003 | Choose an option | Shows its price, stock and details | SCR-006 | FR-CAT-002, [BW-004](../04-workflows/journeys/bw-004.md) |
| INT-004 | Change the basket | Keeps it in the browser. Never lowers a quantity by itself | SCR-007 | FR-INV-005, [BW-005](../04-workflows/journeys/bw-005.md) |
| INT-005 | Create an account | The outside sign-in service does it. NexShop makes the customer account | SCR-002 | FR-ACC-003, [BW-002](../04-workflows/journeys/bw-002.md) |
| INT-006 | Sign in | Checks the proof of the sign-in service and starts a session | SCR-001, SCR-056 | FR-ACC-014, FR-ACC-055, [BW-002](../04-workflows/journeys/bw-002.md) |
| INT-007 | Verify the email address | Without a verified address, no order | SCR-003 | FR-ACC-011, FR-ACC-023, [BW-002](../04-workflows/journeys/bw-002.md) |
| INT-008 | Get back into a lost account | The sign-in service sends a code | SCR-004 | FR-ACC-017, [BW-002](../04-workflows/journeys/bw-002.md) |
| INT-010 | Go on with the basket after signing in | The basket is still there and is checked at checkout | SCR-007 | FR-ACC-016, [BW-005](../04-workflows/journeys/bw-005.md) |
| INT-042 | Sign out (everybody) | Ends only this session | Every page | FR-ACC-050, [BW-002](../04-workflows/journeys/bw-002.md), [BW-003](../04-workflows/journeys/bw-003.md) |
| INT-043 | Change the password | Opens the window of the sign-in service | SCR-036 | FR-ACC-051, [BW-002](../04-workflows/journeys/bw-002.md) |
| INT-044 | Save addresses | Up to five, one of them the usual one | SCR-036 | FR-ACC-052, [BW-006](../04-workflows/journeys/bw-006.md) |
| INT-067 | Choose what happens if an item runs out | Follows the choice for paid orders | SCR-036 | BR-099, [BW-008](../04-workflows/journeys/bw-008.md) |
| INT-058 | Ask the AI chat | Answers about products, offers and delivery, and about own orders after signing in. Changes nothing | SCR-052 | FR-NTF-014, FR-NTF-015, [BW-013](../04-workflows/journeys/bw-013.md) |

## Orders and help after delivery

| Number | What the person does | What the store does | Screen | Rules and workflow |
| --- | --- | --- | --- | --- |
| INT-011 | Place an order | Checks price, stock, coupon and delivery together, holds the units and saves the order | SCR-008 | FR-CHK-002, FR-CHK-005, [BW-006](../04-workflows/journeys/bw-006.md) |
| INT-012 | Pay | Waits for the payment gateway. A declined payment closes the order | SCR-009 | FR-CHK-009, FR-CHK-013, [BW-006](../04-workflows/journeys/bw-006.md) |
| INT-014 | Follow an order | Shows each step when it is recorded | SCR-011 | FR-CHK-037, [BW-007](../04-workflows/journeys/bw-007.md), [BW-013](../04-workflows/journeys/bw-013.md) |
| INT-068 | Follow the parcel | Shows the steps that the shipper reports | SCR-054 | [BW-007](../04-workflows/journeys/bw-007.md) |
| INT-049 | Confirm that the order arrived | Adds the last step. Changes no deadline | SCR-011 | FR-CHK-038, [BW-007](../04-workflows/journeys/bw-007.md) |
| INT-015 | Cancel items | At once until packing starts. After that, staff decide | SCR-013 | FR-CAN-001, FR-CAN-002, [BW-008](../04-workflows/journeys/bw-008.md) |
| INT-016 | Ask for a return or report a fault | Checks the 30 days and opens a case | SCR-014 | FR-RET-001, FR-RET-013, [BW-009](../04-workflows/journeys/bw-009.md) |
| INT-017 | Exchange an item | Shows the price after the inspection and sends the new item when it is accepted and paid. After a declined payment, the customer can try again | SCR-015 | FR-SHP-007, FR-INV-013, [BW-010](../04-workflows/journeys/bw-010.md) |
| INT-018 | Report a delivery problem and choose the solution | Opens a case for staff. After a yes, sends the items again or prepares a refund | SCR-016 | FR-SHP-011, FR-SHP-014, [BW-011](../04-workflows/journeys/bw-011.md) |
| INT-019 | Switch the order emails on or off | For the whole account. Skipped emails are not sent later | SCR-017 | FR-NTF-008, FR-NTF-011, [BW-013](../04-workflows/journeys/bw-013.md) |
| INT-056 | Read the messages with other companies | A customer sees those of an own order, an administrator sees all | SCR-044, SCR-011 | FR-CHK-041, [BW-006](../04-workflows/journeys/bw-006.md), [BW-007](../04-workflows/journeys/bw-007.md) |
| INT-069 | Look behind an order | Shows the events that the services handled. Only on a developer computer | SCR-055 | [BW-001](../04-workflows/journeys/bw-001.md) |

## Work of staff

Operations staff and administrators can do all of this.

| Number | What the person does | What the store does | Screen | Rules and workflow |
| --- | --- | --- | --- | --- |
| INT-021 | Sign in as staff | Opens only the pages of the role | SCR-018 | FR-ACC-047, FR-ACC-056, [BW-003](../04-workflows/journeys/bw-003.md) |
| INT-047 | See the dashboard | Shows the numbers of a period | SCR-039 | FR-ACC-054, [BW-003](../04-workflows/journeys/bw-003.md) |
| INT-023 | Pack and hand over a parcel | Saves each step. Only the handover counts as sent | SCR-021 | FR-SHP-010, [BW-007](../04-workflows/journeys/bw-007.md) |
| INT-024 | Decide about a cancellation | Checks the parcel again at that moment | SCR-021 | FR-CAN-002, FR-CAN-004, [BW-008](../04-workflows/journeys/bw-008.md) |
| INT-046 | Find an order | By exact number or complete email address | SCR-038 | FR-CHK-036, [BW-003](../04-workflows/journeys/bw-003.md) |
| INT-057 | Look at customers | Shows totals, orders and requests. Only for reading | SCR-045 | FR-CHK-043, [BW-003](../04-workflows/journeys/bw-003.md) |
| INT-060 | Read the AI chats of customers | A courier sees only chats about parcels of the own shipper | SCR-051, SCR-041 | FR-NTF-018, [BW-013](../04-workflows/journeys/bw-013.md) |
| INT-027 | Check a delivery problem | Saves the evidence and the decision. Approves no refund | SCR-022 | FR-SHP-016, [BW-011](../04-workflows/journeys/bw-011.md) |
| INT-025 | Authorize and inspect a return | Saves the way back, the receipt and the result | SCR-023 | FR-RET-011, FR-RET-020, [BW-009](../04-workflows/journeys/bw-009.md), [BW-010](../04-workflows/journeys/bw-010.md) |
| INT-026 | Put a returned item back in stock | Adds it once. Never for a faulty item | SCR-024 | FR-INV-012, FR-INV-016, [BW-009](../04-workflows/journeys/bw-009.md) |
| INT-028 | Prepare a refund | Calculates the amount and waits for another person | SCR-025 | FR-RFD-001, [BW-012](../04-workflows/journeys/bw-012.md) |
| INT-059 | Ask the AI chat about open work | Answers with a link to the work. Saves nothing | SCR-053 | FR-NTF-019, [BW-013](../04-workflows/journeys/bw-013.md) |

## Work of administrators

| Number | What the person does | What the store does | Screen | Rules and workflow |
| --- | --- | --- | --- | --- |
| INT-029 | Approve or decline a refund | Refuses the person who prepared it. Then sends it to the payment gateway | SCR-026 | FR-ACC-012, FR-CHK-012, [BW-012](../04-workflows/journeys/bw-012.md) |
| INT-030 | Look at products and options | Only for reading | SCR-027 | FR-CAT-007, [BW-003](../04-workflows/journeys/bw-003.md) |
| INT-031 | Look at prices and stock of an option | Only for reading. Prices go down only through a sale | SCR-028 | FR-CAT-004, [BW-003](../04-workflows/journeys/bw-003.md) |
| INT-032 | Add a delivery or correct the stock | Needs a reason for a correction, and keeps every change | SCR-029 | FR-INV-015, FR-INV-018, [BW-003](../04-workflows/journeys/bw-003.md) |
| INT-033 | Make, change or end a coupon | For new orders only | SCR-030 | FR-CHK-022, FR-CHK-034, [BW-003](../04-workflows/journeys/bw-003.md) |
| INT-061 | Make or end a sale | The store shows the lower price by itself while the sale runs | SCR-046 | FR-CHK-044, FR-CHK-045, [BW-003](../04-workflows/journeys/bw-003.md) |
| INT-062 | Set or switch off free delivery | For standard delivery, from an amount, with dates if needed | SCR-030 | FR-CHK-047, [BW-003](../04-workflows/journeys/bw-003.md) |
| INT-063 | Watch and answer disputes | Sends the tracking number as proof, or gives the money back after a different administrator approved it | SCR-047 | [BW-012](../04-workflows/journeys/bw-012.md) |
| INT-064 | Read the money ledger | Shows every line and compares them with the records | SCR-048 | FR-CHK-050, [BW-003](../04-workflows/journeys/bw-003.md) |
| INT-055 | Choose the payment gateway | Needs a reason. For new payments only | SCR-043 | FR-CHK-040, [BW-003](../04-workflows/journeys/bw-003.md) |
| INT-065 | Choose the email or text service, and send a failed message again | Needs a reason. Waiting messages go through the new service | SCR-049 | FR-NTF-012, FR-NTF-013, [BW-013](../04-workflows/journeys/bw-013.md) |
| INT-066 | Choose the AI service | Needs a reason. The facts still come from the store | SCR-050 | FR-NTF-013, [BW-013](../04-workflows/journeys/bw-013.md) |
| INT-054 | Keep the warehouses for returns | One always stays. Older returns keep their address | SCR-042 | FR-RET-021, [BW-009](../04-workflows/journeys/bw-009.md) |
| INT-034 | See who has staff access | Only for reading | SCR-031 | FR-ACC-053, [BW-003](../04-workflows/journeys/bw-003.md) |
| INT-048 | Read the audit history | Decisions and stock changes. Only for reading | SCR-040 | FR-INV-018, [BW-003](../04-workflows/journeys/bw-003.md) |
| INT-040 | Put the sample data back | Changes the store for everybody. Asks first | SCR-034 | FR-ACC-025, [BW-001](../04-workflows/journeys/bw-001.md) |

## Work of couriers

| Number | What the person does | What the store does | Screen | Rules and workflow |
| --- | --- | --- | --- | --- |
| INT-050 | See the own parcels | Only those of the own shipper | SCR-041 | FR-SHP-020, [BW-007](../04-workflows/journeys/bw-007.md) |
| INT-051 | Accept a parcel and record how it goes | The customer sees each step | SCR-041 | FR-SHP-020, [BW-007](../04-workflows/journeys/bw-007.md) |
| INT-052 | Record the delivery | Only this makes the parcel delivered | SCR-041 | FR-SHP-020, [BW-007](../04-workflows/journeys/bw-007.md) |
| INT-053 | Collect a return | The customer sees that it is on its way | SCR-041 | FR-RET-020, [BW-009](../04-workflows/journeys/bw-009.md) |

## Trying the store

| Number | What the person does | What the store does | Screen | Rules and workflow |
| --- | --- | --- | --- | --- |
| INT-036 | Open the store | Shows the shop with sample data. No account is needed to look around | SCR-005 | FR-ACC-033, [BW-001](../04-workflows/journeys/bw-001.md) |
| INT-037 | Try a staff role | Lists the sample people and fills in the password | SCR-032 | FR-ACC-047, [BW-001](../04-workflows/journeys/bw-001.md) |
| INT-041 | Wait while the store wakes up | Says so and opens by itself | SCR-035 | FR-ACC-035, FR-ACC-036, [BW-001](../04-workflows/journeys/bw-001.md) |

## What each part of the product needs

The [capability map](../02-business/03-business-capability-map.md) describes the thirteen capabilities.

| Capability | Interactions |
| --- | --- |
| CAP-001 | INT-006, INT-036, INT-041 |
| CAP-002 | INT-005 to INT-008, INT-014, INT-021, INT-029, INT-034, INT-042, INT-043, INT-046, INT-048, INT-057 |
| CAP-003 | INT-001, INT-003, INT-004, INT-010, INT-030 to INT-032, INT-047, INT-067 |
| CAP-004 | INT-011, INT-012, INT-044, INT-055, INT-056, INT-063 |
| CAP-005 | INT-011, INT-014, INT-023, INT-049 to INT-052, INT-068 |
| CAP-006 | INT-015 to INT-018, INT-024 to INT-029, INT-053, INT-054 |
| CAP-007 | INT-002, INT-003 |
| CAP-008 | INT-019, INT-065 |
| CAP-009 | INT-036, INT-037, INT-040 |
| CAP-010 | INT-041 |
| CAP-011 | INT-033, INT-061, INT-062 |
| CAP-012 | INT-058 to INT-060, INT-066 |
| CAP-013 | INT-032, INT-048, INT-064, INT-069 |

## What nobody can do

These interactions are not in the store. Their numbers are not used again.

| Number | What it would be | Why it is not there |
| --- | --- | --- |
| INT-009 | Add guest orders to an account | There are no guest orders |
| INT-013 | Open a guest order with a code | There are no guest orders |
| INT-020 | Accept an invitation as staff | Staff are added in the settings of the server |
| INT-022 | Get back a lost second step of staff | The outside sign-in service does this |
| INT-035 | Get back in when no administrator is left | Whoever runs the server adds one in the settings |
| INT-038 | Follow a guided tour inside the store | There is no tour. The [demo script](guided-demo-script.md) is a page to read |
| INT-039 | Read sample messages in an inbox | There is no inbox inside the store |
| INT-045 | Open a separate receipt | The order page shows the same amounts |

## Limits of the screens

| Number | The limit | Where |
| --- | --- | --- |
| GAP-EXP-001 | Products and prices cannot be changed on a page | INT-030, INT-031 |
| GAP-EXP-002 | People cannot be invited, blocked or given another role on a page | INT-020, INT-034, INT-035 |
| GAP-EXP-003 | A parcel that arrives after it was confirmed as lost cannot be recorded | INT-027 |
| GAP-EXP-004 | The new item of an exchange is not held while the customer pays the difference | INT-017 |
| GAP-EXP-005 | The basket stays in one browser. Another device has its own | INT-010 |
| GAP-EXP-006 | The pages are in English only, and prices are in US dollars only | All pages |
| GAP-EXP-007 | All visitors share one store, so one visitor can change what another one sees | INT-036, INT-037 |
| GAP-EXP-008 | The tracking number is the only proof for a dispute that can be sent from the staff website | INT-063 |
| GAP-EXP-009 | Chats of staff and couriers are not kept, so they cannot be read later | INT-059 |

**Next page:** [demo script](guided-demo-script.md).
