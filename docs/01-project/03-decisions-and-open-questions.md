# Business requirements

Version 1.0 | December 2026 | Status: first version.

This page lists what the business needs from the shop. Every requirement is one sentence that a person without technical knowledge can check. The [business rules](../02-business/04-business-rules.md) explain how the shop works in detail.

The requirements are grouped by subject. Their numbers are fixed, because other pages point to them, so they do not run in order.

## Purpose and scope

| ID | Business requirement |
| --- | --- |
| DEC-001 | Running the shop must cost nothing. |
| DEC-002 | Recruiters must be able to open a complete working shop from a link in a resume. |
| DEC-004 | The project must show skill in websites, back-end services and search. |
| DEC-005 | One shop sells its own physical products: computer accessories. |
| DEC-006 | Visitors share one store. The staff roles have sample accounts. |
| DEC-008 | There is a store for customers and a workspace for staff. |
| DEC-009 | The shop serves the United States in US dollars, with made-up addresses. |
| DEC-011 | All payments are tests. |
| DEC-012 | Parcels use the test systems of shippers. |
| DEC-013 | Tracking, cancellation, refunds, returns and exchanges are all part of the shop. |
| DEC-098 | Brands and products are made up, with matching details, prices and pictures. |
| DEC-099 | The shop sells keyboards, mice, headsets, webcams, USB hubs and chargers. |
| DEC-100 | The shop opens with 24 products. |

## Accounts and staff

| ID | Business requirement |
| --- | --- |
| DEC-020 | Anyone can browse. Customers sign in before they order. |
| DEC-021 | Customers can sign up, sign in and recover their account. |
| DEC-022 | Operations staff and administrators have different duties. |
| DEC-023 | A customer signs in to open an order. |
| DEC-024 | Every order belongs to an account from the start. |
| DEC-026 | A customer must verify their email before ordering with an account. |
| DEC-029 | Customers sign in with email and password, or with an account they already have. |
| DEC-032 | The sign-in service helps a customer who forgot the password. |
| DEC-033 | Work accounts for staff need two proofs. Sample accounts need only a password. |
| DEC-035 | The staff list is a setting of the store. |
| DEC-036 | Only the account that placed an order can open it. |
| DEC-037 | The sign-in service looks after backup codes. The store keeps none. |
| DEC-038 | A new customer verifies their email with a short code. |
| DEC-039 | Staff who can no longer sign in are helped outside the store. |
| DEC-148 | Operations and administrators share one staff workspace and see the parts for their role. |
| DEC-149 | Staff have their own sign-in page. |
| DEC-158 | Administrators see who has staff access. Changes are made in the settings of the store. |
| DEC-172 | Codes, sessions and failed sign-ins have limits. |
| DEC-182 | The first version has no page to close a customer account. |
| DEC-189 | Repeating a sign-in step never gives access twice. |
| DEC-190 | The sign-in service sets the time limit for staff codes. |
| DEC-196 | The shop needs sign-out, password change, saved addresses, order lookup, a dashboard and a history of staff actions. |
| DEC-198 | Backup codes are never shown in the store. |
| DEC-206 | Signing out a second time does no harm. |
| DEC-208 | Only the owner can change a saved address. |
| DEC-212 | The usual address changes only when the customer chooses it. |
| DEC-224 | Customers can sign in with an account they already have. It never makes a customer a staff member. For staff this way of signing in can be switched on. |

## Trying the shop

| ID | Business requirement |
| --- | --- |
| DEC-028 | A visitor can try the operations, administrator and courier roles safely with sample accounts. Customers use their own sign-in. |
| DEC-030 | A sign-in ends by itself after a quiet time. There are no separate visits. |
| DEC-034 | Emails to sample addresses never leave the store. |
| DEC-040 | An administrator can put the sample data back to its starting point. |
| DEC-114 | Two sample administrators let a visitor see that nobody approves their own refund. |
| DEC-115 | The staff sign-in page explains each role. |
| DEC-116 | The shop opens with sample orders, returns and refunds. |
| DEC-117 | There is no shared customer account. |
| DEC-118 | A visitor should be able to start within 60 seconds. |
| DEC-123 | Three visitors should be able to use the shop at the same time. |
| DEC-124 | When the shop is too busy, the page says so. |
| DEC-139 | The store opens on the products. The staff site opens on a sign-in page with sample accounts. |
| DEC-174 | Every visitor sees the same sample story, with four products in each group. |
| DEC-191 | Products can be seen without signing in. |
| DEC-207 | To change roles, a visitor signs out and signs in as another person. |

