# Packing, delivery and cancellation

Version 1.0 | December 2026 | Status: first version.

*Chapter 7 of [the story](README.md#read-it-as-a-story): the parcel is packed and travels, or the customer cancels.*

The keyboard is paid. Now it has to leave the shelf, get into a box and reach the customer's door. **Fulfillment** owns that trip. **Ordering** still owns the order, so when a customer wants to cancel, both services must agree on one question: where is the parcel right now?

## Parcel steps

![The trip of a parcel. In the warehouse: waiting, packing, labeled, handed over. At handover the shipper gives a tracking number. With the courier: accepted, out for delivery, delivered. After a failed attempt the courier tries again, or brings the parcel back to the warehouse, where it is labeled and can be handed over again. The customer can confirm that it arrived.](images/parcel.png)

1. Ordering announces a paid order. Fulfillment asks Ordering for the name and address, because events carry no personal data.
2. Staff pack the parcel and make the label.
3. At handover, staff choose a shipper or keep the administrator's usual one. Fulfillment registers the test parcel there and gets a tracking number.
4. The courier of that shipper accepts the parcel, takes it out and records the delivery.

Steps happen in order. If two people record the same step at once, the second one is asked to refresh. Fulfillment announces packing, handover, the courier's steps and delivery, so the order page always shows where the parcel is.

## Tracking

- The customer sees the shipper, the tracking number and the steps on the order page. The tracking page asks the shipper when it opens, and keeps the answer for one minute.
- Shippers can also send updates. They are used only when their signature or secret token is valid.
- An update from a shipper changes the tracking status only. The courier's own record is what makes an order delivered.
- After delivery, the customer can confirm that the order arrived.

## Cancellation

A customer can cancel a whole order, one item or some units, as long as the order is paid and has not left the warehouse.

![A customer asks to cancel. Ordering asks Fulfillment where the parcel is. Not packed yet: cancelled at once, and the refund waits for approval. Being packed: staff decide. If they say yes it is cancelled, if they say no the order continues. Already left: not possible, but the customer can return it after delivery.](images/cancel.png)

Ordering asks Fulfillment where the parcel is at that moment. Fulfillment uses the same check for packing and for cancelling, so a unit cannot be packed and cancelled at the same time.

- Ordering sends the units that should stay in the parcel, not the ones to remove. Sending the request again changes nothing.
- If the parcel is handed over while staff are deciding, the approval is refused.
- The delivery price is refunded only when nothing is left to send. Free delivery stays free when a part is cancelled.
- A cancelled unit gives back what was really paid for it, after a sale and a coupon. The use of the coupon does not come back.
- An unpaid order cannot be cancelled by the customer. It closes by itself after 15 minutes.

The money goes back only after the [refund approval](refund-and-notification-collaboration.md#refund-approval).

**Next, chapter 8:** [something is wrong, or the customer wants something else](returns-exchanges-and-delivery-collaboration.md).
