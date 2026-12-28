# Products, stock and the basket

Version 1.0 | December 2026 | Status: first version, as built.

*Chapter 5 of [the story](README.md#read-it-as-a-story): the customer finds a product and fills a basket.*

The customer types "wireless keyboards under $75", picks one and puts it in the basket. It feels like one thing, but two places do the work. Searching and the basket happen **in the customer's browser**. The products and the stock belong to **Ordering**.

![In the customer's browser, search gets the product list from Ordering, and the basket sends the chosen products to checkout. In Ordering, checkout asks the stock count if enough is left. An administrator enters new counts on the staff site. Fulfillment reports when a parcel left, which lowers the count.](images/basket.png)

## Products and search

The product list is a file that ships with Ordering. It holds names, options, prices and the first stock count. Changing a product or a price means releasing a new file; the staff site cannot do it.

The browser receives the whole list with live stock, and searches it there. A visitor can type a plain sentence such as "wireless keyboards under $75". The store turns it into filters for category, price, color and features, and matches the words that are left. The visitor can remove each filter, add others and sort the results.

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
| Returned item arrives | Nothing by itself. An administrator adds it if it can be sold again |

Two customers cannot buy the same last unit. Ordering checks the stock and saves the order as one step, one checkout at a time.

## Stock management

Only an administrator changes the count:

- **A delivery arrived.** The administrator enters how many units came in.
- **Someone counted the shelf.** The administrator enters the real number and must give a reason.

Each change is kept with the person, the time, the difference and the new count. If two people change the same count at once, the second one is asked to refresh.

### When a count finds too few units

A count can show fewer units than paid orders need. Units already promised as replacements are set aside first. Then the orders that were paid first keep theirs. Each later order loses the missing units in the way its customer chose in the order settings:

- Send the items that are available and cancel the rest. This is the usual setting.
- Cancel the whole order.

The customer gets an email, and the refund goes through the normal [refund approval](refund-and-notification-collaboration.md#refund-approval).

Administrators also keep the list of warehouse addresses for returned items. The stock count is not split by warehouse.

**Next, chapter 6:** [the customer orders and pays](checkout-and-payment-collaboration.md).
