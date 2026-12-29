# Outside companies

Version 1.0 | December 2026 | Status: first version.

Outside companies do five kinds of work for NexShop: they take payments, carry parcels, send emails, send texts and answer chat questions. A sixth kind, the sign-in service, is on the page [Access](../06-architecture/services/access.md).

Each kind has a fixed form inside NexShop. One small part of the code, an **adapter**, translates between this form and one company. To connect a new company, a developer writes one adapter. The orders, the pages and the events stay as they are.

The names of the companies in use are in the [cloud views](../06-architecture/cloud-views.md). Every company is used with a test account: no real money moves and no real parcel travels.

## Payment gateway

Payments is the only service that talks to a gateway.

| We ask it to | We send | We read back |
| --- | --- | --- |
| Start a payment | The amount, the currency, our payment number and order number, and for a gateway with its own page the address to come back to | Its number for the payment, the status, and what the page needs to take the money |
| Tell how a payment stands | Its number for the payment | Status, amount, currency, and the reason of a decline |
| Close an unpaid payment | Its number for the payment | That it is closed, or that the customer has already paid |
| Give money back | Its number for the payment, the amount, and our refund number where it has a place for it | Completed, waiting or failed |
| Tell what it kept | Its number for the payment | The fee, or "not known yet" |
| Take proof for a dispute | Its number for the dispute, the shipper and the tracking number | How the dispute stands |
| Give disputed money back | Its number for the dispute | That the dispute is lost |

**What it sends by itself.** Some gateways send a signed message when a payment, a refund or a dispute changes. For the others, NexShop asks again until the answer is final. One of them is also asked every five minutes for new disputes.

**How we stay safe**

- **The card never comes to us.** The customer types it in a form or on a page of the gateway.
- **The amount and the currency must match** our own record before a payment counts as verified.
- **A lost answer is not a "no".** The payment or refund stays open, and NexShop asks again. Our own number travels with the request, so a repeat does not take the money twice. One gateway has no place for such a number. There, NexShop first reads what was already given back.
- **One gateway takes another currency.** Its adapter converts with a fixed rate, and NexShop itself keeps US cents.
- **A payment stays with its gateway.** When an administrator chooses another one, only new payments go there.

## Shipper

Fulfillment is the only service that talks to a shipper.

| We ask it to | We send | We read back |
| --- | --- | --- |
| Take a parcel | A tracking number or a request for a label. Depending on the shipper also our order number, or the city, state and ZIP code | The tracking number, its own number for the parcel, the status, and a tracking page if it has one |
| Tell where the parcel is | The tracking number | The status, and the steps with time, text and place |

Each shipper has its own words for a status. The adapter turns them into these: `pre_transit`, `in_transit`, `out_for_delivery`, `delivered`, `available_for_pickup`, `attempt_failed`, `returned`, `problem` and `unknown`.

**What it sends by itself.** Some shippers send tracking updates. NexShop checks the signature or the secret, and saves the status. The update alone does not mark an order as delivered: the courier does that in the staff site.

**How we stay safe**

- **The customer's name, phone number and street stay here.** A test shipper gives a sample label, so it does not need them.
- **A sample trip is marked.** Test accounts answer with a fixed trip, so the page says that its places and dates are examples.
- **No answer means no handover.** If the shipper refuses the parcel, nothing is recorded, and staff can try again or choose another one.

## Email service

| We ask it to | We send | We read back |
| --- | --- | --- |
| Send one email | The address, the subject and the text | Taken, or refused and why |

"Sent" means that the service took the email. NexShop does not know if the person got it or read it.

## Text service

| We ask it to | We send | We read back |
| --- | --- | --- |
| Send one text | The phone number and the text | Its number for the text, or a refusal |

Texts go only to the team, with alerts about the store. A customer never gets one.

**Emails and texts wait their turn.** Each one is saved first. A failed one is tried again after ten seconds, then after longer and longer waits up to one hour, 33 times in all. That is about a day. The words are deleted as soon as the message is sent.

## AI service

| We ask it to | We send | We read back |
| --- | --- | --- |
| Answer a question | The question, the last questions and answers of this chat, our instructions, and the list of facts that it may ask for | An answer, or the name of a fact that it needs |

The AI service has no way into the store. When it needs a fact, NexShop looks it up and sends it, but only a fact that this person may see. It gets offers that everybody can see, and never a private coupon.

A slow service is asked again after a few seconds, three times at most, and the first answer counts. After 40 seconds the chat says that it cannot answer now.

## What NexShop saves about these messages

Payments, Fulfillment and Notifications save each message to and from a company. This is the evidence that a payment, a parcel or an email really went out. The [record](records.md#in-more-than-one-service) is called "outside message".

- **Only fields on a fixed list are saved**, such as the amount, the status and the tracking number. A field that is not on the list is left out, so a key, a name or an address cannot slip in.
- **For the AI chat, no words are saved here.** The record shows the model, the facts it asked for and the size of the question.
- **A message with a wrong signature** is saved without its content.
- **Saving never stops the work.** If the evidence cannot be saved, the payment or parcel still goes on.

Administrators see these messages in the staff site. A customer sees those about their own order, with fewer fields.

**Back to:** [Data and contracts](README.md).
