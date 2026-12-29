# Messaging and recovery

Version 1.0 | December 2026 | Status: first version.

*Chapter 10 of [the story](README.md#read-it-as-a-story): a message gets lost or arrives twice, and nothing breaks.*

When the customer paid for the keyboard, Payments had to tell Ordering. What if Ordering was restarting at that moment? What if the message broker was down, or brought the same message twice? The customer must never notice. The order is paid once and sent once.

![1: Payments saves the payment and the event to send together in its database. 2: Payments sends the event to the message broker until the broker accepts it. 3: the broker delivers it to Ordering, maybe twice. 4: Ordering saves the order and the event number together in its database. 5: after too many failed tries, the broker sets the message aside with the failed messages, where it waits for a person.](images/message.png)

## Asking and telling

| Way | Used when | Example |
| --- | --- | --- |
| **Ask** another service directly | The answer is needed now | Payments asks Ordering how much is owed |
| **Tell** the others with an event | Something has happened, and others can act on it later | Payments tells that a payment is verified |

An event says what happened. It carries its own number, the order it belongs to and the time. It carries no name, address or email. A service that needs those asks Ordering.

## A message is not lost

- **The change and the event are saved together.** Either both are in the database or neither is. A crash in between cannot leave a paid order that nobody heard about.
- **Sending is a separate step.** The service sends the saved events in order and marks each one as sent. If the broker is down, the events wait in the database and are sent later.
- **The broker keeps the message** until the receiving service has saved its own work.

Where services sleep when idle, waiting events are sent after the next change, or when the service is woken every hour.

## A message is not handled twice

The same event can arrive twice, for example when a service stops just after sending it and before marking it as sent. That is allowed. The receiving service saves the number of every event it handled, together with the change it made. When the same number comes again, it changes nothing.

The same idea protects the customer's own clicks. A checkout, a cancellation or a return request carries its own number, so sending it again gives back the first result. A refund uses one number at the payment gateway, so trying again never refunds twice.

## Messages can arrive in the wrong order

Several messages are handled at the same time, so a later one can finish first. The services check the facts and not only the order of arrival:

- A late "payment declined" never undoes a verified payment.
- A late message about a parcel never moves a replacement back to an earlier step.
- An older courier step never replaces a newer one on the order's parcel.
- A payment with the wrong amount, or for an order that is already closed, is not accepted. It goes to the failed messages, because a person must look at it.

## When a message keeps failing

The broker delivers a failed message again, and the wait between tries gets longer. How many tries there are depends on the broker and its settings. After the last one, the message is set aside with the failed messages, so it does not block the others. A message that cannot be read at all is set aside at once.

Nothing is deleted at that moment. When [alerts to staff](refund-and-notification-collaboration.md#alerts-to-staff) are on, the team hears about failed messages, and about events that waited more than five minutes to be sent. On the staff site, an administrator sees an event that nobody has handled as "Sent" and not as "Handled". The failed message itself is in the tools of the broker. This version has no button to send it again.

## When an outside company does not answer

A payment gateway can take the money while its answer gets lost. Payments does not guess. It keeps the payment as waiting and asks the payment gateway what really happened. No answer is never treated as "not paid".

[Checkout and payment](checkout-and-payment-collaboration.md) and [refunds](refund-and-notification-collaboration.md#when-the-answer-is-not-clear) show this step by step.

## What this means for the customer

| What goes wrong | What the customer sees |
| --- | --- |
| A service restarts | The next step comes a little later |
| The message broker is down | The order is saved, and the next steps wait |
| The same message comes twice | Nothing |
| The payment gateway does not answer | The payment shows as waiting until the result is known |
| The email service is down | The email comes later, and the order goes on |

**Next, chapter 11:** [how the store keeps strangers out](security-and-trust-boundaries.md).