## Products and search

| ID | Business requirement |
| --- | --- |
| DEC-007 | Customers can search in plain words. |
| DEC-014 | Search runs in the browser and needs no paid service. |
| DEC-041 | All options of a product share one page. Each option has its own code, price and stock. |
| DEC-043 | Items out of stock stay visible but cannot be ordered. |
| DEC-089 | The store shows the filters it understood, and the customer can change them. |
| DEC-090 | Search compares words and filters. It does not depend on smart search. |
| DEC-091 | When nothing matches, the store says so and does not loosen the filters. |
| DEC-092 | A price limit in a search is compared with the price before tax and delivery. |
| DEC-093 | A product appears once, and opens on the option that matches. |
| DEC-094 | A filter the customer chose is stronger than one the store guessed. |
| DEC-095 | When a search is not clear, the customer sees the filters and changes them. |
| DEC-096 | The store explains a match with real product details only. |
| DEC-097 | Customers can sort by best match or by price. |
| DEC-156 | The product list changes only with a new release of the store. |
| DEC-178 | Search has clear rules for features, order and page size. |
| DEC-214 | Administrators see the stock of every product option. |

## Stock

| ID | Business requirement |
| --- | --- |
| DEC-010 | Stock is limited, and two customers cannot buy the same last item. |
| DEC-042 | The shop has one stock. |
| DEC-044 | Stock is held when the customer places the order, not earlier. |
| DEC-045 | If one item is out of stock, the whole order is refused and nothing is charged. |
| DEC-067 | Returned goods are checked before operations staff or an administrator put them back in stock. |
| DEC-157 | Only administrators add new stock or correct a count, and a corrected count needs a reason. Operations staff can only put back a returned item. |
| DEC-169 | Goods that cannot be sold again are not added to the stock. |
| DEC-194 | Items leave the stock when the parcel is handed over. |
| DEC-199 | Sent items are never counted as free stock. |
| DEC-202 | The inspection note says when returned goods cannot be sold. |
| DEC-240 | A returned item goes back in stock only when staff choose this at the inspection. A faulty item never does. |
| DEC-241 | Administrators see a history of every stock change, with the person, the time and the reason. |
| DEC-242 | Nobody can edit or delete a line of the stock history. |

## Basket and checkout

| ID | Business requirement |
| --- | --- |
| DEC-031 | The basket from before sign-in is still there after sign-in. |
| DEC-046 | A customer never pays a changed price without seeing it. |
| DEC-133 | Each browser has one basket, so baskets are never added together. |
| DEC-134 | If the basket asks for more than the stock, the customer decides what to change. |
| DEC-135 | A product that is no longer sold leaves the basket. It is never swapped for another. |
| DEC-136 | Every change to the basket is saved in the browser. |
| DEC-137 | Baskets on different devices stay separate. |
| DEC-138 | The customer can always browse, whatever is in the basket. |
| DEC-184 | Delivery prices are fixed: $5 for standard and $14 for express. Standard delivery can be free with an offer. |
| DEC-185 | The basket is emptied only after the payment. |
| DEC-192 | Changing the number in the basket sets the total. |
| DEC-200 | Adding a product keeps the newest basket. |

## Payment and tax

| ID | Business requirement |
| --- | --- |
| DEC-047 | An unpaid order holds stock for 15 minutes. |
| DEC-048 | If a payment arrives after the order closed, the order stays closed and a person decides what to do. |
| DEC-049 | The shop never returns money by itself. A person prepares every refund. |
| DEC-050 | After a declined payment, the customer starts a new order. |
| DEC-077 | Tax is a flat 8%, shown as an example. |
| DEC-088 | Every order has a price. |
| DEC-160 | Tax is rounded for each item line and for delivery. |
| DEC-187 | The shop trusts a message from another company only after checking who sent it. |
| DEC-188 | Refused messages from other companies are clearly reported. |
| DEC-197 | The order pages do not show internal payment numbers. |
| DEC-232 | An administrator chooses the payment gateway for new orders. |
| DEC-252 | A money ledger lists every payment, gateway fee, refund and lost dispute. Only administrators see it. |
| DEC-253 | Nobody can edit or delete a line of the money ledger. A mistake is corrected with a new line. |

## Discount codes

The first version has discount codes. These are their requirements.

