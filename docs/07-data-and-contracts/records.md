# Records

Version 1.0 | December 2026 | Status: first version.

Each service has its own database, and no service looks into the database of another. This page lists every record and its fields. The names are written as in the messages, with small letters and underscores.

**How to read the tables.** A star `*` means that the field can be empty. These fields mean the same everywhere, so the tables do not explain them again:

| Field | Meaning |
| --- | --- |
| `id` | The number that the service gives to the record |
| `order_id`, `account_id`, `payment_id` | The order, customer or payment that it belongs to |
| `reference`, `order_reference` | The number that people see, such as `NX-007262-C1` |
| `number` | On a cancellation, case or report: 1 for the first of this order, 2 for the second |
| `operation_id` | The number that keeps a repeated request from working twice |
| `created_at`, `at` | When it was made or happened |
| `row_version` | Changes with every save, so two people cannot overwrite each other |
| Fields that end in `_by` and `_by_name` | Who did it. The name is copied, so the history stays readable |

## Ordering

### Order

One purchase of one customer. The status is not saved. It comes from the dates below, so it can never disagree with them.

| Field | Meaning |
| --- | --- |
| `id`, `number`, `operation_id`, `row_version`, `created_at` | `number` is the part after `NX-` |
| `terms` | A fingerprint of what the customer confirmed. A repeated request with other content is refused |
| `account_id`, `customer_name`, `customer_email` | The customer, copied at that moment |
| `address_line1`, `address_line2`\*, `city`, `region`, `postal_code` | Where the parcel goes. A later change of the address book does not change it |
| `delivery_service` | `standard` or `express` |
| `items_cents` | The items, after the coupon |
| `delivery_cents`, `tax_cents` | What the customer pays for delivery, and the tax |
| `refunded_cents` | What already went back |
| `payment_id`\* | The payment |
| `paid_at`\*, `closed_at`\*, `packing_at`\*, `shipped_at`\*, `delivered_at`\* | The steps. `closed_at` means that it was never paid |

### Order line

| Field | Meaning |
| --- | --- |
| `id`, `order_id` | |
| `sku`, `name`, `price_cents` | What was bought, with the name and price of that day |
| `quantity` | 1 to 10 |

### Discounts of an order

| Record | Fields | Meaning |
| --- | --- | --- |
| Coupon use | `order_id`, `coupon_id`, `account_id`, `code`, `discount_cents` | The one coupon of this order |
| Line discount | `line_id`, `cents` | The part of the coupon on this line, so a refund gives back the right amount |
| Delivery discount | `order_id`, `cents` | How much the free delivery was worth |
| Sale units | `line_id`, `order_id`, `account_id`, `sale_id`, `product_id`, `quantity`, `was_cents` | Units bought in a sale, with the normal price. The limits of a flash sale count these |

### Cancellation

| Field | Meaning |
| --- | --- |
| `id`, `order_id`, `number`, `reference`, `operation_id` | |
| `status` | `Cancelled`, `Waiting for review` or `Not approved` |
| `reason`\* | The words of the customer |
| `lines` | The units: `line_id`, `sku`, `name`, `quantity` |
| `items_cents`, `tax_cents`, `delivery_cents` | What goes back |
| `refund_status` | `None`, `After the review`, `Waiting for approval`, or how the refund went |
| `requested_at` | |

**Cancellation decision**, when packing had started: `cancellation_id`, `approved`, `note`\*, `decided_by`, `decided_by_name`, `decided_at`.

### Case

A return, an exchange or a report of a faulty item.

| Field | Meaning |
| --- | --- |
| `id`, `order_id`, `number`, `reference`, `operation_id` | |
| `kind` | `return`, `exchange` or `fault` |
| `fault_reason`\* | `defective`, `damaged_on_arrival` or `incorrect_item` |
| `lines` | The units |
| `replacement_sku`\*, `replacement_name`\* | For an exchange: what the customer wants instead |
| `description`\* | The words of the customer |
| `status` | `Requested`, `Authorized`, `Not authorized`, `Sent back`, `Received`, `Inspection passed`, `Inspection failed` or `Refunded` |
| `requested_at`, `deadline_at` | The second is the last day to ask for a return: 30 days after the delivery |

