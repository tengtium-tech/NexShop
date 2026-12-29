# Access and identity

Version 1.0 | December 2026 | Status: first version.

This domain answers three questions: who are you, what may you see, and what may you do? It also covers the basket, because a visitor fills it before anybody knows who they are.

The [Access service](../06-architecture/services/access.md) does the work. The basket stays in the customer's browser.

- [Who uses NexShop](#who-uses-nexshop)
- [How a customer signs in](#how-a-customer-signs-in)
- [How staff sign in](#how-staff-sign-in)
- [Sessions](#sessions)
- [What each role may do](#what-each-role-may-do)
- [The basket](#the-basket)
- [Saved addresses](#saved-addresses)
- [Trying the staff roles](#trying-the-staff-roles)
- [The model](#the-model)
- [Requirements](#requirements), [workflows](#workflows) and [test cases](#test-cases)
- [What the store does not do](#what-the-store-does-not-do)

## Who uses NexShop

| Role | Who it is | Where they work |
| --- | --- | --- |
| Visitor | Anybody who has not signed in | Customer website |
| Customer | Somebody with an account | Customer website |
| Operations staff | Packs parcels, handles returns and prepares refunds | Staff website |
| Administrator | Does the same, and also manages stock and settings and approves refunds | Staff website |
| Courier | Delivers parcels and collects returns for one shipper | Courier page of the staff website |

A visitor is not an account with fewer rights. The store simply does not know who it is.

## How a customer signs in

An outside sign-in service checks the customer: the password, the code by email, or an account that the customer already has at another company. NexShop never sees or stores a customer's password.

1. The customer signs in at the sign-in service, on a page inside the store.
2. The service gives the browser a short-lived proof.
3. The store hands this proof to Access once.
4. Access checks it: is it real, is it still valid, does it come from the store's own pages, and is the email address verified?
5. Access finds the account and starts a NexShop session. From here, the other services only know the NexShop session.

**The first time**, Access makes a new customer account. It also adds a made-up address, so nobody has to type a real one to try the store.

**The next time**, Access recognizes the customer by the permanent number from the sign-in service, not by the email address. An email address can change. The store keeps the name and the email address from the first sign-in, also when the customer changes them at the service later.

**If the email address already belongs to another account**, Access refuses and tells the customer to sign in the way they did before. It never joins two accounts by itself.

The customer changes the name, the password and the ways to sign in at the sign-in service. The account page of the store opens it.

## How staff sign in

Staff use a separate page and a separate session. A customer session never opens the staff website, even in the same browser.

| Way | For whom |
| --- | --- |
| Sample account with a shared password | Everybody who wants to try the staff roles. See [below](#trying-the-staff-roles) |
| An outside sign-in service for staff | A shop with its own staff. It is a setting, and it is off in the sample store |

With an outside service, two things come from different places. The service proves *who* the person is. The staff list of NexShop decides *if* they are staff, and in which role. A role that the service claims changes nothing.

The staff list is a setting that Access reads when it starts. A person who is taken off the list loses the account and all sessions at that moment.

If the service reports that the person used only one step to sign in, Access refuses. Not every service reports this. For those, the shop must switch on the second step at the service.

**Wrong passwords.** Only the sample accounts have a password in NexShop itself. While they are private, five wrong passwords in 15 minutes make the next try wait: 1 minute, then 2, 4, 8, and at most 15. An account is never blocked for good. When the sample accounts are public, wrong passwords are not counted, because a stranger could then block them for everybody.

## Sessions

| | Ends without activity | Ends in any case |
| --- | --- | --- |
| Customer | After 30 minutes | After 24 hours |
| Staff and couriers | After 15 minutes | After 8 hours |

- **Signing out ends one session.** Other devices stay signed in.
- **It works everywhere at once.** Each service asks Access on every request, so an ended session stops working in all of them.
- **The browser holds only a random key.** Scripts on the page cannot read it, and other websites cannot send requests with it.
- **Access stores only a fingerprint of the key.** Somebody who reads the database cannot use it to take over a session.

## What each role may do

| Task | Visitor | Customer | Operations | Administrator | Courier |
| --- | --- | --- | --- | --- | --- |
| Browse, search, fill a basket | Yes | Yes | | | |
| Order, pay, cancel, return | | Own orders | | | |
| Pack parcels and hand them over | | | Yes | Yes | |
| Decide on cancellations, returns and parcel problems | | | Yes | Yes | |
| Prepare a refund | | | Yes | Yes | |
| Put a returned item back in stock when it passes the inspection | | | Yes | Yes | |
| Approve a refund | | | | Yes, but not their own | |
| See the dashboard and the customers | | | Yes | Yes | |
| Manage stock and warehouses | | | | Yes | |
| See sales, coupons and the free delivery offer | Those that run now, without private coupons | The same as a visitor | All | All | |
| Start, change or end them | | | | Yes | |
| See the money ledger | | | | Yes | |
| Ask the AI chat | Products and offers | Also their own orders | Open work | Open work | Parcels of their shipper |
| Read the questions of customers | | | Yes | Yes | Only about parcels of their shipper |
| Choose the payment gateway, the usual shipper, and the email, text and AI services | | | | Yes | |
| See staff access, provider messages and disputes | | | | Yes | |
| Record a delivery, collect a return | | | | | Only for their own shipper |

Three rules go deeper than the role:

- **An order belongs to one customer.** When somebody else asks for it, the answer is "Order not found". So nobody learns if an order number exists.
- **A parcel belongs to one shipper.** A courier of another shipper gets the answer that the parcel is not with their shipper.
- **A refund needs two people.** The person who prepared it cannot approve it. The store remembers the person, not the role.

On the customers page, administrators see the full email address of a customer, and operations staff see it partly hidden. The search for one order hides a part of it for both. The public sample accounts always see it partly hidden, also as administrator.

Each service checks these rules itself. A hidden button on a page protects nothing.

## The basket

The basket is a list of options and quantities in the customer's browser. No service keeps it.

- It works without signing in, and it is still there after signing in.
- It does not follow the customer to another device or browser.
- It holds no stock and fixes no price. Prices, stock and delivery are checked when the customer orders.
- Adding an option that is already in the basket raises its quantity. Three in the basket plus two makes five.
- One order can have up to 20 different options, and up to 10 of each.

| What happens | What the customer sees |
| --- | --- |
| Not enough stock | Checkout says how many are left, or that the item is out of stock. The basket does not change by itself |
| An option is no longer sold | It leaves the basket without a message |
| The payment is confirmed | The basket is emptied |
| The payment is not finished or fails | The basket stays |

## Saved addresses

A customer can keep up to five addresses. Each has a short name, and one can be the usual address, which checkout fills in first.

- Saving an address does not make it the usual one. The customer chooses that. Only the made-up address of a new account starts as the usual one.
- If the usual address is removed, there is none until the customer chooses another.
- An address must be in one of the 48 connected states or Washington, DC.
- An order keeps its own copy. Changing a saved address never changes an order.

## Trying the staff roles

The staff sign-in page lists the sample accounts and fills in the password. A visitor chooses a role and a person.

| Sample account | How many | Why |
| --- | --- | --- |
| Operations staff | 1 | Prepares refunds |
| Administrators | 2 | One prepares a refund and the other approves it, so the two-person rule can be tried |
| Couriers | 1 for each shipper | Each one sees only the parcels of their shipper |

All visitors share one store. A visitor can see what other visitors did, and an order from the customer website appears in the staff website for everybody. The store starts with [sample orders](../02-business/07-demonstration-sample-data.md) in every state, so there is something to do in each role.

An administrator can put the whole store back to its saved sample data. This changes the store for everybody. Sessions stay, so nobody is signed out by it. The questions to the AI chat stay too, because real visitors asked them.

**When nobody has used the store for a while**, its services can be asleep. The first visitor then sees that the store is waking up, and that this can take about two minutes. The page opens by itself. If it takes longer, the page says so and keeps trying.

## The model

The [domain model](01-domain-model.md) explains the patterns. This part shows how they look in this domain.

### Records that belong together

| Root | Holds | Rule that it protects |
| --- | --- | --- |
| **Account** | Name, email address, role, outside sign-ins, saved addresses | One email address belongs to one account. Signing in never changes a role |
| **Session** | Fingerprint of the key, account, start and last activity | A session is valid only inside both time limits |

**Why a session is not a part of the account.** It is read on every request and its time changes all day. The account changes a few times a year. Apart from each other, a customer can use two devices, and neither waits for the other.

**Why an outside sign-in is its own record.** It connects "number 123 at that service" to one NexShop account. The rest of the model knows only the account. If the shop changes the sign-in service, orders and addresses do not change.

### Values

| Value | What it holds |
| --- | --- |
| **Caller** | The answer to "who is this?": account, role, name, email address, if the email address is verified, and the shipper of a courier. It is true for one request and never saved |
| **Address** | Street, city, state and ZIP code, with the rule for a valid one |

### Rules that always hold

| Rule | What protects it |
| --- | --- |
| Two people cannot register the same email address at the same moment | The database accepts each address once. The second person is told to sign in |
| A session ends on time | The limits are checked on every request, and an expired session is deleted |
| A courier has a shipper, and nobody else has one | The staff list is refused when this is wrong, and the service does not start |
| The outside service cannot make somebody staff | Customers and staff use different ways in, and the role is never read from the proof |

### How it relates to the others

Access is an **open host service**. The other services ask all the same question and get the same kind of answer. What the person may *do* is decided by the service that owns the record: Ordering for an order, Payments for a refund.

The check of the outside proof is the **anti-corruption layer**. Behind it, no other service knows which sign-in service is used. Only Access and the sign-in page of the store know.

**Access sends no events.** An event arrives a moment later, and for "is this person still signed in?" a moment is too long. So the others ask each time. The price is that they all need Access to be awake.

The **basket is outside the model** on purpose. It is a wish, not a promise. It becomes part of the business when Ordering accepts the order.

## Requirements

### Customers

| Number | Requirement |
| --- | --- |
| FR-ACC-001 | Anybody can browse, search and fill a basket without signing in. |
| FR-ACC-003 | A customer can register, sign in and get back into a lost account. |
| FR-ACC-007 | A customer can never see or change the order, payment or return of another customer. |
| FR-ACC-011 | An order needs a verified email address. |
| FR-ACC-014 | Customers sign in through the outside sign-in service. NexShop keeps no customer password. |
| FR-ACC-017 | A customer who forgot the password gets a code by email from the sign-in service. |
| FR-ACC-023 | The sign-in service verifies the email address. Access refuses a sign-in without a verified address. |
| FR-ACC-034 | Each customer sees only their own orders, also in the shared sample store. |
| FR-ACC-050 | Everybody who is signed in can sign out. This ends only the current session. |
| FR-ACC-051 | A customer changes the password at the sign-in service, which the account page opens. |
| FR-ACC-052 | A customer can save up to five addresses with a name, and choose one as the usual address. Saved addresses never change an order. |
| FR-ACC-055 | A returning customer is recognized by the permanent number from the sign-in service. A first sign-in makes a customer account. An email address that already belongs to an account is refused, and staff access is never given. |

### Basket

| Number | Requirement |
| --- | --- |
| FR-ACC-016 | The basket is still there after signing in. Quantities, prices and stock are checked at checkout. |
| FR-ACC-040 | Adding an option that is already in the basket adds up the quantities. Different options stay apart. |
| FR-ACC-041 | If there is not enough stock, checkout stops and says how many are left. The store never lowers a quantity by itself. |
| FR-ACC-042 | An option that is no longer sold leaves the basket. The store never swaps it for another one. |

### Staff and couriers

| Number | Requirement |
| --- | --- |
| FR-ACC-005 | Operations staff and administrators have different rights. |
| FR-ACC-010 | Both can prepare a refund. An administrator who did not prepare it approves it. An approval does not prove that the money has arrived. |
| FR-ACC-012 | Nobody can approve a refund that they prepared, also not after a repeated request or in another role. |
| FR-ACC-018 | With an outside sign-in service for staff, a second step is needed. A sign-in that is reported with only one step is refused. |
| FR-ACC-026 | A returned item is not put back in stock by itself. Operations staff or an administrator decide it when they record the inspection. |
| FR-ACC-027 | Both can approve or refuse a return and record the inspection. The store saves who did it. |
| FR-ACC-028 | Only administrators make, change and end sales, coupons and the free delivery offer. Operations staff can see them. |
| FR-ACC-029 | Both can confirm a parcel problem after they checked the evidence. A refund for it still needs an administrator. See [shipping](06-shipping-and-fulfillment.md). |
| FR-ACC-053 | Administrators see who has staff access: the name, the role, the way to sign in and the last activity. They cannot change it there. |
| FR-ACC-054 | Both see a dashboard with the orders, sales, customers and stock of a chosen period, the period before, and the parcels of each shipper. |
| FR-ACC-056 | A shop can let staff sign in through an outside service. The role always comes from the staff list of NexShop. |
| FR-ACC-057 | A courier works for exactly one shipper and reaches only the courier page, with the parcels and return pickups of that shipper. |

### Trying the store

| Number | Requirement |
| --- | --- |
| FR-ACC-004 | Sample staff accounts exist beside the normal customer accounts. |
| FR-ACC-030 | There is one sample account for operations staff and there are two for administrators, so a refund can be prepared and approved by different people. |
| FR-ACC-033 | The store starts with sample orders and cases in every state. New orders follow the same rules. |
| FR-ACC-035 | A sleeping store wakes up on the first visit. This can take about two minutes. |
| FR-ACC-036 | While it wakes up, the page says so and opens by itself. It does not show an empty shop as if it were ready. |
| FR-ACC-037 | Several visitors can use the store at the same time. |
| FR-ACC-038 | The number of requests of one visitor can be limited, so one visitor cannot slow down the store for others. The limit is a setting. |
| FR-ACC-039 | If the services do not answer, the page says that it takes longer than usual and keeps trying. |
| FR-ACC-047 | The staff sign-in page lists the sample accounts and fills in the password. |

## Workflows

| Number | Workflow | Where to read it |
| --- | --- | --- |
| WF-ACC-001 | Look around and fill a basket | [The basket](#the-basket) |
| WF-ACC-003 | Register and sign in as a customer | [How a customer signs in](#how-a-customer-signs-in) |
| WF-ACC-004 | Get back into an account | The sign-in service does this. It sends a code to the email address of the account |
| WF-ACC-006 | Try the staff roles | [Trying the staff roles](#trying-the-staff-roles) |
| WF-ACC-007 | Work as staff, each in their role | [What each role may do](#what-each-role-may-do) |
| WF-ACC-008 | Give somebody staff access | The person is added to the staff list, and Access is restarted. See [How staff sign in](#how-staff-sign-in) |

## Test cases

Each line says what must be true. These are descriptions of tests, not test results.

### Customers

| Number | What must be true |
| --- | --- |
| TV-ACC-001 | Without signing in, a visitor can browse, search and fill a basket. |
| TV-ACC-003 | Registering, signing in, getting back into an account and the sample staff accounts are separate ways in. |
| TV-ACC-013 | An account without a verified email address cannot place an order. |
| TV-ACC-016 | Customers sign in through the sign-in service. The password sign-in of NexShop itself is refused online. |
| TV-ACC-019 | A new password needs a valid code from the sign-in service. |
| TV-ACC-025 | A sign-in without a verified email address is refused, and no account is made. |
| TV-ACC-033 | A customer who opens the order of another customer gets "Order not found". |
| TV-ACC-056 | When a customer registers and signs in again after a lost answer, there is still one account. |
| TV-ACC-059 | After signing out, the old session is refused in every service. Sessions on other devices still work. |
| TV-ACC-060 | The account page opens the sign-in service to change the password. The store itself has no field for it. |
| TV-ACC-061 | A sixth address is refused. Changing or removing an address changes no order. The address of another customer is reported as not found. |
| TV-ACC-067 | Choosing a usual address takes this mark from the one before. Removing it leaves none. If two changes arrive together, the last one stays. |
| TV-ACC-069 | Saving an address does not make it the usual one. |
| TV-ACC-070 | A first sign-in makes one customer account without staff access. A later sign-in opens the same account, also after the email address changed at the sign-in service. |
| TV-ACC-071 | A new sign-in with an email address that already belongs to an account is refused, and nothing is connected. |
| TV-ACC-072 | A proof that is false, expired or made for another website is refused, and nothing is created. |

### Basket

| Number | What must be true |
| --- | --- |
| TV-ACC-018 | After signing in, the basket has the same items. Checkout uses today's prices and stock. |
| TV-ACC-044 | Two of an option plus three more makes five. Another option stays on its own line. No stock is held. |
| TV-ACC-045 | With five in the basket and three in stock, checkout is refused and says that three are left. The basket still says five, and nothing is charged. |
| TV-ACC-046 | An option that is no longer sold leaves the basket. The other items stay, and nothing takes its place. |
| TV-ACC-054 | Choosing the quantity three in the basket makes it three. Adding two on the product page then makes it five. |
| TV-ACC-055 | The basket is emptied when its order is paid, not before. |

### Staff and couriers

| Number | What must be true |
| --- | --- |
| TV-ACC-004 | Operations staff are refused when they call a task for administrators, also without using the page. |
| TV-ACC-012 | Operations staff cannot approve a refund. "Approved" and "Refund sent" are different states. |
| TV-ACC-014 | An administrator cannot approve a refund that they prepared. The other administrator can. |
| TV-ACC-020 | With an outside service for staff, a sign-in that is reported with only one step gets no session. |
| TV-ACC-028 | A customer or courier cannot confirm a parcel problem. A confirmed problem alone does not send a refund. |
| TV-ACC-052 | Staff use their own sign-in page. A customer session does not open the staff website. |
| TV-ACC-053 | Operations staff and administrators share pages, but only administrators see the tasks for administrators. |
| TV-ACC-062 | Only an administrator can open the staff access page. It shows no password or key. |
| TV-ACC-063 | Operations staff and administrators can open the dashboard. Customers and couriers are refused. |
| TV-ACC-068 | The dashboard counts the orders of the chosen period and compares them with the period before. Each order has exactly one state. |
| TV-ACC-073 | A person who is not on the staff list gets no staff session. A role that the outside service claims changes nothing. |
| TV-ACC-074 | A courier gets only the courier page, with the parcels of their own shipper. The other staff pages refuse them, and the courier tasks refuse other staff. |

### Trying the store

| Number | What must be true |
| --- | --- |
| TV-ACC-006 | An order from the customer website appears in the staff website, and the customer sees each step that staff record. |
| TV-ACC-029 | With one sample account for operations staff and two for administrators, a refund can be prepared by one person and approved by another. |
| TV-ACC-032 | The store has sample orders in every state, and a visitor can place new ones. |
| TV-ACC-035 | A sleeping store opens by itself after the first visit. |
| TV-ACC-036 | While the store wakes up, the page says so and shows no empty shop. |
| TV-ACC-037 | Trying again while the store wakes up places no order and changes no data. |
| TV-ACC-038 | Several visitors can shop and work as staff at the same time. Each customer sees only their own orders. |
| TV-ACC-040 | With the limit on, a visitor who sends too many requests is refused for a short time. Other visitors are not. |
| TV-ACC-041 | Such a refusal changes no order and starts no second payment. |
| TV-ACC-043 | When the services do not answer, the page does not say that the store is ready. |
| TV-ACC-051 | A visitor can open each sample staff account from the sign-in page, without registering. |

## What the store does not do

These numbers stay in the list, so that nobody looks for something that is not there.

### Buying without an account

Every order belongs to an account. So there is no guest order to find, to prove or to connect.

| Number | What is true |
| --- | --- |
| FR-ACC-002 | Checkout has one way: signed in. |
| FR-ACC-008 | There is no code by email to open a guest order. |
| FR-ACC-009 | There are no guest orders to add to an account. |
| FR-ACC-021 | There is no guest access to switch off. |
| WF-ACC-002 | There is no guest checkout. |
| WF-ACC-005 | There is no page to add guest orders to an account. |
| TV-ACC-002 | A visitor who goes to checkout is asked to sign in. |
| TV-ACC-007 | No order can be opened without signing in. |
| TV-ACC-008 | An order number alone shows nothing. |
| TV-ACC-009 | No code opens an order. |
| TV-ACC-010 | A new account starts without orders, also if its email address is known. |
| TV-ACC-011 | No order can move to another account. |
| TV-ACC-023 | There is no guest link that could still open an order. |

### A basket that is saved in the account

The basket exists once, in the browser. So there are never two baskets to put together.

| Number | What is true |
| --- | --- |
| FR-ACC-043 | No basket is saved in the account. |
| FR-ACC-044 | Nothing is put together, so nothing can be added twice. |
| FR-ACC-045 | Another device has its own basket. |
| FR-ACC-046 | Signing in does not wait for the basket. |
| TV-ACC-047 | Signing in twice does not change a quantity. |
| TV-ACC-048 | A failed sign-in leaves the basket as it was. |
| TV-ACC-049 | A change on another device does not reach this basket. |
| TV-ACC-050 | After signing in, the customer can check out at once. |
| TV-ACC-065 | With the store open in two tabs, the last change to the basket stays. |

### Pages to manage staff

Staff access is a setting, as [described above](#how-staff-sign-in). Passwords and second steps of staff belong to the outside service.

| Number | What is true |
| --- | --- |
| FR-ACC-020 | There is no page to invite staff. |
| FR-ACC-022 | There are no backup codes for staff. |
| FR-ACC-024 | Somebody who lost the second step gets help from the outside service. |
| FR-ACC-048 | There is no page to change a role or to block somebody. |
| FR-ACC-049 | Somebody who was taken off the staff list and is added again gets a new account. |
| WF-ACC-009 | There is no page to replace a lost second step. |
| TV-ACC-022 | A person who is not on the staff list cannot become staff in any page of the store. |
| TV-ACC-024 | No page asks for a backup code. |
| TV-ACC-026 | No administrator can remove the second step of another person. |
| TV-ACC-064 | No page shows a backup code. |

### A private store for each visitor

All visitors share one store and one set of data.

| Number | What is true |
| --- | --- |
| FR-ACC-006 | Visitors have no data of their own, except their own customer account. |
| FR-ACC-013 | A sample administrator works in the real shared store, also in its settings. |
| FR-ACC-015 | There is no visit that ends after some hours. Only the [session](#sessions) ends. |
| FR-ACC-019 | There is no inbox inside the store. Order emails go to the address of the account. |
| FR-ACC-025 | There is no fresh start for one visitor. An administrator resets the store for everybody. |
| FR-ACC-031 | There is no guided tour. |
| FR-ACC-032 | Every page follows the normal rules. There is no way around them for a tour. |
| TV-ACC-005 | Two visitors who use the same sample account see the same data. |
| TV-ACC-015 | A sample account has the rights of its role, and no page lets it add staff. |
| TV-ACC-017 | When a session ends, the orders stay. |
| TV-ACC-021 | A public sample account never sees the full email address of a customer. |
| TV-ACC-027 | A reset puts every service back to the same saved moment. If one service has no saved copy, nothing is reset. |
| TV-ACC-030 | Visitors look around freely, in any order. |
| TV-ACC-031 | No tour can mark a step as done. |
| TV-ACC-034 | Sample orders belong to sample customers. A new visitor does not own them. |
| TV-ACC-039 | There is no promise about how many visitors fit at the same time. |
| TV-ACC-042 | There is no separate page about the project when the services are down. |
| TV-ACC-066 | Signing out of a sample account changes nothing in the store. |

### Removing data

| Number | What is true |
| --- | --- |
| TV-ACC-057 | The store deletes no order, payment or approval by itself after some time. |
| TV-ACC-058 | The store has no page to delete an account and all its orders. |

**Next page:** [Catalog and inventory](03-catalog-and-inventory.md), the products and how many can be sold.
