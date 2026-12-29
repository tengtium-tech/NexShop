# Portfolio overview

Version 1.0 | December 2026 | Status: first version.

This is NexShop on one page: what it is, how an order moves through it, what makes it difficult, and where to read more.

## In short

NexShop is an online store for tech accessories. Customers shop on one website, and the team works on another one. Behind them, five small services handle accounts, orders, payments, parcels and messages.

It is a portfolio project by one person. The products are fictional, payments and parcels are tests, and it costs nothing to run.

## Follow one order

| Step | Who | What happens |
| --- | --- | --- |
| 1. Shop | Customer | Searches in plain words or asks the AI chat, picks an option and fills a basket |
| 2. Order | Customer | Signs in, chooses an address and delivery, can enter a coupon code, and places the order. The stock is held for 15 minutes |
| 3. Pay | Payment gateway | Takes the test payment and tells NexShop the result |
| 4. Pack | Operations staff | Pack the items and hand the parcel to a shipper |
| 5. Deliver | Courier | Accepts the parcel and records the delivery. The customer follows each step |
| 6. Get help | Customer | Cancels before packing, or asks for a return, an exchange or help with a fault after delivery |
| 7. Refund | Staff | One person prepares the refund, and a different administrator approves it |

## The difficult parts

| What can happen | What NexShop does |
| --- | --- |
| Two customers want the last item | Only one order is accepted. The other customer is told before paying |
| The customer clicks "Place order" many times | One order and one payment are made |
| The payment gateway does not answer | The order waits, and NexShop asks again. It never guesses the result |
| A message between services is late or arrives twice | It waits until the service is ready, and it takes effect once |
| Someone tries to approve their own refund | NexShop refuses it |
| Two refunds are sent at the same moment | Together they are never more than the payment |
| A customer returns one item of an order with a coupon | The coupon is divided over the items to the cent, so the refunds are exactly what was paid |
| The AI chat makes up a price or a coupon code | The store finds the mistake, and the answer is not shown |

Automatic tests check these cases each time the code changes.

## The five services

| Service | What it looks after |
| --- | --- |
| Access | Accounts and sign-in |
| Ordering | Products, offers, stock, orders, returns and exchanges |
| Payments | Payments, refunds and the money ledger |
| Fulfillment | Parcels and delivery |
| Notifications | Emails, alerts for the team, and the AI chat |

Each service has its own database, and no service reads the database of another. The store can run on different clouds, or on a mix of them.

## What it does not have

- Guest checkout.
- More than one coupon code for an order.
- A separate copy of the store for each visitor. Everyone shares one store.
- Real money, real parcels or a real tax calculation.
- A test with many visitors. The store is made for a few visitors at a time.

## Where to read more

| You want to know | Read |
| --- | --- |
| Why the project exists, and its goals | [Project discovery](01-concept-and-project-discovery.md) |
| What the business needs | [Business requirements](03-decisions-and-open-questions.md) |
| How the shop must work | [Business rules](../02-business/04-business-rules.md) |
| How the parts work together | [Architecture, told as a story](../06-architecture/README.md#read-it-as-a-story) |
| What works today, and what is missing | [What works today](../13-delivery/readiness-dashboard.md) |
| Where the store can run | [Cloud views](../06-architecture/cloud-views.md) |

**Next page:** [documentation structure](06-documentation-structure.md), what each folder holds.
