# Ordering service

Version 1.0 | December 2026 | Status: first version.

Ordering is the biggest service. It has the products, the stock, the offers and the orders, and it decides what a customer gets back. These belong together, because one sale changes all of them in the same moment.

The business rules are in [catalog and inventory](../../03-domains/03-catalog-and-inventory.md), [checkout and payments](../../03-domains/05-checkout-and-payments.md), [cancellation and refunds](../../03-domains/07-cancellation-and-refunds.md) and [returns and exchanges](../../03-domains/08-returns-and-exchanges.md).

## What it decides

| Ordering decides | It leaves to others |
| --- | --- |
| Which products are sold, and how many are left | The search words and the basket. They stay in the customer's browser |
| The price, the discount, the tax and the total | The price of a delivery. Fulfillment gives it |
| If an order is accepted | If the money arrived. Payments knows that |
| If units can be cancelled or returned | If a parcel is already packed. Fulfillment knows that |
| How much money is owed for a cancellation or a return | The approval and the refund itself. Payments does both |

## What it keeps

| Group | Records |
| --- | --- |
| Orders | Order, order line, discount of a line, discount on the delivery, what the courier did last, the customer's word that the parcel arrived |
| Stock | Stock level, stock movement, warehouse |
| Offers | Sale, units sold in a sale, coupon, use of a coupon, change of a coupon, free delivery offer |
| Cancelled units | Cancellation, decision of the staff |
| Returns, exchanges and faults | Case, step of a case, way back to the warehouse |
| What the customer gets instead | Remedy: a replacement, a refund or an exchange |
| Customer's choice | What to do when something runs out of stock |

The products and their normal prices are a file that comes with the service. There is no page to change them.

## What it can be asked

**Shop**

| Request | What it does | Who |
| --- | --- | --- |
| `GET /catalog` | Gives every product with today's price and the units that can be sold | Everybody |
| `GET /catalog/search` | Finds products by words, category and highest price. The AI chat uses it | Everybody |
| `GET /products` | Gives every option on its own line, for the basket and checkout | Everybody |
| `GET /coupon-offers` | Lists the coupons that administrators show to all customers | Everybody |
| `GET /free-delivery` | Gives the amount from which delivery is free now | Everybody |

**Order**

| Request | What it does | Who |
| --- | --- | --- |
| `POST /coupon-checks` | Tells what a coupon would give for this basket. It uses nothing up | Customer |
| `POST /purchases` | Places the order and starts the payment | Customer |
| `POST /orders/{id}/payment` | Opens the payment of an unpaid order again | Customer |
| `GET /orders`, `GET /orders/{id}` | Shows the newest 50 orders, or one order | Customer |
| `POST /orders/{id}/receipt-confirmation` | Records that the customer has the parcel | Customer |
| `GET /order-settings`, `PUT /order-settings` | Shows or changes the choice for items that run out of stock | Customer |

**Change your mind, or report a problem**

| Request | What it does | Who |
| --- | --- | --- |
| `POST /orders/{id}/cancellations` | Cancels units, or asks staff when packing has started | Customer |
| `POST /orders/{id}/after-sales-cases` | Asks for a return, an exchange or a check of a faulty item | Customer |
| `POST /orders/{id}/after-sales-cases/{caseId}/drop-off` | Records the receipt when the customer brings the item to the shipper | Customer |
| `POST /orders/{id}/after-sales-cases/{caseId}/quote` | Gives the price difference of an exchange | Customer |
| `POST /orders/{id}/after-sales-cases/{caseId}/quote/acceptance` | Accepts it, and starts the extra payment when there is one | Customer |
| `POST /orders/{id}/delivery-remedies` | Chooses a replacement or a refund after a confirmed delivery problem | Customer |
| `GET /orders/{id}/remedies` | Shows the replacements and refunds of this order | Customer |

**Staff work**

| Request | What it does | Who |
| --- | --- | --- |
| `GET /store-overview` | Gives the numbers of the dashboard | Staff |
| `GET /order-lookup`, `GET /customers`, `GET /customers/{id}` | Finds an order or a customer | Staff |
| `GET /cancellation-reviews`, `POST /cancellations/{id}/decision` | Lists the cancellations that need a decision, and records it | Staff |
| `GET /after-sales-cases`, `POST /after-sales-cases/{id}/steps` | Lists the cases, and records a step such as the inspection | Staff |
| `POST /after-sales-cases/{id}/warehouse` | Chooses where the item goes back to | Staff |
| `POST /after-sales-cases/{id}/replacement` | Sends a free replacement for a faulty item | Staff |
| `GET /refund-candidates` | Lists what is owed to customers | Staff |
| `GET /courier/pickups`, `POST /courier/pickups/{id}/collection` | Lists the returns to collect, and records a collection | Courier |

