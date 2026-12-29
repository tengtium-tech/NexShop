# Platform foundation

Version 1.0 | December 2026 | Status: first version.

Five services make up the store. Each one has its own work, but some things must work the same way in all of them: who is asking, what happens when a message comes twice, or how a service starts. These things are built once, and every service uses them. This page lists them.

**The foundation has no business rules.** It does not know what an order or a refund is. That stays in the service that owns it.

## What every service gets

| Shared part | What it does | More about it |
| --- | --- | --- |
| **One way in** | Online, a service refuses a request that did not come through the store's websites or from another service | [Security](../06-architecture/security-and-trust-boundaries.md#one-way-in) |
| **Who is asking** | Asks Access who is signed in, every time. So after a sign-out, the old session stops working in every service at once | [Common rules](../07-data-and-contracts/common-rules.md#who-is-asking) |
| **Asking another service** | Adds the key that only the services have, waits 30 seconds at most, and turns "no answer" into one clear message for the customer | [Which service asks which](../06-architecture/system-components-and-deployment-view.md#which-service-asks-which) |
| **Refusals** | Gives every refusal the same form: a status number and one plain sentence | [Common rules](../07-data-and-contracts/common-rules.md#when-a-request-is-refused) |
| **Sending events** | Saves an event together with the change that it reports, and sends it afterwards, in order | [Messaging and recovery](../06-architecture/messaging-reliability-and-recovery.md#a-message-is-not-lost) |
| **Receiving events** | Keeps the number of each handled event, so a second copy changes nothing | [Messaging and recovery](../06-architecture/messaging-reliability-and-recovery.md#a-message-is-not-handled-twice) |
| **Background work** | Does work that nobody waits for, such as sending emails or checking a payment | [Work that nobody waits for](../06-architecture/system-components-and-deployment-view.md#work-that-nobody-waits-for) |
| **Locks** | Lets only one copy of a service do a piece of work at a time | [Below](#when-a-service-runs-as-several-copies) |
| **Records that are only added** | Makes the database refuse to change or delete a line of the money ledger or the stock history | [Records](../07-data-and-contracts/records.md#money-ledger) |
| **Evidence of outside messages** | Saves what was sent to an outside company and what came back, without secrets | [Outside companies](../07-data-and-contracts/outside-companies.md#what-nexshop-saves-about-these-messages) |
| **Problems** | Lets a service say what is wrong, so the team gets an alert | [Operations and quality](../06-architecture/operations-observability-and-quality.md#alerts) |
| **Sample data** | Saves the data of a service and puts it back, with fresh dates | [Sample data](../06-architecture/access-and-demonstration-collaboration.md#sample-data) |

Not every service needs every part. Access sends and receives no events. Only Payments, Fulfillment and Notifications save evidence of outside messages.

## The same code in every place

The store runs on one computer and on different clouds, with the same code. Settings choose what is different:

| Setting | What it chooses |
| --- | --- |
| Database | One of two database products |
| Message broker | One of four brokers |
| Secrets | Where the service reads its keys and passwords |
| Background work | All the time, or only when needed |
| Way in | The key that the websites add to each request |

A service never asks "on which cloud am I?". It reads these settings, and the rest of the code does not notice the difference. The [cloud views](../06-architecture/cloud-views.md) show what each place uses.

## How a service starts

1. **It reads its settings and secrets.** If one that it needs is missing, it stops and names the setting. It does not start half working.
2. **It waits for its database.** A database that sleeps needs time to wake up, so the service tries for about two minutes.
3. **It adds tables that are missing.** It does not change a table that is already there.
4. **It puts the guard** on the records that may only be added.
5. **It starts to answer** requests and to receive events.

## Two ways to do background work

| | The service stays on | The service sleeps when nobody uses it |
| --- | --- | --- |
| When the work runs | All the time, in short rounds | After a request that changed something, and when the hourly scheduler wakes the service |
| An event is sent | Within about a second | Before the request is finished |
| Good for | A store with many orders | A free or very cheap place to run |

In the second way, the service finishes this work before it answers. After the answer, the host may stop it at any moment.

## When a service runs as several copies

A busy host can start a second copy of a service. Then two copies could send the same email or sell the last unit twice. A lock in the service's own database prevents this:

- **Work in the background:** the copy that has the lock does the work, and the others skip it. This is used for sending events, emails and texts, for checking payments, and for alerts.
- **Placing an order:** orders go through the stock check one after the other. An order waits ten seconds at most. After that, the customer reads that the store is busy.

If a copy stops in the middle, its lock is free again at once.

## What a new service must do

A new service gets all of this with a few lines. What it must bring itself:

1. Its own database, that no other service reads.
2. For each request, a check of who may use it.
3. For each event that it receives, a change that is safe when an older event comes late.
4. For each request that must not work twice, a number that the caller sends along.
5. Its own problem checks, if something in it can get stuck.

## Limits of this version

- **Changes to existing tables** need a separate step by a person. The service adds new tables only.
- **All services share one key** for their requests to each other. A service cannot prove which of the five it is.
- **A person with full rights to the database** can still remove the guard on the ledger and the stock history.

**Back to:** [all folders](../README.md).
