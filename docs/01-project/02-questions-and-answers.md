# Questions and answers

Version 1.0 | December 2026 | Status: first version.

A shop is full of small questions. What if two people want the last keyboard? Who may give money back? What if a lost parcel arrives after all?

This page has the 266 questions asked about NexShop. All of them are answered, and the answers describe the first version of the store. The [business rules](../02-business/04-business-rules.md) explain the details.

The questions are grouped by subject, so their numbers do not run in order.

## The project and its audience

| ID | Question | Answer |
| --- | --- | --- |
| PQA-001 | What may the store cost to run? | Nothing. It uses free services that never create a bill. |
| PQA-002 | Is a store on one computer enough? | No. Recruiters need a public store that opens from a link. |
| PQA-003 | What kind of system is it? | Small services that can be released separately, each with its own data. |
| PQA-005 | Which skills should it show? | Websites, back-end services, work that crosses several services, and product search. |
| PQA-006 | What kind of store is it? | One shop that sells its own physical products. It is not a marketplace. |
| PQA-012 | Which websites are needed? | A store for customers and a workspace for staff. |
| PQA-013 | Which country and currency? | The United States and US dollars, with made-up addresses. |
| PQA-016 | What happens after a purchase? | Tracking, cancellations, refunds, returns and exchanges all belong to the shop. |

## Accounts and sign-in

| ID | Question | Answer |
| --- | --- | --- |
| PQA-022 | Must customers register before they order? | Yes. Anyone can browse and fill a basket, but customers sign in before they order. |
| PQA-023 | Are sample accounts the only way in? | No. It is a complete store, so customers can also register, sign in and recover an account. |
| PQA-025 | How does a guest prove that an order is theirs? | There are no guest orders. Customers sign in and see only their own orders. |
| PQA-026 | How does a guest order join an account? | There are no guest orders to add. Every order belongs to an account from the start. |
| PQA-028 | When must an email address be verified? | Before the first order with an account. Signing in is possible earlier. |
| PQA-031 | How do customers sign in? | With email and password, or with an account they already have. |
| PQA-034 | What if a customer forgets the password? | The sign-in service helps them choose a new one. |
| PQA-038 | Can a guest still open an order that joined an account? | There are no guest orders. Only the account opens its orders. |
| PQA-040 | How does a customer verify the email? | By entering a short code sent to that address. |
| PQA-185 | Which limits protect sign-in? | Codes work for a short time and a few tries, failed sign-ins slow down, and quiet sessions end by themselves. |
| PQA-195 | How is a customer account closed? | The first version has no page for this. |
| PQA-202 | What if the answer to a sign-in step gets lost? | Trying again is safe. It never gives access twice. |
| PQA-219 | What does signing out a second time do? | Nothing. The person is already signed out. |
| PQA-221 | How is a saved address changed? | Only by its owner, and never on top of a newer change. |
| PQA-225 | Does the first or newest address become the usual one? | No. The customer chooses. A new account starts with a made-up address. |
| PQA-237 | Can people sign in with an account they already have? | Yes, customers can. For staff it is ready but switched off. NexShop decides who is staff. |

## Staff and permissions

| ID | Question | Answer |
| --- | --- | --- |
| PQA-024 | How is staff work divided? | Operations staff handle orders and returns. Administrators also manage the stock and settings, and approve refunds. |
| PQA-035 | How do staff prove who they are? | Sample accounts use a password. Work accounts with a second proof are ready but switched off. |
| PQA-037 | How does a new staff member get in? | The staff list is a setting of the store, so a new person is added there. |
| PQA-039 | What if staff lose the phone with their codes? | The sign-in service handles this. The store has no backup codes of its own. |
| PQA-041 | What if the backup codes are lost too? | The sign-in service handles this too. |
| PQA-161 | Do operations and administrators have separate websites? | No. They share one workspace, and each role sees its own parts. |
| PQA-162 | Where do staff sign in? | On their own sign-in page, apart from the customers. |
| PQA-171 | What may administrators do with staff accounts? | They see who has access. Changes are made in the settings of the store. |
| PQA-203 | How long does a staff code work? | The sign-in service sets the limit. |
| PQA-209 | Which common features were still missing? | Sign-out, password change, saved addresses, order lookup, a dashboard and a history of staff actions. All of them are there now, and the order page takes the place of a receipt. |
| PQA-211 | What if the answer with a staff member's backup codes gets lost? | The store has no backup codes, so there is nothing to lose. |