**Stock and offers**

| Request | What it does | Who |
| --- | --- | --- |
| `GET /stock`, `GET /stock-movements` | Shows the stock and its history | Administrator |
| `POST /stock/{sku}/receipts` | Adds new units | Administrator |
| `POST /stock/{sku}/counts` | Records what was counted on the shelf | Administrator |
| `GET /warehouses` | Lists the warehouses for returns | Staff |
| `POST /warehouses`, `PUT /warehouses/{id}`, `DELETE /warehouses/{id}` | Adds, changes or removes one | Administrator |
| `GET /sales`, `GET /coupons`, `GET /free-delivery/offers` | Lists the offers | Staff |
| `POST /sales`, `POST /sales/{id}/end` | Starts a sale, or ends it early | Administrator |
| `POST /coupons`, `PUT /coupons/{id}`, `POST /coupons/{id}/end` | Makes, changes or ends a coupon | Administrator |
| `POST /free-delivery/offers` | Sets a new free delivery offer, or switches it off | Administrator |

**For the other services**

| Request | What it does | Who |
| --- | --- | --- |
| `GET /order-details/{id}`, `GET /replacement-details/{id}` | Gives the name, address and items of a parcel or an email | Service |
| `POST /order-references` | Gives the order numbers that people know | Service |
| `GET /refund-eligibility/{kind}/{id}` | Answers how much is owed for this cancellation, case or problem | Service |

## Events

| Sends | When |
| --- | --- |
| PurchaseAccepted | The order is saved and waits for the payment |
| PurchaseReady | The payment is verified, so the parcel can be packed |
| PurchaseClosedAfterDecline | The payment was declined, or the time was over |
| CancellationCommitted | A cancellation is final |
| ReplacementReady | A replacement can be packed |

| Receives | What it does |
| --- | --- |
| PaymentVerified | Checks the amount, marks the order as paid and sends PurchaseReady. For the difference of an exchange, it sends the new item |
| PaymentDeclined | Closes the order. For the difference of an exchange, the customer can try again. A late "declined" never undoes a payment that was verified |
| RefundCompleted, RefundFailed | Shows the result on the order, and on the cancellation or case that it was for |
| DisputeLost | When the whole payment is lost, cancels everything that the shipper does not have yet |
| PackingStarted, CourierStepRecorded, DeliveryRecorded | Moves the order or the replacement forward. An old message never undoes a newer step |
| ParcelHandedOver | Also takes the units off the stock |

## What it always protects

- **Every amount comes from the service.** The browser sends the total that the customer saw. If it is different now, the order is refused, and the customer sees the new total first.
- **The last unit is sold once.** The stock, the units of a flash sale and the uses of a coupon are checked and saved together with the order. One order at a time passes this point, also when several copies of the service run.
- **One click, one order.** The page sends an operation number with the order. The same number again gives the same order. The same number for a different basket is refused.
- **A unit has one end.** It cannot be cancelled twice, or cancelled and returned, or refunded and replaced.
- **The stock history only grows.** The database refuses to change or remove a line.
- **An order keeps its prices.** A sale or a coupon that changes later does not change it.

## Work in the background

Ordering sends its saved events and receives those of Payments and Fulfillment. It has no timer of its own: a sale starts and ends by its date, and Payments tells Ordering when the time to pay is over.

A shelf count can find fewer units than paid orders need. Ordering then settles this at once. Orders that were paid first keep their units. The others lose them in the way that each customer chose: only the missing item, or the whole order.

## When something fails

| What happens | What Ordering does |
| --- | --- |
| Payments does not answer after the order is saved | The order stays, unpaid. The customer opens the payment again from the order page |
| Fulfillment does not answer | An order cannot be placed, because the price of the delivery is missing. A cancellation has to wait too |
| Two people change the same order | The second one is asked to look again. Nothing is overwritten |
| A payment arrives for an order that is already closed | The event is set aside for a person. It is not hidden |

## Limits

- An unpaid order cannot be cancelled. It closes by itself when the time to pay is over.
- All warehouses share one stock number. A warehouse is only the address for returns.
- The staff lists show the newest entries, and a search on the page looks only through those.

**Next page:** [Payments](payments.md).
