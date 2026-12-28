# Business requirements

Version 1.0 | December 2026 | Status: first version, as built.

This page lists what the business asked for before NexShop was built, and what became of each request. It shows how the shop was thought through: who it serves, how money and parcels move, and what happens when something goes wrong.

The [business rules](../business/business-rules.md) say how the shop works today. When the last column shows a rule number such as BR-018, that rule also says whether it was built. Other results are:

| Result | Meaning |
| --- | --- |
| **Met** | The project works this way |
| **Changed** | The first version does it in another way |
| **Not included** | Part of the business idea, but not in the first version |

The numbers are fixed, because other pages point to them.

## Purpose and scope

| ID | Business requirement | Result |
| --- | --- | --- |
| DEC-001 | Running the shop must cost nothing. | BR-001 |
| DEC-002 | Recruiters must be able to open a complete working shop from a link in a resume. | Met |
| DEC-004 | The project must show skill in websites, back-end services and search. | Met |
| DEC-005 | One shop sells its own physical products: computer accessories. | BR-002 |
| DEC-006 | Visitors use sample accounts, and each visitor has separate data. | Changed. Visitors share one store, BR-011 |
| DEC-008 | There is a store for customers and a workspace for staff. | Met |
| DEC-009 | The shop serves the United States in US dollars, with made-up addresses. | BR-002 |
| DEC-011 | All payments are tests. | BR-002 |
| DEC-012 | Parcels use the test systems of delivery companies. | BR-002 |
| DEC-013 | Tracking, cancellation, refunds, returns and exchanges are all part of the shop. | Met |
| DEC-098 | Brands and products are made up, with matching details, prices and pictures. | BR-002 |
| DEC-099 | The shop sells keyboards, mice, headsets, webcams, USB hubs and chargers. | BR-003 |
| DEC-100 | The shop opens with 24 products. | BR-003 |

## Accounts and staff

| ID | Business requirement | Result |
| --- | --- | --- |
| DEC-020 | Anyone can browse. Customers can order as a guest or with an account. | BR-005 |
| DEC-021 | Customers can sign up, sign in and recover their account. | BR-007 |
| DEC-022 | Operations staff and administrators have different duties. | BR-008 |
| DEC-023 | A guest needs a short code from their email to open an order. | BR-006 |
| DEC-024 | A guest can add earlier orders to a new account, but only by choice. | BR-006 |
| DEC-026 | A customer must verify their email before ordering with an account. | BR-005 |
| DEC-029 | Customers sign in with email and password. | BR-007 |
| DEC-032 | A forgotten password is replaced with the help of a short code by email. | BR-007 |
| DEC-033 | Staff prove who they are in two ways. | BR-007 |
| DEC-035 | New staff are invited by an administrator. | BR-049 |
| DEC-036 | When a guest order joins an account, only that account can open it. | BR-006 |
| DEC-037 | Staff receive backup codes for a lost phone. | BR-080 |
| DEC-038 | A new customer verifies their email with a short code. | BR-005 |
| DEC-039 | Staff who lose every sign-in method are helped by a different administrator. | Not included |
| DEC-148 | Operations and administrators share one staff workspace and see the parts for their role. | Met |
| DEC-149 | Staff have their own sign-in page. | Met |
| DEC-158 | Administrators manage other staff, but not themselves, and never remove the last administrator. | BR-049 |
| DEC-172 | Codes, sessions and failed sign-ins have limits. | BR-063 |
| DEC-182 | A customer account is closed only after a careful request. | Not included |
| DEC-189 | Repeating a sign-in step never gives access twice. | BR-074 |
| DEC-190 | The time limit for staff codes follows the technology in use. | Met. The outside sign-in service sets it |
| DEC-196 | The shop needs sign-out, password change, saved addresses, receipts, order lookup, a dashboard and a history of staff actions. | Met, except receipts (BR-084). The sign-in service handles passwords |
| DEC-198 | Backup codes are never shown twice. | BR-080 |
| DEC-206 | Signing out a second time does no harm. | Met |
| DEC-208 | Only the owner can change a saved address. | BR-097 |
| DEC-212 | The usual address changes only when the customer chooses it. | BR-097 |
| DEC-224 | Customers and staff can sign in with an account they already have. It never makes a customer a staff member. | Met. Staff sign-in this way is built but switched off |

