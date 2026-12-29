# Test strategy

Version 1.0 | December 2026 | Status: first version.

This page says which tests the store has, when they run, and what they do not cover.

## The tests

| Kind | What it does | Why this way |
| --- | --- | --- |
| **Full tests** | Start all the services, the databases and the message broker. Then they act as a customer, a staff member and a courier, and check the answers | Most mistakes happen between the services. A test of one part alone does not find them |
| **Small tests** | Check one calculation or one decision, without the store running | A discount or a refund has many cases. Here they take almost no time |
| **Test of the website host** | Checks which requests the website passes on, and which it refuses | It is the only way into the store |
| **Database check** | Tries to change and to delete a line of the money ledger and of the stock history. The database must refuse | The rule must hold even if the program has a mistake |

There are about 140 automatic checks. They take about five minutes, with the start of the store.

## What the full tests go through

- **The normal way:** an account, an order, a payment, packing, the handover, the delivery and the receipt.
- **Changes of mind:** a cancellation before and after packing, a return, an exchange with a price difference.
- **Problems:** a declined payment, a lost parcel, missing units, a faulty item, and a stock count that finds too few units.
- **Who may do what:** each role tries something that it may not do, and the store must refuse.

## The bad days

| What goes wrong | What must be true |
| --- | --- |
| The same order arrives ten times at once | One order and one payment |
| Four customers buy the last unit at once | One gets it, and three hear that it is sold out |
| Several refunds are sent at once | Together they are never more than the payment |
| The payment gateway's message is lost | The store asks the gateway and finds the payment |
| Somebody sends a false payment message | It is refused and changes nothing |
| The same message arrives twice | It counts once |
| A service was stopped | It catches up when it is back |
| A message fails again and again | It is put aside for a person, and the others go on |

## Stand-ins

The automatic tests do not call outside companies. A test must give the same result every time, also when a company has a problem.

| Outside company | In the automatic tests |
| --- | --- |
| Payment gateway | A stand-in that approves or declines when the test says so |
| Shipper | A stand-in that makes a label |
| Email and text services | A mailbox for tests, or a prepared answer |
| AI service | A prepared answer, also wrong ones. The test checks what the store does with it |
| Sign-in service | A prepared proof. Test customers use a sign-in that only a test has |

So these tests do not show that the connection to a real company works. **A person checks that by hand,** with the test mode of the company: an order is paid, sent and refunded in the running store. The [saved messages](../07-data-and-contracts/outside-companies.md#what-nexshop-saves-about-these-messages) show what both sides said.

## When the tests run

1. Every change to the main code starts all the tests, with new and empty databases.
2. If a test fails, the logs are kept, so that somebody can read what happened.
3. A person starts a release. It stops if the tests of exactly that version did not pass.

## What is not tested automatically

- **The pages.** No test opens a browser and clicks. The websites are only built, which finds mistakes in the types. A person looks at the pages, on a computer and on a phone.
- **The basket and the results of a search.** They work in the browser. An automatic check reads thirteen sentences and compares the filters. The 36 [search examples](search-evaluation-set.md) were run through the code of the store by hand.
- **Speed and many visitors.** The time for the start and the number of visitors at once are not measured by a test.
- **A full reset of the sample data.** The tests check who may do it. The reset itself is checked by hand, because it would remove the orders of the other tests.
- **Exact deadlines.** No test waits 30 days. A person checks these rules in the code.

The [acceptance scenarios](acceptance-scenarios.md) show this for each situation.

**Next page:** [Acceptance scenarios](acceptance-scenarios.md).
