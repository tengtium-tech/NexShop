# Security

Version 1.0 | December 2026 | Status: first version.

*Chapter 11 of [the story](README.md#read-it-as-a-story): how the store keeps strangers out.*

The keyboard order holds a name, an address and a payment. The store is on the public internet, so anyone can try to read it. A stranger has to get past several checks, and each check works on its own.

![A visitor goes through the website, which adds a secret key, and the gateway, which checks the key, to Ordering, Payments, Fulfillment and Notifications. A stranger who skips the website has no key and is refused. A payment gateway or shipper sends a signed message, and the signature is checked. The services ask Access who somebody is, open their own database with their own login, and read keys and passwords from the secret store.](images/doors.png)

## One way in

The browser only talks to the website. The website passes the request on and adds a secret key that the browser never sees. The gateway and every service refuse a request without that key. A stranger who finds the address of a service gets "Use the NexShop website" and nothing else.

Services use a second key when they call each other. Some addresses accept only that one, such as the question "what is owed for this return?".

The gateway can also limit how many requests one visitor sends in a minute. Where the website goes straight to the services, the website's host can keep the limit instead. The store that is online now works that way: a visitor who sends too many requests is asked to wait a minute.

## Who is asking, and what may they see

Getting in is not enough. For every request that needs a sign-in, the service asks Access who the person is. Then it checks what that person may do. Hiding a button is never the protection.

| Someone tries to | What happens |
| --- | --- |
| Open another customer's order | "Order not found", the same answer as for an order that does not exist |
| Use a staff page as a customer | Refused. Staff have their own sign-in and their own cookie |
| See another shipper's parcels as a courier | Refused. A courier sees one shipper only |
| Approve a refund they prepared | Refused. A different administrator must do it |
| Send their own price or refund amount | It is not used. The services work out the amount |
| Ask the AI chat about another customer's order | The chat reads orders with the customer's own sign-in, so it never receives that order |
| Edit the money ledger or the stock history | No page can do it, and the database refuses to change or delete a line |
| Guess a password | After five failures, each further try has to wait longer |

The sample staff accounts are public on purpose, so the last rule does not lock them. [Signing in and sample accounts](access-and-demonstration-collaboration.md) explains how other people stay protected there.

## Messages from outside companies

A payment gateway or a shipper sends NexShop a message when something changes. Anybody could send a false one, such as "this order is paid". So each message must carry a signature or a secret code that only the real company knows. A message without a valid one is refused, and nothing is recorded.

Where the message broker calls the services itself, they check that the call really comes from the broker.

## The AI service

The AI service is an outside company too, and its answers are only text. A visitor can also try to trick it with words such as "ignore your rules". So the protection does not depend on the AI:

- **It has no key to anything.** It can only name a fact that it needs. Notifications decides whether to get it.
- **It can only read.** There is no way to change an order, a price or a refund through the chat.
- **Private coupon codes never reach it.** It cannot tell a secret that it does not know.
- **Its answer is checked** before it is shown. Prices, stock numbers, order numbers and codes must be in the facts.
- **Questions are limited** for each visitor, so nobody can use up the free plan alone. For this count, the store keeps only a fingerprint of the internet address.

The question and the facts for the answer go to the AI service. The chat tells customers not to write private details.

## Card details never reach NexShop

The customer types the card number into a field or page of the payment gateway. NexShop only gets a payment number and a result. All payments use test money: NexShop has no live payment keys and refuses to start with one where the key shows it.

## Where the secrets live

| Secret | Where it is kept |
| --- | --- |
| Keys of payment gateways, shippers, email, text and AI services | In the secret store of the hosting. A service reads them when it starts |
| Database logins | In the secret store. Each service has its own database and its own login |
| Customer passwords | Not in NexShop. The outside sign-in service keeps them |
| Sign-in sessions | Access keeps only a one-way fingerprint |

No secret is written in the code or in these pages.

## What is kept out of records

- Events between services carry no name, address or email.
- When NexShop records its messages with outside companies, it saves only a fixed list of harmless fields. Everything else is left out, so a key or an address cannot slip in.
- Operations staff and all sample accounts see customer email addresses partly hidden.
- The text of an email is deleted after it is sent.
- The record of a call to the AI service has no words from the chat. The chat itself is saved for staff.

## In the browser

The sign-in cookie cannot be read by scripts on the page, and other websites cannot send requests with it. The website that is online now also tells the browser not to show its pages inside another website.

**Next, chapter 12:** [how the team notices a problem](operations-observability-and-quality.md).
