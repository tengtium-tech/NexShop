# Cancellation and refunds

Version 1.0 | December 2026 | Status: first version.

This page has two parts. **Cancelling** takes units out of an order before the parcel leaves. **Refunding** sends money back, after a cancellation or for another reason.

They are two different things. An order can be cancelled today, and the money can come back tomorrow. The [Ordering](../06-architecture/services/ordering.md) service knows what is cancelled and what is owed. The [Payments](../06-architecture/services/payments.md) service sends the money.

- [When a customer can cancel](#when-a-customer-can-cancel)
- [Cancelling before packing](#cancelling-before-packing)
- [Cancelling after packing started](#cancelling-after-packing-started)
- [When the store cancels](#when-the-store-cancels)
- [What comes back](#what-comes-back)
- [Two people for every refund](#two-people-for-every-refund)
- [How the money goes back](#how-the-money-goes-back)
- [The model](#the-model)
- [Requirements](#requirements), [workflows](#workflows) and [test cases](#test-cases)
- [What the store does not do](#what-the-store-does-not-do)

## When a customer can cancel

| The order is | What the customer can do |
| --- | --- |
| Not paid | Nothing to do. It closes by itself after [15 minutes](05-checkout-and-payments.md#the-fifteen-minutes) |
| Paid, not packed yet | Cancel. It happens at once |
| Being packed, or ready for the shipper | Ask to cancel. Staff decide |
| With the shipper | Not possible. The customer can [return](08-returns-and-exchanges.md) it after the delivery |

A customer can cancel the whole order, one item, or some units of an item. The rest of the order continues, with the same prices. Only the owner of the order can cancel it. Knowing the order number is not enough.

If a parcel does not arrive, this is not a cancellation. The customer [reports it](06-shipping-and-fulfillment.md#when-a-parcel-does-not-arrive).

## Cancelling before packing

1. The customer opens the order, chooses the units, and can write a reason.
2. Ordering asks Fulfillment if the units can still come out of the parcel.
3. Fulfillment takes them out. The units are cancelled.
4. The units can be sold again at once.
5. The customer gets an email. The refund waits for approval.

The page can be old. A customer sees "Packing has not started", but staff started a second ago. So the answer in step 3 decides, not the page. If packing has started, the request goes to staff.

A cancelled unit cannot be brought back. The customer orders it again.

## Cancelling after packing started

The request waits for staff. Nothing is cancelled yet, and the customer sees that it waits.

| Staff decide | What happens |
| --- | --- |
| Yes | The units are taken out of the parcel and cancelled. The refund waits for approval |
| No | A reason is needed, and the customer sees it. The order continues |

- Operations staff and administrators can decide. One decision is final.
- **The request does not stop the parcel.** If the parcel leaves while the request waits, staff cannot say yes any more. They say no, and the customer can return the items.
- Saying yes to a cancellation does not approve the refund. That is another step, and [two people](#two-people-for-every-refund) are needed for it.

## When the store cancels

Sometimes a stock count finds fewer units than the paid orders need. Then the store cannot send every order.

1. Replacements that were promised come first.
2. After that, the order that was paid first gets its units first.
3. For an order that is short, the setting of the customer decides: send the rest, or cancel the whole order. Without a choice, the store sends the rest.
4. The missing units are cancelled, with the reason. The refund is approved like any other.

See [products and stock](03-catalog-and-inventory.md) for the count.

The store also cancels when the customer got the whole payment back through a [dispute](05-checkout-and-payments.md#disputes). Everything that the shipper does not have yet is cancelled, also when it is already packed. The refund of this cancellation is complete at once, because the money is already back.

## What comes back

The amount always comes from the prices of the order, never from today's prices. It is what the customer really paid, after a sale and a coupon. Nobody types it in.

| Reason | Items and their tax | Delivery and its tax |
| --- | --- | --- |
| The whole order is cancelled | All units | Yes |
| A part is cancelled | The cancelled units | No. Yes, with the cancellation that leaves nothing to send |
| A return passes the inspection | The returned units | No |
| A faulty item, and no replacement in stock | The faulty units | No |
| A whole parcel is lost, and the customer chooses a refund | All units | Yes |
| Some units are missing, and the customer chooses a refund | The missing units | No |
| An exchange for a cheaper option | The difference | No |

There is no fee for cancelling.

An example: one keyboard for $39.00, two mice for $12.00 each, and delivery for $5.00. With 8% tax, the customer paid $73.44.

| The customer cancels | Refund |
| --- | --- |
| The keyboard | $42.12 |
| Later, both mice | $31.32, with the delivery, because nothing is left to send |
| **Together** | **$73.44**, exactly what was paid |

If a line is cancelled in steps, its price and its tax are divided so that the parts are never more than what was paid. The [money page](../02-business/05-money-allocation-and-cancellation-policies.md) has more examples.

### Discounts after a cancellation

| Discount | What happens |
| --- | --- |
| A sale | The other units keep their sale price |
| A coupon | Each item gives back what was paid for it, after its part of the discount. The rest of the order keeps its part, also when it is now below the minimum of the coupon |
| A coupon that paid for the units completely | The units are cancelled, but no refund is prepared, because nothing was paid for them |
| Free delivery | It stays free, also when the rest is now below the amount |
| The use of a coupon, and units of a flash sale | They stay used. The customer does not get them back |

## Two people for every refund

| Step | Who |
| --- | --- |
| Prepare the refund | Operations staff or an administrator |
| Approve or decline it | A **different** administrator |

- Ordering is asked twice what is owed: when the refund is prepared, and again when it is approved. If nothing is owed any more, for example because a replacement was sent, the approval is refused.
- To decline, a reason is needed. The reason is for staff.
- The service checks all this, not only the page.
- The customer sees the amount and the state of the refund, but not who worked on it.

No refund is sent without these two people, also after a technical problem. If a payment comes [too late](05-checkout-and-payments.md#when-a-payment-comes-too-late), a person looks at it.

## How the money goes back

The money goes back to the payment it came from, and to the same card or account. The customer cannot give another one. There is no store credit.

1. Payments sets the amount aside. So two refunds at the same time cannot be more than the payment.
2. Payments asks the payment gateway to send the money.
3. The gateway answers.

| The answer | What happens |
| --- | --- |
| Sent | The refund is completed. The order shows it, and the customer gets an email |
| Refused | The refund failed. The amount is free again |
| Not finished yet, or no clear answer | The refund stays open. Payments asks again with the same number |

One gateway does not recognize a repeated refund. There, Payments first compares how much the gateway has already refunded with its own record. If the money was already sent, the refund is completed and not sent again. If the two amounts do not explain each other, nothing is sent, and a person looks at it.

An approved refund is not a completed refund. Only the answer of the gateway completes it. If a refund is still open after one hour, administrators get an alert.

If a gateway first says "sent" and later "failed", the refunded total of the order is corrected.

A completed refund is also a line in the [money ledger](05-checkout-and-payments.md#the-money-ledger), with a minus. If it fails later, a second line puts the amount back. The first line stays.

## The model

The [domain model](01-domain-model.md) explains the patterns. This part shows how they look in this domain.

### Who knows what

| Question | Who answers |
| --- | --- |
| Can the units still come out of the parcel? | Fulfillment |
| What is cancelled, and what is owed for it? | Ordering |
| Is there enough left in the payment? Was the money sent? | Payments |

No service keeps a copy of the answer of another one to decide with. It asks at the moment when it matters.

### The records

| Record | Service | Kind | What it holds |
| --- | --- | --- | --- |
| **Cancellation** | Ordering | Entity inside the order | The units, the reason, and the refund: items, tax and delivery apart |
| **Cancelled units** | Ordering | Value | Which line and how many. They never change after the request |
| **Decision** | Ordering | Entity inside the cancellation | Yes or no, the note, who and when |
| **Refund proposal** | Payments | Entity, a root of its own | What it is for, the amount, who prepared it, who decided |
| **Refund** | Payments | Entity | The amount, the state, and the number that the gateway sees |

**A cancellation is a new record, not a change.** The lines of the order stay as they were bought. What is left is worked out: bought units minus cancelled units. So the history is always complete.

**The proposal and the refund are two records.** The proposal is a decision of people. The refund is a fact about money. An approval can be there while the money is still on the way.

### One name for one debt

Everything that is owed has a name, for example `cancellation:` or `case:` with the number of the record. This name travels the whole way:

1. Ordering uses it to say what is owed.
2. The proposal is unique by this name, so nobody can prepare the same refund twice.
3. The refund uses the name as its **operation number**. The same number again gives the same refund, not a second one.
4. When the refund is completed, the name in the event tells Ordering which record is settled.

### Rules that always hold

| Rule | What protects it |
| --- | --- |
| A unit is never cancelled twice | Units that are cancelled or waiting for staff do not count as left. The cancellations of an order have a running number, which is unique |
| A unit is not packed and cancelled at the same moment | Fulfillment decides, and both change the same parcel |
| Pressing the button twice cancels once | Each request has its own operation number |
| A request has one decision | The decision is unique for the cancellation |
| Nobody approves their own refund | Payments compares the two people |
| All refunds together are never more than the payment | The amount is set aside first. The payment has a version, so two refunds cannot use the same money |
| A refund is never sent twice, also when an answer is lost | The gateway recognizes the repeated number, or its refunded total is compared first |

### Events

| Event | From | What happens next |
| --- | --- | --- |
| `CancellationCommitted` | Ordering | The customer gets an email |
| `RefundCompleted` | Payments | Ordering adds it to the refunded total. The customer gets an email |
| `RefundFailed` | Payments | Ordering shows that it failed. If it was completed before, the total is corrected |

Taking units out of the parcel is a direct question, not an event, because the customer waits for the answer. The money can wait, so it is an event. The chapters about [cancellation](../06-architecture/fulfillment-and-cancellation-collaboration.md#cancellation) and [refund approval](../06-architecture/refund-and-notification-collaboration.md#refund-approval) show both in pictures.

## Requirements

### Cancellation

| Number | Requirement |
| --- | --- |
| FR-CAN-001 | A customer can cancel alone only until packing starts. |
| FR-CAN-002 | After packing started and before the handover, staff decide about a request. The request alone cancels nothing. |
| FR-CAN-003 | After the handover there is no cancellation. A received item is returned, and a missing parcel is reported. |
| FR-CAN-004 | The real state of the parcel is checked at the moment of the cancellation. |
| FR-CAN-005 | Cancellation and refund are shown apart. A cancelled order can still wait for its refund. |
| FR-CAN-006 | A customer can cancel the whole order, one item or some units. The rest stays as it is. |
| FR-CAN-007 | Repeated requests never cancel, release or refund a unit twice. The original purchase stays readable. |

### Refunds

| Number | Requirement |
| --- | --- |
| FR-RFD-001 | Operations staff or an administrator prepare a refund. A different administrator approves it. |
| FR-RFD-003 | The result of a refund is checked with the payment gateway. An unclear result does not start a new refund, and all refunds together are never more than the payment. |
| FR-RFD-004 | A refund goes back to the payment it came from. There is no store credit and no other destination. |
| FR-RFD-005 | Cancelling the whole order refunds everything that was paid, without a fee and without paying earlier refunds again. |
| FR-RFD-006 | Cancelling a part refunds the units at the price that was paid, after their part of a discount, with their tax. The delivery stays paid while something is left to send. |
| FR-RFD-007 | A return refunds the accepted items with their tax, but not the delivery, also if everything is returned. |
| FR-RFD-008 | A refund for a faulty item has the item and its tax, but not the delivery. |
| FR-RFD-009 | A refund for a lost parcel has all units that are still owed, the delivery and the tax of both. |

## Workflows

| Number | Workflow | Where to read it |
| --- | --- | --- |
| WF-CAN-001 | Cancel before packing | [Cancelling before packing](#cancelling-before-packing) |
| WF-CAN-002 | Ask to cancel after packing started | [Cancelling after packing started](#cancelling-after-packing-started) |

## Test cases

Each line says what must be true. These are descriptions of tests, not test results.

### Cancellation

| Number | What must be true |
| --- | --- |
| TV-CAN-001 | The owner of an order can cancel before packing. Another customer who knows the number cannot. |
| TV-CAN-002 | A page that was opened before packing cannot skip the staff decision. |
| TV-CAN-003 | After the handover, a cancellation is refused. |
| TV-CAN-004 | Cancelling, packing and handover at the same moment never give two different truths, and never two refunds. |
| TV-CAN-005 | After a cancellation, the refund waits until the gateway has completed it. |
| TV-CAN-006 | A customer cannot get a refund without the approval of an administrator. |
| TV-CAN-008 | Cancelling one unit leaves the rest of the order as it is, and only this unit can be sold again. |
| TV-CAN-009 | A customer cannot cancel more units than are left, also not with two requests at the same time. |
| TV-CAN-010 | Cancelling a part does not change the price, the discount or the delivery of the rest. |

### Refunds

| Number | What must be true |
| --- | --- |
| TV-RFD-001 | A refund goes to the original payment. A request cannot name another destination. |
| TV-RFD-002 | Cancelling the whole order refunds items, delivery and tax, without a fee. |
| TV-RFD-003 | New prices, earlier refunds, repeated messages and unclear answers never make a refund too high or completed too early. |
| TV-RFD-004 | A refund of the full amount needs two people, like every other refund. |
| TV-RFD-005 | Cancelling a part refunds only these units and their tax. The delivery stays paid. |
| TV-RFD-006 | Cancelling an order in steps gives back exactly what was paid, and the delivery once. |
| TV-RFD-007 | A return does not refund the delivery, also if every item is returned. |
| TV-RFD-008 | A refund for a faulty item does not have the delivery in it, also if every item is faulty. |
| TV-RFD-009 | Different reasons for the same order never refund the delivery twice, and never more than was paid. |
| TV-RFD-010 | A refund for a lost parcel has everything that is still owed, with the delivery. It needs two people and no return. |
| TV-RFD-011 | A customer sees only the amount and the state of the own refund, not who worked on it. The refund of another customer is not found. |

## What the store does not do

Some limits to know:

- **A failed refund cannot be sent again in the store.** Staff finish it on the site of the payment gateway.
- **A declined refund stays declined.** It cannot be prepared again, and the customer's page still says that it waits for approval.
- **A refund that staff make on the site of a gateway** is not in the store. For one gateway, a later refund of the same payment can then stay open until a person looks at it.
- **Two open requests for one order can affect the delivery price.** The amount is fixed when the customer asks. If the last request is approved and an earlier one is not, the delivery is refunded although something is still sent. Staff see the amount before they approve it.
- **A request does not have a deadline**, and nobody gets an alert about it. Staff see it in their list.
- **There is no email** when staff say no to a cancellation. The order page shows it with the reason.

These numbers stay in the list, so that nobody looks for something that is not there.

| Number | What is true |
| --- | --- |
| FR-CAN-008 | An order whose payment is not clear yet cannot be cancelled. It is either paid soon, or it closes by itself. |
| TV-CAN-007 | A payment that comes after an order was closed does not open the order again. A person looks at it. |
| FR-RFD-002 | There are no automatic refunds. Every refund needs two people. |

**Next page:** [Returns and exchanges](08-returns-and-exchanges.md), when the parcel arrived and something should go back.