## Trying the store

| ID | Question | Answer |
| --- | --- | --- |
| PQA-007 | How do recruiters get in? | The staff site has sample accounts. In the store, visitors use their own sign-in. |
| PQA-014 | What if several people try the store at once? | They share one store, with the same orders and stock. Only the basket is separate. |
| PQA-030 | Which roles can a visitor try? | Operations, administrator and courier with sample accounts, and customer with their own sign-in. |
| PQA-032 | How long does a visit last? | As long as a normal sign-in: for customers 30 minutes without activity or 24 hours, for staff 15 minutes or 8 hours. |
| PQA-036 | Where do sample customers read their messages? | Emails to sample addresses never leave the store. |
| PQA-042 | Can a visitor start again? | Yes. An administrator resets the sample data, for everyone at once. |
| PQA-117 | Which sample staff are there? | One operations person, two administrators and a courier for each shipper. Two administrators show that nobody approves their own refund. |
| PQA-118 | How should a recruiter explore the store? | Freely. The staff sign-in page explains each role. |
| PQA-119 | Is the store empty at the start? | No. It opens with sample orders, returns and refunds. |
| PQA-120 | How many sample customers are there? | There is no shared customer account. Visitors use their own sign-in. |
| PQA-121 | How long may a recruiter wait for the store to start? | The goal is up to 60 seconds. The page shows a message while the store starts. |
| PQA-126 | How many visitors at once should be tested? | Three. This test has not been done yet. |
| PQA-127 | What if the store is too busy? | It says so and offers to try again. There is no waiting line. |
| PQA-136 | What if the page opens but the services do not? | The page stays visible, says what is wrong and offers to try again. |
| PQA-152 | What does a recruiter see first? | The store opens on the products. The staff site opens on its sign-in page, with the sample accounts. |
| PQA-187 | What does the sample data hold, and what counts as activity? | The same sample story every time, with four products in each group. Activity is normal use of the site while signed in. |
| PQA-204 | Does a visitor see products before the visit starts? | Yes. Anyone can see the products without signing in. |
| PQA-220 | Can a visitor change roles without ending the visit? | There is no separate visit. The visitor signs out and signs in as another person. |

## Products and search

| ID | Question | Answer |
| --- | --- | --- |
| PQA-008 | What does the shop sell? | Tech accessories, such as keyboards, headsets, webcams and hubs. |
| PQA-009 | How should search work? | Customers write what they want in plain words. |
| PQA-017 | How does search stay free? | It runs in the browser, so it needs no paid service. |
| PQA-043 | How are colors and other options shown? | On one product page. Each option has its own code, price and stock. |
| PQA-092 | Does the store turn a sentence into filters? | Yes, such as product group, price and features. The customer sees them and can change them. |
| PQA-093 | What if smart search is not available? | The store uses word search only, so it does not depend on smart search. |
| PQA-094 | What if nothing matches? | The store says so. It never loosens a filter in secret. |
| PQA-095 | Which price does a price limit use? | The price of the option, before tax and delivery. |
| PQA-096 | Does a product appear once for each option? | No. It appears once, and opens on the option that matches. |
| PQA-097 | What if the sentence and a chosen filter disagree? | The filter that the customer chose wins. |
| PQA-098 | What if a word can mean two things? | The store shows the filters it understood, and the customer can change them. |
| PQA-099 | Does the store explain a match? | Yes, with real product details only. |
| PQA-100 | How can results be sorted? | By best match, or by price in both directions. |
| PQA-101 | Are the products real? | No. Brands and products are made up and clearly samples. |
| PQA-102 | Which product groups are there? | Keyboards, mice, headsets, webcams, USB hubs and chargers. |
| PQA-103 | How many products are there? | 24, and some have several options. |
| PQA-169 | Can a product be deleted? | The product list changes only with a new release of the store. Old orders keep their own details. |
| PQA-191 | What are the exact search rules? | Search uses product group, price, stock and features. The cheapest option that fits is shown first, with 12 products on a page. |
| PQA-227 | Do administrators see older versions of a product? | No. The store keeps no older versions. |

