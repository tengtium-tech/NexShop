# Quality goals

Version 1.0 | December 2026 | Status: first version.

This page says how fast and how reliable the store should be, how the store reaches it, and what is known today. These are goals for a sample store with a few visitors at a time. They are not promises.

## What is known

| Word | Meaning |
| --- | --- |
| **Measured** | Somebody measured the time in the store that is online |
| **Tested** | An automatic test checks it before each release, but not with a large number of visitors |
| **Partly** | A part of the goal is measured or tested. The text says which |
| **Not measured** | The store is made for it, but nobody has checked the number |

"95 of 100" means that at least 95 of 100 tries must reach the goal. The slowest ones may take longer.

## Speed

| Number | Goal | How the store does it | Known today |
| --- | --- | --- | --- |
| NFR-DEM-001 | A visitor can start within 60 seconds, also when the services were asleep | The website wakes all services at once, and opens by itself | **Partly.** The store that is online now answered after 11 seconds in one try. On a slower free host it took about two minutes, so there the goal is missed |
| NFR-DEM-003 | Products, basket and orders are there within 2 seconds, in 95 of 100 tries | One request brings all products. The basket is kept in the browser | **Partly.** The list of products took 1.3 seconds or less in 95 of 100 tries. The slowest took 5.1 seconds. Order pages are not measured |
| NFR-DEM-004 | A search shows its result within 2 seconds, in 95 of 100 tries | The browser searches in the products that it already has, without a request | **Not measured** |
| NFR-DEM-005 | The store confirms an action within 3 seconds, in 95 of 100 tries. The page shows within 1 second that it is working | The answer comes when the action is saved. Slow work, such as an email, comes after it | **Not measured** |
| NFR-DEM-006 | A new step is on the order page within 5 seconds, and its email leaves within 30 seconds, in 95 of 100 tries | An open order page asks again after 1.5 seconds. Emails are sent as soon as possible | **Partly.** A test checks that the email about a payment is ready within 8 seconds. No real email service is part of it |

The numbers for the products come from December 2026: three visitors at once, 40 requests each, from one place. They have the time of the network, but not the time that the browser needs to draw the page.

## Several visitors

| Number | Goal | How the store does it | Known today |
| --- | --- | --- | --- |
| NFR-DEM-002 | Three visitors use the store and the staff website for ten minutes, and nobody sees or changes the work of another | Each request is checked against the person who is signed in. Two changes of the same order at the same moment cannot overwrite each other | **Partly.** Tests check who may see what, and actions at the same moment. Ten minutes with three people were not tried |
| NFR-DEM-007 | At least 95 of 100 requests get the right answer in these ten minutes | A request that the hosting refused because it was busy is sent again, if nothing has happened yet | **Partly.** All 120 requests for the products worked, in 35 seconds |
| NFR-DEM-008 | The goals for speed are also true with the sample data and at least 20 more orders | An order page reads only its own order, not the whole list | **Not measured** |

Three visitors are the size of the check, not a limit of the store. One visitor can send only a certain number of requests in a minute. After that, the store asks to wait.

## Reliability

| Number | Goal | How the store does it | Known today |
| --- | --- | --- | --- |
| NFR-DEM-009 | After a stop, a service continues its waiting work within 60 seconds | The work is saved in the database and in the message broker, not only in memory | **Tested.** Ordering stops receiving while a payment arrives. After it starts again, the order is paid within 25 seconds |
| NFR-DEM-010 | When an outside service is back, open work is in order within 2 minutes | The store asks the payment gateway about open payments, and sends waiting events and emails again | **Partly.** A test loses the message about a payment. The store finds the payment within 45 seconds. Longer breaks can take longer, because the wait between tries grows |
| NFR-DEM-011 | The sample data is back within 15 minutes | An administrator resets the store with one button | **Partly.** The reset was done by hand and worked. Its time was not written down. It is not a backup: newer orders are lost |
| NFR-DEM-012 | No mistake at all in four things: nobody sees the data of another person, nothing is paid or refunded twice, nobody gets both a replacement and a refund, and nothing is sold that is not there | Each service checks its own rules again when it saves | **Tested,** with ten identical orders, several refunds and four buyers of the last unit at the same moment |

NFR-DEM-012 is the most important goal. The store may be slow for a moment, but it may not be wrong. No goal for speed is a reason to leave out a check.

## Measuring again

1. Use the store that is online, and write down the month, the host and the number of requests.
2. Measure the first start after a quiet time separately from the normal use.
3. Do not leave out slow or failed requests.
4. Do not send real load to the outside companies.
5. If a goal is missed, write it here. Do not change the goal to fit the result.

**Back to:** [Operations](README.md).