| ID | Business requirement |
| --- | --- |
| DEC-078 | One discount code can be used for each order. |
| DEC-080 | A discount is never more than the price of the items. |
| DEC-081 | A discount code can have dates, a minimum, chosen products and a limit. |
| DEC-082 | Only administrators manage discount codes. |
| DEC-083 | A limited code is held while the customer pays. |
| DEC-084 | A used code stays used after a refund. |
| DEC-085 | The minimum for a code is counted before the discount, tax and delivery. |
| DEC-086 | A held code ends together with the held stock. |
| DEC-087 | A late payment never goes past the limit of a code. |
| DEC-159 | A discount is divided fairly over the items. |
| DEC-162 | A percentage discount is rounded to the nearest cent. |
| DEC-164 | A change to a code affects new orders only. |
| DEC-223 | After a code is made, only its dates, its minimum, its limits and who sees it can change. |

## Sales and free delivery

| ID | Business requirement |
| --- | --- |
| DEC-243 | Administrators can put chosen products on sale for a time, with a percentage off. |
| DEC-244 | A flash sale also has a limited number of units, and can have a limit for each customer. |
| DEC-245 | If two sales include the same product, the customer gets the larger discount. |
| DEC-246 | A discount code works on the sale price. |
| DEC-247 | An administrator chooses for each code if the store shows it to customers. |
| DEC-248 | Standard delivery is free from an amount that an administrator sets. Express delivery is never free. |
| DEC-249 | A discount code can also give free standard delivery. |
| DEC-250 | Free delivery stays free when the customer later cancels or returns a part of the order. |
| DEC-251 | Only administrators change sales, codes and free delivery. Operations staff can see them, and every change is recorded. |

## Packing, delivery and tracking

| ID | Business requirement |
| --- | --- |
| DEC-051 | The customer sees delivery prices before paying. |
| DEC-079 | The shop delivers in the 48 connected states and Washington, DC. |
| DEC-101 | An order travels in one parcel. |
| DEC-102 | A parcel counts as sent when the shipper takes it. |
| DEC-110 | The address of an order cannot be changed. |
| DEC-195 | The checkout shows the delivery prices to the customer. |
| DEC-201 | Every parcel has its own reference. |
| DEC-203 | The customer can follow the order step by step. |
| DEC-204 | The customer can confirm that the order arrived. |
| DEC-205 | The customer can confirm this only after the delivery is recorded. |
| DEC-217 | The steps also show when an order was closed or is waiting. |
| DEC-218 | No parcel becomes delivered by itself. |
| DEC-227 | Each shipper has a courier who records the delivery. |
| DEC-228 | The customer sees an estimated delivery. |

## Cancellation and refunds

| ID | Business requirement |
| --- | --- |
| DEC-025 | Staff prepare a refund, and an administrator approves it. |
| DEC-027 | Nobody approves a refund that they prepared. |
| DEC-052 | Customers cancel by themselves until packing starts. After that, staff decide. |
| DEC-053 | A customer can cancel everything, one item or some units. |
| DEC-056 | Money goes back the way it was paid. There is no store credit. |
| DEC-057 | Cancelling the whole order refunds everything. |
| DEC-059 | Cancelling a part refunds that part. |
| DEC-161 | An unpaid order closes by itself after 15 minutes. |
| DEC-175 | When the shop cannot send an item, the store cancels it and staff prepare the refund. |
| DEC-177 | A refund goes back to the payment it came from. |
| DEC-193 | A customer sees the state and amount of a refund. |

## Returns, exchanges and faults

| ID | Business requirement |
| --- | --- |
| DEC-054 | Customers have 30 days after delivery to ask for a return. |
| DEC-055 | A customer may open and try an item before returning it. |
| DEC-058 | The store does not charge for sending an item back. |
| DEC-060 | A return refunds the items and their tax, not the first delivery. |
| DEC-061 | An exchange stays within the same product. |
| DEC-062 | Stock for an exchange is checked when the price is given. It is not held. |
| DEC-063 | The customer pays or gets back the price difference. |
| DEC-064 | The new item is sent after the inspection and any extra payment. |
| DEC-065 | The new item is not held while the customer pays. |
| DEC-066 | If the new item is out of stock, the customer tries again later. |
| DEC-068 | If the extra payment is late, the new item is sent when the payment arrives. |
| DEC-069 | The new item is not held while a refund waits for approval. |
| DEC-070 | Operations and administrators approve returns and record inspections. |
| DEC-071 | A customer can return everything, one item or some units. |
| DEC-072 | The store does not charge for the delivery of an exchange. |
| DEC-073 | Customers have 30 days after delivery to report a fault. |
| DEC-074 | A refund for a fault covers the items and their tax, not the first delivery. |
| DEC-075 | The customer has 14 days to send the item. |
| DEC-076 | The 30 days are counted to the exact hour, wherever the customer lives. |
| DEC-163 | In an exchange, the old item counts for what was paid. |
| DEC-165 | The customer describes the problem. Photos are not needed. |
| DEC-166 | Staff cannot make exceptions to deadlines. |
| DEC-171 | Records of returns and deliveries cannot be edited. |
| DEC-183 | The price of an exchange is valid for 15 minutes. |
| DEC-215 | The customer can follow a return step by step. |
| DEC-222 | One return can hold several products. An exchange holds one. |
| DEC-229 | Staff choose between a drop-off and a pickup. |
| DEC-230 | Administrators keep a list of warehouse addresses for returns. |
| DEC-231 | A faulty item is replaced while it is in stock, and refunded only when it is not. |