## Stock

| ID | Question | Answer |
| --- | --- | --- |
| PQA-015 | Is stock limited? | Yes. It is held while the customer pays, and freed when the payment fails or takes too long. |
| PQA-044 | How many places hold stock? | One. Warehouses are only addresses for returns. |
| PQA-045 | Can customers order something that is out of stock? | No. It stays visible, but it cannot be ordered. |
| PQA-047 | When is stock held? | When the customer places the order. A basket holds nothing. |
| PQA-048 | What if one item in the order is out of stock? | The whole order is refused, nothing is charged and the basket stays. |
| PQA-070 | Who puts returned items back on sale? | Operations staff or an administrator, when the item passes the inspection. |
| PQA-170 | Who changes the stock count? | Only administrators, and a corrected count needs a reason. Operations staff can put back a returned item at the inspection. |
| PQA-182 | What happens to returned items that cannot be sold? | They are not added back to the stock. |
| PQA-260 | How does a returned item get back into the stock? | Staff tick "Put back in stock" at the inspection. It is off at first, and never possible for a faulty item. |
| PQA-261 | Can someone change the history of the stock or the money? | No. Each change is a new line, and the database refuses to edit or delete one. Only the reset of the sample data starts the history again. |
| PQA-207 | When do items leave the stock? | Once, when the parcel is handed over. |
| PQA-212 | Are sent items still counted as free stock? | No. They leave the count when the parcel is handed over. |
| PQA-215 | How are unsellable returned items written down? | In the inspection note of the return. |

## The basket

| ID | Question | Answer |
| --- | --- | --- |
| PQA-033 | What happens to the basket when a customer signs in? | It stays. The basket is kept in the browser and is still there after sign-in. |
| PQA-146 | Are the numbers added when two baskets are joined? | There is only one basket, so nothing has to be added. |
| PQA-147 | What if the basket asks for more than the stock? | The customer is told and decides what to change. |
| PQA-148 | What if a product in the basket is no longer sold? | It leaves the basket. |
| PQA-149 | When is the joined basket saved? | There is only one basket. It is saved in the browser after every change. |
| PQA-150 | What if the basket changes on another device at the same moment? | Each device has its own basket, so nothing is mixed. |
| PQA-151 | What if the baskets cannot be joined? | This cannot happen, because there is only one basket. |
| PQA-198 | When is the basket emptied? | After the payment. |
| PQA-205 | What does changing the number in the basket do? | It sets the total. Adding from a product page adds to it. |
| PQA-213 | What if the basket changed just before a product is added? | The product is added to the newest basket. |

## Checkout and payment

| ID | Question | Answer |
| --- | --- | --- |
| PQA-049 | What if a price changes while an item is in the basket? | The customer sees the new price before ordering, and is never charged another amount. |
| PQA-050 | How long does an unpaid order hold its stock? | 15 minutes. Opening the page again gives no extra time. |
| PQA-051 | What if a payment arrives after the stock was freed? | The order stays closed. The payment is recorded, and a person decides what to do. The store does not send it back by itself. |
| PQA-052 | May the shop return money without an approval? | No. Staff prepare every refund, and a different administrator approves it. |
| PQA-053 | How does a customer try again after a declined payment? | With a new order, after checking prices and stock again. |
| PQA-080 | How is tax calculated? | A flat 8%, clearly shown as an example. |
| PQA-091 | Can an order cost nothing? | No. Every order has a price. |
| PQA-173 | How is tax rounded? | To the nearest cent, for each item line and for delivery. |
| PQA-200 | How does the shop know that a message really comes from the payment gateway or shipper? | It checks the proof in the message before it believes it. |
| PQA-201 | What happens to a message without valid proof? | It is refused, always in the same way. |
| PQA-210 | Do customers see internal payment details? | The order pages show no internal payment numbers. Customers can open the messages with the payment gateway and shipper, without private details. |
| PQA-245 | Who chooses the payment gateway? | The administrator, for new orders. |

## Offers

The shop has four kinds of offers: discounts, flash sales, coupon codes and free delivery.

