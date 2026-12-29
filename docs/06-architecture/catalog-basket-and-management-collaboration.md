# Products, stock and the basket

Version 1.0 | December 2026 | Status: first version.

*Chapter 5 of [the story](README.md#read-it-as-a-story): the customer finds a product and fills a basket.*

The customer types "wireless keyboards under $75", picks one and puts it in the basket. It feels like one thing, but more than one place does the work. Searching and the basket happen **in the customer's browser**. The products, the prices and the stock belong to **Ordering**. A customer who prefers to ask can use the AI chat, which belongs to **Notifications**.

![In the customer's browser, search gets the product list from Ordering, and the basket sends the chosen products to checkout. In Ordering, the product list has today's prices with sales and the stock that is left, and checkout asks the stock count if enough is left. The stock count keeps its history. An administrator enters new counts on the staff site. Fulfillment reports when a parcel left, which lowers the count.](images/basket.png)

## Products and search

The product list is a file that ships with Ordering. It holds names, options, normal prices and the first stock count. Changing a product or a normal price means releasing a new file; the staff site cannot do it.

The browser receives the whole list with today's prices and live stock, and searches it there. A visitor can type a plain sentence such as "wireless keyboards under $75". The store turns it into filters for category, price, color and features, and matches the words that are left. The visitor can remove each filter, add others and sort the results.

## Sales

An administrator can start a sale for chosen products: a percentage off, with a start and an end. A flash sale also has a limited number of units, and can have a limit for each customer.

The sale does not change the product list. **One place in Ordering works out today's price** from the list and the sales that run now. The product page, the basket, the coupon check, the AI chat and checkout all use it, so they cannot show different prices. Nothing has to start or stop a sale at midnight, because the dates are compared each time.

If a product is in two sales, the larger discount counts. When the units of a flash sale are gone, the normal price is back. The [rules of sales](../03-domains/05-checkout-and-payments.md#sales-and-flash-sales) have the details.

## Asking instead of searching

The customer can also open the chat and ask "which wireless keyboard is under $75?".

![A customer asks a question in the customer store. 1: the question goes to Notifications. 2: Notifications sends it to the AI service. 3: the AI service says which facts it needs. 4: Notifications gets them from Ordering, Payments and Fulfillment, with the customer's own sign-in for orders and parcels. 5: Notifications checks the answer and shows it to the customer.](images/chat.png)

1. The website sends the question to Notifications, which counts it. One visitor can ask 30 questions a day, and 5 in a minute.
2. Notifications sends it to the outside AI service, with a short list of things that the AI may look up.
3. The AI never opens a database. It names a fact that it needs, such as "keyboards up to $75", up to four times.
4. Notifications asks the owner: Ordering for products, offers and orders, Fulfillment for parcels, Payments for the payment. For orders and parcels it uses the customer's own sign-in, so nobody can ask about the order of somebody else.
5. Notifications compares the answer with these facts. Product names, prices, stock numbers, order numbers and coupon codes must match. If they do not, the AI can try once more, and after that the customer sees a fixed sentence instead.

**The chat can only read.** It has no way to order, cancel or refund. If the AI service does not answer within 40 seconds, the chat says so, and the rest of the store works as before.

These checks find a wrong number or code. They cannot prove that every sentence is right.

Staff and couriers have a chat too. It reads their open work with their own sign-in, so an answer never shows more than their pages do. The [domain page](../03-domains/09-customer-notifications.md#the-ai-chat) says what is saved and who can read it.

## Basket

The basket holds only product codes and quantities. It is saved in the browser, which means:

- It is still there after signing in on the same browser.
- It does not follow the customer to another device.
- Products that are no longer sold are removed from it.
- It holds no price and no stock promise. Ordering works out both again at checkout.

## Stock

The basket reserves nothing. The keyboard is held only when the customer presses the order button.

There is one stock count for each product option. Ordering works out what can be sold each time:

**Can be sold = units on the shelf - units that open orders and replacements still need**

| Moment | What changes |
| --- | --- |
| Checkout starts | The units are held for the order |
| Payment is declined, or not made within 15 minutes | The units are free again |
| Units are cancelled before handover | The units are free again |
| Parcel is handed to the shipper | The units leave the shelf count |
| Returned item passes the inspection | It is on the shelf again only if staff tick "Put back in stock". A faulty item never is |

Two customers cannot buy the same last unit. Ordering checks the stock and saves the order as one step, one checkout at a time.

## Stock management

Only an administrator types in a count:

- **A delivery arrived.** The administrator enters how many units came in.
- **Someone counted the shelf.** The administrator enters the real number and must give a reason.

Two changes happen without typing. The handover of a parcel lowers the count, and a returned item can go back in stock at its inspection. For the second one, operations staff may decide too.

**Every change is a line in the stock history**, with the person, the time, the reason, the difference and the new count. The database refuses to change or delete a line, so the lines of an option always add up to its count. If two people change the same count at once, the second one is asked to refresh.

### When a count finds too few units

A count can show fewer units than paid orders need. Units already promised as replacements are set aside first. Then the orders that were paid first keep theirs. Each later order loses the missing units in the way its customer chose in the order settings:

- Send the items that are available and cancel the rest. This is the usual setting.
- Cancel the whole order.

The customer gets an email, and the refund goes through the normal [refund approval](refund-and-notification-collaboration.md#refund-approval).

Administrators also keep the list of warehouse addresses for returned items. The stock count is not split by warehouse.

**Next, chapter 6:** [the customer orders and pays](checkout-and-payment-collaboration.md).
