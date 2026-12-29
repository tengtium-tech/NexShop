# Money, refunds and exchanges

Version 1.0 | December 2026 | Status: first version.

This page shows how the shop calculates every amount: the total of an order, a discount, what comes back after a cancellation or a return, and the price of an exchange. All amounts are in US dollars. The examples use real prices of the store.

## The total of an order

The total has three parts: the items, the delivery and the tax. Tax is 8% and is calculated for each item line, after any discount, and for the delivery, rounded to the nearest cent. It is an example, not a real tax calculation.

A customer orders one black Quillon Full Office keyboard and two Quillon Basic Wired mice, with standard delivery:

| Part | Price | Tax | Together |
| --- | --- | --- | --- |
| One keyboard at $39.00 | $39.00 | $3.12 | $42.12 |
| Two mice at $12.00 | $24.00 | $1.92 | $25.92 |
| Standard delivery | $5.00 | $0.40 | $5.40 |
| **Total** | **$68.00** | **$5.44** | **$73.44** |

The order keeps these prices. When the price of the keyboard changes tomorrow, this order does not change. The refund examples below start from this order.

## An order with offers

The store calculates in this order:

1. **Sale.** The price of a product on sale is lowered first.
2. **Free delivery.** If the items now cost at least the amount for free delivery, standard delivery is free. In the sample store, this amount is $75. After the coupon, at least $1.00 for the items must be left to pay. If not, the customer pays for the delivery.
3. **Coupon.** The discount is divided over the items by their price.
4. **Tax.** It is 8% of what is left for each item line, and of the delivery.

The same customer enters a coupon for 10% off. The items cost $63.00, so the discount is $6.30:

| Part | Price | Discount | Tax | Together |
| --- | --- | --- | --- | --- |
| One keyboard | $39.00 | -$3.90 | $2.81 | $37.91 |
| Two mice | $24.00 | -$2.40 | $1.73 | $23.33 |
| Standard delivery | $5.00 | | $0.40 | $5.40 |
| **Total** | **$68.00** | **-$6.30** | **$4.94** | **$66.64** |

If this customer cancels the keyboard, $37.91 comes back, because that is what was paid for it.

More rules for a coupon:

- **On a sale price:** a keyboard for $39.00 with 15% off costs $33.15 in the sale. A coupon for 15% takes off another $4.97, so the customer pays $28.18 before tax.
- **Never below zero:** a coupon for $20 on items for $12 takes off $12. The customer still pays for the delivery.
- **The minimum:** it is counted from the price of the items before the coupon, tax and delivery.
- **Free delivery with a code:** it takes off the $5.00 for standard delivery and its tax. The items keep their price.

## What comes back

The store calculates the refund from the prices of the order. Staff never type an amount.

| What happens | What the customer gets back | In the example |
| --- | --- | --- |
| The whole order is cancelled | Everything, with the delivery | $73.44 |
| The keyboard is cancelled | The keyboard and its tax | $42.12 |
| One of the two mice is cancelled | One mouse and its tax | $12.96 |
| The keyboard is cancelled first, and both mice later | The keyboard first. Then the mice and the delivery, because nothing is left to deliver | $42.12, then $31.32 |
| The keyboard is returned and passes the inspection | The keyboard and its tax, not the delivery | $42.12 |
| The keyboard is faulty | A free replacement, or the keyboard and its tax when it is out of stock | $0.00 or $42.12 |
| The parcel never arrived | A free replacement while the items are in stock, or everything with the delivery. The customer chooses | $0.00 or $73.44 |
| One mouse is missing from the parcel | A free replacement while it is in stock, or one mouse and its tax. The customer chooses | $0.00 or $12.96 |

When a line is cancelled in steps, the tax is divided so that the parts add up to exactly the tax that was paid.

Delivery that was free stays free when the customer cancels or returns a part. The store does not ask for it later.

## The price of an exchange

After the returned item passes the inspection, the store compares two amounts:

- **The credit:** what the customer paid for the old item, with its tax.
- **The cost:** today's normal price of the new option, minus the same discount that the customer had, with its tax. When the customer asks for the same option again, or for one with the same normal price, the cost is the same as the credit.

| Exchange | Credit | Cost | Result |
| --- | --- | --- | --- |
| Black keyboard for the same black keyboard | $42.12 | $42.12 | Nothing to pay |
| Black keyboard ($39.00) for the silver one ($42.00) | $42.12 | $45.36 | The customer pays $3.24 |
| Silver keyboard ($42.00) for the black one ($39.00) | $45.36 | $42.12 | The customer gets $3.24 back |

The discount of the first order counts for the new option too, so the customer pays only the difference. For example, a customer bought the black keyboard in a sale with 15% off:

| | Normal price | With 15% off | With tax |
| --- | --- | --- | --- |
| Black keyboard, already paid | $39.00 | $33.15 | $35.80 |
| Silver keyboard, wanted now | $42.00 | $35.70 | $38.56 |
| **The customer pays** | | | **$2.76** |

The delivery of the new item is free. The price is valid for 15 minutes, and after that the customer asks for a new one. The credit counts only inside this exchange. It is not store credit.

## How the money goes back

1. The store says what is owed and why.
2. One person prepares the refund.
3. A different administrator approves it.
4. The payment gateway sends the money back to the payment it came from.

## The money ledger

The store writes down each movement of money in one list, the money ledger. Only administrators see it.

| Movement | Amount |
| --- | --- |
| A payment is confirmed | + |
| The payment gateway reports its fee | - |
| A refund is complete | - |
| A refund that was complete fails later | + |
| A dispute is lost | - |
| A lost dispute is won after all | + |

An example: a customer pays $73.44, the gateway keeps a fee of $2.43, and a refund of $42.12 is sent. The ledger then has three lines, and together they are $28.89.

- **Nobody can change a line.** The database refuses to edit or delete it. A mistake is corrected with a new line. Only a reset of the sample data starts the ledger again.
- **The page checks itself.** It compares its lines with the payments, refunds and disputes in the store, for each payment gateway, and shows whether they match.
- **A fee can come later.** The amount comes from the payment gateway. Until then, the page shows how many fees are missing.

## Limits that protect the money

Three limits protect the shop and the customer:

- **Never twice.** The same cancellation, return or problem leads to one refund only.
- **Never too much.** All refunds of a payment together cannot be more than the payment.
- **Never another way.** The money goes back the way it was paid.

The [refund approval](../06-architecture/refund-and-notification-collaboration.md#refund-approval) chapter shows these steps in a picture.

## Limits to know

- The delivery price is not refunded for a faulty or wrong item.
- The extra payment of an exchange is a payment of its own. It cannot be refunded in the store.
- One exchange covers one item of an order, and a replacement cannot be returned or exchanged again.
- If an item was returned and its parcel is also reported missing, the store does not subtract one from the other. Staff check both requests before they approve money.
- The money ledger does not compare itself with the balance at the payment gateway. It also has no line for the fee of a dispute, or for a part of a fee that a gateway gives back with a refund.

**Next page:** [notification messages](06-notification-message-catalog.md), the emails that customers get.