| ID | Question | Answer |
| --- | --- | --- |
| PQA-081 | Are there discount codes? | Yes. A coupon takes off a percentage or an amount, or makes standard delivery free. One can be used for each order. |
| PQA-083 | What if a discount is larger than the price of the items? | The items cost nothing, but never less. Delivery is still paid. |
| PQA-084 | Which limits can a code have? | Dates, a minimum, chosen products, a number of uses, and a number of uses for each customer. |
| PQA-085 | Who manages the codes? | Only administrators. |
| PQA-086 | When is a limited code used up? | It is held when the order is placed, and used when the order is paid. |
| PQA-087 | Does a refund give the code back? | No. A used code stays used. |
| PQA-088 | How is the minimum counted? | From the price of the items, before discount, tax and delivery. |
| PQA-089 | How long is a code held for an unpaid order? | As long as the stock. When the order closes without payment, the code is free again. |
| PQA-090 | What if a payment arrives after the code was freed? | The order is already closed and stays closed. The payment is recorded, and a person checks it. |
| PQA-172 | How is a discount divided over the items? | Fairly, by the price of each item, to the last cent. |
| PQA-175 | How is a percentage discount rounded? | To the nearest cent. |
| PQA-177 | What if a code changes while someone is paying? | The order keeps the old terms. The change counts for new orders. |
| PQA-236 | What can change after a code is made? | Its dates, minimum, limits, and whether customers see it in the store. |
| PQA-253 | Can a coupon be used on a product that is on sale? | Yes. The sale price counts first, and then the coupon. |
| PQA-254 | What if two sales have the same product? | The larger discount counts. They are not added together. |
| PQA-255 | Does a flash sale have a limit for each customer? | Only when an administrator sets one. It counts for each product, with all its colors together. |
| PQA-256 | Who can start or end an offer? | Only administrators. Operations staff can see the offers. |
| PQA-257 | When is delivery free? | From an amount that an administrator sets, for standard delivery only. Express is always paid. |
| PQA-258 | Does delivery stay free if the customer cancels or returns a part? | Yes. |
| PQA-259 | Can a code be kept private? | Yes. An administrator chooses for each code whether customers see it in the store. |

## Packing and delivery

| ID | Question | Answer |
| --- | --- | --- |
| PQA-010 | What does NexShop do, and what does the shipper do? | NexShop owns the order. The shipper makes the label and reports where the parcel is. |
| PQA-011 | Are parcels real? | No. They use the shippers' own test systems. |
| PQA-046 | Is there an account with a shipper? | Yes, with test access. Test parcels and tracking work. |
| PQA-054 | How is the delivery price set? | It is fixed: $5 for standard and $14 for express. Standard can be free with an offer. |
| PQA-082 | Where does the shop deliver? | In the 48 connected states and Washington, DC. |
| PQA-104 | How many parcels does an order have? | One. |
| PQA-105 | When does a parcel count as sent? | When the shipper takes it, not when the label is made. |
| PQA-113 | Can the address of an order change? | No. The customer cancels and orders again. |
| PQA-197 | How long is a delivery price valid? | It does not run out. The store checks it again when the order is placed. |
| PQA-208 | Who may ask for a delivery price during checkout? | The Ordering service, for the customer. |
| PQA-214 | How does staff tell a replacement parcel from the first one? | Every parcel has its own reference. |
| PQA-216 | Can the customer follow the order step by step? | Yes, from accepted to received. |
| PQA-217 | What does "Confirm receipt" change? | Only the last step. It changes no deadline and no right. |
| PQA-218 | When can the customer confirm receipt? | Only after the delivery is recorded. |
| PQA-230 | What do the steps show when an order stops? | A closed step for a declined or late payment, and a waiting state when something is on hold. |
| PQA-231 | How is a sample parcel delivered without a real courier? | The shipper's courier in the store records each step. |
| PQA-240 | Should a parcel become delivered by itself? | No. The shipper's courier accepts it and records the delivery, so the complete flow is visible. |
| PQA-241 | Is anything missing in the steps? | Yes: "out for delivery" and an estimated delivery date. |

## Cancellations