## Delivery problems

| ID | Business requirement |
| --- | --- |
| DEC-103 | For a lost parcel, the customer gets a replacement or a refund. |
| DEC-104 | The refund for a lost parcel includes the delivery price. |
| DEC-105 | A replacement for a lost parcel is free. |
| DEC-106 | Customers have 30 days to report a delivered parcel that they did not get. |
| DEC-107 | Customers have 60 days after handover when no delivery is recorded. |
| DEC-108 | Staff check the report before anything is sent or refunded. |
| DEC-109 | If the lost parcel arrives after all, the customer is not charged. |
| DEC-170 | If only some units are missing, those units are replaced or refunded. |

## Messages to customers

| ID | Business requirement |
| --- | --- |
| DEC-111 | The order page always shows the true state, and emails tell the news. |
| DEC-112 | Customers get an email for each important step. |
| DEC-113 | Customers can switch order emails off. |
| DEC-126 | Emails must work without buying a web address. |
| DEC-127 | The email service is tested before it is used. |
| DEC-167 | The email setting belongs to the customer. |
| DEC-168 | Skipped emails are not sent later. |
| DEC-173 | Order emails go to the address of the order. The text is deleted once the email is sent. |
| DEC-181 | Records about money are kept until the sample data is reset. |

## AI chat

| ID | Business requirement |
| --- | --- |
| DEC-254 | Customers can ask questions about products, offers and delivery in a chat. |
| DEC-255 | Only a customer who is signed in can ask about orders, and only about their own. |
| DEC-256 | Staff and couriers can ask what work is waiting for them. |
| DEC-257 | The chat answers from the data of the store. It can never change anything. |
| DEC-258 | The store checks the prices, stock numbers, order numbers and codes in an answer before it shows it. |
| DEC-259 | The chat never tells a customer about a code that the store does not show. |
| DEC-260 | The number of questions from one visitor is limited. |
| DEC-261 | Staff can read the questions of customers. A courier reads only those about parcels of their own shipper. |

## Staff tools and evidence

| ID | Business requirement |
| --- | --- |
| DEC-209 | The order page shows the details of a receipt. |
| DEC-210 | Staff find an order by its number or the customer's full email. |
| DEC-211 | The dashboard counts orders and sales for a period. |
| DEC-213 | The dashboard warns when five units or fewer are left. |
| DEC-216 | "Receipt" means proof of purchase. "Confirm receipt" means the parcel arrived. |
| DEC-226 | Operations and administrators see the same dashboard and choose the period. |
| DEC-233 | The shop keeps the messages with other companies as evidence. |
| DEC-234 | Staff see which payment gateway a parcel was paid with. |
| DEC-235 | Staff have a page about customers. |
| DEC-236 | Administrators with a work account see a full email address. Everyone else on the staff site sees it partly hidden. |
| DEC-237 | The customer page also lists people who have not ordered yet. |
| DEC-238 | Customers are grouped as first-time, repeat or inactive. |
| DEC-239 | The dashboard shows parcels for each shipper. |
| DEC-262 | An administrator chooses the email service, the text service and the AI service. |

## Hosting and releases

| ID | Business requirement |
| --- | --- |
| DEC-119 | When a free limit is reached, the shop pauses instead of creating a bill. |
| DEC-120 | Services may sleep when nobody uses the shop. |
| DEC-121 | The shop may use several hosting companies. |
| DEC-122 | The shop uses a free web address. |
| DEC-125 | Services may share a database server, but each has its own database. |
| DEC-128 | The website still opens when the services are not ready. |
| DEC-129 | A new version goes online only when a person starts it. |
| DEC-130 | One online copy of the shop is enough. |
| DEC-131 | The documentation becomes public together with the working shop. |
| DEC-132 | Hosting is tested after the documents are ready. |
| DEC-225 | Hosting may need a payment card when the expected cost stays zero. |