## Trying the shop

| ID | Business requirement | Result |
| --- | --- | --- |
| DEC-028 | A visitor can try the customer, operations and administrator roles safely. | Changed. Customers use their own sign-in. Staff and courier roles have sample accounts |
| DEC-030 | A visit ends after two hours without activity, or after one day. | Changed. There are no separate visits, only normal sessions, BR-063 |
| DEC-034 | Sample customers read their messages in a private inbox in the shop. | Changed. Emails to sample addresses never leave the store |
| DEC-040 | A visitor can start again with fresh data. | BR-011 |
| DEC-114 | Two sample administrators let a visitor see that nobody approves their own refund. | BR-010 |
| DEC-115 | A guide helps visitors, and they can also explore alone. | Changed. The staff sign-in page explains the roles. There is no step-by-step guide in the store |
| DEC-116 | The shop opens with sample orders, returns and refunds. | BR-065 |
| DEC-117 | There are two sample customers. | Changed. Customers use real sign-in |
| DEC-118 | A visitor can start within 60 seconds. | BR-044 |
| DEC-123 | Three visitors can use the shop at the same time. | A goal. It has not been measured |
| DEC-124 | When the shop is too busy, the page says so. | BR-044 |
| DEC-139 | The demo opens on a sign-in page with sample accounts. | Changed. The store opens on the products. The staff site opens on the sign-in page |
| DEC-174 | Every visitor sees the same sample story, with four products in each group. | BR-065 |
| DEC-191 | Products can be seen before a visit starts. | BR-075 |
| DEC-207 | Changing roles does not end the visit. | Changed. A visitor signs out and signs in as another person |

## Products and search

| ID | Business requirement | Result |
| --- | --- | --- |
| DEC-007 | Customers can search in plain words. | BR-012 |
| DEC-014 | Search must not need a paid service. | Met. Search runs in the browser |
| DEC-041 | All options of a product share one page. Each option has its own code, price and stock. | BR-003 |
| DEC-043 | Items out of stock stay visible but cannot be ordered. | BR-003 |
| DEC-089 | The store shows the filters it understood, and the customer can change them. | BR-012 |
| DEC-090 | If smart search is not available, simple word search still works. | Met. Word search is the only kind |
| DEC-091 | When nothing matches, the store says so and does not loosen the filters. | BR-012 |
| DEC-092 | A price limit in a search is compared with the price before tax and delivery. | BR-013 |
| DEC-093 | A product appears once, and opens on the option that matches. | BR-013 |
| DEC-094 | A filter the customer chose is stronger than one the store guessed. | BR-012 |
| DEC-095 | When a search is not clear, the store asks instead of guessing. | Not included |
| DEC-096 | The store explains a match with real product details only. | BR-013 |
| DEC-097 | Customers can sort by best match or by price. | BR-013 |
| DEC-156 | Products are prepared, sold and retired, but never deleted. | BR-047 |
| DEC-178 | Search has clear rules for features, order and page size. | BR-068 |
| DEC-214 | Administrators see every product, also those not on sale. | BR-047 |

## Stock

| ID | Business requirement | Result |
| --- | --- | --- |
| DEC-010 | Stock is limited, and two customers cannot buy the same last item. | BR-017 |
| DEC-042 | The shop has one stock. | BR-003 |
| DEC-044 | Stock is held when the customer places the order, not earlier. | BR-014 |
| DEC-045 | If one item is out of stock, the whole order is refused and nothing is charged. | BR-017 |
| DEC-067 | Returned goods are checked before they are sold again. | BR-035 |
| DEC-157 | Only administrators change the stock, with a reason. | BR-048 |
| DEC-169 | Goods that cannot be sold again are kept apart. | BR-060 |
| DEC-194 | Items leave the stock when the parcel is handed over. | BR-078 |
| DEC-199 | Sent items are never counted as free stock. | BR-078 |
| DEC-202 | Returned goods that cannot be sold are written down separately. | BR-081 |

