# Access service

Version 1.0 | December 2026 | Status: first version.

Access knows who is signed in. Every other service asks it before it does something for a customer, a staff member or a courier.

The business rules are in [access and identity](../../03-domains/02-access-and-identity.md).

## What it decides

| Access decides | It leaves to others |
| --- | --- |
| Who a person is, and in which role | If the person may do one certain thing. The service that is asked decides that |
| If a session is still valid | Who owns an order. Ordering knows that |
| If somebody is on the staff list | The password of a customer. An outside sign-in service keeps it |
| Which shipper a courier works for | Which parcels that shipper has. Fulfillment knows that |

## What it keeps

| Record | What it is |
| --- | --- |
| Account | One person: name, email address and role |
| External login | The permanent number of this person at an outside sign-in service |
| Session | A sign-in that is active. Only a fingerprint of the key is saved |
| Courier shipper | The shipper that a courier works for |
| Saved address | An address in a customer's address book |
| Failed sign-in | A wrong password for a staff account that has its password here |
| Email code | A code to prove an email address, used only on a developer's computer |

## What it can be asked

**Signing in and out**

| Request | What it does | Who |
| --- | --- | --- |
| A sign-in with the proof of the outside sign-in service | Checks the proof, finds or creates the customer account, and starts a session | Everybody |
| `POST /staff-sessions` | Starts a session for a sample staff account | Everybody with the sample password |
| `GET /staff-sign-in-options` | Tells the sign-in page which ways are switched on | Everybody |
| `GET /staff-sign-in`, `GET /staff-sign-in-result` | Sends a staff member to an outside sign-in service, and takes them back. Off in the sample store | Everybody on the staff list |
| `GET /sessions/current` | Tells the page who is signed in. "Nobody" is a normal answer | Everybody |
| `DELETE /sessions/{kind}` | Ends the customer session or the staff session of this browser | Everybody |

**Address book and staff list**

| Request | What it does | Who |
| --- | --- | --- |
| `GET /saved-addresses` | Lists the customer's addresses | Customer |
| `POST /saved-addresses` | Adds one, up to five | Customer |
| `PATCH /saved-addresses/{id}`, `DELETE /saved-addresses/{id}` | Changes or removes one | Customer |
| `GET /staff-members` | Shows who can use the staff site, in which role, and when they were last there | Administrator |

**For the other services**

| Request | What it does | Who |
| --- | --- | --- |
| `POST /session-checks` | Answers whose session this is, with the role, or that it is not valid | Service |
| `POST /customer-accounts` | Gives the accounts for the customer list on the staff site | Service |

There is one more request, `POST /sample-buyer-sessions`. A script uses it to make sample orders as one of the sample customers. It needs its own key, and it does not exist when this key is not set. Online it opens only the sample accounts on a fixed list.

On a developer's computer, Access can also register customers itself with a password and an email code (`POST /registrations`, `POST /customer-sessions`, `POST /email-proofs`, `POST /email-proof-submissions`), or sign them in directly at other companies (`GET /sign-in-options`, `GET /external-sign-in/{provider}`, `GET /external-sign-in-result`, `POST /external-sign-in-connections`). The automated tests use this. Online, no customer account is made in this way.

## What it always protects

- **One email address, one account.** The database refuses a second one, even when two sign-ups arrive together.
- **Two accounts are never joined by themselves**, only because the email address is the same.
- **A role never comes from outside.** An outside service proves who a person is. The staff list gives the role.
- **A session key cannot be read from the database.** Only its fingerprint is there.
- **A guess is slowed down.** After five wrong passwords, the next try has to wait. This does not count for sample accounts that are public.

## Work in the background

Access has none, and it uses no events. Old sessions need no cleaning job to stop working: the time is checked on every use.

When Access starts, it reads the staff list from the settings and makes the accounts match it. A person who is no longer on the list loses the account and all sessions.

## When something fails

| What happens | What the customer or the team sees |
| --- | --- |
| The outside sign-in service does not answer | Nobody can sign in newly. People who are signed in go on working |
| Access does not answer | The product list still works, because it needs no sign-in. Everything that needs a person has to wait |
| A session ends in the middle of the work | The page asks the person to sign in again. Nothing is saved twice |

## Limits

- The staff list is a setting. A change needs a restart, and there is no page to invite somebody.
- Expired sessions that nobody uses again stay in the database, but they open nothing.

**Next page:** [Ordering](ordering.md).