| Record | Fields | Meaning |
| --- | --- | --- |
| Case step | `id`, `case_id`, `step`, `approved`, `evidence`\*, `note`\*, `by`, `by_name`, `at` | One step of the staff. The customer sees the note, never the evidence |
| Way back | `case_id`, `method`, `shipper`\*, `address`\*, `drop_off_receipt`\*, `sent_at`\*, `remedy`\* | How the item comes back: `drop_off` or `pickup`. `remedy` is what the customer gets for a faulty item |

### Remedy

What a customer gets instead of the first item: a replacement, a refund, or the result of an exchange.

| Field | Meaning |
| --- | --- |
| `id`, `order_id`, `created_at` | |
| `for` | The problem that it settles, such as `case:…`. There can be only one remedy for each |
| `kind` | `replacement`, `refund` or `exchange` |
| `lines`, `replacement_name`\* | What is sent |
| `credit_cents`, `cost_cents` | For an exchange: the value of the returned item and the price of the new one, both with tax |
| `extra_cents`, `refund_cents` | What the customer still pays, or gets back |
| `expires_at`\* | The price of an exchange is good for 15 minutes |
| `status` | `Quoted`, `Waiting for payment`, `Payment declined`, `Replacement on its way`, `Replacement being packed`, `Replacement with the carrier`, `Replacement out for delivery`, `Replacement delivered` or `Refund` |
| `refund_status`\*, `payment_id`\*, `parcel_reference`\* | The refund, the extra payment and the parcel |

### Stock

| Record | Fields | Meaning |
| --- | --- | --- |
| Stock level | `sku`, `on_hand`, `row_version` | The units on the shelf now |
| Stock movement | `id`, `sku`, `kind`, `change`, `on_hand_after`, `reason`\*, `by`, `by_name`, `at` | One change of the count: `opening`, `receipt`, `correction`, `shipped` or `return`. **Only added.** The database refuses to change or delete a line |
| Warehouse | `id`, `name`, `address` | Where returns go |

The units for sale are not saved. They are the units on the shelf, less the units that open orders and replacements still need. An unpaid order counts for 20 minutes: the 15 minutes to pay, and five to be safe. A closed order stops counting at once. **An item in a basket does not count.** The basket is in the customer's browser, and the store does not know it.

### Offers

| Record | Fields | Meaning |
| --- | --- | --- |
| Sale | `id`, `name`, `flash`, `percent_off`, `products`, `starts_at`, `ends_at`, `units_per_product`\*, `limit_per_buyer`\*, `created_by_name`, `created_at`, `ended_at`\*, `ended_by_name`\* | A discount for chosen products. Only a flash sale can have limits. `ended_at` means that it was stopped early |
| Coupon | `id`, `code`, `percent_off`\*, `amount_cents`\*, `products`\*, `created_at`, `starts_at`, `ends_at`\*, `minimum_cents`\*, `total_uses`\*, `uses_per_buyer`\*, `ended_at`\*, `shown_to_buyers` | A coupon with neither a percentage nor an amount gives free Standard delivery. Empty `products` means every product |
| Coupon change | `id`, `coupon_id`, `what`, `details`\*, `by_name`, `at` | The history of a coupon |
| Free delivery offer | `id`, `from_cents`\*, `starts_at`, `ends_at`\*, `by_name`, `at` | Free Standard delivery from this amount. An empty amount means "switched off". A new line replaces the last one, so the history stays |

### Small records of an order or customer

| Record | Fields | Meaning |
| --- | --- | --- |
| Parcel progress | `order_id`, `step`, `reason`\*, `at` | The last step of the courier |
| Receipt confirmation | `order_id`, `confirmed_at` | The customer says that the parcel arrived |
| Order preference | `account_id`, `cancel_whole_order`, `changed_at` | What to do when an item runs out: cancel everything, or send the rest |

The products and their normal prices are a file that comes with the service, not a record.

## Payments

### Payment

| Field | Meaning |
| --- | --- |
| `id`, `order_id`, `created_at`, `row_version` | There is one payment for an order. The extra payment of an exchange belongs to its remedy. After a decline it can have a new one, but only one is open or paid |
| `amount_cents` | The full amount |
| `provider`, `provider_reference`\* | The gateway, and its number for this payment |
| `status` | `Pending`, `Declined` or `Verified` |
| `decline_reason`\* | The words of the gateway |
| `verified_by`\* | `callback` when the gateway told us, `reconciliation` when we asked |
| `refund_reserved_cents` | Refunds that are done or on their way, together. So two refunds cannot give back more than was paid |
| `revision` | Goes up with every change |
| `next_check_at`, `checks` | When to ask the gateway again, and how often we asked |

