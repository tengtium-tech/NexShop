# Fulfillment service

Version 1.0 | December 2026 | Status: first version.

Fulfillment knows where each parcel is, from the shelf to the door. It is the only service that talks to the shippers.

The business rules are in [shipping and fulfillment](../../03-domains/06-shipping-and-fulfillment.md).

## What it decides

| Fulfillment decides | It leaves to others |
| --- | --- |
| If an address can get a delivery, and what the delivery costs | If the delivery is free. Ordering decides that |
| How far a parcel is | What the customer bought and paid. Ordering knows that |
| If units can still come out of a parcel | If a cancellation is accepted. Ordering asks and then decides |
| If a delivery problem is confirmed | What the customer gets for it. The customer chooses in Ordering |

## What it keeps

| Record | What it is |
| --- | --- |
| Fulfillment order | One parcel, with its own copy of the name, the address and the items |
| Delivery tracking | The shipper, the tracking number and the latest status |
| Courier progress | What the courier recorded last on this parcel |
| Delivery default | The shipper that is used when staff do not choose one |
| Investigation | A customer's report that something did not arrive |
| Investigation finding | What staff found, and the evidence |
| Outside message | A message to or from a shipper, without secrets |

## What it can be asked

**Customer**

| Request | What it does | Who |
| --- | --- | --- |
| `POST /delivery-quotes` | Checks an address and gives the delivery services with their prices | Everybody |
| `GET /orders/{orderId}/tracking` | Lists the parcels of an order, with shipper and tracking number | Customer |
| `GET /orders/{orderId}/tracking/{parcel}` | Asks the shipper where this parcel is | Customer |
| `POST /orders/{orderId}/non-delivery-reports` | Reports that a parcel, or a part of it, did not arrive | Customer |
| `GET /orders/{orderId}/investigations` | Shows these reports and what staff found | Customer |

**Warehouse and staff**

| Request | What it does | Who |
| --- | --- | --- |
| `GET /fulfillment-orders` | Lists the parcels: the newest 200 open ones and the newest 200 delivered ones. A search looks through all | Staff |
| `POST /fulfillment-orders/{id}/packing` | Starts the packing | Staff |
| `POST /fulfillment-orders/{id}/shipments` | Makes the label | Staff |
| `POST /fulfillment-orders/{id}/handover` | Gives the parcel to a shipper | Staff |
| `POST /fulfillment-orders/{id}/simulated-delivery` | Records a delivery without a shipper. It exists only while the automated tests run | Staff |
| `GET /investigations`, `POST /investigations/{id}/finding` | Lists the delivery problems, and records what staff found | Staff |
| `GET /shipper-counts` | Counts the parcels of each shipper for the dashboard | Staff |
| `GET /delivery-providers` | Lists the shippers that are set up | Staff |
| `PUT /delivery-providers/default` | Chooses the usual shipper | Administrator |

**Courier**

| Request | What it does | Who |
| --- | --- | --- |
| `GET /courier/parcels` | Lists the parcels of this shipper, with those delivered in the last day | Courier |
| `POST /courier/parcels/{id}/acceptance` | Accepts a parcel | Courier |
| `POST /courier/parcels/{id}/pickup` | Records that it is out for delivery | Courier |
| `POST /courier/parcels/{id}/delivery` | Records that it is delivered | Courier |
| `POST /courier/parcels/{id}/failed-attempts` | Records a failed try, and if the parcel goes back to the warehouse | Courier |

**For the other services, and from outside**

| Request | What it does | Who |
| --- | --- | --- |
| `POST /orders/{orderId}/remaining-units` | Takes cancelled units out of a parcel, or says that it is too late | Service |
| `GET /orders/{orderId}/shipper` | Tells who delivered an order, so the same shipper collects a return | Service |
| `GET /orders/{orderId}/sent-parcels` | Gives the shipper and tracking number of each parcel that a shipper has, as proof for a dispute | Service |
| `GET /investigations/{id}/facts` | Gives the result of an investigation, for the replacement or refund | Service |
| `GET /shippers/{shipper}/orders` | Tells which orders a shipper has, so a courier sees only questions about those | Service |
| `POST /delivery-callbacks/{provider}` | Takes a tracking update of a shipper | Outside company |

## Events

| Sends | When |
| --- | --- |
| PackingStarted | Staff start to pack |
| ParcelHandedOver | The shipper has the parcel |
| CourierStepRecorded | The courier accepted it, took it out, could not deliver it, or brought it back |
| DeliveryRecorded | The parcel is delivered |

| Receives | What it does |
| --- | --- |
| PurchaseReady | Asks Ordering for the name, the address and the items, and creates the parcel |
| ReplacementReady | Does the same for a replacement, as a parcel of its own |

Fulfillment uses no other event of Ordering. For a cancellation, Ordering asks it directly, because the answer decides what the customer is told.

## What it always protects

- **One order, one parcel.** The database refuses a second one. A replacement has its own number.
- **The steps have an order.** A step that does not fit the state of the parcel is refused. If two people press at the same time, the first one counts.
- **Packing and cancelling cannot both win.** Both change the same parcel, and the second one sees that it changed.
- **A courier reaches only the parcels of one shipper.** For any other parcel, the answer is that it is not with this shipper.
- **A missing item is reported once.** The reports together never pass what was in the parcel.
- **A report proves nothing by itself.** Staff must write down the evidence before anything is replaced or refunded.

## Work in the background

Fulfillment sends its saved events and receives those of Ordering. It does not ask the shippers all the time: when a customer opens the tracking page, it asks at that moment and keeps the answer for one minute.

## When something fails

| What happens | What Fulfillment does |
| --- | --- |
| The shipper does not answer at the handover | The parcel stays ready for handover. Staff try again, or choose another shipper |
| The shipper does not answer when a customer looks | The page says so. The steps that NexShop recorded are still on the order page |
| A tracking update has no valid proof | It is refused, and its text is not kept |
| Ordering does not answer when a parcel is created | The event comes again later |

## Limits

- One order is one parcel. It cannot be split.
- A label that was made before a cancellation is not made again.
- A new report on a delivery problem is only on the staff page. No email goes to staff.

**Next page:** [Notifications](notifications.md).