## Basket and checkout

| ID | Business requirement | Result |
| --- | --- | --- |
| DEC-031 | The basket from before sign-in is joined with the saved one. | BR-014 |
| DEC-046 | A customer never pays a changed price without seeing it. | BR-016 |
| DEC-133 | When two baskets are joined, the numbers are added. | BR-014 |
| DEC-134 | If the basket asks for more than the stock, the customer decides what to change. | BR-015 |
| DEC-135 | A product that is no longer sold is never swapped for another. | BR-015 |
| DEC-136 | A joined basket is saved once. | BR-014 |
| DEC-137 | Newer changes to a basket are kept. | BR-014 |
| DEC-138 | If baskets cannot be joined, the customer can still browse. | BR-014 |
| DEC-184 | A delivery price is valid for a short time. | BR-071 |
| DEC-185 | The basket is emptied only after the purchase. | BR-072 |
| DEC-192 | Changing the number in the basket sets the total. | BR-076 |
| DEC-200 | Adding a product keeps the newest basket. | BR-076 |

## Payment, tax and discounts

| ID | Business requirement | Result |
| --- | --- | --- |
| DEC-047 | An unpaid order holds stock for 15 minutes. | BR-018 |
| DEC-048 | If a payment arrives late, the customer gets the items or the money back. | BR-020 |
| DEC-049 | The shop returns money by itself only when its own systems caused the problem. | Not included. A person checks these cases, BR-020 |
| DEC-050 | After a declined payment, the customer starts a new order. | BR-019 |
| DEC-077 | Tax is a flat 8%, shown as an example. | BR-022 |
| DEC-078 | One discount code can be used for each order. | BR-023 |
| DEC-080 | A discount is never more than the price of the items. | BR-023 |
| DEC-081 | A discount code can have dates, a minimum, chosen products and a limit. | BR-023 |
| DEC-082 | Only administrators manage discount codes. | BR-024 |
| DEC-083 | A limited code is held while the customer pays. | BR-024 |
| DEC-084 | A used code stays used after a refund. | BR-024 |
| DEC-085 | The minimum for a code is counted before the discount, tax and delivery. | BR-023 |
| DEC-086 | A held code ends together with the held stock. | BR-018 |
| DEC-087 | A late payment never goes past the limit of a code. | BR-020 |
| DEC-088 | An order that costs nothing needs no payment. | BR-021 |
| DEC-159 | A discount is divided fairly over the items. | BR-050 |
| DEC-160 | Tax is rounded for each item line and for delivery. | BR-051 |
| DEC-162 | A percentage discount is rounded to the nearest cent. | BR-053 |
| DEC-164 | A change to a code affects new orders only. | BR-055 |
| DEC-187 | The shop trusts a message from another company only after checking who sent it. | BR-073 |
| DEC-188 | Refused messages from other companies are clearly reported. | BR-073 |
| DEC-197 | Customers do not see internal payment details. | BR-079 |
| DEC-223 | After a code is made, only its dates, minimum and limit can change. | BR-024 |
| DEC-232 | An administrator chooses the payment company for new orders. | BR-091 |

## Packing, delivery and tracking

| ID | Business requirement | Result |
| --- | --- | --- |
| DEC-051 | The customer sees delivery prices before paying. | BR-016 |
| DEC-079 | The shop delivers in the 48 connected states and Washington, DC. | BR-025 |
| DEC-101 | An order travels in one parcel. | BR-026 |
| DEC-102 | A parcel counts as sent when the delivery company takes it. | BR-026 |
| DEC-110 | The address of an order cannot be changed. | BR-025 |
| DEC-195 | The checkout can ask for delivery prices for the customer. | Met |
| DEC-201 | Every parcel has its own reference. | BR-082 |
| DEC-203 | The customer can follow the order step by step. | BR-086 |
| DEC-204 | The customer can confirm that the order arrived. | BR-083 |
| DEC-205 | This is possible only after the delivery is recorded. | BR-083 |
| DEC-217 | The steps also show when an order was closed or is waiting. | Met. The order page shows a closed order and a waiting cancellation |
| DEC-218 | Sample parcels move forward by themselves. | Changed by DEC-227 |
| DEC-227 | Each delivery company has a courier who records the delivery. | BR-088 |
| DEC-228 | The customer sees an estimated delivery. | BR-087 |

