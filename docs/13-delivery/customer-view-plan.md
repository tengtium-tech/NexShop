# Customer view plan

Version 0.1 | December 2026 | Status: Complete in the local application; not published. A row shows when something is decided or built.

This page tracks one addition: a customer view in the staff workspace. Staff could open one customer and see their orders and problems together. Update the status here whenever a step changes.

## Progress

| Step | What it adds | Status |
| --- | --- | --- |
| 1. Choose who may use it | The roles: operations staff and administrators | Done (DEC-235) |
| 1b. Choose how the email is shown | Whether administrators see the full email | Done (DEC-236) |
| 2. Write the rules | Requirement FR-CHK-043, permission PERM-057, screen SCR-045, two operations and TV-CHK-051 | Done |
| 3. Customer list | Name, email, paid orders, total spent, refunds and last order, with search and paging | Done, local only |
| 4. Customer page | One customer's totals, orders, cancellations, returns, exchanges, delivery cases and refunds | Done, local only |
| 4b. People without orders | Everyone who signed up is listed, also before a first order | Done, local only (DEC-237) |
| 5. Customer groups | First-time (one paid order), Repeat (two or more) and Inactive (no order for more than 90 days), with a filter on the list | Done, local only (DEC-238) |
| 6. Check and finish | Permission tests, phone and desktop checks, and the demo guide | Done, local only |

Status words: Waiting for the owner, Not started, In progress, Done, Dropped.

## Roles

The owner chose no new role (DEC-235). The customer section joins the existing staff workspace for operations staff and administrators. The owner also chose what each role sees of the email (DEC-236).

| Role | Access | Email |
| --- | --- | --- |
| Operations | Customer list and customer page | Masked, as in order lookup (PERM-046) |
| Administrator | Customer list and customer page | Full |
| Courier | None; a courier keeps only the assigned parcels | None |
| Customer | None; a customer keeps their own purchases page | Own email only |

Reasons:

- Operations staff already handle the orders, returns and delivery cases that the page would gather.
- A separate support role would need its own sign-in, permissions, screens and tests, and in this store it would do the same work as operations.
- A separate role becomes useful if support staff should answer customers without packing orders or preparing refunds.

## Questions for the owner

None are open.

## Later ideas, not part of this plan

| Idea | Why it waits |
| --- | --- |
| Promotion codes | Already specified (SCR-030) but not built; a separate piece of work |
| Customer questions outside an order case | Needs a new conversation workflow |
| Reminders about an unfinished cart | Carts would have to be kept by the store, and marketing messages are out of scope |
| Loyalty points and product suggestions | No business rules exist |

## Finished when

- Both permitted roles can find a customer and open their page, and every other role is refused.
- The totals agree with the store overview for the same orders.
- The pages work on a phone and on a desktop.
- The shared documents describe what was built.