## How the project works

These requirements are about the work itself, not about the shop.

| ID | Business requirement |
| --- | --- |
| DEC-003 | The shop is made of small services, and the business does not depend on one technology. |
| DEC-015 | Questions, workflows and requirements are written down. |
| DEC-016 | Documents and code have separate repositories. |
| DEC-017 | Shared documents stay free of product names, except the page about cloud options. |
| DEC-018 | Technology choices are described with the code. |
| DEC-019 | The shop as a whole and each build have their own task board. |
| DEC-140 | Business data follows a known trade standard. |
| DEC-141 | The trade standard must be free to use. |
| DEC-142 | Business rules are finished before technical design. |
| DEC-143 | Services exchange data in a simple, common format. |
| DEC-144 | The trade vocabulary is UBL 2.4. |
| DEC-145 | Every customer journey is described before it is designed. |
| DEC-146 | The documents follow one clear structure. |
| DEC-147 | Every subject has one home in the documents. |
| DEC-150 | Screens and rules are described before coding. |
| DEC-151 | The code follows the words and limits of the business. |
| DEC-152 | Each service may be organized in its own way. |
| DEC-153 | Ordering owns the products, and search runs in the browser. |
| DEC-154 | Ordering also owns the orders and the stock. |
| DEC-155 | Five services cover all the business areas, and each area has a clear owner. |
| DEC-176 | The shop is built in steps, starting with the complete order journey. |
| DEC-179 | Speed and quality goals are set after the online shop is measured. |
| DEC-180 | The online shop limits the number of requests from one visitor. |
| DEC-186 | The trade vocabulary is a guide, not a promise. |
| DEC-219 | The shop does not claim to follow the full trade standard. |
| DEC-220 | A few quality choices may wait until the shop is online. |
| DEC-221 | Building starts when the owner accepts the plans. |

## Hosting and external-provider verification

Before the shop uses an outside service, it must be clear that the service is free and that it works.

| ID | What has to be checked |
| --- | --- |
| VERIFY-001 | A place for the websites |
| VERIFY-002 | A place for the services |
| VERIFY-003 | Databases that keep each service's data apart |
| VERIFY-004 | Storage for baskets. None is needed, because the basket stays in the browser |
| VERIFY-005 | Safe delivery of messages between services |
| VERIFY-006 | Test parcels and tracking |
| VERIFY-007 | Smart search. None is needed, because search compares words and filters |
| VERIFY-008 | An AI service for search. None is needed, for the same reason |
| VERIFY-009 | Test payments and refunds |
| VERIFY-010 | Emails to customers |

## The big questions

| ID | Question | Short answer |
| --- | --- | --- |
| OPEN-001 | Who may do what? | Operations staff handle orders and returns. Administrators also manage the stock and settings, and approve refunds |
| OPEN-002 | How does a visitor get a clean shop? | An administrator puts the sample data back |
| OPEN-003 | What does the shop sell? | 24 computer accessories in six groups |
| OPEN-004 | What if a payment is late or unclear? | The store checks again before anyone pays twice. A person checks a late payment |
| OPEN-005 | What happens when a customer cancels? | It is free until packing starts. After that, staff decide |
| OPEN-006 | How do returns and exchanges work? | Within 30 days after delivery, with an inspection before a refund or a new item |
| OPEN-007 | How are parcels sent, and what if one is lost? | One parcel for each order. A lost one is replaced or refunded |
| OPEN-008 | How does search understand a customer? | It turns plain words into filters that the customer can change |
| OPEN-009 | How fast must the shop open? | The goal is 60 seconds, with a message while it starts |
| OPEN-010 | What must the first version contain? | The complete order journey, without guest checkout |
| OPEN-011 | How do guests open their orders? | There are no guest orders. Customers sign in |
| OPEN-012 | How long does a sign-in last? | Customers: 30 minutes without activity or 24 hours. Staff: 15 minutes or 8 hours |
| OPEN-013 | What happens to the basket at sign-in? | It stays in the browser |
| OPEN-014 | How do discounts work? | One code for each order, managed by administrators |
| OPEN-015 | Which messages does a customer get? | An email for each important step, which the customer can switch off |
| OPEN-016 | How closely does the shop follow the trade standard? | It uses the words of the standard, not its documents |

**Next page:** [assumptions and risks](04-assumptions-and-risks.md), what can go wrong and how NexShop handles it.