## Cancellation and refunds

| ID | Business requirement | Result |
| --- | --- | --- |
| DEC-025 | Staff prepare a refund, and an administrator approves it. | BR-040 |
| DEC-027 | Nobody approves a refund that they prepared. | BR-040 |
| DEC-052 | Customers cancel by themselves until packing starts. After that, staff decide. | BR-027 |
| DEC-053 | A customer can cancel everything, one item or some units. | BR-028 |
| DEC-056 | Money goes back the way it was paid. There is no store credit. | BR-040 |
| DEC-057 | Cancelling the whole order refunds everything. | BR-029 |
| DEC-059 | Cancelling a part refunds that part. | BR-029 |
| DEC-161 | A customer can ask to cancel while the payment is still unclear. | BR-052 |
| DEC-175 | Staff can cancel items that the shop cannot send. | BR-066 |
| DEC-177 | A refund goes back to the payment it came from. | BR-067 |
| DEC-193 | A customer sees the state and amount of a refund. | BR-077 |

## Returns, exchanges and faults

| ID | Business requirement | Result |
| --- | --- | --- |
| DEC-054 | Customers have 30 days after delivery to ask for a return. | BR-030 |
| DEC-055 | A customer may open and try an item before returning it. | BR-031 |
| DEC-058 | The customer pays to send an item back, unless the shop is at fault. | BR-034 |
| DEC-060 | A return refunds the items and their tax, not the first delivery. | BR-034 |
| DEC-061 | An exchange stays within the same product. | BR-036 |
| DEC-062 | Stock for an exchange is held after the inspection and the customer's yes. | BR-037 |
| DEC-063 | The customer pays or gets back the price difference. | BR-036 |
| DEC-064 | The new item is sent after the inspection and any extra payment. | BR-038 |
| DEC-065 | The new item is held for 15 minutes while the customer pays. | BR-037 |
| DEC-066 | If the new item is out of stock, the customer chooses another option or a refund. | BR-038 |
| DEC-068 | If the extra payment is late, the customer still gets the item or the money. | BR-039 |
| DEC-069 | The new item is held for a day while a refund waits for approval. | BR-037 |
| DEC-070 | Operations and administrators approve returns and record inspections. | BR-033 |
| DEC-071 | A customer can return everything, one item or some units. | BR-032 |
| DEC-072 | The customer pays the delivery of an exchange, unless the shop is at fault. | BR-036 |
| DEC-073 | Customers have 30 days after delivery to report a fault. | BR-030 |
| DEC-074 | For a fault, delivery is refunded only when every item was faulty. | BR-034 |
| DEC-075 | The customer has 14 days to send the item. | BR-033 |
| DEC-076 | The 30 days are counted to the exact hour, wherever the customer lives. | BR-030 |
| DEC-163 | In an exchange, the old item counts for what was paid. | BR-054 |
| DEC-165 | The customer describes the problem. Photos are not needed. | BR-056 |
| DEC-166 | Staff cannot make exceptions to deadlines. | BR-057 |
| DEC-171 | A wrong record is corrected by a second person. | BR-062 |
| DEC-183 | The price of an exchange is valid for 15 minutes. | BR-070 |
| DEC-215 | The customer can follow a return step by step. | Met |
| DEC-222 | A customer can return several products at once. | Changed. One return can hold several items. An exchange holds one item |
| DEC-229 | Staff choose between a drop-off and a pickup. | BR-089 |
| DEC-230 | Administrators keep a list of warehouse addresses for returns. | BR-089 |
| DEC-231 | A faulty item is replaced while it is in stock, and refunded only when it is not. | BR-090 |