### Refund

| Field | Meaning |
| --- | --- |
| `id`, `payment_id`, `operation_id`, `created_at`, `row_version` | |
| `amount_cents` | |
| `status` | `Pending`, `Completed` or `Failed` |
| `reason`\* | Why it failed |

### Refund proposal

| Field | Meaning |
| --- | --- |
| `id`, `order_id`, `order_reference`, `payment_id` | |
| `for` | What the refund is for, such as `cancellation:…`. There can be only one for each |
| `label`, `amount_cents` | What the approver sees. Ordering gives the amount |
| `prepared_by`, `prepared_by_name`, `prepared_at` | |
| `status` | `Waiting for approval`, `Approved` or `Not approved` |
| `decided_by`\*, `decided_by_name`\*, `decided_at`\*, `note`\* | The decision, always by another person |
| `refund_id`\* | The refund, after the approval |

### Money ledger

Every movement of money is one line. **Lines are only added.** The database refuses to change or delete one.

| Field | Meaning |
| --- | --- |
| `number` | Goes up line by line |
| `key` | What moved and why. The same movement is never written twice |
| `kind` | `payment`, `fee`, `refund`, `refund_returned`, `dispute_lost` or `dispute_returned` |
| `payment_id`, `order_id`, `provider` | |
| `amount_cents` | More than zero comes in, less than zero goes out |
| `at` | |
| `from_record` | True when the line was written later, from a record that had no line yet |

### Other records

| Record | Fields | Meaning |
| --- | --- | --- |
| Gateway fee | `payment_id`, `cents`\*, `asks`, `next_ask_at` | What the gateway kept. It is empty until the gateway says it. NexShop asks 12 times at most |
| Dispute | `id`, `payment_id`, `order_id`, `amount_cents`, `reason`, `status`, `opened_at`, `updated_at` | The customer asked the bank for the money. `status` is one of the states that all gateways share, such as `needs_response`, `under_review`, `won` or `lost` |
| Dispute answer | `id`, `dispute_id`, `kind`, `note`, `status`, `by`, `by_name`, `at`, `decided_by_name`\*, `decided_at`\* | What administrators did. `kind` is `tracking` or `refund`. `note` has the tracking numbers or the reason. `status` is `Waiting for approval`, `Sent` or `Not approved` |
| Gateway switch | `id`, `provider`, `before`, `setting`, `reason`, `changed_by`, `changed_by_name`, `at` | Who chose another gateway, and why. `setting` is the gateway from the settings at that moment |

## Access

| Record | Fields | Meaning |
| --- | --- | --- |
| Account | `id`, `email`, `display_name`, `role`, `password_hash`\*, `email_verified_at`\*, `created_at` | One person. `role` is `customer`, `operations`, `administrator` or `courier`. The fingerprint of a password is empty when an outside service signs the person in |
| External login | `provider`, `subject`, `account_id` | The permanent number of this person at the outside service |
| Session | `token_hash`, `account_id`, `created_at`, `last_seen_at` | An open sign-in. Only a fingerprint of the key is saved |
| Failed sign-in | `id`, `email`, `at` | A wrong password, to slow down guessing |
| Email code | `id`, `account_id`, `code_hash`, `created_at`, `attempts`, `consumed_at`\* | A code to prove an email address |
| Courier shipper | `account_id`, `shipper` | The shipper that a courier works for |
| Saved address | `id`, `account_id`, `label`, `line1`, `line2`\*, `city`, `region`, `postal_code`, `is_default`, `created_at` | One entry of the address book, five at most for one customer |

## Fulfillment

### Fulfillment order

One parcel. It is a copy of what Ordering said when the parcel was made.

| Field | Meaning |
| --- | --- |
| `id`, `order_id`, `order_reference`, `created_at`, `row_version` | One order has one parcel. A replacement has its own |
| `recipient`, `address`, `delivery_service` | Who gets it, and where |
| `lines` | The units to pack |
| `packing_at`\*, `handed_over_at`\*, `delivered_at`\* | The steps |
| `shipment_id`\*, `tracking_label`\* | Made with the label |
| `last_actor_id`\* | Who recorded the last step |

