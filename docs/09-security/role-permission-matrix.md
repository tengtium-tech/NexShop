# Role-permission matrix

Version 1.0 | December 2026 | Status: first version.

This page says who may do what. Each line has the same number as in the [list of interactions](../05-experience/role-and-interaction-coverage.md): PERM-001 belongs to INT-001. That page has the screen and the workflow.

## How to read it

| Word | Meaning |
| --- | --- |
| **Yes** | May do it |
| **Own** | Only for the own account, orders and requests |
| **See** | May look, but not change |
| – | May not do it. The service refuses a request that is made by hand too. For PERM-030, PERM-031 and PERM-048, only the page is missing (see below) |

A **visitor** is not signed in. A **customer** and a **staff member** sign in on different websites, and one sign-in gives nothing on the other. So a staff member who wants to buy something needs a customer account.

Every person has exactly one role. An administrator may do everything that operations staff may do, and more.

## Shopping and the account

These belong to the customer website. Staff and couriers have no special rights there.

| Number | Action | Visitor | Customer | Limit |
| --- | --- | --- | --- | --- |
| PERM-001 | Look at products | Yes | Yes | |
| PERM-002 | Search, filter and sort | Yes | Yes | |
| PERM-003 | Choose an option | Yes | Yes | Holds no stock |
| PERM-004 | Change the basket | Yes | Yes | The basket is only in this browser |
| PERM-005 | Create an account | Yes | – | Gives a customer account, never a staff role |
| PERM-006 | Sign in | Yes | – | With the outside sign-in service |
| PERM-007 | Verify the email address | – | Own | Needed before the first order |
| PERM-008 | Get back into a lost account | Own | Own | With a code from the sign-in service |
| PERM-010 | Go on with the basket after signing in | – | Yes | |
| PERM-042 | Sign out | – | Own | Ends this session only. Staff and couriers can do it too |
| PERM-043 | Change the password | – | Own | At the sign-in service |
| PERM-044 | Save addresses | – | Own | Five at most |
| PERM-067 | Choose what happens if an item runs out | – | Own | |
| PERM-058 | Ask the AI chat | Yes | Yes | It answers about orders only for the customer who owns them. 30 questions a day |

## Orders and help after delivery

A customer does this for the own orders only. Staff cannot do it in the name of a customer.

| Number | Action | Visitor | Customer | Limit |
| --- | --- | --- | --- | --- |
| PERM-011 | Place an order | – | Yes | Needs a verified email address |
| PERM-012 | Pay | – | Own | Nobody can mark a payment as paid. Only the payment gateway confirms it |
| PERM-014 | Follow an order | – | Own | |
| PERM-068 | Follow the parcel | – | Own | |
| PERM-049 | Confirm that the order arrived | – | Own | Only after the delivery is recorded |
| PERM-015 | Cancel items | – | Own | At once before packing. During packing, staff decide |
| PERM-016 | Ask for a return or report a fault | – | Own | Until 30 days after the delivery |
| PERM-017 | Exchange an item | – | Own | For another option of the same product |
| PERM-018 | Report a delivery problem and choose the solution | – | Own | The choice comes after staff confirm the problem |
| PERM-019 | Switch the order emails on or off | – | Own | Staff cannot change it |
| PERM-069 | Look behind an order | – | Own | Only on a developer's computer |

## Work of staff

| Number | Action | Operations | Administrator | Courier | Limit |
| --- | --- | --- | --- | --- | --- |
| PERM-021 | Sign in as staff | Yes | Yes | Yes | The role comes from the list of NexShop, never from the person |
| PERM-047 | See the dashboard | Yes | Yes | – | |
| PERM-023 | Pack and hand over a parcel | Yes | Yes | – | |
| PERM-024 | Decide about a cancellation | Yes | Yes | – | Not after the handover |
| PERM-046 | Find an order | Yes | Yes | – | Needs the whole order number or email address. The email is partly hidden in the result |
| PERM-057 | Look at customers | See | See | – | Operations staff see the email partly hidden |
| PERM-060 | Read the AI chats of customers | See | See | See | A courier sees only questions about parcels of the own shipper |
| PERM-027 | Check a delivery problem | Yes | Yes | – | A confirmed problem sends no money |
| PERM-025 | Authorize and inspect a return | Yes | Yes | – | Nobody can go past a deadline |
| PERM-026 | Put a returned item back in stock | Yes | Yes | – | Only at the inspection, once, and never for a faulty item |
| PERM-028 | Prepare a refund | Yes | Yes | – | The store calculates the amount. Nobody can type one |
| PERM-059 | Ask the AI chat about open work | Yes | Yes | Yes | About the own work. It only answers |

