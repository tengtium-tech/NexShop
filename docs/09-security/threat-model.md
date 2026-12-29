# Threat model

Version 1.0 | December 2026 | Status: first version.

This page lists what somebody could try against the store, what stops them, and what is still possible. It covers the store as it is: a public demo with test payments. No outside expert has tested the security of the store.

The chapter about [security](../06-architecture/security-and-trust-boundaries.md) shows how the protection is built. This page looks at it from the other side.

## What is worth protecting

| What | Why |
| --- | --- |
| Orders, names and addresses | They belong to a customer |
| Payments and refunds | A mistake costs money, in a real shop |
| Stock, prices and offers | A false change hurts every customer |
| Sign-ins | Who has one can act as this person |
| Keys for outside companies | Who has one can act as the store |
| The history | It shows who did what |

## What we do not trust

- **The browser.** Everything that it sends can be changed: the price, the role, the number of an order.
- **A message from outside.** Anybody can send one and say "this is paid".
- **The words of a visitor.** A search, a description or a question to the AI chat can be a trick.
- **The AI service.** Its answer can be wrong.

## What somebody could try

### To see or change the data of others

| Somebody tries to | What stops it | Rules |
| --- | --- | --- |
| Open the order of another customer by guessing its number | The service checks the owner. The answer is "Order not found" | BR-010 |
| Do the work of staff with a customer sign-in | Staff have a separate sign-in and cookie. The service checks the role each time | BR-008, PERM-021 |
| Do more than the role allows, with a request made by hand | The service checks the role, not the page | BR-008, PERM-029, PERM-032 |
| See the parcels of another shipper as a courier | The parcel is "not found" | PERM-050 |
| Collect the email addresses of customers with a sample account | They are partly hidden, also for a sample administrator | BR-095 |
| Call a service directly, without the website | It refuses every request without a key that the browser never sees | |

### To take over a sign-in

| Somebody tries to | What stops it | Rules |
| --- | --- | --- |
| Guess the password of a customer | NexShop has no customer passwords. The sign-in service protects them | BR-007 |
| Sign in with a false or old proof | The proof is checked: who made it, for which website, and until when | BR-007 |
| Take over an account with the same email address | A second sign-in with a used address is refused, and nothing is connected | FR-ACC-055 |
| Steal the session with a script in a page | Scripts cannot read the cookie | |
| Send a request from another website with the cookie of a customer | The browser does not send the cookie with it | |
| Use an old session | It ends by itself, and signing out ends it in every service | BR-063 |
| Use a copy of the database to sign in | Only fingerprints of sessions are saved | |
| Become staff | The role comes only from the list of staff in the settings | BR-049 |

### To get money or goods

| Somebody tries to | What stops it | Rules |
| --- | --- | --- |
| Pay less by changing the price in the browser | The store uses its own prices. The payment is for the amount from Ordering | BR-016 |
| Send a false "this is paid" message | It needs a valid signature. The amount and the currency must match too | BR-019 |
| Approve the own refund | A different administrator must approve. The store checks who prepared it | BR-040, PERM-029 |
| Get two refunds, or a refund and a replacement | Each problem has one solution. The store checks again what is owed before money moves | BR-067 |
| Get more back than was paid | The payment keeps count of all its refunds | BR-067 |
| Buy the last unit twice, or use a coupon too often | Orders go through this check one after the other | BR-017, BR-023 |
| Send the same request many times | The number of the operation gives back the first result | |
| Mark a parcel as delivered with a false message | The message needs a signature or a secret, and only the courier's record counts as a delivery | PERM-052 |

### To hide something

| Somebody tries to | What stops it | Rules |
| --- | --- | --- |
| Change the money ledger or the stock history | No page can do it, and the database refuses it | BR-116 |
| Correct the stock without a trace | A correction needs a reason, and is kept with the name and the time | BR-048 |

### To misuse the AI chat

| Somebody tries to | What stops it | Rules |
| --- | --- | --- |
| Make it tell a secret | It gets only facts that this person may see. Private coupon codes never reach it | PERM-058 |
| Make it change an order or a price | It can only read | PERM-058 |
| Make it promise a wrong price | Prices, stock, order numbers and codes in an answer are compared with the facts | |
| Use up the free questions | 30 questions a day and 5 a minute for one visitor | |

### To stop the store

| Somebody tries to | What stops it | Rules |
| --- | --- | --- |
| Send very many requests | A limit for each visitor, at the gateway or at the host of the website | |
| Lock out a sample account with wrong passwords | Wrong passwords do not lock a public sample account | |
| Break the store with a lost or repeated message | Messages are saved first, and a repeated one changes nothing | |

## What is still possible

We know these limits and accept them in this version, because the store is a demo:

- **A visitor with a sample account can change the shared store.** They can end a sale or correct the stock. An administrator can put the sample data back.
- **A visitor with a sample account can see names and delivery addresses in orders.** So the checkout page asks for a made-up address.
- **One visitor can be both people of a refund,** by using two sample accounts. In a real shop, these are two people with their own sign-in.
- **The staff website has no second sign-in step** for sample accounts. A shop with real staff can use an outside sign-in service with a second step.
- **All services share one key** when they call each other. If it leaked, somebody could act as any of them, but only after finding their addresses.
- **An attack with very many computers** could make the store slow or use up its free plan. The limit for each visitor does not stop that.
- **A person with full rights to a database** can remove its guard and change the history.

**Next page:** [Privacy and data lifecycle](privacy-and-data-lifecycle.md).
