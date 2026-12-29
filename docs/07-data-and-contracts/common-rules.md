# Common rules

Version 1.0 | December 2026 | Status: first version.

These rules are the same in every request, event and record.

## Form

| What | Rule | Example |
| --- | --- | --- |
| Messages | JSON, with small letters and underscores in the names | `order_reference` |
| Money | Whole US cents. The name ends in `_cents`. There is no other currency | `1999` is $19.99 |
| Time | Date and time in UTC. The page shows it in the reader's own time | `2026-12-28T16:50:26Z` |
| Identifier | A short prefix that names the kind, and 32 random characters. It says nothing about the order or the customer | `ord-e93b…cf2f` |
| Product code | Fixed text for one option of a product, called `sku` | `HDS-04-WHT` |
| Order number | `NX-` and six digits. This is the number that people see | `NX-007262` |
| Address | Street, second line, city, state, five-digit ZIP code and the country `US`. Only the contiguous United States and Washington, DC | |
| Empty value | `null`, or an empty list | |

**Numbers that belong to an order** start with its order number: `NX-007262-C1` is its first cancellation, `-R1` its first return, exchange or fault report, `-D1` its first delivery problem, and `-P2` a replacement parcel.

**Knowing a number opens nothing.** The service always checks who is asking.

## Money

- **Tax is 8%** and is rounded to the cent for each line of the order, and for the delivery.
- **The service works out every price.** A page sends the amount that the customer saw, but only so that the service can compare. If the price changed, the order is refused and the page shows the new total. The amount from a page is never charged.
- **A refund is never worked out from a rounded total.** Each part is kept: items, tax and delivery.

The [business rules](../02-business/04-business-rules.md) have the prices, discounts and refund rules.

## Who is asking

| Caller | How it proves who it is |
| --- | --- |
| Customer | A session cookie of the store. It ends after 30 minutes without use, or after 24 hours |
| Staff and couriers | A session cookie of the staff site. It ends after 15 minutes without use, or after 8 hours |
| Visitor with an AI chat | A cookie that only opens this chat |
| Another NexShop service | A secret key in the `Service-Key` header |
| Outside company | A signature or a secret that only this company has |

Both cookies are hidden from scripts on the page. The service asks Access about the session on every request. The websites reach a service through the gateway, at `/api/` and the name of the service, for example `/api/ordering/catalog`.

## When the same request comes twice

A customer can click twice, and a network can lose an answer. Two things keep this safe.

**An operation number.** The page makes a new number for one intention and sends it in the `Operation-Id` header, 8 to 64 characters long. If the same number comes again, the service gives the first result and does nothing new.

| Request | Same number again | Same number with other content |
| --- | --- | --- |
| Place an order | The same order | Refused |
| Cancel units | The same cancellation | The first result |
| Ask for a return, an exchange or a fault check | The same case | The first result |
| Report a delivery problem | The same report | The first result |

**A rule in the database.** For the other steps, the database allows only one. There can be one payment for an order, one prepared refund for a cancellation or case, one parcel for an order, and one inspection for a return. The second try gets the first result, or an answer that somebody was faster.

**Two people at the same time.** When two people change the same record, the first one wins. The second one is told to look again. Nothing is overwritten in silence.

## When a request is refused

A refusal has a status number and, in the field `detail`, one plain sentence. The page can show this sentence to the person as it is.

```json
{
  "status": 422,
  "detail": "Only 3 of Voltra Glide are in stock."
}
```

| Status | Meaning | Example |
| --- | --- | --- |
| 400 | The request is not complete, or the signature of an outside company is wrong | The operation number is missing |
| 401 | Nobody is signed in | "Sign in to continue." |
| 403 | This person may not do this | Operations staff try to approve a refund |
| 404 | It does not exist, or it belongs to somebody else. The answer is the same, so nobody can find out which | Another customer's order |
| 409 | It does not fit the situation now | The parcel was already handed over |
| 422 | The content breaks a rule | A quantity of 0 |
| 429 | Too many requests | More than 600 in one minute from one place, or too many questions to the AI chat |
| 503 | A service or an outside company does not answer | "Part of the store is not available right now. Try again in a moment." |

There are no error codes. A program looks at the status, and a person reads the sentence.

## Lists

A list gives the newest records first, up to a fixed number, such as 50 orders or 500 refunds. There are no pages to turn. Where older records matter, the list has a search.

## Changes to a message

The services are released together, so a request has no version number. An event has one, `event_version`, and it is 1 for every event. A new field may be added at any time, and a reader ignores a field that it does not know.

**Next page:** [Requests](requests.md).