## Delivery problems

| ID | Business requirement | Result |
| --- | --- | --- |
| DEC-103 | For a lost parcel, the customer gets a replacement or a refund. | BR-042 |
| DEC-104 | The refund for a lost parcel includes the delivery price. | BR-042 |
| DEC-105 | A replacement for a lost parcel is free. | BR-042 |
| DEC-106 | Customers have 30 days to report a delivered parcel that they did not get. | BR-041 |
| DEC-107 | Customers have 60 days after handover when no delivery is recorded. | BR-041 |
| DEC-108 | Staff check the report before anything is sent or refunded. | BR-041 |
| DEC-109 | If the lost parcel arrives after all, staff look at it. The customer is not charged. | Changed. The store never charges the customer, but it has no page for this case |
| DEC-170 | If only some units are missing, those units are replaced or refunded. | BR-061 |

## Messages to customers

| ID | Business requirement | Result |
| --- | --- | --- |
| DEC-111 | The order page always shows the true state, and emails tell the news. | BR-043 |
| DEC-112 | Customers get an email for each important step. | BR-043 |
| DEC-113 | Customers can switch order emails off. | BR-058 |
| DEC-126 | Emails must work without buying a web address. | Met |
| DEC-127 | The email service is tested before it is used. | Met |
| DEC-167 | The email setting belongs to the customer. | BR-058 |
| DEC-168 | Skipped emails are not sent later. | BR-059 |
| DEC-173 | Order emails go to the address of the order, and texts are not kept long. | BR-064 |
| DEC-181 | Records about money are kept longer than messages. | BR-069 |

## Staff tools and evidence

| ID | Business requirement | Result |
| --- | --- | --- |
| DEC-209 | A receipt is ready once the order is paid. | BR-084 |
| DEC-210 | Staff find an order by its number or the customer's full email. | BR-085 |
| DEC-211 | The dashboard counts orders and sales for a period. | BR-096 |
| DEC-213 | The dashboard warns when five units or fewer are left. | BR-096 |
| DEC-216 | "Receipt" means proof of purchase. "Confirm receipt" means the parcel arrived. | Met |
| DEC-226 | Operations and administrators see the same dashboard and choose the period. | BR-096 |
| DEC-233 | The shop keeps the messages with other companies as evidence. | BR-092 |
| DEC-234 | Staff see which payment company a parcel was paid with. | BR-093 |
| DEC-235 | Staff have a page about customers. | BR-094 |
| DEC-236 | Only administrators see a full email address. | BR-095 |
| DEC-237 | The customer page also lists people who have not ordered yet. | BR-094 |
| DEC-238 | Customers are grouped as first-time, repeat or inactive. | BR-094 |
| DEC-239 | The dashboard shows parcels for each delivery company. | BR-096 |

## Hosting and releases

| ID | Business requirement | Result |
| --- | --- | --- |
| DEC-119 | Hosting must not need a payment card. | Changed by DEC-225 |
| DEC-120 | Services may sleep when nobody uses the shop. | Met |
| DEC-121 | The shop may use several hosting companies. | Met |
| DEC-122 | The shop uses a free web address. | Met |
| DEC-125 | Services may share a database server, but each has its own database. | Met |
| DEC-128 | The website still opens when the services are not ready. | BR-044 |
| DEC-129 | A new version goes online only when a person starts it. | Met |
| DEC-130 | One online copy of the shop is enough. | Met |
| DEC-131 | The documentation becomes public together with the working shop. | Met |
| DEC-132 | Hosting is tested after the documents are ready. | Met |
| DEC-225 | Hosting may need a payment card when the expected cost stays zero. | BR-001 |

## How the project works

These requirements are about the work itself, not about the shop.

