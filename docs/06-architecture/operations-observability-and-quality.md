# Operations and quality

Version 1.0 | December 2026 | Status: first version.

*Chapter 12 of [the story](README.md#read-it-as-a-story): how the team notices a problem.*

The keyboard was paid, but the order does not move. The customer should not be the one who finds out first. The store looks for problems itself, tells the team, and keeps enough records to see what happened.

![Notifications asks Ordering, Payments, Access and Fulfillment every five minutes whether they have problems. When a problem starts or is solved, it sends one email through the email service, and a text message if a text service is set up, to the team.](images/notice.png)

## Alerts

Each service knows its own problems best, so each one can say what is wrong. Notifications asks them all every five minutes and adds its own.

| Problem | Who finds it |
| --- | --- |
| A service does not answer | Notifications |
| An event has waited more than five minutes to be sent | The service that sends it |
| A message could not be handled and was set aside | The service that receives it |
| A refund has waited more than an hour for the payment gateway | Payments |
| A dispute needs an answer | Payments |
| An email or a text could not be sent for a day | Notifications |

The team gets one alert when a problem starts and one when it is solved, not one every five minutes. An email or a text that cannot be sent is tried again for about a day.

Alerts are off until someone sets where they go. They need a place where Notifications stays on. Where it sleeps when idle, alerts can come late or not at all.

## What the team can look at

An administrator opens these on the staff site:

- **Messages between services:** what was sent, when it was handled, and how often a repeated one was ignored.
- **Messages with outside companies:** every call to or from a payment gateway, a shipper, the email service, the text service and the AI service, with its answer and time. Only [harmless fields](security-and-trust-boundaries.md#what-is-kept-out-of-records) are kept.
- **The money ledger:** every movement of money, and whether it still agrees with the payments, fees, refunds and disputes.
- **The stock history:** every change of a count, with the person and the reason.

Operations staff and administrators can read the questions of customers to the AI chat, also those without an answer.

Customers can open the payment and delivery messages of their own order.

Each service also writes a log of what it does and what fails. The hosting keeps these logs.

## When the store wakes up

Where the store runs for free, its services sleep when nobody uses them. The first visitor sees "The demo store is waking up", and the page opens by itself when the store is ready. The website wakes all services at once, so the visitor waits only one time.

Work that was waiting continues when a service wakes. An hourly wake-up makes sure that nothing waits for a visitor.

## Tests before a release

1. Every change to the main code starts the tests automatically.
2. The tests start all the services with real databases and a message broker, and use the store like a customer and the team would. The payment gateway and the shipper are stand-ins, so no payment or parcel leaves the test.
3. A person starts the release by hand. It stops if the tests of that exact version did not pass.

The tests also cover the bad days in this story: the same message twice, a service that was stopped, ten identical orders at the same moment, a false payment message, and two refunds at once.

## Limits of this version

- **Backups:** NexShop makes no backups of its own. An administrator can put back the saved sample data, as [chapter 4](access-and-demonstration-collaboration.md#sample-data) describes. Newer orders are lost then.
- **Going back:** there is no button to undo a release. The team releases a corrected version.
- **Database changes:** a service adds new tables by itself when it starts. It does not change existing ones.
- **Size:** the store is made for a few visitors at a time. It has not been tested with many.

**Next, chapter 13:** [where the store can run, and where it runs now](cloud-views.md).