| ID | Question | Answer |
| --- | --- | --- |
| PQA-055 | Until when can a customer cancel without asking? | Until packing starts. After that staff decide, and after handover it is a return. |
| PQA-056 | Can a customer cancel a part of an order? | Yes: everything, one item or some units. |
| PQA-060 | What is refunded when the whole order is cancelled? | Everything, including delivery and tax. |
| PQA-062 | What is refunded when a part is cancelled? | The price paid for those units and their tax. Delivery stays paid. |
| PQA-174 | Can a customer cancel while the payment is still unclear? | No. An unpaid order closes by itself after 15 minutes. |
| PQA-188 | What if the shop cannot send a paid order? | The store cancels the missing items. Their refund needs an approval, like every refund. |

## Refunds

| ID | Question | Answer |
| --- | --- | --- |
| PQA-027 | Who decides about a refund? | Operations staff prepare it, and an administrator approves it. |
| PQA-029 | Can someone approve a refund they prepared? | No. It must be a different administrator. |
| PQA-059 | Where does the money go? | Back the way it was paid. There is no store credit. |
| PQA-206 | What does a customer see of a refund? | Its state and amount, not the staff work behind it. |

## Returns and exchanges

| ID | Question | Answer |
| --- | --- | --- |
| PQA-057 | How long can a customer ask for a return? | 30 days after delivery. |
| PQA-058 | Can an opened item be returned? | Yes. The inspection must find it undamaged and complete. |
| PQA-061 | Who pays to send an item back? | The customer pays the carrier. For a confirmed fault, the shop pays. The store takes nothing off the refund for it. |
| PQA-063 | Is the first delivery refunded with a return? | No. The items and their tax are. |
| PQA-064 | What can an item be exchanged for? | The same product, in the same or another option. |
| PQA-065 | When is the new item held? | It is not held. The store checks the stock when it gives the price. |
| PQA-066 | What if the new item has another price? | The customer pays the difference or gets it back. |
| PQA-067 | When is the new item sent? | After the inspection and any extra payment. |
| PQA-068 | How long is the new item held while the customer pays? | It is not held during the payment. |
| PQA-069 | What if the new item is out of stock? | The customer tries again later. |
| PQA-071 | What if the extra payment arrives too late? | The new item is sent when the payment arrives. |
| PQA-072 | How long is the new item held while a refund waits for approval? | It is not held during that time. |
| PQA-073 | Who approves a return and records the inspection? | Operations staff or an administrator. A refund still needs its own approval. |
| PQA-074 | Can a customer return a part of an order? | Yes. The same unit cannot be in two requests. |
| PQA-075 | Who pays the delivery of the new item? | The shop. The customer is not charged. |
| PQA-076 | How long can a customer report a fault? | 30 days after delivery. |
| PQA-077 | What is refunded for a fault? | The items and their tax, but only when no replacement is in stock. |
| PQA-078 | How soon must the item be sent back? | Within 14 days after staff approve the return. |
| PQA-079 | How are the 30 days counted? | To the exact hour, wherever the customer lives. |
| PQA-176 | What is the old item worth in an exchange? | What the customer paid for it, with tax. Another option counts at today's price, with the same sale and coupon discount that the customer had. |
| PQA-178 | Must a customer send photos? | No. A description is enough, and staff write down what they find. |
| PQA-179 | Can staff make an exception to a deadline? | No. |
| PQA-190 | What if a replacement is returned too, or an order has two payments? | A replacement cannot be returned again. Money goes back only to the payment it came from. |
| PQA-196 | How long is the price of an exchange valid? | 15 minutes. |
| PQA-228 | What does the customer see of a return? | Each step, from the request to the result. |
| PQA-235 | How does a customer return several products at once? | One return can hold several products. An exchange holds one. |
| PQA-242 | How do returned items reach the shop? | The customer sends them, or the shipper that brought the order collects them. Operations staff choose. |
| PQA-243 | Where does a return go? | To the warehouse that staff choose. Administrators keep the list. |
| PQA-244 | What does a customer get for a faulty item? | A replacement while it is in stock, and a refund only when it is not. |

## Delivery problems

