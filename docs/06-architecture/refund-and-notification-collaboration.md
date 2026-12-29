# Refunds and notifications

Version 1.0 | December 2026 | Status: first version.

*Chapter 9 of [the story](README.md#read-it-as-a-story): the money goes back, and the customer gets an email.*

The customer sent the keyboard back, and it passed inspection. Now the store owes them money. This is the step where a mistake costs the most, so no single person can do it alone.

**Ordering** knows what is owed. **Payments** owns the refund. **Notifications** owns the emails and alerts.

## Refund approval

![1: a staff member prepares the refund in Payments. 2: Payments asks Ordering how much is owed. 3: a different administrator approves. 4: Payments sends the refund to the payment gateway, and the money goes back to the customer. 5: Payments sends a refunded event to the message broker. 6: the broker brings it to Ordering and Notifications. 7: Notifications writes an email, and the email service sends it to the customer.](images/refund.png)

Payments asks Ordering twice: once when the refund is prepared, and again when it is approved. If the item was replaced in the meantime, nothing is owed any more and the approval is refused.

| What is owed for | Amount |
| --- | --- |
| Cancelled units | Items and tax, plus delivery when nothing is left to send |
| Return, or a fault without a replacement | Items and tax |
| Exchange for a cheaper option | The difference |
| Confirmed delivery problem | Items and tax, plus delivery when the whole parcel is missing |

- The amount always comes from Ordering. Nobody types it in. It is what the customer really paid for the units, after a sale and a coupon.
- Only an administrator can approve, and never a refund they prepared themselves. The service checks this, not only the screen.
- A refusal needs a reason, and it is final in this version.
- Everything refunded for a payment can never be more than what was paid.

## When the answer is not clear

Payments sets the amount aside before it calls the payment gateway. If no clear answer comes back, the refund stays waiting, and Payments sends it again under the same number. It never makes a second refund: the gateway recognizes the number, or Payments first compares the amount that the gateway has already refunded. Where the services sleep when idle, this happens the next time Payments wakes.

A failed refund gives the amount back, so the total stays right. If the payment gateway first reports a refund as completed and later as failed, the order's refunded total is corrected too.

A completed refund is a line in the [money ledger](checkout-and-payment-collaboration.md#the-money-ledger). If it fails later, a second line brings the money back. The first line stays.

## Disputes

A customer can ask their bank, or the payment gateway, to take a payment back. Payments records it and shows it to administrators with the order. One payment gateway sends a message about it. Payments asks another one every five minutes. The third one reports no disputes to NexShop.

Administrators can answer in two ways:

- **Send the tracking number.** Payments asks Fulfillment for the parcels that a shipper has, and sends their tracking numbers to the payment gateway as proof.
- **Refund the customer.** One administrator asks, and a different one approves, like for every refund. The approval is saved before the payment gateway is asked. If the gateway refuses, the request waits again.

A lost dispute is a line in the money ledger, and Payments sends the event DisputeLost, saved together with that line. When the whole payment is lost, Ordering cancels everything that the shipper does not have yet, so nobody sends a parcel that was already paid back. It asks Fulfillment first, like for every cancellation. Payments counts the lost money as gone, so it can never be refunded a second time.

## Emails to customers

Notifications listens to the events of the other services and writes one email for each of these moments:

- Order recorded
- Payment verified, also for the difference of an exchange
- Order closed, because the payment was declined or not made in time
- Units cancelled, also when the store ran out of stock
- Parcel handed over, also for a replacement
- Delivery recorded, also for a replacement
- Refund completed

Notifications asks Ordering for the name, address and items when it writes the email, because events carry no personal data.

- The email is saved first and sent after that. If the email service is down, the email waits. It is tried again for about a day, with longer pauses. Where the service sleeps when idle, it tries again when it wakes.
- An administrator can choose another email service. The waiting emails then go through that one. An email that still failed after a day is on a list, with a "Send again" button.
- Once an email is sent, its text is deleted. The customer has it.
- The same event a second time does not write a second email.
- A customer can switch order emails off. The order page still shows everything. Emails that were skipped are not sent later.
- Emails to sample addresses never leave the store.

A problem with an email never stops an order, a parcel or a refund.

## Alerts to staff

When alerts are switched on, Notifications asks every service for its problems every five minutes. It sends an email, and a text message if one is set up, when a problem starts and again when it is solved. Examples are a service that does not answer, a message that could not be handled, and a new dispute. The email and the text are saved and tried again like every other message. Without an address for alerts, they stay off. The five-minute check needs a place where Notifications stays on. Where it sleeps when idle, alerts can come late or not at all.

**Next, chapter 10:** [a message gets lost or arrives twice, and nothing breaks](messaging-reliability-and-recovery.md).
