# Events

Version 1.0 | December 2026 | Status: first version.

An event says that something happened. The service that owns the fact sends it, and other services react. This page lists the 14 events with their fields.

An event never has a name, an address, an email address or a card number. A service that needs those asks the owner directly.

## The envelope

Every event has the same outside, and its own `payload` inside.

| Field | Meaning |
| --- | --- |
| `event_id` | The number of this one event. A receiver uses it to ignore an event that comes twice |
| `event_code` | The fixed code from the table below |
| `event_name` | The name in words |
| `event_version` | The version of the content. It is 1 for every event |
| `source_service` | `ordering`, `payments` or `fulfillment` |
| `operation_id` | The operation that caused the event |
| `record` | What the event is about: `type`, `id` and `revision` |
| `occurred_at` | When it happened |
| `visit_id` | Always empty. No service uses it |
| `correlation_id` | The order. For the parcel or the payment of an exchange or replacement, it is the remedy |
| `payload` | The fields of this event |

## One real example

Ordering sent this event when a payment was verified. Fulfillment read it and made a parcel.

```json
{
  "event_id": "evt-9d4c5a95f89d4ea1bc0211400bbc5b13",
  "event_code": "EVT-ORD-002",
  "event_name": "PurchaseReady",
  "event_version": 1,
  "source_service": "ordering",
  "operation_id": "op-1c12d427234545c4a155cb416adc2ff1",
  "record": {
    "type": "order",
    "id": "ord-e93b3f749de349efa8fb17f32eb0cf2f",
    "revision": 1
  },
  "occurred_at": "2026-12-28T16:50:26.466916+00:00",
  "visit_id": null,
  "correlation_id": "ord-e93b3f749de349efa8fb17f32eb0cf2f",
  "payload": {
    "order_id": "ord-e93b3f749de349efa8fb17f32eb0cf2f",
    "order_reference": "NX-007262",
    "lines": [
      { "line_id": "lin-2548379503c5435c81b6cced105387e6", "sku": "HDS-04-WHT", "quantity": 2 },
      { "line_id": "lin-cc7b72f45c294924bada9fdf6afb3a74", "sku": "MSE-02-BLK", "quantity": 2 }
    ],
    "ready_at": "2026-12-28T16:50:25.966985+00:00"
  }
}
```

## From Ordering

Topic `nexshop.orders`.

| Code | Event | It means | Payload |
| --- | --- | --- | --- |
| EVT-ORD-001 | PurchaseAccepted | The order is saved and waits for the payment | `order_id`, `order_reference`, `owner` (`kind`, `id`), `total_cents`, `payment_required`, `admission_deadline`: the end of the 15 minutes to pay |
| EVT-ORD-002 | PurchaseReady | The payment is verified, so the parcel can be packed | `order_id`, `order_reference`, `lines` (`line_id`, `sku`, `quantity`), `ready_at` |
| EVT-ORD-003 | PurchaseClosedAfterDecline | The order is closed without a payment | `order_id`, `order_reference`, `payment_id`, `expired`: true when the time was over, false when the payment was declined |
| EVT-ORD-005 | CancellationCommitted | Units are cancelled for good | `order_id`, `order_reference`, `cancellation_id`, `reference`, `units` (`line_id`, `sku`, `name`, `quantity`), `reason_kind`: `customer_request`, `unfulfillable` or `dispute_lost` |
| EVT-ORD-006 | ReplacementReady | A replacement can be packed as its own parcel | `order_id`, `order_reference`, `remedy_id`, `reference`, `lines` (`line_id`, `sku`, `name`, `quantity`) |

## From Payments

Topic `nexshop.payments`.

| Code | Event | It means | Payload |
| --- | --- | --- | --- |
| EVT-PAY-001 | PaymentVerified | The gateway confirmed the full amount | `payment_id`, `purpose`, `owner` (`type`, `id`), `amount_cents` |
| EVT-PAY-002 | PaymentDeclined | The payment failed, or the time was over | `payment_id`, `owner`, `expired` |
| EVT-PAY-004 | RefundCompleted | The gateway confirmed the refund | `proposal_id`: the refund, `eligibility` (`type`, `id`), `total_cents`, `funding_lines` (`payment_id`, `amount_cents`), `for`: what the refund is for, such as `case:…` |
| EVT-PAY-005 | RefundFailed | The refund did not reach the customer | `proposal_id`, `eligibility`, `failed_lines` (`payment_id`, `amount_cents`), `for`, `after_completed`: true when the refund looked complete before |
| EVT-PAY-006 | DisputeLost | The customer got the money back through a dispute | `dispute_id`, `payment_id`, `owner` (`type`, `id`), `amount_cents` |

## From Fulfillment

Topic `nexshop.fulfillment`. In these events, `kind` is `original` for the parcel of the order, or `replacement`.

| Code | Event | It means | Payload |
| --- | --- | --- | --- |
| EVT-FUL-001 | PackingStarted | Staff started to pack | `order_id`, `fulfillment_id`, `kind`, `started_at` |
| EVT-FUL-002 | ParcelHandedOver | The shipper has the parcel | `order_id`, `fulfillment_id`, `shipment_id`, `kind`, `handed_over_at`, `units` (`line_id`, `sku`, `quantity`) |
| EVT-FUL-003 | DeliveryRecorded | The parcel is delivered | `order_id`, `fulfillment_id`, `shipment_id`, `kind`, `delivered_at` |
| EVT-FUL-004 | CourierStepRecorded | The courier recorded a step | `order_id`, `fulfillment_id`, `kind`, `step`: `accepted`, `out_for_delivery`, `attempt_failed` or `returned`, `reason`, `at` |

The numbers 004 of Ordering and 003 of Payments are not used.

## Who reads them

The [service pages](../06-architecture/services/README.md#events) show which service reads which event and what it does. Access and Notifications send no events. Access also reads none.

## What a receiver can count on

- **An event is never lost by a crash.** It is saved together with the change that it reports, and sent afterwards.
- **An event can come twice, or late.** The receiver keeps the `event_id`, and an old event never undoes a newer step.
- **An event that cannot be handled is set aside**, so the others go on. The team can see it.

[Messaging and recovery](../06-architecture/messaging-reliability-and-recovery.md) explains how this works. Administrators can read the newest events in the staff site, exactly as they were sent.

**Next page:** [Records](records.md).