| ID | Question | Answer |
| --- | --- | --- |
| PQA-106 | What if a parcel is lost? | The customer chooses the same items again or a refund. |
| PQA-107 | What is refunded for a lost parcel? | The items, the delivery and the tax, minus anything already refunded. |
| PQA-108 | Who pays for the replacement of a lost parcel? | The shop. |
| PQA-109 | How long can a customer say "delivered, but I do not have it"? | 30 days after the recorded delivery. |
| PQA-110 | What if no delivery was ever recorded? | 60 days after the parcel was handed over. |
| PQA-111 | Who confirms that a parcel is lost? | Operations staff or an administrator, after checking. |
| PQA-112 | What if the lost parcel arrives after all? | The customer is not charged for it. |
| PQA-183 | What if only some units are missing? | Those units are sent again or refunded. |
| PQA-184 | How is a wrong record corrected? | It is not changed. Records of returns and deliveries cannot be edited. |

## Messages to customers

| ID | Question | Answer |
| --- | --- | --- |
| PQA-114 | How do customers hear about their order? | The order page always shows the true state, and emails tell the news. |
| PQA-115 | Which steps send a message? | Order, payment, sending, delivery, cancellation, refund, and the extra payment of an exchange. |
| PQA-116 | Can customers switch order emails off? | Yes. The order page still shows everything. |
| PQA-180 | What does switching emails off cover? | All order emails of the account. Codes for signing in still arrive. |
| PQA-181 | Are skipped emails sent later? | No. Only new messages are sent. |
| PQA-186 | Where do order emails go, and how long are they kept? | To the address of the order. The text is deleted once the email is sent. |
| PQA-194 | How long are other records kept? | Until the sample data is reset. |

## Staff tools

| ID | Question | Answer |
| --- | --- | --- |
| PQA-222 | When can a customer get a receipt? | There is no separate receipt. The order page shows the same details. |
| PQA-223 | How do staff find an order? | By its exact number or the customer's full email. |
| PQA-224 | What does the dashboard count? | The orders of a chosen period, with their state today. |
| PQA-226 | When does the shop warn about low stock? | At five units or fewer. |
| PQA-229 | Is a receipt the same as confirming receipt? | No. A receipt is proof of purchase. Confirming receipt means the parcel arrived. |
| PQA-239 | Do operations staff get a dashboard? | Yes, the same as administrators. They can change only the period. |
| PQA-246 | How can the shop prove that it really talks to other companies? | It keeps the messages, and shows them to administrators and to the customer of the order. |
| PQA-247 | Do staff see how an order was paid? | Yes, in a "Paid with" column with a filter. |
| PQA-248 | Who looks after customers? | Operations staff and administrators. There is no extra role. |
| PQA-249 | Who sees a customer's full email address? | Administrators with a work account. Operations staff and all sample accounts see it partly hidden. |
| PQA-250 | Does the customer page list people who never ordered? | Yes. |
| PQA-251 | Which groups of customers are there? | First-time, repeat and inactive. Inactive means more than 90 days without an order. |
| PQA-252 | Does the dashboard show parcels for each shipper? | Yes, next to how customers pay. |
| PQA-262 | How does the shop know where its money went? | The money ledger has a line for each payment, gateway fee, refund and lost dispute. Only administrators see it. |
| PQA-263 | What can the AI chat do? | It answers questions about products, offers, delivery and the customer's own orders. It cannot order, cancel or refund. |
| PQA-264 | What stops the AI chat from inventing something? | The store checks the prices, stock numbers, order numbers and coupon codes in each answer. If one does not match, the answer is not shown. |
| PQA-265 | Who can read the questions of customers? | Operations staff and administrators. A courier sees only questions about parcels of their own shipper. |
| PQA-266 | Is there a limit for the AI chat? | Yes, 30 questions a day and 5 in a minute for each visitor. |

## Hosting

