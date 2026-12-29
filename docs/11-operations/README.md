# Operations

Version 1.0 | December 2026 | Status: first version.

This folder answers one question: how is the store kept healthy while it is online?

| Page | What it answers |
| --- | --- |
| [Quality goals](quality-requirements.md) | How fast and how reliable must the store be, and what was measured? |

How the store finds its own problems, wakes up and gets a new version is in the architecture story, in [Operations and quality](../06-architecture/operations-observability-and-quality.md).

## The main ideas

- **The store looks after itself first.** Work that was waiting goes on by itself, and a lost payment message is found again.
- **A person decides about money.** The store never guesses what happened to a payment or a refund.
- **Free hosting has a price.** The services sleep when nobody uses them, so the first visitor waits.

## When something goes wrong

| What the team sees | What it means | What to do |
| --- | --- | --- |
| "The demo store is waking up" | The services were asleep | Wait. The page opens by itself |
| "This is taking longer than usual" | A service has not answered for four minutes | Look at the hosting: is the service running, and is a free limit used up? Read its log |
| Events wait to be sent | The message broker does not accept them | Check the broker. The events are saved, and are sent when it is back |
| Messages could not be handled | A service failed several times with the same message | Read the reason in the tools of the broker and in the log. Correct the cause first. The store has no button to send the message again |
| A refund waits for the payment gateway | The gateway has not said yet if the money went back | Look at the refund at the gateway. Do not make a second one |
| A dispute needs an answer | A customer asked the bank for the money back | Answer it on the page of the disputes, before its date. Other proof than the tracking number is sent on the website of the payment gateway |
| An email or a text could not be sent | The service refused it for a day | Check the service. An administrator can change to another one that is set up |
| The AI chat does not answer | The free amount of the day is used, or the AI service has a problem | Change to another AI service, or wait for the next day. The rest of the store works |
| The numbers of the ledger do not agree | A payment, fee, refund or dispute has no line, or a wrong one | The administrator sees it on the page of the ledger. Find the cause. Lines are never changed |
| A new version has a mistake | The tests did not find it | Correct it and release again. There is no button to go back |
| The sample data is in disorder | Many people have tried the store | An administrator resets the store. Orders made after the saved copy are lost |

[Alerts](../06-architecture/operations-observability-and-quality.md#alerts) can tell the team about most of these problems. They are off until somebody sets where they go. Without them, a person has to look.

## Not part of this version

- Backups of its own.
- A plan with people who are on duty.
- A public page that shows if the store is up.

**Next page:** [Quality goals](quality-requirements.md).
