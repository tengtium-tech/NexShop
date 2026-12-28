# Checkout and payment

Version 1.0 | December 2026 | Status: first version, as built.

*Chapter 6 of [the story](README.md#read-it-as-a-story): the customer orders and pays.*

The keyboard is in the basket and the customer presses the order button. In the next moments the store must do two things right: sell the keyboard only once, and take the money only once.

**Ordering** owns the order and its prices. **Payments** owns the payment and talks to the payment gateways. Every payment is a test, so no real money moves.

## The normal path

![The customer orders in the customer store. 1: the store sends the order to Ordering. 2: Ordering asks Fulfillment for the delivery price. 3: Ordering asks Payments to start the payment. 4: Payments creates it at the payment gateway. 5: the customer pays the gateway. 6: the result goes to Payments. 7: Payments sends a paid event to the message broker. 8: the broker brings it to Ordering and Notifications. 9: Ordering sends a ready event. 10: the broker brings it to Fulfillment, which packs the parcel.](images/checkout.png)

| Step | What happens |
| --- | --- |
| 1, 2 | Ordering gets the order, and Fulfillment checks the address and gives the delivery price. Then Ordering checks the stock and saves the order |
| 3, 4 | Ordering asks Payments to start the payment, and Payments creates it at the payment gateway |
| 5, 6 | The customer pays, and the gateway sends the signed result to Payments |
| 7, 8 | Payments announces that the order is paid. Ordering marks it as paid, and Notifications emails the customer |
| 9, 10 | Ordering announces that the order is ready, and Fulfillment creates the packing work |

Solid lines are direct requests. Dashed lines are events, and nobody waits for them.

The browser sends only product codes, quantities, the address, and the delivery service. Ordering takes the prices from its own product list, asks Fulfillment for the delivery price, and adds the tax.

| Part of the total | In this version |
| --- | --- |
| Items | Up to 20 different products, 1 to 10 units of each |
| Delivery | Fixed sample prices: standard $5.00, express $14.00 |
| Tax | A flat 8% as an example, not a real tax calculation |

## One order, one payment

- Every checkout carries its own operation number. Sending it again returns the same order.
- An order has one payment. Opening the payment page again continues that payment and does not start a second one.
- Payments saves the payment before it calls the payment gateway, so a lost answer can be found later.
- The result must match the saved amount and currency, or it is refused.
- A new state and its event are saved together, so the event cannot be lost.

## How the result arrives

Payments learns the result in two ways. Both are recorded in the same way, so it does not matter which one comes first.

1. **The payment gateway sends a message.** It is used only when its signature is valid.
2. **Payments asks.** It asks the gateway each time the customer opens the payment again. It also checks waiting payments by itself:

| Where the services | Payments checks |
| --- | --- |
| Stay on | About every 20 seconds for the first ten minutes, then every hour for about a day |
| Sleep when idle | When the customer opens the page of the unpaid order, and when the hourly scheduler wakes Payments |

The browser never decides that an order is paid.

## When it does not go well

| Situation | What happens |
| --- | --- |
| Not enough stock | No order is made. The customer sees how many are left |
| Payment service does not answer | The order is saved. The customer can try to pay again and is not charged twice |
| Payment declined | The order closes and the units are free again |
| Not paid within 15 minutes | At its next check, Payments cancels the payment and the order closes. The units are free again then, and after 20 minutes at the latest |
| Paid at the last moment | The payment gateway decides. If it was paid, the order is paid |
| Declined first, but the payment gateway later says paid | The payment is recorded as paid. The order is already closed, so a person must check it |
| The same result arrives twice | The second one changes nothing |

A closed order is not opened again. The customer starts a new checkout.

## Choosing the payment gateway

An administrator chooses the payment gateway for new payments. Each payment remembers its own gateway, so older payments and their refunds stay where they started.

**Next, chapter 7:** [the parcel is packed and travels, or the customer cancels](fulfillment-and-cancellation-collaboration.md).
