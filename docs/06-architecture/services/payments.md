# Payments service

Version 1.0 | December 2026 | Status: first version.

Payments knows if money really arrived, and if it really went back. It is the only service that talks to the payment gateways. All payments in the store are test payments.

The business rules are in [checkout and payments](../../03-domains/05-checkout-and-payments.md) and [cancellation and refunds](../../03-domains/07-cancellation-and-refunds.md).

## What it decides

| Payments decides | It leaves to others |
| --- | --- |
| If a payment is verified, declined or too late | How much an order costs. Ordering gives the amount |
| If there is still enough left on a payment to refund | How much is owed, and why. Ordering answers that |
| If a refund has the approval of a second person | The card details. The customer types them on the gateway's own form |
| Which gateway takes new payments | Who wins a dispute. The bank or the gateway decides |

## What it keeps

| Record | What it is |
| --- | --- |
| Payment | One payment for one order, or for the price difference of an exchange |
| Refund | Money on its way back, or already back |
| Refund proposal | A refund that staff prepared, with the decision about it |
| Dispute | A customer asked the bank to take the money back |
| Dispute answer | The tracking numbers that were sent, or the refund that was asked for, and who approved it |
| Ledger line | One movement of money. Lines are only added |
| Gateway fee | What the gateway kept from a payment |
| Gateway switch | Who changed the payment gateway, when and why |
| Outside message | A message to or from a gateway, without secrets |

## What it can be asked

**For the other services**

| Request | What it does | Who |
| --- | --- | --- |
| `POST /payments` | Starts the payment of an order. The same order again gives the same payment | Service |
| `GET /payments/{id}` | Tells how a payment stands | Service |
| `POST /payments/{id}/refunds` | Refunds a part of a payment | Service |
| `POST /payment-providers` | Tells which gateway took each payment | Service |
| `GET /payment-gateways/current` | Tells which gateway takes new payments, for the AI chat | Service |
| `GET /refund-prepared/{kind}/{id}` | Tells if a refund is already prepared, so that no replacement is sent as well | Service |

**Staff work**

| Request | What it does | Who |
| --- | --- | --- |
| `GET /refund-proposals` | Lists the newest 500 prepared refunds | Staff |
| `POST /refund-proposals` | Prepares a refund | Staff |
| `POST /refund-proposals/{id}/decision` | Approves or declines it | Administrator, but not the one who prepared it |
| `POST /paid-with` | Shows how orders were paid, up to 500 at a time | Staff |
| `GET /disputes` | Lists the newest 100 disputes with their answers | Administrator |
| `POST /disputes/{id}/tracking` | Sends the tracking numbers of the order to the gateway | Administrator |
| `POST /disputes/{id}/refund` | Asks to give the disputed money back | Administrator |
| `POST /disputes/{id}/refund/decision` | Approves or declines it | Administrator, but only a different one can approve |
| `GET /money-ledger` | Shows the newest 500 lines and the totals | Administrator |
| `GET /payment-gateways`, `POST /payment-gateways/switches` | Shows the gateways, and chooses one for new payments | Administrator |

**From outside**

| Request | What it does | Who |
| --- | --- | --- |
| `POST /provider-callbacks/{provider}` | Takes the message of a gateway, such as "paid" or "refunded" | Outside company |

## Events

| Sends | When |
| --- | --- |
| PaymentVerified | The gateway confirms the full amount |
| PaymentDeclined | The gateway refuses, or 15 minutes are over |
| RefundCompleted | The gateway confirms the refund |
| RefundFailed | The refund did not work, also when it looked complete before |
| DisputeLost | The customer got the money back through a dispute |

Payments receives no events. Ordering asks it directly to start a payment, because the customer waits for the answer.

## What it always protects

- **One order, one payment.** The database refuses a second one that is open or paid. Only for the difference of an exchange can a new payment follow a declined one, after the declined one is closed at the gateway.
- **Only the gateway can say "paid".** The customer's browser cannot.
- **The amount must match.** A payment with a different amount or currency is not accepted.
- **Refunds never pass the payment.** The amount is reserved before the gateway is asked, so two refunds at once cannot both take the same money. What a lost dispute gave back counts as gone.
- **One reason, one refund.** A cancellation, a case or a delivery problem can be refunded only once. The same request again sends no second refund.
- **Two people for every refund.** Payments asks Ordering again if the money is still owed, just before it goes back.
- **The ledger explains every cent.** Payment, fee, refund and lost dispute are lines of their own. The database refuses to change or remove a line.
- **A payment stays with its gateway.** After a switch, older payments are still checked and refunded where they were made.

## Work in the background

One job runs every few seconds. Only one copy of the service does it at a time.

| Job | How often |
| --- | --- |
| Ask the gateway about payments without a result, also declined ones that could still be paid | Every 20 seconds for the first ten minutes, then every hour for about a day |
| Close payments that are older than 15 minutes | In every round. If the customer paid in the last moment, the payment counts |
| Send refunds again that have no result | After 30 seconds, and then in every round. One of the gateways is asked every ten minutes |
| Ask what the gateway kept as its fee | Up to 12 times: a few times at once, then every six hours |
| Ask the gateway that sends no messages about disputes for new and changed ones | Every five minutes |

The extra payment of an exchange is not closed after 15 minutes, because nothing is held for it.

## When something fails

| What happens | What Payments does |
| --- | --- |
| The message of the gateway never arrives | The job above asks the gateway and finds the result |
| The message arrives twice, or in the wrong order | It has no second effect. A later "declined" does not undo "paid" |
| The gateway does not answer when a refund is sent | The refund waits and is sent again with the same number, so the money goes back once |
| A refund waits for more than an hour | It is on the list of problems, and in an alert when alerts are on |
| A dispute needs an answer | The same |

## Limits

- A dispute about a part of a payment does not change the order or the stock. Staff decide what to do.
- The tracking number is the only proof that NexShop sends for a dispute. Other proof is sent on the gateway's website.
- A refund that was not approved cannot be prepared again on the staff site.
- The ledger is a list of movements, not a full bookkeeping system.

**Next page:** [Fulfillment](fulfillment.md).
