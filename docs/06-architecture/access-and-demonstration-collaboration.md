# Signing in and sample accounts

Version 1.0 | December 2026 | Status: first version.

*Chapter 4 of [the story](README.md#read-it-as-a-story): a customer signs in, and so does the team.*

The customer from [chapter 1](system-context.md) wants the keyboard. Looking around needs no account, but an order needs to belong to somebody. So the customer signs in first.

On the other side, somebody has to pack that keyboard. The team signs in too, through a different door.

![Two ways in. A customer uses the customer store: the store signs the customer in with the outside sign-in service, sends the proof to Access, and Access checks the proof. The team uses the staff site, which sends a sample account and the shared password to Access. Ordering, Payments, Fulfillment and Notifications all ask Access who somebody is.](images/signin.png)

Both doors lead to **Access**. It is the only service that keeps accounts, sessions, saved addresses and staff roles.

## Customer sign-in

1. The customer signs in with the outside sign-in service and gets a proof that is valid for a short time.
2. The store sends that proof to Access once.
3. Access checks the proof and starts a NexShop session.

NexShop never receives or stores the password. Access accepts the proof only when all of these are true:

- The sign-in service signed it, and it has not expired.
- It was made for a page of the NexShop store, not for another website.
- It contains an email address that the customer has verified.

The first sign-in creates the NexShop account and adds a made-up delivery address, so nobody has to type their own. A customer can keep up to five addresses. An order keeps its own copy of the address, so a later change does not touch it.

Visitors can browse and fill a basket without an account. They must sign in to order.

## Sessions

| Person | Ends without activity | Ends in any case |
| --- | --- | --- |
| Customer | After 30 minutes | After 24 hours |
| Staff and couriers | After 15 minutes | After 8 hours |

The session is a random code in a cookie. Access stores only a one-way fingerprint of it, so a copy of the database cannot be used to sign in. Customers and staff have separate cookies.

Every other service asks Access who the person is, each time a request needs a sign-in. Signing out therefore works everywhere at once. If Access does not answer, the request is refused with a "try again" message.

## Staff and couriers

Staff and couriers use sample accounts with one shared sample password. The sign-in page of the staff site lists them, so a visitor can try each role.

| Role | Sees |
| --- | --- |
| Operations | Orders, parcels, returns, delivery problems, refund preparation, customers, and the sales and coupons without changing them |
| Administrator | The same, plus stock, changing sales and coupons, refund approval, the money ledger, settings, history and the sample data |
| Courier | Only the parcels and return pickups of one shipper |

The accounts are public, so the store protects other people:

- Customer email addresses are partly hidden, even from the sample administrator.
- Failed sign-ins do not lock a public sample account. Otherwise a stranger could block it for everyone.
- The person who prepares a refund can never approve it, so the two sample administrators have separate accounts.

Sign-in with a work account is built too. It is switched off, because this store is for visitors.

## Sample data

All visitors share one store and one set of orders. An administrator can put the store back to its saved sample data:

1. The store asks every service whether it has a saved copy. If one is missing or does not answer, nothing changes.
2. Every service then puts back its own copy.
3. If one service fails halfway, running the reset again repairs it.

Open alerts stay after a reset, so the same alert is not sent twice. The questions to the AI chat stay too, because real visitors asked them. The money ledger and the stock history start again from the saved copy. This is the only moment when the database lets their lines go.

**Next, chapter 5:** [the customer finds a product and fills a basket](catalog-basket-and-management-collaboration.md).
