# Requests

Version 1.0 | December 2026 | Status: first version.

This page lists what a caller sends in each request, and what comes back. What a request *does* is on the page of its [service](../06-architecture/services/README.md).

**How to read the tables**

- **Who:** the words are explained under [who may make a request](../06-architecture/services/README.md#who-may-make-a-request).
- **Send:** the fields in the body. A `?` before a name means that the field is in the address, such as `?q=NX-007262`. A star `*` means that the field may be empty. "–" means that nothing is sent.
- **Comes back:** the fields of the answer. "List of" means none, one or many.
- Every request also follows the [common rules](common-rules.md). Requests marked **once** need an `Operation-Id`.

## Ordering

### Shop

| Request | Who | Send | Comes back |
| --- | --- | --- | --- |
| `GET /catalog` | Everybody | – | `categories`, and `products` with their options. Each option has `sku`, `attributes`, `price_cents`, `stock`, and in a sale `was_cents` and `sale` |
| `GET /catalog/search` | Everybody | `?words`\*, `?category`\*, `?max_price_cents`\* | `products`, eight at most, and `categories` with their lowest price |
| `GET /products` | Everybody | – | List of options: `sku`, `name`, `description`, `price_cents`, `stock`, `was_cents`, `sale` |
| `GET /coupon-offers` | Everybody | – | List of the coupons that everybody may see, with the code, the discount, the products, the minimum and the end |
| `GET /free-delivery` | Everybody | – | `from_cents` and `ends_at`. Both are empty when there is no offer |

### Order

| Request | Who | Send | Comes back |
| --- | --- | --- | --- |
| `POST /coupon-checks` | Customer | `code`, `lines` (`sku`, `quantity`) | `code`, `free_shipping`, `discount_cents`, `items_tax_cents` |
| `POST /purchases` **once** | Customer | `lines` (`sku`, `quantity` from 1 to 10), `address`, `delivery_service` (`standard` or `express`), `coupon_code`\*, and the amounts that the customer saw: `items_cents`\*, `delivery_cents`\* | `order_id`, `reference`, `total_cents`, `payment` |
| `POST /orders/{id}/payment` | Customer | – | The same `payment` again |
| `GET /orders` | Customer | – | List of orders |
| `GET /orders/{id}` | Customer | – | One order: status, lines, amounts, address, dates, and its cancellations and cases |
| `POST /orders/{id}/receipt-confirmation` | Customer | – | The order |
| `GET /order-settings` | Customer | – | `cancel_whole_order`, `changed_at` |
| `PUT /order-settings` | Customer | `cancel_whole_order` | The same |

`payment` has what the page needs to take the money: `payment_id`, `provider`, `client_secret` and `publishable_key`. For a gateway with its own payment page, `client_secret` is the address of that page.

Each line of an order also says how many units can still be cancelled (`cancellable`) or returned (`returnable`), so the page does not work this out itself.

### Change your mind, or report a problem

| Request | Who | Send | Comes back |
| --- | --- | --- | --- |
| `POST /orders/{id}/cancellations` **once** | Customer | `lines` (`sku`, `quantity`), `reason`\* | The cancellation, with its amounts and `status` |
| `POST /orders/{id}/after-sales-cases` **once** | Customer | `kind` (`return`, `exchange` or `fault`), `lines`, `description`. A fault also needs `fault_reason` (`defective`, `damaged_on_arrival` or `incorrect_item`), an exchange `replacement_sku` | The case, with its `status` and timeline |
| `POST /orders/{id}/after-sales-cases/{caseId}/drop-off` | Customer | `receipt` | The case |
| `POST /orders/{id}/after-sales-cases/{caseId}/quote` | Customer | – | The remedy: `credit_cents`, `cost_cents`, `extra_cents` or `refund_cents`, and `expires_at` |
| `POST /orders/{id}/after-sales-cases/{caseId}/quote/acceptance` | Customer | – | `remedy`, and `payment` when there is something to pay |
| `POST /orders/{id}/delivery-remedies` | Customer | `investigation_id`, `choice` (`replacement` or `refund`) | The remedy |
| `GET /orders/{id}/remedies` | Customer | – | List of remedies |

The customer sees the notes of the staff, but never the evidence that staff wrote down.

### Staff work

| Request | Who | Send | Comes back |
| --- | --- | --- | --- |
| `GET /store-overview` | Staff | `?days`\*, `?threshold`\* | The numbers of the dashboard: orders, sales, refunds, stock, customers, offers, places and newest orders |
| `GET /order-lookup` | Staff | `?q`: a whole order number or a whole email address | List of orders, with the email address partly hidden |
| `GET /customers` | Staff | `?q`\*: a part of a name, or a whole email address | List of customers, with `paid_orders`, `spent_cents`, `refunded_cents` and `last_order_at` |
| `GET /customers/{id}` | Staff | – | One customer, with orders, cancellations and cases |
| `GET /cancellation-reviews` | Staff | – | List of the newest 500, open and decided |
| `POST /cancellations/{id}/decision` | Staff | `approve`, `note` (needed for "no") | The cancellation, with the decision |
| `GET /after-sales-cases` | Staff | – | List of the newest 500, with steps and evidence |
| `POST /after-sales-cases/{id}/steps` | Staff | `step` (`authorization`, `handover`, `receipt` or `inspection`), `approve`, `evidence`, `note`. An authorization also has `return_method` (`drop_off` or `pickup`), `warehouse_id` and `remedy`, an inspection `put_back` | The case |
| `POST /after-sales-cases/{id}/warehouse` | Staff | `warehouse_id` | The case |
| `POST /after-sales-cases/{id}/replacement` | Staff | – | The case |
| `GET /refund-candidates` | Staff | – | List of what is owed: `for`, `order_reference`, `customer_name`, `label`, `amount_cents`, `owed_since` |
| `GET /courier/pickups` | Courier | – | List of returns to collect: name, address, items, `collect_by` |
| `POST /courier/pickups/{id}/collection` | Courier | – | `case_id` |

### Stock and offers

| Request | Who | Send | Comes back |
| --- | --- | --- | --- |
| `GET /stock` | Administrator | – | List of options with the units on hand, promised to orders, and for sale |
| `GET /stock-movements` | Administrator | `?sku`\* | List of movements, newest first |
| `POST /stock/{sku}/receipts` | Administrator | `quantity` (1 to 10,000), `reason`\* | The movement |
| `POST /stock/{sku}/counts` | Administrator | `quantity` (0 to 100,000), `reason` | The movement, and `short_orders`: how many orders lost units because of it |
| `GET /warehouses` | Staff | – | List of `id`, `name`, `address` |
| `POST /warehouses`, `PUT /warehouses/{id}` | Administrator | `name`, `address` | The warehouse |
| `DELETE /warehouses/{id}` | Administrator | – | Nothing |
| `GET /sales` | Staff | – | List of sales, with their status and the units sold |
| `POST /sales` | Administrator | `name`, `flash`, `percent_off` (1 to 90), `product_ids`, `starts_at`\*, `ends_at`. A flash sale may have `units_per_product`\* and `limit_per_buyer`\* | `id` |
| `POST /sales/{id}/end` | Administrator | – | Nothing |
| `GET /coupons` | Staff | – | List of coupons, with their status, uses and history |
| `POST /coupons` | Administrator | `code`, and one of `percent_off`, `amount_cents` or `free_shipping`. Then `product_ids`\* and the terms | `id` |
| `PUT /coupons/{id}` | Administrator | The terms | Nothing |
| `POST /coupons/{id}/end` | Administrator | – | Nothing |
| `GET /free-delivery/offers` | Staff | – | The offer that runs now, the planned one and the history |
| `POST /free-delivery/offers` | Administrator | `from_cents` (empty switches it off), `starts_at`\*, `ends_at`\* | Nothing |

**The terms of a coupon** are `starts_at`\*, `ends_at`\*, `minimum_cents`\*, `total_uses`\*, `uses_per_buyer`\* and `shown_to_buyers`. Only these can change after the coupon is made. The code and the discount stay as they are.

### For the other services

| Request | Who | Send | Comes back |
| --- | --- | --- | --- |
| `GET /order-details/{id}` | Service | – | `order_id`, `order_reference`, `customer_name`, `customer_email`, `total_cents`, `delivery_service`, `address`, `lines`, `account_id`, `coupon_code`, `coupon_cents`, `free_delivery` |
| `GET /replacement-details/{id}` | Service | – | The same fields, for a replacement parcel |
| `POST /order-references` | Service | `ids` | For each identifier, its order number |
| `GET /refund-eligibility/{kind}/{id}` | Service | – | `order_id`, `order_reference`, `amount_cents` and `label`, or 404 when nothing is owed |

## Payments

| Request | Who | Send | Comes back |
| --- | --- | --- | --- |
| `POST /payments` | Service | `order_id`, `amount_cents` | `payment_id`, `provider`, `client_secret`, `publishable_key` |
| `GET /payments/{id}` | Service | – | `payment_id`, `order_id`, `amount_cents`, `provider`, `provider_reference`, `status`, `decline_reason`, `verified_by`, `refundable_cents` |
| `POST /payments/{id}/refunds` **once** | Service | `amount_cents` | `refund_id`, `amount_cents`, `status`, `reason` |
| `POST /payment-providers` | Service | `payment_ids` | For each payment, its gateway |
| `GET /payment-gateways/current` | Service | – | `gateway` |
| `GET /refund-prepared/{kind}/{id}` | Service | – | `prepared` |
| `GET /refund-proposals` | Staff | – | List of prepared refunds |
| `POST /refund-proposals` | Staff | `kind` (`cancellation`, `case`, `delivery` or `exchange`), `source_id` | The prepared refund: `proposal_id`, `label`, `amount_cents`, `status`, who prepared it, who decided, and how the refund went |
| `POST /refund-proposals/{id}/decision` | Administrator, but not the one who prepared it | `approve`, `note` (needed for "no") | The prepared refund |
| `POST /paid-with` | Staff | `order_ids`, 500 at most | For each order, its gateway |
| `GET /disputes` | Administrator | – | List of `dispute_id`, `order_reference`, `customer_name`, `amount_cents`, `reason`, `status`, `is_open`, `needs_answer`, the `answers` and the dates |
| `POST /disputes/{id}/tracking` | Administrator | – | Nothing, or 409 when no shipper has a parcel of the order |
| `POST /disputes/{id}/refund` | Administrator | `reason` (3 to 300 characters) | Nothing |
| `POST /disputes/{id}/refund/decision` | Administrator. Only a different one can approve | `approve` | Nothing |
| `GET /money-ledger` | Administrator | – | `balance_cents`, the totals of each gateway, and the newest lines |
| `GET /payment-gateways` | Administrator | – | `active`, `gateways` (`name`, `ready`) and the last 50 `switches` |
| `POST /payment-gateways/switches` | Administrator | `provider`, `reason` (3 to 300 characters) | The same as above |
| `POST /provider-callbacks/{provider}` | Outside company | The message of the gateway | `recorded` |

**Nobody sends the amount of a refund.** Staff only name the cancellation or the case. Payments asks Ordering how much is owed, when the refund is prepared and again before it is approved.

## Access

| Request | Who | Send | Comes back |
| --- | --- | --- | --- |
| `GET /sessions/current` | Everybody | – | `customer` and `staff`. Each one is empty when nobody is signed in |
| `DELETE /sessions/{kind}` | Everybody | – | Nothing |
| `POST /staff-sessions` | Everybody with the sample password | `email`, `password` | The person, and the session cookie |
| `GET /staff-sign-in-options` | Everybody | – | The ways to sign in that are switched on, and the sample people |
| `GET /staff-sign-in`, `GET /staff-sign-in-result` | Everybody on the staff list | – | The browser is sent on |
| `GET /saved-addresses` | Customer | – | List of `address_id`, `label`, `address`, `is_default` |
| `POST /saved-addresses` | Customer | `label` (40 characters at most), `address`, `make_default` | The saved address |
| `PATCH /saved-addresses/{id}` | Customer | `label`\*, `address`\*, `make_default`\* | The saved address |
| `DELETE /saved-addresses/{id}` | Customer | – | `address_id`, `outcome` |
| `GET /staff-members` | Administrator | – | List of `display_name`, `role`, `sign_in`, `account`, `on_staff_list`, `last_seen_at` |
| `POST /session-checks` | Service | `token` | `subject_id`, `role`, `email`, `display_name`, `email_verified`, `shipper`, `restricted` |
| `POST /customer-accounts` | Service | `q`\*, `id`\* | List of `id`, `name`, `email`, `created_at`, 500 at most |

A customer signs in with the proof of an outside sign-in service. The page [Access](../06-architecture/services/access.md) explains this, and the few requests that only a developer's computer has.

## Fulfillment

| Request | Who | Send | Comes back |
| --- | --- | --- | --- |
| `POST /delivery-quotes` | Everybody | `address` | List of `service`, `name`, `amount_cents`, `estimate`, `source` |
| `GET /orders/{orderId}/tracking` | Customer | – | List of `parcel_reference`, `shipper`, `tracking_number` |
| `GET /orders/{orderId}/tracking/{parcel}` | Customer | – | The same, with `status`, `steps`, `page_url` and `sample_trip` |
| `POST /orders/{orderId}/non-delivery-reports` **once** | Customer | `problem` (`not_arrived`, `delivered_not_received` or `missing_contents`), `description`. For missing contents also `sku` and `quantity` | The report |
| `GET /orders/{orderId}/investigations` | Customer | – | `can_report`, `deadline_at`, the items, and the `reports` with what staff found |
| `GET /fulfillment-orders` | Staff | `?q`\*: an order number or a name | List of parcels |
| `POST /fulfillment-orders/{id}/packing` | Staff | – | The parcel |
| `POST /fulfillment-orders/{id}/shipments` | Staff | – | The parcel |
| `POST /fulfillment-orders/{id}/handover` | Staff | `provider`\* | The parcel, with its tracking number |
| `POST /fulfillment-orders/{id}/simulated-delivery` (only while the automated tests run) | Staff | – | The parcel |
| `GET /investigations` | Staff | – | List of the newest 500 reports |
| `POST /investigations/{id}/finding` | Staff | `confirmed`, `evidence`, `note` (needed for "no") | The report |
| `GET /shipper-counts` | Staff | `?days`\* | List of `shipper`, `parcels`, `delivered` |
| `GET /delivery-providers` | Staff | – | `default`, who chose it, and the `providers` |
| `PUT /delivery-providers/default` | Administrator | `provider` | `default` |
| `GET /courier/parcels` | Courier | – | `shipper` and `parcels`, 50 at most |
| `POST /courier/parcels/{id}/acceptance`, `POST /courier/parcels/{id}/pickup`, `POST /courier/parcels/{id}/delivery` | Courier | – | `id`, `phase` |
| `POST /courier/parcels/{id}/failed-attempts` | Courier | `reason` (3 to 200 characters), `return_to_warehouse` | `id`, `phase` |
| `POST /orders/{orderId}/remaining-units` | Service | `lines` (`line_id`, `quantity`), `staff_review` | `outcome`: `NotStarted`, `Applied`, `PackingStarted` or `Shipped` |
| `GET /orders/{orderId}/shipper` | Service | – | `shipper` |
| `GET /orders/{orderId}/sent-parcels` | Service | – | List of `shipper`, `tracking_number` |
| `GET /investigations/{id}/facts` | Service | – | `order_id`, `problem`, `sku`, `quantity`, `status` |
| `GET /shippers/{shipper}/orders` | Service | – | `order_ids` |
| `POST /delivery-callbacks/{provider}` | Outside company | The tracking update of the shipper | `recorded` |

## Notifications

| Request | Who | Send | Comes back |
| --- | --- | --- | --- |
| `GET /chat` | Everybody | – | The questions and answers that are still open in this browser or account |
| `POST /chat/questions` | Everybody | `text` (2 to 500 characters), `new` | `id`, `question`, `answer`, `answered`, `links`, `at` |
| `POST /staff-chat/questions` | Staff, courier | `text`, `earlier` (the last questions and answers) | The answer, with links |
| `GET /chats` | Staff | – | List of chats: the name, the number of questions, the last one, and the orders |
| `GET /chats/{id}` | Staff | – | The chat. Only administrators also see the AI service, the time it took and the reason of a failure |
| `GET /courier/chat-questions` | Courier | – | List of `question`, `answer`, `at`, `order_ids` |
| `GET /commerce-preference` | Customer | – | `email_enabled`, `scope`, `changed_at` |
| `PUT /commerce-preference` | Customer | `email_enabled` | The same |
| `GET /message-services` | Administrator | – | For `email`, `text` and `ai`: the active service, the others and what waits. Also the `failed` messages and the last 50 `switches` |
| `POST /message-services/switches` | Administrator | `kind` (`email`, `text` or `ai`), `service`, `reason` (3 to 300 characters) | The same |
| `POST /message-services/{kind}/{id}/tries` | Administrator | – | The same |
| `GET /sample-data` | Administrator | – | `saved_at` |
| `POST /sample-data/resets` | Administrator | – | Nothing |
| `POST /confidential-deliveries` | Service | `message_ref`, `recipient_email`, `values` | `status` |

## In every service

The [service pages](../06-architecture/services/README.md#what-every-service-has) list who may use these and where they exist.

| Request | Send | Comes back |
| --- | --- | --- |
| `GET /problems` | – | List of `key` and `message` |
| `GET /service-messages` | – | The broker, and the newest events: 300 that were `sent` and 900 that were `handled` |
| `GET /provider-calls` | – | The newest 100 messages of each outside company |
| `GET /orders/{orderId}/provider-calls` | – | The messages about this order, with fewer fields |
| `GET /sample-copy`, `PUT /sample-copy`, `POST /sample-copy` | `at`, to save or bring back | `saved_at` |
| `POST /background-runs` | – | Nothing |

The gateway answers one request itself. `GET /api/awake` says if the services are awake, and it wakes them up when they sleep.

**Next page:** [Events](events.md).
