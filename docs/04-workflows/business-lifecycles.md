# Business lifecycles

Version 1.0 | December 2026 | Status: first version.

A lifecycle shows the states that one thing can be in, and what moves it from one state to the next. The [workflows](journeys/README.md) tell the story of a task. This page looks at one thing at a time.

| Number | What it is about | Question |
| --- | --- | --- |
| [LC-001](#lc-001) | The store | Is the store ready, and whose data is in it? |
| [LC-002](#lc-002) | A session | Is this person signed in? |
| [LC-003](#lc-003) | A basket | Is something in it, or is it waiting for a payment? |
| [LC-004](#lc-004) | An order | How far is the order? |
| [LC-005](#lc-005) | A payment | Did the money arrive? |
| [LC-006](#lc-006) | A unit in the stock | Can this unit be sold? |
| [LC-007](#lc-007) | A parcel | Where is the parcel? |
| [LC-008](#lc-008) | A return, an exchange or a fault | How far is the request? |
| [LC-009](#lc-009) | A solution | What does the customer get? |
| [LC-010](#lc-010) | A refund | Is the money back? |
| [LC-011](#lc-011) | An email | Did the email leave the store? |
| [LC-012](#lc-012) | A sale or a coupon | Does the offer count now? |

**One order has several states at the same time.** The order can be delivered, its parcel for a replacement can be packed, and a refund can wait for approval. They are different facts, so NexShop keeps them apart.

**Most states are not saved.** An order, a parcel and a sale save what happened and when. The state is worked out from that, so it can never disagree with the facts.

**In the pictures,** the green arrows are the normal way. Blue means on the way, green means as it should be, and red means stopped or over. A double border is a final state.

## LC-001

**The store.** Is the store ready, and whose data is in it? All visitors share this one store.

Workflows: [BW-001](journeys/bw-001.md).

![A state diagram of LC-001: the store. The table below has the same steps in words.](images/lc-001.png)

| From | To | What causes it |
| --- | --- | --- |
| Asleep | Waking up | Somebody opens a page, where the services sleep when idle |
| Waking up | Ready | All services answer. This can take about two minutes |
| Ready | Being reset | An administrator starts a reset, and every service has a saved copy |
| Being reset | Ready | The saved data is back |
| Ready | Asleep | Nobody used the store for a while, where the services sleep when idle |

If one service has no saved copy, the reset does not start.

## LC-002

**A session.** Is this person signed in? Access answers this for every request, so an ended session stops everywhere at once.

Workflows: [BW-002](journeys/bw-002.md), [BW-003](journeys/bw-003.md).

![A state diagram of LC-002: a session. The table below has the same steps in words.](images/lc-002.png)

| From | To | What causes it |
| --- | --- | --- |
| Signed out | Signed in | The proof of the sign-in service is good, or the password of a sample account |
| Signed in | Signed in | The person does something. The time without activity starts again |
| Signed in | Signed out | The person signs out. For staff, an administrator can end the session too, and it ends when the person is taken off the staff list |
| Signed in | Signed out | No activity for 30 minutes, or 24 hours in all. For staff, 15 minutes and 8 hours |

Each device has its own session. A session never changes from customer to staff.

## LC-003

**A basket.** The basket is in the browser. No service knows it, so these states are only on the page.

Workflows: [BW-005](journeys/bw-005.md).

![A state diagram of LC-003: a basket. The table below has the same steps in words.](images/lc-003.png)

| From | To | What causes it |
| --- | --- | --- |
| Empty | Filled | The customer adds an option |
| Filled | Empty | The customer removes the last one |
| Filled | Waiting for the payment | The order is placed |
| Waiting for the payment | Empty | The payment is confirmed |
| Waiting for the payment | Filled | The payment is declined or not finished |

If the order is refused, for example because a unit is missing, the basket stays filled.

## LC-004

**An order.** How far is the order? Ordering saves the time of each fact and works out the state from them.

Workflows: [BW-006](journeys/bw-006.md), [BW-007](journeys/bw-007.md), [BW-008](journeys/bw-008.md).

![A state diagram of LC-004: an order. The table below has the same steps in words.](images/lc-004.png)

| From | To | What causes it |
| --- | --- | --- |
| Waiting for payment | Paid | Payments has proof |
| Waiting for payment | Closed, payment declined | The gateway refused it |
| Waiting for payment | Closed, not paid in time | The 15 minutes are over |
| Paid | Packing | Staff start packing |
| Packing | Shipped | The shipper has the parcel |
| Shipped | Delivered | The courier recorded it |
| Paid or Packing | Cancelled | Every unit is cancelled |

The order page has more steps, such as "out for delivery" and "received". A cancelled part does not change the state of the order. A closed or cancelled order never opens again.

## LC-005

**A payment.** Did the money arrive? Only the payment gateway knows, and Payments keeps its answer.

Workflows: [BW-006](journeys/bw-006.md), [BW-010](journeys/bw-010.md).

![A state diagram of LC-005: a payment. The table below has the same steps in words.](images/lc-005.png)

| From | To | What causes it |
| --- | --- | --- |
| Pending | Verified | The gateway says that it was paid |
| Pending | Declined | The gateway refused it, or the 15 minutes of the order are over |
| Declined | Verified | The gateway corrects itself. The order stays closed, and a person looks at it |

No answer is not a state. The payment stays pending, and Payments asks again. A verified payment never goes back. The payment for the difference of an exchange has the same states, but no 15 minutes. After a decline, the customer can start a new one. If the gateway corrects itself there, the new item is sent.

## LC-006

**A unit in the stock.** Can this unit be sold? Only the units on the shelf are counted and saved. Whether a unit is held is worked out from the open orders.

Workflows: [BW-006](journeys/bw-006.md), [BW-007](journeys/bw-007.md), [BW-008](journeys/bw-008.md), [BW-009](journeys/bw-009.md), [BW-010](journeys/bw-010.md), [BW-011](journeys/bw-011.md).

![A state diagram of LC-006: a unit in the stock. The table below has the same steps in words.](images/lc-006.png)

| From | To | What causes it |
| --- | --- | --- |
| Can be sold | Held | An order is placed, or a replacement is promised |
| Held | Can be sold | The payment is declined, 15 minutes pass, or the unit is cancelled |
| Held | Left the shop | The parcel is handed to the shipper |
| Left the shop | Can be sold | The unit came back, passed the inspection, and staff ticked "Put back in stock" |

New units come in with a delivery. An administrator can also correct the count. Every change of the count has a line in the stock history.

## LC-007

**A parcel.** Where is the parcel? The person who does a step records it. A replacement has a parcel of its own, with the same states.

Workflows: [BW-007](journeys/bw-007.md), [BW-008](journeys/bw-008.md), [BW-011](journeys/bw-011.md).

![A state diagram of LC-007: a parcel. The table below has the same steps in words.](images/lc-007.png)

| From | To | What causes it |
| --- | --- | --- |
| Waiting to be packed | Being packed | Staff start packing |
| Being packed | Ready for handover | Staff make the label |
| Ready for handover | With the shipper | Staff hand it over, and the shipper answers |
| With the shipper | With the courier | The courier accepts it |
| With the courier | Out for delivery | The courier takes it out |
| With the courier or out for delivery | Delivered | The courier delivers it |
| With the courier or out for delivery | With the courier | The delivery failed, and the courier tries again |
| With the courier or out for delivery | Ready for handover | The delivery failed, and the parcel is back in the warehouse |

A label is not a handover. If every unit is cancelled before the handover, nothing is sent. A report about a problem does not change the state of the parcel.

## LC-008

**A return, an exchange or a fault.** How far is the request? All three kinds take the same steps until the inspection.

Workflows: [BW-009](journeys/bw-009.md), [BW-010](journeys/bw-010.md).

![A state diagram of LC-008: a return, an exchange or a fault. The table below has the same steps in words.](images/lc-008.png)

| From | To | What causes it |
| --- | --- | --- |
| Requested | Authorized | Staff agree and choose the way back |
| Requested | Not authorized | Staff refuse, with a reason |
| Authorized | Sent back | Staff confirm the receipt number, or the courier records the pickup, within 14 days |
| Sent back | Received | The warehouse has it |
| Received | Inspection passed | Staff agree with the condition, or confirm the fault |
| Received | Inspection failed | Staff refuse, with a reason |
| Inspection passed | Refunded | The refund of a return or a fault is complete |

After a passed inspection, an exchange goes on with its [price](#lc-009), and a confirmed fault with a new item or a refund. The tick "Put back in stock" is not a state.

## LC-009

**A solution.** What does the customer get? This is the price of an exchange, or the solution for a fault or a delivery problem.

Workflows: [BW-009](journeys/bw-009.md), [BW-010](journeys/bw-010.md), [BW-011](journeys/bw-011.md).

![A state diagram of LC-009: a solution. The table below has the same steps in words.](images/lc-009.png)

| From | To | What causes it |
| --- | --- | --- |
| Quoted | Waiting for payment | The customer accepts a price with something to pay |
| Quoted | Replacement on its way | The customer accepts a price with nothing to pay |
| Quoted | Quoted | The 15 minutes are over, and the customer asks for a new price |
| Waiting for payment | Replacement on its way | The difference is paid |
| Waiting for payment | Payment declined | The gateway refused it |
| Payment declined | Waiting for payment | The customer tries again, with a new payment |
| Replacement on its way | Replacement delivered | The parcel takes its [steps](#lc-007): packing, with the carrier, out for delivery, delivered |

A free replacement for a fault or a delivery problem starts with "Replacement on its way". A refund for a delivery problem is only "Refund", and then takes the way of a [refund](#lc-010). "On its way" means that the warehouse has the task, not that the shipper has the parcel.

## LC-010

**A refund.** Is the money back? The decision of people and the movement of money are two records.

Workflows: [BW-008](journeys/bw-008.md), [BW-009](journeys/bw-009.md), [BW-010](journeys/bw-010.md), [BW-011](journeys/bw-011.md), [BW-012](journeys/bw-012.md).

![A state diagram of LC-010: a refund. The table below has the same steps in words.](images/lc-010.png)

| From | To | What causes it |
| --- | --- | --- |
| Owed | Waiting for approval | The first person prepares it |
| Waiting for approval | Approved | A different administrator agrees, and it is still owed |
| Waiting for approval | Not approved | A different administrator declines, with a reason |
| Approved | Completed | The gateway sent the money |
| Approved | Failed | The gateway refused |
| Completed | Failed | The gateway first said "sent", and later "failed" |

While the gateway has not answered, the refund is pending, and Payments asks again. "Not approved" and "Failed" are ends in the store.

## LC-011

**An email.** Did the email leave the store? A text message to staff takes the same way.

Workflows: [BW-013](journeys/bw-013.md).

![A state diagram of LC-011: an email. The table below has the same steps in words.](images/lc-011.png)

| From | To | What causes it |
| --- | --- | --- |
| Waiting | Sent | The email service took it |
| Waiting | Waiting | It did not work, and it is tried again later |
| Waiting | Failed | 33 tries did not work |
| Failed | Waiting | An administrator presses "Send again" |

If the customer switched the emails off, no email is written. "Sent" does not mean that it arrived or was read.

## LC-012

**A sale or a coupon.** Does the offer count now? The state is worked out from the dates, the limits and the orders. No program has to start or stop an offer.

Workflows: [BW-003](journeys/bw-003.md), [BW-006](journeys/bw-006.md).

![A state diagram of LC-012: a sale or a coupon. The table below has the same steps in words.](images/lc-012.png)

| From | To | What causes it |
| --- | --- | --- |
| Planned | Running | The start time is here |
| Running | Ended | The end time is here, or an administrator ends it |
| Planned | Ended | An administrator ends it before it starts |
| Running | Used up | A coupon has no uses left |
| Used up | Running | An unpaid order gave its use back, or an administrator raised the limit |

An offer that an administrator ended never starts again. A flash sale whose units are gone is still running, but that product has its normal price again.

## What is not here

A report about a parcel has only three states: open, confirmed or refused. [BW-011](journeys/bw-011.md) shows them. The outside services have states of their own. The store translates them into the states on this page.

**Next folder:** [Experience](../05-experience/README.md), what each person sees on the screen.
