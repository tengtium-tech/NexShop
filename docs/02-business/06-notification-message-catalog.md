# Notification messages

Version 1.0 | December 2026 | Status: first version.

This page lists the emails that NexShop sends to a customer, when each one is sent, and what it says. Each message has a number, such as MSG-004, that other pages use.

An email only reports something that has already happened. It never changes an order. The order page always shows the true state, also when an email is late or lost.

## Emails about an order

Words in braces are filled in by the store. The examples use order NX-000123.

| Message | When | Subject | Text |
| --- | --- | --- | --- |
| MSG-001 | The order is accepted | We recorded order NX-000123 | We recorded your order for {items}, total {amount}. It is waiting for your test payment. |
| MSG-002 | The payment is confirmed | Test payment verified for NX-000123 | A test payment of {amount} was verified on {date}. We will tell you when your order ships. |
| MSG-003 | The payment is declined | Payment declined for NX-000123 | The payment for this order was declined, so this order is closed and nothing was charged. You can start a new checkout from your basket. |
| MSG-004 | The shipper takes the parcel | Your parcel for NX-000123 was handed to the carrier | Your parcel with {items} was handed over on {date}. This is a demo store, so no real parcel is sent. |
| MSG-005 | The parcel is delivered | Delivery recorded for NX-000123 | Delivery was recorded on {date}. You can request a return within 30 days of that date. |
| MSG-006 | A cancellation is final | Cancellation confirmed for NX-000123 | We cancelled {items}. {what is still on its way} Any refund is shown separately and is not complete yet. |
| MSG-011 | A refund is complete | Refund completed for NX-000123 | A refund of {amount} to your original test payment is complete. |
| MSG-017 | The extra payment of an exchange is confirmed | Payment received for your exchange on NX-000123 | A test payment of {amount} for the price difference was verified on {date}. We are preparing your replacement: {items}. |

Some messages have other words in a special case:

| Message | Special case | What changes |
| --- | --- | --- |
| MSG-001 | The customer used a coupon | After the total, the text adds "after {amount} off with coupon {code}", or "with free Standard delivery" |
| MSG-003 | The order was not paid in time | The subject is "Order closed for NX-000123". The text says that the order was not paid within 15 minutes and that nothing was charged |
| MSG-004 and MSG-005 | The parcel is a replacement | The subject says "Your replacement for NX-000123", and the text lists the items in the replacement parcel. MSG-005 then says nothing about a return, because a replacement cannot be returned |
| MSG-006 | The shop ran out of stock after the order | The text adds: "We ran out of stock after you ordered, and we are sorry." |
| MSG-006 | The customer got the money back through a dispute | The last sentence is: "Your payment was already given back after your dispute, so there is no other refund." |

Every email starts with the customer's name and ends with this line: "NexShop is a demonstration store with fictional products and test payments. Nothing here is a real order."

## What has no email

The customer sees these steps on the order page only.

| Message | Step |
| --- | --- |
| MSG-007 | Staff approve a return, an exchange or a fault report |
| MSG-008 | Staff refuse a request |
| MSG-009 | A returned item passes the inspection |
| MSG-010 | A returned item fails the inspection |
| MSG-012 | A refund fails |

## Emails about signing in

The outside sign-in service sends the codes for a new account and for a forgotten password. Those emails are not written by NexShop.

| Message | Purpose | Who sends it |
| --- | --- | --- |
| MSG-013 | The code that proves an email address | The sign-in service. NexShop has its own version for tests on a developer's computer only |
| MSG-014 | The code for a new password | The sign-in service |
| MSG-015 | The code that opens an order of a guest | Nobody. There is no guest checkout |
| MSG-016 | The invitation for a member of staff | Nobody. The list of staff is a setting of the store |

## Rules for every order email

- **To whom:** the email address of the customer who placed the order.
- **The customer decides:** a customer can switch order emails off. Emails that were skipped are not sent later.
- **Trying again:** if the email service does not answer, the store keeps trying for about a day. After that, an administrator can send the email again.
- **Privacy:** the text is deleted once the email is sent. An email never contains a password, card details or the data of another customer.
- **No advertising:** the store sends no newsletters, sales or coupon codes.

The [emails to customers](../06-architecture/refund-and-notification-collaboration.md#emails-to-customers) chapter shows how an event becomes an email.

**Next page:** [sample data](07-demonstration-sample-data.md), the products, people and orders in the sample store.