The phase comes from these fields: `awaiting_packing`, `packing`, `ready_for_handover`, `handed_over`, `delivered`, or `cancelled` when no units are left.

### Investigation

| Field | Meaning |
| --- | --- |
| `id`, `order_id`, `number`, `reference`, `account_id`, `operation_id` | |
| `problem` | `not_arrived`, `delivered_not_received` or `missing_contents` |
| `sku`\*, `quantity` | What is missing |
| `description` | The words of the customer |
| `window_basis`, `deadline_at` | The last day to report: 30 days after the delivery, or 60 days after the handover when nothing was delivered |
| `status` | `reported`, `confirmed` or `not_confirmed` |
| `reported_at` | |

**Finding of the staff:** `investigation_id`, `confirmed`, `evidence`, `note`\*, `found_by`, `found_by_name`, `found_at`.

### Other records

| Record | Fields | Meaning |
| --- | --- | --- |
| Delivery tracking | `fulfillment_order_id`, `provider`, `tracking_code`, `provider_reference`, `tracking_url`\*, `status`, `updated_at` | The shipper of a parcel, and the last status |
| Courier progress | `fulfillment_order_id`, `courier_name`, `picked_up_at`\*, `failed_at`\*, `failed_reason`\*, `returned_at`\*, `updated_at` | The record exists from the moment that the courier accepts the parcel |
| Delivery default | `id`, `provider`, `changed_by`, `changed_by_name`, `changed_at` | The usual shipper. There is only one line |

## Notifications

| Record | Fields | Meaning |
| --- | --- | --- |
| Email | `id`, `to`, `subject`, `body`, `captured`, `attempts`, `next_try_at`, `sent_at`\*, `created_at` | `body` is deleted when the email is sent. `captured` means that it is only shown on a page, because the address is an example |
| Text message | `id`, `to`, `body`, `attempts`, `next_try_at`, `sent_at`\*, `created_at` | The same, for a text to the team |
| Commerce preference | `account_id`, `email_enabled`, `changed_at` | If a customer wants emails about orders. No record means yes |
| Service switch | `id`, `kind`, `service`, `before`, `reason`, `changed_by`, `changed_by_name`, `at` | Who chose another email, text or AI service, and why |
| Chat | `id`, `owner`, `customer_id`\*, `customer_name`, `started_at`, `last_at` | `owner` is the customer, or the fingerprint of a visitor's cookie |
| Chat turn | `id`, `chat_id`, `question`, `answer`\*, `error`\*, `service`, `visitor`, `milliseconds`, `at`, `links` | One question and its answer. `error` is the reason when there is no answer |
| Order of a chat turn | `chat_turn_id`, `order_id`, `reference` | An order that the answer was about, so a courier sees only questions about their parcels |
| Chat use | `id`, `visitor`, `staff`, `at` | Counts the questions of a day for the limits. It has no words |
| Alert | `key`, `message`, `opened_at` | A problem that the team was told about, and that is not solved yet |

`visitor` is a fingerprint of the internet address. The address itself is not saved.

## In more than one service

| Record | In | Fields | Meaning |
| --- | --- | --- | --- |
| Outbox message | Ordering, Payments, Fulfillment | `id`, `event_id`, `topic`, `body`, `created_at`, `published_at`\* | An event that waits, or that was sent |
| Inbox message | Ordering, Fulfillment, Notifications | `event_id`, `event_name`, `order_id`, `handled_at`, `duplicates_ignored` | An event that was handled, so a second copy does nothing |
| Outside message | Payments, Fulfillment, Notifications | `id`, `order_id`\*, `provider`, `incoming`, `method`, `path`, `status`\*, `request`\*, `response`\*, `provider_request_id`\*, `milliseconds`, `at`, `times`, `last_at` | A message to or from an [outside company](outside-companies.md#what-nexshop-saves-about-these-messages). The same question with the same answer is counted in `times` |

## Where personal data is

| Service | Personal data |
| --- | --- |
| Access | Name, email address, saved addresses |
| Ordering | Name, email address and address of each order, and what the customer wrote |
| Fulfillment | Name and address of each parcel, and what the customer reported |
| Notifications | Email address or phone number of each message, and the chats |
| Payments | The names of staff who prepared or decided something. No card number |

**Next page:** [Outside companies](outside-companies.md).
