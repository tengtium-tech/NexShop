# Workflow catalog

Version 1.0 | December 2026 | Status: first version.

This page is a short overview of the thirteen workflows. Each one has a [page of its own](journeys/README.md) with the steps, the problems, the rules and a picture.

A workflow goes across the borders of the domains. For example, a return starts in [returns](../03-domains/08-returns-and-exchanges.md), needs [shipping](../03-domains/06-shipping-and-fulfillment.md) for a pickup, and ends in [refunds](../03-domains/07-cancellation-and-refunds.md). The domain pages explain the rules. The workflows show the order of the steps.

## All workflows

**Look around.** Before there is an order.

| Workflow | In short |
| --- | --- |
| [BW-001: try the store and the staff roles](#bw-001-try-the-store-and-the-staff-roles) | A visitor looks around, tries a staff role with a sample account, and can put the sample data back. |
| [BW-002: create an account and sign in](#bw-002-create-an-account-and-sign-in) | A customer registers or signs in at an outside service. The store makes the account and starts a session. |
| [BW-004: find a product and choose an option](#bw-004-find-a-product-and-choose-an-option) | A sentence becomes filters. Each product is shown once, with the cheapest option that fits. |
| [BW-005: fill a basket](#bw-005-fill-a-basket) | The customer collects options in the browser. Nothing is held and no price is fixed. |

**Buy and receive.** The way that most orders take.

| Workflow | In short |
| --- | --- |
| [BW-006: place an order and pay](#bw-006-place-an-order-and-pay) | The order is checked and saved in one step. The customer has 15 minutes to pay, and the gateway proves the payment. |
| [BW-007: pack and deliver an order](#bw-007-pack-and-deliver-an-order) | Staff pack one parcel and hand it to a shipper. The courier delivers it. |

**Change your mind, or solve a problem.** Four ways that can end in a refund, and the refund itself.

| Workflow | In short |
| --- | --- |
| [BW-008: cancel an order or a part of it](#bw-008-cancel-an-order-or-a-part-of-it) | Until packing starts, the customer cancels alone. After that, staff decide. |
| [BW-009: return an item](#bw-009-return-an-item) | The item comes back, and staff inspect it. The customer gets the money, or a new item for a fault. |
| [BW-010: exchange an item](#bw-010-exchange-an-item) | The customer gets another option of the same product, and pays or gets only the difference. |
| [BW-011: report a parcel that did not arrive](#bw-011-report-a-parcel-that-did-not-arrive) | Staff check a report about a lost parcel or missing units. The customer then chooses a new parcel or the money. |
| [BW-012: give money back](#bw-012-give-money-back) | One person prepares a refund, a different administrator approves it, and the gateway sends the money. |

**Run the shop and keep in touch.** What happens behind the customer website.

| Workflow | In short |
| --- | --- |
| [BW-003: work as staff and run the store](#bw-003-work-as-staff-and-run-the-store) | Staff do the work of their role. Administrators also manage stock, sales, coupons, free delivery and the outside services. |
| [BW-013: keep the customer informed](#bw-013-keep-the-customer-informed) | Emails tell the customer about important moments. The AI chat answers questions. |

## What all workflows have in common

- **The service that owns a fact decides.** A page can be old, so the service checks again when somebody presses a button.
- **Pressing twice does it once.** Each order, cancellation and refund has a number that is used only once.
- **No answer is not a "no".** If a payment gateway or a shipper is silent, the store asks again before it does something new.
- **A step that needs money needs a proof.** An order is paid when the gateway proves it, and a refund is complete when the gateway sent it.
- **Important steps keep the person and the time.**

## BW-001: try the store and the staff roles

A visitor looks around, tries a staff role with a sample account, and can put the sample data back.

- **Steps:** Open the store, choose a sample account, do the work of this role, reset if needed.
- **To remember:** All visitors share one store. A reset changes it for everybody.
- **Leads:** Notifications runs the reset. Every service puts back its own data.
- **States:** [LC-001](business-lifecycles.md#lc-001).

[Read the workflow](journeys/bw-001.md)

## BW-002: create an account and sign in

A customer registers or signs in at an outside service. The store makes the account and starts a session.

- **Steps:** Sign in at the outside service, Access checks the proof, a session starts.
- **To remember:** There is no guest checkout, and NexShop never sees a password of a customer.
- **Leads:** Access, with an outside sign-in service.
- **States:** [LC-002](business-lifecycles.md#lc-002).

[Read the workflow](journeys/bw-002.md)

## BW-003: work as staff and run the store

Staff do the work of their role. Administrators also manage stock, sales, coupons, free delivery and the outside services.

- **Steps:** Sign in, see what is open, do one step, and it is saved with the name.
- **To remember:** The staff list decides the role, and each service checks it again.
- **Leads:** Access for the sign-in. Each service for its own lists and settings.
- **States:** [LC-002](business-lifecycles.md#lc-002), [LC-012](business-lifecycles.md#lc-012).

[Read the workflow](journeys/bw-003.md)

## BW-004: find a product and choose an option

A sentence becomes filters. Each product is shown once, with the cheapest option that fits.

- **Steps:** Sentence, filters, results, product, option.
- **To remember:** All filters must fit the same option, and the store never drops a filter by itself.
- **Leads:** The customer website searches. Ordering gives the products and the stock.
- **States:** none.

[Read the workflow](journeys/bw-004.md)

## BW-005: fill a basket

The customer collects options in the browser. Nothing is held and no price is fixed.

- **Steps:** Add, change, check out, pay, empty.
- **To remember:** The basket stays in one browser, also after signing in.
- **Leads:** The customer website. Ordering checks prices and stock at checkout.
- **States:** [LC-003](business-lifecycles.md#lc-003).

[Read the workflow](journeys/bw-005.md)

## BW-006: place an order and pay

The order is checked and saved in one step. The customer has 15 minutes to pay, and the gateway proves the payment.

- **Steps:** Address, coupon, total, order, payment, paid.
- **To remember:** One missing unit stops the whole order, and money that comes too late is looked at by a person.
- **Leads:** Ordering. Payments talks to the payment gateway, and Fulfillment gives the delivery prices.
- **States:** [LC-004](business-lifecycles.md#lc-004), [LC-005](business-lifecycles.md#lc-005), [LC-006](business-lifecycles.md#lc-006), [LC-012](business-lifecycles.md#lc-012).

[Read the workflow](journeys/bw-006.md)

## BW-007: pack and deliver an order

Staff pack one parcel and hand it to a shipper. The courier delivers it.

- **Steps:** Pack, label, hand over, accept, out for delivery, delivered.
- **To remember:** Only the record of the courier makes an order delivered.
- **Leads:** Fulfillment. Ordering shows the progress.
- **States:** [LC-007](business-lifecycles.md#lc-007).

[Read the workflow](journeys/bw-007.md)

## BW-008: cancel an order or a part of it

Until packing starts, the customer cancels alone. After that, staff decide.

- **Steps:** Choose the units, check the parcel, cancel or ask staff, refund.
- **To remember:** Fulfillment decides if packing has started, not the page.
- **Leads:** Ordering. Fulfillment says if the units can still come out of the parcel.
- **States:** [LC-004](business-lifecycles.md#lc-004), [LC-007](business-lifecycles.md#lc-007), [LC-010](business-lifecycles.md#lc-010).

[Read the workflow](journeys/bw-008.md)

## BW-009: return an item

The item comes back, and staff inspect it. The customer gets the money, or a new item for a fault.

- **Steps:** Ask, authorize, send back, receive, inspect, refund or new item.
- **To remember:** A new item comes before a refund when something is faulty.
- **Leads:** Ordering. Fulfillment knows the shipper for a pickup.
- **States:** [LC-008](business-lifecycles.md#lc-008), [LC-010](business-lifecycles.md#lc-010).

[Read the workflow](journeys/bw-009.md)

## BW-010: exchange an item

The customer gets another option of the same product, and pays or gets only the difference.

- **Steps:** Return the item, see the price, accept, pay the difference if needed, new parcel.
- **To remember:** The new item is sent only after the inspection and any extra payment.
- **Leads:** Ordering. Payments takes the difference, and Fulfillment sends the new item.
- **States:** [LC-008](business-lifecycles.md#lc-008), [LC-009](business-lifecycles.md#lc-009), [LC-010](business-lifecycles.md#lc-010).

[Read the workflow](journeys/bw-010.md)

## BW-011: report a parcel that did not arrive

Staff check a report about a lost parcel or missing units. The customer then chooses a new parcel or the money.

- **Steps:** Report, look into it, confirm, choose, new parcel or refund.
- **To remember:** The customer chooses once, and a refund for a lost parcel includes the delivery.
- **Leads:** Fulfillment for the report and the finding, then Ordering for the solution.
- **States:** [LC-007](business-lifecycles.md#lc-007), [LC-010](business-lifecycles.md#lc-010).

[Read the workflow](journeys/bw-011.md)

## BW-012: give money back

One person prepares a refund, a different administrator approves it, and the gateway sends the money.

- **Steps:** Prepare, approve, ask the gateway, complete.
- **To remember:** Nobody approves a refund that they prepared.
- **Leads:** Payments. Ordering says what is owed.
- **States:** [LC-010](business-lifecycles.md#lc-010).

[Read the workflow](journeys/bw-012.md)

## BW-013: keep the customer informed

Emails tell the customer about important moments. The AI chat answers questions.

- **Steps:** Event, email, send. Or question, look up, check, answer.
- **To remember:** An email reports what has already happened. The chat cannot change anything.
- **Leads:** Notifications. The other services give the facts.
- **States:** [LC-011](business-lifecycles.md#lc-011).

[Read the workflow](journeys/bw-013.md)

## Shared business words

The same words mean the same thing in all workflows: customer, product, option, order, line, quantity, price, discount, tax, delivery, parcel and refund. They follow a common trade vocabulary, UBL 2.4, as [this comparison](../14-reference/edi-standards-evaluation.md) shows. The store uses the words only. It does not exchange UBL documents with other companies.

**Next page:** [The thirteen workflows](journeys/README.md), step by step.