| ID | Business requirement | Result |
| --- | --- | --- |
| DEC-003 | The shop is made of small services, and the business does not depend on one technology. | Met |
| DEC-015 | Questions, workflows and requirements are written down. | Met |
| DEC-016 | Documents and code are kept together. | Changed. They have separate repositories |
| DEC-017 | Shared documents stay free of product names. | Met, except the page about cloud options |
| DEC-018 | Technology choices are described with the code. | Met |
| DEC-019 | The shop as a whole and each build have their own task board. | Met |
| DEC-140 | Business data follows a known trade standard. | BR-046 |
| DEC-141 | The trade standard must be free to use. | BR-046 |
| DEC-142 | Business rules are finished before technical design. | BR-045 |
| DEC-143 | Services exchange data in a simple, common format. | Met |
| DEC-144 | The trade vocabulary is UBL 2.4. | BR-046 |
| DEC-145 | Every customer journey is described before it is designed. | BR-045 |
| DEC-146 | The documents follow one clear structure. | Met |
| DEC-147 | Every subject has one home in the documents. | Met |
| DEC-150 | Screens and rules are described before coding. | Met |
| DEC-151 | The code follows the words and limits of the business. | Met |
| DEC-152 | Each service may be organized in its own way. | Met |
| DEC-153 | Products and search belong together. | Changed. Ordering owns the products, and search runs in the browser |
| DEC-154 | Orders and discounts belong together, and stock is separate. | Changed. Ordering also owns the stock |
| DEC-155 | The business has ten areas, each with a clear owner. | Changed. Five services cover them |
| DEC-176 | The shop is built in steps, and the last step is the complete shop. | Changed. The first version leaves out some parts, such as guest checkout and discount codes |
| DEC-179 | Speed and quality goals wait for the online shop. | Met |
| DEC-180 | Limits on the number of requests wait for measurements. | Met |
| DEC-186 | The trade vocabulary is a guide, not a promise. | BR-046 |
| DEC-219 | The shop does not claim to follow the full trade standard. | BR-046 |
| DEC-220 | A few quality choices may wait until the shop is online. | Met |
| DEC-221 | Building starts when the owner accepts the plans. There was no outside review. | Met |

## Hosting and external-provider verification

Before the shop used an outside service, the business wanted to know that it was free and that it worked.

| ID | What had to be checked | Result |
| --- | --- | --- |
| VERIFY-001 | A place for the websites | Works online |
| VERIFY-002 | A place for the services | Works online |
| VERIFY-003 | Databases that keep each service's data apart | Works online |
| VERIFY-004 | Storage for baskets | Not needed. The basket stays in the browser |
| VERIFY-005 | Safe delivery of messages between services | Works online |
| VERIFY-006 | Test parcels and tracking | Works |
| VERIFY-007 | Smart search | Not needed. Word search is used |
| VERIFY-008 | A free AI service for search | Not needed |
| VERIFY-009 | Test payments and refunds | Works |
| VERIFY-010 | Emails to customers | Works |

## Questions the business had to answer

These were the big questions at the start, and where the answers are now.

| ID | Question | Answer |
| --- | --- | --- |
| OPEN-001 | Who may do what? | BR-008, BR-010 |
| OPEN-002 | How does a visitor get a clean shop? | BR-011 |
| OPEN-003 | What does the shop sell? | BR-003 |
| OPEN-004 | What if a payment is late or unclear? | BR-019, BR-020 |
| OPEN-005 | What happens when a customer cancels? | BR-027 to BR-029 |
| OPEN-006 | How do returns and exchanges work? | BR-030 to BR-039 |
| OPEN-007 | How are parcels sent, and what if one is lost? | BR-025, BR-026, BR-041, BR-042 |
| OPEN-008 | How does search understand a customer? | BR-012, BR-013, BR-068 |
| OPEN-009 | How fast must the shop open? | BR-044 |
| OPEN-010 | What must the first version contain? | The rules marked **Built** |
| OPEN-011 | How do guests open their orders? | BR-006 |
| OPEN-012 | How long does a sign-in last? | BR-063 |
| OPEN-013 | What happens to the basket at sign-in? | BR-014 |
| OPEN-014 | How do discounts work? | BR-023, BR-024 |
| OPEN-015 | Which messages does a customer get? | BR-043, BR-058, BR-059 |
| OPEN-016 | How closely does the shop follow the trade standard? | BR-046 |
