# Returns, exchanges and delivery problems

Version 1.0 | December 2026 | Status: first version.

*Chapter 8 of [the story](README.md#read-it-as-a-story): something is wrong, or the customer wants something else.*

The keyboard arrived, but the customer wanted the white one. Or a key does not work. Or the parcel never came at all. There are two paths, and both end the same way: a new parcel or a refund.

![Two paths. The item goes back: staff approve, the item is sent back, and staff inspect it. The parcel has a problem: staff investigate, and when the problem is confirmed the customer chooses. Both paths end in a new parcel, or in a refund that waits for approval.](images/aftersales.png)

- **The item goes back.** Ordering owns returns, exchanges and fault reports.
- **The parcel has a problem.** Fulfillment owns the report, because it knows what happened to the parcel. Ordering then gives the replacement or the refund.

## What a customer can ask for

| Request | When | Result |
| --- | --- | --- |
| Return | Within 30 days after delivery | Refund of the items and their tax |
| Exchange | Within 30 days after delivery | Another option of the same product, or the same one again |
| Fault report | Within 30 days after delivery | Free replacement, or a refund when the item is out of stock |
| Delivery problem | Within 30 days after delivery, or 60 days after handover when no delivery is recorded | Free replacement or a refund, as the customer chooses |

The same unit cannot be cancelled, returned or exchanged twice.

## Sending an item back

| Step | Who does it | If the answer is no |
| --- | --- | --- |
| Requested | The customer | |
| Authorized | Staff | Not authorized, and the customer is told why |
| Sent back | The customer drops it off, or a courier collects it | |
| Received | Staff | |
| Inspected | Staff | Failed, and the customer is told why |

- When staff approve, they choose how the item comes back. The customer drops it off for a chosen warehouse, or the shipper that brought the order collects it.
- The customer has 14 days to send it. For a drop-off, the customer enters the receipt number and staff confirm it. For a pickup, the courier records it.
- Every step keeps the person, the time, the evidence and any note. A refusal always tells the customer why.

At the inspection, staff can tick "Put back in stock". It is off at the start, so nothing goes back by accident, and it is not possible for a fault. The units are then for sale again, with a line in the [stock history](catalog-basket-and-management-collaboration.md#stock-management).

No step moves money. A return that passed inspection waits for the [refund approval](refund-and-notification-collaboration.md#refund-approval).

## Fault reports

A fault report is for an item that is defective, damaged or not the one that was ordered. The customer describes the problem, and the item goes through the same steps.

- If the item is in stock, the customer gets a free replacement. Staff cannot choose a refund then.
- If it is out of stock, the customer gets a refund.
- Stock is checked again when the inspection passes, because it can change while the item travels.
- If stock comes back before a refund is prepared, staff can still send a replacement.

## Exchanges

1. The returned item passes inspection.
2. The customer asks for the price. It stays valid for 15 minutes.
3. The customer accepts it.

| New option | What happens |
| --- | --- |
| Has the same normal price, or is the same option | The new parcel is made at once |
| Costs more | The customer pays the difference as a separate payment, then the parcel is made |
| Costs less | The parcel is made at once, and the difference waits for refund approval |

Only the difference between the two options counts. If the customer bought the old one with a sale or a coupon, the new one gets the same discount, also when the sale is over. The [domain page](../03-domains/08-returns-and-exchanges.md#the-price) has examples.

If the payment of the difference is declined, the exchange stays open and the customer can try again with a new payment. Payments first closes the declined one at the gateway, so nobody pays twice.

Stock is checked when the price is given, but not held.

## Delivery problems

The customer can report that a parcel has not arrived, that it was recorded as delivered but never received, or that units are missing. Fulfillment checks that the report fits what the delivery record says.

Staff look at the evidence and record whether the problem is confirmed. Only then can the customer choose:

- **Replacement**, when the units are in stock.
- **Refund.** If the whole parcel is missing, the delivery price is refunded too. If only some units are missing, it is not.

## Replacement parcels

Every replacement and exchange is a new parcel with its own reference, such as the order number followed by `-P1`. It goes through the same packing, handover and delivery steps. The first parcel's history stays as it was, and the customer sees both on the order page.

**Next, chapter 9:** [the money goes back, and the customer gets an email](refund-and-notification-collaboration.md).