| ID | Question | Answer |
| --- | --- | --- |
| PQA-122 | May hosting ask for a payment card? | Yes, when the expected cost stays zero. |
| PQA-123 | May services sleep when nobody visits? | Yes, if the page says that they are starting. |
| PQA-124 | May the store use several hosting companies? | Yes. It gives more free choices. |
| PQA-125 | Does the store need its own web address? | No. A free one is enough. |
| PQA-128 | May services share a database server? | Yes, but each has its own database, and none can read another's. |
| PQA-129 | Is there an owned web address for sending email? | No, so email must work without one. |
| PQA-130 | What had to be checked for email? | That a free service sends to real inboxes. It does. |
| PQA-131 | Was there an account for sending email? | Yes, on a free plan. |
| PQA-132 | Was that account ready to send? | Yes, after it was verified. |
| PQA-133 | How was sending tested first? | With one message to the project's own mailbox. |
| PQA-134 | Did the message arrive? | Yes, in the normal inbox. |
| PQA-135 | Which sender address did it show? | An address of the email service, not one of the shop. |
| PQA-137 | Does every change go online by itself? | No. A person chooses a tested version and releases it. |
| PQA-138 | Was there a place for the websites? | Yes. The websites are online. |
| PQA-139 | Was there a place for the services? | Yes. The services are online. |
| PQA-140 | Was there a place for the databases? | Yes. The databases are online. |
| PQA-141 | Was there a place for saved baskets? | It was not needed. The basket stays in the browser. |
| PQA-142 | Was there a message broker? | Yes. The services send each other messages online. |
| PQA-143 | How many online copies of the store are needed? | One. Testing happens before a release. |
| PQA-144 | When does the project become public? | The store and the documents are public now. The code and the task boards are private. |
| PQA-145 | What comes first, hosting or documents? | The documents. Hosting is tested later. |
| PQA-238 | May hosting need a card when the expected cost stays zero? | Yes, for the services only, with a limit and an alert. |

## How the project works

| ID | Question | Answer |
| --- | --- | --- |
| PQA-004 | How is the work written down? | Questions, workflows, requirements and tasks are all kept. |
| PQA-018 | Where are the documents and the code? | In two separate repositories. |
| PQA-019 | Does the shop depend on one technology? | No. The rules are the same for every build. |
| PQA-020 | Where are the technology choices described? | With the code, not in the shared documents. |
| PQA-021 | Does each build have its own task board? | Yes, next to one for the whole shop. |
| PQA-153 | Should business data follow a trade standard? | Yes, one that is free to use. |
| PQA-154 | Which standard must it be? | No special one. Several were compared. |
| PQA-155 | What comes first, business rules or technical design? | The business rules. |
| PQA-156 | Does a simple data format replace the trade standard? | No. The format is for sending data. The standard is for the meaning of the words. |
| PQA-157 | Which standard was chosen? | UBL 2.4, as a guide for words such as order, item and shipment. |
| PQA-158 | Are the workflows finished before the data is designed? | Yes, all thirteen journeys. |
| PQA-159 | Is the structure of the documents set early? | Yes, before the details are written. |
| PQA-160 | Do the folders have numbers? | Yes, in reading order. |
| PQA-163 | Are screens described before coding? | Yes, with the roles and permissions. |
| PQA-164 | Must every service be built in the same style? | No. Each service may be built in its own way. |
| PQA-165 | May each service choose its own inner structure? | Yes. The business words and the separate services stay shared. |
| PQA-166 | Do products and search belong in one service? | No. The Ordering service owns the products, and search runs in the browser. |
| PQA-167 | Do orders and discounts belong in one service? | Yes. The Ordering service owns the orders, the stock and the offers, so an order and the use of a code are saved together. |
| PQA-168 | How many business areas and services are there? | Five services cover all the business areas, and each area has a clear owner. |
| PQA-189 | In which order is the store built? | In steps. The first version has the complete order journey, without guest checkout. |
| PQA-192 | Are the speed and quality goals fixed now? | No. They wait until the online store is measured. |
| PQA-193 | Is there a limit on requests from the start? | Not at the start. The online store now limits each visitor. |
| PQA-199 | Is every field compared with the trade standard? | No. The standard only guides the words. |
| PQA-232 | Must that comparison be finished before coding? | No. The standard is a guide for words only. |
| PQA-233 | Do open quality choices stop the coding? | No. A few can wait until the store is online. |
| PQA-234 | Did someone outside review the plans? | No. The owner accepted them, and building started. |

**Next page:** [business requirements](03-decisions-and-open-questions.md), what the business asked for because of these answers.
