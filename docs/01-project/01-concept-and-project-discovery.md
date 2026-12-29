# Project discovery

Version 1.0 | December 2026 | Status: first version.

Four questions come before any code: why build this store, who is it for, what belongs in it, and what are the limits? This page gives the answers, and the goals that the first version must reach.

## Why build it

NexShop is a portfolio project. It shows how one person takes a product from a business idea to a working website: the rules, the screens, the services behind them, the tests and the running store.

A store is a good subject because everyone knows how shopping works, and because the hard parts are hidden. A payment can stay without an answer. A parcel can come back. Two customers can want the same last keyboard. A real shop must handle all of these, so NexShop does too.

## Who it is for

| Person | What they want |
| --- | --- |
| Recruiter | Open one link from a resume, try the store without installing anything, and understand it in a few minutes |
| Engineer who interviews | See how the parts work together, and what happens when something fails |
| Customer in the story | Find a product, pay safely, follow the parcel, and get help when something is wrong |
| Staff in the story | See what needs work, and make only the changes their role allows |

## What belongs in it

One store sells its own physical products to customers in the United States, in US dollars. It is not a marketplace, so there are no other sellers to pay.

| Part | The first version |
| --- | --- |
| Shopping | Products with options, such as color, each with its own price and stock. A product that is out of stock stays visible but cannot be ordered |
| Search | Customers type plain words, such as "wireless keyboards under $75" |
| Offers | Discounts, flash sales, coupon codes, and free delivery from an amount |
| AI chat | Customers ask about products, delivery and their own orders. Staff ask what is waiting for them |
| Checkout | Customers sign in, choose an address and delivery, and pay with a test payment |
| Packing and delivery | Staff pack the order, a shipper takes it, and the customer follows each step |
| After the sale | Cancellations, returns, exchanges, replacements, delivery problems and refunds |
| Money and stock records | Every payment, gateway fee, refund and stock change is a line that nobody can edit |
| Staff roles | Operations staff handle orders. Administrators also approve refunds, and manage the stock and the offers. Couriers see only the parcels of their own shipper |

The part after the sale is not optional. Many sample stores stop at "thank you for your order", and that is where the interesting work begins.

## The limits

- **It costs nothing to run.** When a free limit is reached, the store pauses instead of creating a bill. Services may sleep when nobody is visiting.
- **Nothing is real except the software.** The products and sample people are fictional, and payments and parcels use test systems.
- **The rules do not depend on a technology.** The business rules stay the same if the store moves to another cloud or changes a payment gateway, a shipper or the AI service.

## The goals

| Goal | How NexShop reaches it |
| --- | --- |
| A recruiter can use the store and the staff site without installing anything | Both are websites, and the staff site offers sample accounts |
| The services, not the screens, protect the data | Every service checks the role and the owner again. A test proves that people reach only what is theirs |
| The complete journey works, from search to refund | Every step has its own page, and staff do their part in the staff site |
| The store survives failures | Tests send the same order ten times at once, repeat a message, lose a payment result, and stop a service from receiving messages for a while. Each order is still made once and paid once |
| It runs for free | Every part uses a free plan. The [cloud views](../06-architecture/cloud-views.md) show how |
| A visitor always finds a store with data in it | The sample data can be put back at any time by an administrator |
| Customers can search in plain words | The search understands words, categories, features and price limits |
| It is fast enough for a few visitors at a time | This still has to be measured on the online store |

The [business requirements](03-decisions-and-open-questions.md) list everything the shop needs. The [business rules](../02-business/04-business-rules.md) say how it works.

**Next page:** [questions and answers](02-questions-and-answers.md), the details of the shop.