## Work of administrators

| Number | Action | Operations | Administrator | Limit |
| --- | --- | --- | --- | --- |
| PERM-029 | Approve or decline a refund | – | Yes | Never a refund that this administrator prepared |
| PERM-030 | Look at products and options | – | See | There is no page to change them |
| PERM-031 | Look at prices and stock of an option | – | See | |
| PERM-032 | Add a delivery or correct the stock | – | Yes | A correction needs a reason. Every change is kept |
| PERM-033 | Make, change or end a coupon | See | Yes | The code and the discount cannot be changed |
| PERM-061 | Make or end a sale | See | Yes | A sale cannot be changed, only ended |
| PERM-062 | Set or switch off free delivery | See | Yes | Standard delivery only |
| PERM-063 | See and answer disputes | – | Yes | A refund needs the approval of a different administrator |
| PERM-064 | Read the money ledger | – | See | Nobody can change or delete a line |
| PERM-055 | Choose the payment gateway | – | Yes | Needs a reason. For new payments only |
| PERM-065 | Choose the email or text service, and send a failed message again | – | Yes | A change needs a reason |
| PERM-066 | Choose the AI service | – | Yes | Needs a reason |
| PERM-054 | Keep the warehouses for returns | See | Yes | One always stays |
| PERM-034 | See who has staff access | – | See | |
| PERM-048 | Read the audit history | – | See | |
| PERM-040 | Put the sample data back | – | Yes | Changes the store for everybody |

Three pages of the administrator only collect facts, so the staff site does not show them to operations staff: products (PERM-030), prices (PERM-031) and the audit history (PERM-048). Products and prices are public in the store. Operations staff see the decisions about their requests and refunds in their own work, but never the stock history.

An administrator also chooses the usual shipper. Operations staff see this choice, and can pick another shipper for one parcel.

| Number | Action | Customer | Operations | Administrator | Limit |
| --- | --- | --- | --- | --- | --- |
| PERM-056 | Read the messages with other companies | Own | – | See | Only harmless fields are kept. A customer sees fewer of them |

## Work of couriers

A courier works for one shipper. A parcel of another shipper is "not found". No other role has these rights.

| Number | Action | Courier | Limit |
| --- | --- | --- | --- |
| PERM-050 | See the own parcels | Yes | Only parcels that were handed over to this shipper |
| PERM-051 | Accept a parcel and record how it goes | Yes | Accepting comes first |
| PERM-052 | Record the delivery | Yes | Only for an accepted parcel |
| PERM-053 | Collect a return | Yes | Only from orders that this shipper delivered |

## Trying the store

| Number | Action | Who | Limit |
| --- | --- | --- | --- |
| PERM-036 | Open the store | Everybody | |
| PERM-037 | Try a staff role | Everybody | With a sample account. It has the rights of its role, and email addresses of customers stay partly hidden |
| PERM-041 | Wait while the store wakes up | Everybody | Trying again changes nothing |

## What nobody can do

These numbers belong to actions that are not in the store.

| Number | Action | Instead |
| --- | --- | --- |
| PERM-009 | Add guest orders to an account | There are no guest orders |
| PERM-013 | Open a guest order with a code | There are no guest orders |
| PERM-020 | Accept an invitation as staff | The list of staff is a setting of the store |
| PERM-022 | Get back a lost second step of staff | The outside sign-in service does this |
| PERM-035 | Get back in when no administrator is left | Whoever runs the server changes the list of staff |
| PERM-038 | Follow a tour inside the store | There is no tour |
| PERM-039 | Read sample messages in an inbox | There is no inbox |
| PERM-045 | Open a separate receipt | The order page shows the same amounts |

**Next page:** [Threat model](threat-model.md).
