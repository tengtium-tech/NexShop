# Privacy and data lifecycle

Version 1.0 | December 2026 | Status: first version.

This page says which personal data the store keeps, who can see it, where it goes, and when it goes away. It describes what the store does. It is not legal advice, and it does not claim that the store follows a certain law.

**The store is a public demo.** Everybody can open the staff website with a sample account. So the store asks customers not to use real details: a new account starts with a made-up address, the checkout page says that others can see the address, and the AI chat asks not to share personal details.

## What is kept, and where

| Data | Service | Why |
| --- | --- | --- |
| Name and email address of the account | Access | To know the customer |
| Address book, five addresses at most | Access | To fill in the checkout |
| Name, email address and delivery address of each order | Ordering | To send the order. It is a copy, so a later change of the account does not change an old order |
| Reasons and descriptions that a customer writes | Ordering, Fulfillment | To decide about a cancellation, a return or a missing parcel |
| Name and address of each parcel | Fulfillment | To deliver it |
| Email address and subject of each email | Notifications | To see what was sent |
| Questions to the AI chat, and the answers | Notifications | So that the customer can go on, and staff can help |
| Fingerprint of the internet address of a chat visitor | Notifications | To count the questions |
| Names of staff who decided something | All but Access | For the history |

The page about [records](../07-data-and-contracts/records.md) lists every field.

**What the databases do not have:** card numbers, passwords of customers, the internet address itself, and the text of an email that was sent.

## Who can see it

| Who | What they see |
| --- | --- |
| The customer | The own account, addresses, orders and chat |
| Operations staff | Names and delivery addresses in their work, chats, and email addresses partly hidden |
| Administrator | The same, with the whole email address on the page about customers |
| Sample administrator | Like an administrator, but the email address is always partly hidden |
| Courier | Name and address of the parcels and pickups of one shipper, and the chat questions about these parcels |

A customer sees the notes of the staff, but not what staff wrote down as evidence, and not who worked on a refund.

## What leaves the store

| Company | What it gets | What it does not get |
| --- | --- | --- |
| Sign-in service | The email address, the password and what the customer types there | Orders |
| Payment gateway | The amount, and the numbers of the payment and the order. The customer types the card there | Name and address from NexShop |
| Shipper | The order number, or the city, state and ZIP code | Name, phone number and street |
| Email service | The email address and the text of the email | |
| Text service | The phone number of the team, and the alert | Anything about a customer |
| AI service | The question, the last answers, and facts about products or the own orders | The name, the email address, the delivery address and the payment number, unless the customer types them in the question |

Between the services, events carry no name and no address. The saved [messages with outside companies](../07-data-and-contracts/outside-companies.md#what-nexshop-saves-about-these-messages) have only harmless fields.

## When it goes away

| Data | How long |
| --- | --- |
| Text of an email or a text message | Until it is sent. If it can never be sent, it stays until the sample data is reset |
| Session | Stops working after 30 minutes without activity or 24 hours. For staff, after 15 minutes or 8 hours. It is deleted at the sign-out, or when somebody tries to use it after that time |
| Count of chat questions | One day. The next question deletes the old ones |
| Saved address | Until the customer deletes it |
| Orders, parcels, payments, refunds, the ledger and all histories | Until the sample data is reset |
| Accounts | Until the sample data is reset. The account at the sign-in service is separate and stays |
| Chats | They stay, also after a reset |

**A reset** puts every service back to its saved copy. What came later is gone: accounts, orders and addresses. What is in the saved copy comes back. Only chats, open alerts and sessions are not touched.

## Limits of this version

- **No page deletes an account with its orders.** A customer cannot do it alone. Whoever runs the store must do it in the database.
- **No page gives a customer a copy of all their data.** The account and order pages show it.
- **Nothing is deleted by age,** apart from the count of chat questions. An old session stops working. If nobody uses it again, its line stays, with only a fingerprint.
- **Chats have no end date.** They hold the name of the customer and everything that was typed.
- **Backups** of the host can still have data that was deleted in the store. The time depends on the host.

A shop with real customers needs answers to these points first.

**Back to:** [Security and access](README.md).
