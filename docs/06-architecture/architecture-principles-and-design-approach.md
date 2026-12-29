# Architecture principles

Version 1.0 | December 2026 | Status: first version.

The [chapters of the story](README.md#read-it-as-a-story) show how NexShop works. This page explains the thinking behind them: twelve principles, how the business shapes the design, and how the code inside each service is organized.

## The twelve principles

| ID | Principle | What it means in NexShop |
| --- | --- | --- |
| ARC-001 | Start from the business, then place the services | A service exists because its facts and rules belong together. A screen, a table or a folder of documents is not a reason for a service. The business has twelve areas, and [five services](bounded-contexts-and-service-boundaries.md) hold them |
| ARC-002 | Give each word one meaning inside a border | Ordering says "order" and Fulfillment says "parcel" for the same purchase, because each decides something different. Words are translated at the border |
| ARC-003 | One owner for each fact | Only Ordering changes stock, and only Payments says that money arrived. The owner also protects the rule when two people act at the same moment |
| ARC-004 | Choose the inner structure for each service | A service with many rules gets layers. A small service is organized by feature. See [inside the services](#inside-the-services) |
| ARC-005 | The owner decides, not the screen | A website may hide a button to help people, but the service checks the rule again. A payment page that says "success" proves nothing. Payments checks it with the payment gateway |
| ARC-006 | Plan for the outside to fail | Every payment gateway, shipper, email, text and AI service can be slow, silent or wrong. A missing answer means "not known yet". It never means yes or no |
| ARC-007 | Keep data private to its service | A service asks another service, or hears its events. It never reads another service's database, not even when both databases run on the same server |
| ARC-008 | One safe step inside a service, small steps between services | Stock, coupon use and order are saved in one step, because one service owns them. Payment and packing follow as separate steps, and each can be repeated safely |
| ARC-009 | Keep facts, messages and tables apart | An event has a business name, such as "payment verified", and carries only what others need. It is not a copy of a database table |
| ARC-010 | Use a pattern only where it helps | Orders and returns have rich objects with rules. A list for the staff dashboard is a plain query |
| ARC-011 | Same behavior everywhere | The database, the message broker and the place where the store runs can change. The business rules do not change with them |
| ARC-012 | Say only what is proven | The documents state the limits of the store as clearly as its features. A diagram is not a test |

## How the business shapes the design

NexShop uses domain-driven design. The idea is to agree on the words and rules of the business first, and to let the software follow them.

It works on two levels:

- **The large borders.** Which facts and rules belong together, and who owns them? The answer gives the five services. Products, stock, offers, orders and returns are together in Ordering, because the last unit in stock, the last use of a coupon and the order must be saved in one step.
- **The rules inside a border.** Which records may only change together, and which steps are allowed? For example, a parcel cannot be delivered before it is handed over.

The [domain model](../03-domains/01-domain-model.md) explains both levels in full, with each pattern and the reason for it.

## Inside the services

Services do not have to look the same inside. The number of rules decides.

| Service | Structure | Why |
| --- | --- | --- |
| Ordering | Four layers | It has the most rules: prices, offers, stock, checkout, cancellations, returns, exchanges and what the shop owes |
| Access, Payments, Fulfillment, Notifications | By feature | Each has fewer rules. Everything for one feature is in one place, so a change is easy to find and to read |
| Gateway | One small program | It passes requests on and makes no business choices |

### Layers, in Ordering

| Layer | What it holds | What it must not know |
| --- | --- | --- |
| Business rules | Orders, stock, offers, cases, and the rules that always hold | The web, the database, other services |
| Use cases | One class for each subject, such as purchases, cancellations or coupons, with one method for each thing a person can do. This layer also says what it needs from outside, for example "give me today's delivery prices" | Which database product is used, and how another service is called |
| Outside connections | The database, the calls to other services, and the events that arrive | Business choices |
| Web | Who is asking, and which use case to start | Business rules |

Dependencies point inwards: the outer layers know the inner ones, and never the other way round. The projects are set up so that the business rules cannot use the web or the database by accident.

The use cases work with records through the database library directly. There is no extra layer that hides it. This keeps the code short, and the library already works with more than one database product.

### Features, in the other four

One folder holds one feature, such as refund proposals or the money ledger. In it are the web addresses, the rules and the shapes of the requests. The database records are in a folder next to the features. What talks to an outside company has its own place behind one common shape, so a payment gateway or a shipper can be added without changing the features.

### Shared code

Shared code holds only what every service needs: sending and receiving events, checking who is signed in, locks, and reading settings. It holds no business rules. The events that services exchange are described once, in a small shared project.

## Domain models and exchange contracts

What a service stores and what it tells others are two different things.

- **Between a website and a service**, requests and answers are JSON. An answer holds what the screen needs, and nothing secret.
- **Between services**, an event names the fact, the record it is about, a number of its own and the time. The receiver uses that number to ignore a repeat.
- **With outside companies**, their words and statuses are translated at the border. The rest of the service sees only NexShop's own words.

The [data and contracts folder](../07-data-and-contracts/README.md) has the details.

## What the design leaves out

| Not used | Why |
| --- | --- |
| One database transaction across services | Saved events and safe repeats give the same result without locking several databases together |
| A central program that directs all the services | Each service knows its next step and announces what happened |
| Rebuilding records from their events | Records are stored as they are now. Money and stock also keep a history that only grows |
| One structure for all the services | Four extra layers in a small service add files, and no safety |
| An automatic check of the layers | The project setup prevents the most important mistakes. No separate test watches the rest |

## Sources

| Idea | Source |
| --- | --- |
| Domain-driven design | Eric Evans, [Domain-Driven Design Reference](https://www.domainlanguage.com/wp-content/uploads/2016/05/DDD_Reference_2015-03.pdf) |
| Dependencies that point inwards | Robert C. Martin, [The Clean Architecture](https://blog.cleancoder.com/uncle-bob/2012/08/13/the-clean-architecture.html) |
| Code organized by feature | Jimmy Bogard, [Vertical Slice Architecture](https://www.jimmybogard.com/vertical-slice-architecture/) |

**Back to** [the architecture index](README.md).
