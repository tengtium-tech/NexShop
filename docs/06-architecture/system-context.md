# System context

Version 1.0 | December 2026 | Status: first version.

*Chapter 1 of [the story](README.md#read-it-as-a-story): who comes to the store, and which outside companies help it.*

NexShop is a store for tech accessories. A customer sees one website and buys a keyboard. Behind that simple purchase, a team packs the parcel, a courier brings it, and six kinds of outside companies do their part.

It is a demonstration store. The products and sample people are fictional, payments and parcels are tests, and no real money moves.

## The whole picture

![People on the left: a visitor and a customer use the customer store; operations staff, an administrator and a courier use the staff site. NexShop in the middle: both websites send everything to five services. Other companies on the right: a sign-in service, payment gateways, shippers, an email service, a text message service and an AI service. Results come back from the payment gateways and the shippers.](images/context.png)

## The people

| Person | What they do | What they cannot do |
| --- | --- | --- |
| Visitor | Looks around, searches, asks the AI chat, and fills a basket | Order without signing in |
| Customer | Orders, pays, tracks, cancels, returns, exchanges, and reports a fault or a delivery problem | See another customer's orders |
| Operations staff | Pack and hand over parcels, decide cancellations and returns, inspect returned items and put good ones back in stock, investigate delivery problems and prepare refunds | Approve a refund, or manage stock, offers and staff |
| Administrator | Everything operations staff do. Also approves refunds, manages stock, sales, coupons, free delivery and warehouses, sees the money ledger and who has staff access, chooses the payment gateway, the usual shipper, and the email, text and AI services, and resets the sample data | Approve a refund they prepared themselves |
| Courier | Accepts, takes out and delivers parcels, records a failed attempt, and collects returns | See the parcels of another shipper |

Customers use the customer store. The team and the couriers use the staff site, where each role sees its own screens. The services check the role again for every request, so hiding a button is never the only protection.

## The outside companies

| Company | What it does for NexShop | What NexShop still decides |
| --- | --- | --- |
| Sign-in service | Proves who the customer is and that the email is theirs | The customer's account and orders |
| Payment gateways | Take the test payment, send refunds, and report the results and disputes | What may be paid, the amount, and who must approve a refund |
| Shippers | Register the test parcel and report where it is | The delivery price, and when a parcel is packed and handed over |
| Email service | Sends order emails, and alerts to the team | What is sent, when, and to whom |
| Text messages | Sends alerts to the team | When there is something to report |
| AI service | Puts the answers of the chat into words | What it may look up, and whether an answer is shown |

- **NexShop never receives a customer's password or card number.** They go straight from the customer's browser to the sign-in service and the payment gateway.
- **There is a choice.** Several payment gateways, shippers, email services, text services and AI services can be connected. Every payment and parcel remembers its own company, so older ones finish where they started.
- **Sample people get no real email.** Messages to sample addresses stay inside the store.

## What NexShop does not trust

| It does not trust | So it |
| --- | --- |
| The browser | Checks prices, stock, roles and ownership again in the services |
| A message from outside without proof | Uses it only when its signature or secret token is valid |
| The words of an AI | Checks product names, prices, stock numbers, order numbers and coupon codes before the customer sees them |
| A missing answer | Keeps the payment waiting and asks again. It never guesses the result |
| The same message twice | Handles it once, so nothing is charged, refunded or shipped again |

**Next, chapter 2:** [what runs behind the websites, and who asks whom](system-components-and-deployment-view.md).
