# Contract and lifecycle decisions

Version 0.1 | October 2026 | Status: Confirmed under DEC-179 through DEC-223, the owner's answers to the questions in the owner decision queue (seventeen first, then six follow-ups from an independent review); the numeric values are product choices, not security, legal or compliance claims.

This document is the canonical record of the owner's answers to the questions that the contract review and the continuous documentation pass left open. The project owner answered each question separately and accepted the recommended option every time. Each answer is recorded as one decision (DEC-179 to DEC-223, PQA-192 to PQA-236, with DEC-196 and PQA-209 recording the added actor features) and, where it is a rule, as a business rule (BR-069 to BR-085). Where an answer defers a choice, the decision says so and the choice stays with the named owner of that work.

Written text is authoritative; diagrams add no rule. Existing decisions stay in force, including DEC-150, and anything not stated here stays OPEN. The [owner decision queue](../13-delivery/owner-decisions-needed.md) keeps each question with its options, and the [decision application plans](../13-delivery/decision-application-plans.md) say what each answer changed.

## Summary

| Subject | Decision | Rule | Outcome |
| --- | --- | --- | --- |
| Quality profiles | DEC-179 | None | The twelve profiles stay Proposed until the hosting evidence of milestone M1 |
| Request budgets | DEC-180 | None | Deferred until normal tasks have been measured |
| Retention clocks | DEC-181 | BR-069 | Clock starts, ninety-day protected history |
| Account retirement | DEC-182 | None | Owner-reviewed request, no automatic period |
| Exchange quote validity | DEC-183 | BR-070 | Fifteen minutes |
| Delivery choice validity | DEC-184 | BR-071 | Ten minutes or the source's earlier expiry |
| Basket clearing | DEC-185 | BR-072 | At readiness, from an unchanged revision only |
| Field-level UBL notes | DEC-186 | None | Stay Proposed; DEC-219 later removes the review requirement |
| Callback trust | DEC-187 | BR-073 | Authenticated adapter handoff |
| Callback errors | DEC-188 | None | One shared invalid-callback error |
| Lost responses | DEC-189 | BR-074 | Recorded outcome, never a replayed secret |
| Staff authenticator window | DEC-190 | None | Deferred to the branch security profile |
| Catalog reads | DEC-191 | BR-075 | Baseline before a visit, visit-scoped after |
| Basket quantity edits | DEC-192 | BR-076 | An edit sets the total |
| Refund outcome view | DEC-193 | BR-077 | Separate customer view |
| Stock at handover | DEC-194 | BR-078 | Committed moves to shipped once |
| Delivery quote callers | DEC-195 | None | Ordering may request quotes for a visitor |
| Customer funding detail | DEC-197 | BR-079 | Staff-only in every customer response |
| Lost activation response | DEC-198 | BR-080 | Redacted outcome, then factor recovery |
| Allocation and partial shipment | DEC-199 | None | Allocation stays intent; shipped totals are in the stock view |
| Product-page add | DEC-200 | None | Read, compute the total, submit with the revision |
| Fulfillment identity | DEC-201 | BR-082 | Own identifier per original or replacement |
| Returned non-saleable units | DEC-202 | BR-081 | Separate return-receipt ledger entry |
| Order timeline | DEC-203 | None | One storefront timeline from accepted to received |
| Receipt confirmation | DEC-204 | BR-083 | A status step only |
| When receipt can be confirmed | DEC-205 | BR-083 | Only after recorded delivery |
| Repeat sign-out | DEC-206 | None | The normal not-signed-in answer counts as signed out |
| Persona sign-out | DEC-207 | None | Persona session and visit grant are separate |
| Saved address updates | DEC-208 | None | Guarded update and guarded removal |
| Receipt availability | DEC-209 | BR-084 | At readiness, completed facts only |
| Staff order lookup | DEC-210 | BR-085 | Exactly one selector |
| Store overview counting | DEC-211 | None | UTC acceptance cohorts, current states |
| Saved address default | DEC-212 | None | Only the customer's choice sets the default |
| Low-stock default | DEC-213 | None | Five saleable units, adjustable in the view |
| Product management history | DEC-214 | None | Current state only; no change history in the first release |
| Case timeline | DEC-215 | None | A customer timeline from requested to resolved |
| Receipt wording | DEC-216 | None | Keep both names and distinguish them in the glossary |
| Closed and held orders | DEC-217 | None | A closed step and a held state on the order timeline |
| Demo delivery by the courier | DEC-227 (replaces DEC-218) | None | The shipper's courier accepts, then delivers |
| Out for delivery and estimate | DEC-228 (extends DEC-203) | None | One more timeline step and an estimated delivery range |
| How a return comes back | DEC-229 | None | Buyer drop-off or courier pickup, chosen at authorization |
| Return warehouses | DEC-230 | None | The administrator keeps them; staff choose one for a drop-off |
| Remedy for a confirmed fault | DEC-231 | None | Replacement while in stock, refund only when not |
| Choice of payment provider | DEC-232 | None | An administrator chooses, for new payments only |
| Provider messages as evidence | DEC-233 | None | All for an administrator, own order for a buyer |
| Payment provider in the fulfillment list | DEC-234 | None | Name only, for operations and administrators |
| Customer section for staff | DEC-235 to DEC-238 | None | Operations and administrators; the whole email for administrators only |
| UBL scope | DEC-219 | None | Semantic reference only; field notes stay Proposed hints; no review before coding |
| Accepted deferrals | DEC-220 | None | DEC-179, DEC-180 and DEC-190 stay deferred and do not block the gate |
| Gate sign-off | DEC-221 | None | Independent review waived; the gate signed off by the owner; M1 is the first build step |
| Several products in one request | DEC-222 | None | One ordinary request per product line, checked together by the screen |
| Promotion edit fields | DEC-223 | None | Minimum spend, dates and global limit only |

## Quality profiles and request budgets

The twelve demonstration quality profiles stay Proposed. They are reviewed against the free-tier hosting evidence collected at milestone M1 and then adopted or amended by the owner. The Confirmed sixty-second startup and three-visitor targets are unchanged (DEC-179).

The proposed request budgets for new visit starts, catalog and search reads, and commerce or staff changes are deferred until normal guided tasks have been measured, so that visitors behind a shared network are not blocked unfairly. The sign-in, proof and recovery limits of DEC-172 stay in force (DEC-180).

## Retention clocks and protected history

Content and log retention clocks start at creation, and delivery-metadata clocks start at the recorded terminal attempt. Minimal redacted financial, approval, ownership, idempotency and reconciliation history is kept for ninety days after the effect is safely resolved, and for longer while a required replay horizon or an unresolved reference remains. The periods of DEC-173 and DEC-174 are unchanged. A clock is never reset by polling, a repeated callback, a new visit or reading a message (DEC-181, BR-069).

## Account retirement

A normal customer account is retired or deleted only through an authenticated, owner-reviewed request. Interactive access is deactivated first, protected purchase and financial references are reviewed, and only what is safe to remove is removed. There is no automatic inactivity period and no new erase operation (DEC-182).

## Exchange quote validity

An exchange quote is valid for fifteen minutes from the moment it is issued. After that a new quote is reviewed, and refreshing a quote never extends a stock hold. An accepted quote keeps the fixed deadlines of its own stock hold (DEC-183, BR-070).

## Delivery choice validity

A delivery choice is valid for ten minutes from issue, or until its source's own earlier expiry. A stale or changed choice needs renewed review. An accepted order is never repriced (DEC-184, BR-071).

## Basket clearing after a purchase

The basket is cleared at purchase readiness, and only when it is still at the revision the order was prepared from. Only the accepted contribution is removed. A basket the customer edited in the meantime is left intact, and the customer is told the purchase is complete. A duplicate or uncertain clearing request applies once (DEC-185, BR-072).

## Field-level UBL notes

The sixty-one field-level notes that reference UBL 2.4 stay Proposed. Nothing claims conformance (DEC-186). The owner later narrowed the scope in writing: see UBL scope below (DEC-219).

## Callback trust and errors

Evidence from a payment, shipping or email provider reaches a service only through an integration adapter. The adapter verifies the provider's original signature and then hands the normalized result to the service under its own authenticated workload identity. A header or field that claims verification proves nothing (DEC-187, BR-073).

Shipping and email callbacks that fail the origin, handoff, association or replay check receive one shared invalid-callback error. Payments keeps its payment-specific error for amount and currency checks (DEC-188).

## Lost responses for secret-bearing commands

Sign-in, email-proof, recovery-code and staff sign-in commands carry an operation identity. A retry with the same identity returns the recorded outcome and tells the user what to do next. It never returns a consumed proof, a second code or a session credential, so a lost response means the user starts that step again (DEC-189, BR-074).

## Staff authenticator window

The acceptance window and one-use enforcement for staff authenticator codes belong to the implementation branch's security profile. Password plus authenticator and the six-digit form stay required, and the email-code lifetime does not apply to them (DEC-190).

## Catalog reads before and during a visit

Anyone may read the baseline catalog before a visit starts. Once a visit exists, every catalog and search read and every catalog change resolves only that visit's data. A visit never reads another visit's data (DEC-191, BR-075).

## Basket quantity edits

Editing a basket line sets the requested total for that variant: changing a line to five means five. Adding the same variant from a product page adds to the existing quantity. The sign-in merge of a guest basket into an account basket stays additive, as already decided (DEC-192, BR-076).

## Customer refund outcome view

A customer sees a separate refund outcome view for their own order or case, with the status and the total. The preparer, the approver and the per-payment funding detail stay staff-only (DEC-193, BR-077).

## Stock change at carrier handover

A recorded carrier handover moves committed units to shipped once. Physical on-hand and committed units decrease, shipped units increase and available stock is unchanged. On-hand plus shipped always equals the opening quantity plus receipts, corrections, resale credits and, since DEC-202, return receipts. Expiry never releases shipped stock (DEC-194, BR-078).

## Delivery quote callers

Ordering may request delivery quotes for a visitor through the shared quote operation as a scoped service caller. Customer ownership and the test or simulated source label are unchanged (DEC-195).

## Customer funding detail

Payment identifiers and per-payment funding lines stay staff-only in every customer response, including exchange quotes and case results. A customer sees credits, prices and settlement amounts. The split of a credit or refund across the original payments happens inside Payments (DEC-197, BR-079).

## Lost staff activation response

If the response that carries a staff member's recovery codes is lost, a retry with the same operation identity returns a redacted recorded outcome and never the codes, which are shown once. A staff member who lost them asks a different administrator for factor recovery through the existing process (DEC-198, BR-080).

## Allocation results and partial shipment

An allocation result keeps its original allocated quantities as intent. Shipped totals appear in the stock view. A handover may progress part of an allocation; the remaining committed units stay committed until their own handover or release, and an expiry never releases shipped units (DEC-199).

## Product-page add

A product-page add reads the current basket, computes the new total and submits it with the basket revision, so the basket command stays an absolute set. A conflicting edit leads to renewed review instead of a silent overwrite (DEC-200).

## Fulfillment order identity

Every fulfillment order, original or replacement, has its own fulfillment identifier. It is carried through acceptance, the queue, packing and shipment creation, so packing and shipment creation act on exactly the selected parcel. Every existing dispatch gate stays (DEC-201, BR-082).

## Returned non-saleable units

Physically returned units that fail the resale check are recorded as their own return-receipt ledger entry and stay on hand as non-saleable. The stock equation reads: on-hand plus shipped equals the opening quantity plus receipts, corrections, resale credits and return receipts. Operations gain no ordinary stock-receipt authority, and a return receipt is never an ordinary receipt or a resale credit (DEC-202, BR-081).

## Order timeline and receipt confirmation

The storefront shows each customer one order timeline: order accepted, payment confirmed, packing, handed to the carrier, out for delivery, delivered and received. The timeline is built from the facts that the owning services have recorded, and a step is done only when its fact is recorded. Payment confirmed does not apply to a zero total, and once an order is cancelled the later steps do not apply (DEC-203).

The customer can confirm that the order arrived. The confirmation is a status step only. It never changes a deadline, eligibility or evidence: the thirty-day return and fault windows still count from the carrier's recorded delivery, and a customer still cannot supply a different delivery date (DEC-204, BR-083).

The customer may confirm only after the carrier's delivery is recorded. If tracking never shows delivery, the existing non-delivery report applies instead (DEC-205, BR-083).

## Sign-out and persona sessions

A repeat sign-out after the session credential has been revoked gets the normal not-signed-in answer, which the client treats as signed out. No exception to authentication is made for it (DEC-206). A demonstration persona session is a grant separate from the visit grant. Signing out of a persona revokes only the persona session and leaves the visit and its visit grant untouched, and selecting a persona starts a new persona session. Token formats stay with the implementation branch (DEC-207).

## Saved address updates

A customer changes a saved address, or makes it the default, through a guarded update protected by ownership and a revision check. Removal is guarded the same way, and removing the default leaves no default until the customer picks one. Accepted orders never change (DEC-208).

## Order receipt availability

An order receipt is available once the purchase has reached readiness: payment verified, or no payment required. It lists only committed cancellations and completed financial adjustments. Pending payments and proposed refunds stay on the order page and timeline (DEC-209, BR-084).

## Staff order lookup

Staff look up an order by exactly one of an order reference or an exact customer email, never both and never neither. The lookup stays within the staff member's scope, masks the email, and offers no unfiltered or status-only list and no customer directory (DEC-210, BR-085).

## Store overview counting

The store overview, which operations staff and administrators both see, counts the orders accepted in the chosen period: the last 24 hours, the last seven days, the last 30 or 90 days, or all time, counted back from the time shown. It reports their current state at the time shown and compares each figure with the period before (DEC-226). Each order is in one state. The accepted value is the sum of the accepted totals of those orders before any later cancellation or refund (DEC-211).

## Saved address default

A saved address becomes the default only when the customer chooses it. Saving an address never sets the default by itself, whether it is the first address or the latest one saved. If the customer has not chosen a default, checkout shows the saved addresses without a preselected one (DEC-212).

## Low-stock default

The store overview's low-stock warning uses a threshold of five saleable units (DEC-213). The threshold is not changed in the view (DEC-226).

## Product management history

Administrators see every product, including drafts and archived ones, with its current state and revision. No change history of products, variants or prices is provided in the first release. Stock adjustments and staff-access actions keep their own audit histories (DEC-214).

## Case timeline

Every return, exchange and delivery-remedy case shows the customer a timeline: requested, authorized, handed over, received, inspected and resolved. A step is done only when its fact is recorded, and the inspection result is shown once it is recorded. Steps that do not apply to a case, such as handover and receipt for a delivery remedy, or any step after a rejection, show as not applicable (DEC-215).

## Receipt wording

The order receipt is the proof-of-purchase document, and the receipt confirmation is the customer's confirmation that the order arrived. Both names stay, and the [glossary](business-glossary.md) distinguishes them. Neither operation is renamed (DEC-216).

## Closed and held orders

The order timeline also covers orders that do not run to delivery. An order whose payment was declined, or whose payment window expired, ends on a closed step, and nothing is charged. A step that is current but paused, for example during a protected cancellation or a blocked fulfillment, shows as held (DEC-217).

## Out for delivery and estimated delivery

The out for delivery step is done when the courier records that the parcel left for the customer, and it keeps its time after delivery. If a failed attempt follows, the step is pending again until the courier next goes out. If a parcel is delivered without that record, the step does not apply and is left out (DEC-228).

The estimated delivery is a range from the earliest to the latest business day quoted for the chosen service: 3 to 5 for standard and 1 to 2 for express in the demonstration. Counting starts on the day after the recorded handover, or after the payment confirmation while there is no handover, so the range can move when the parcel is handed over. A new handover after a return to the warehouse starts the count again. Saturdays and Sundays are skipped; public holidays are not. The estimate disappears once the order is delivered, cancelled or closed. It is never evidence and changes no deadline, charge or eligibility (DEC-228).

## How a return comes back

Staff choose the way back when they authorize a return, exchange or fault case; without a choice it is a drop-off (DEC-229).

- **Buyer drops it off.** The case shows the name and address of the warehouse staff chose, the handover deadline and a field for the drop-off receipt number. The number is the buyer's statement, not proof: the case stays authorized until staff confirm it and record the handover. The buyer can correct the number until then. The time the system recorded the buyer's statement decides whether a confirmed handover was in time, so a later check by staff does not make it late.
- **Courier picks it up (demonstration only).** The system takes the delivery company from the order's own delivery record; nobody selects it. If none is on record, the pickup is refused and the buyer drops the items off. Only that company's courier sees the pickup, and their collection is recorded as the return handover. Staff cannot record that handover for them. The pickup stays on the courier's page until staff record the warehouse receipt.

Staff can turn a pickup that has not been collected into a drop-off. That does not restart or extend the 14 days. The way back changes no deadline, postage responsibility, inspection or refund amount. No pickup charge is defined.

**Return warehouses (DEC-230).** The administrator adds, changes and removes the warehouses; operations only choose from the list. No warehouse is preselected.

- An authorization for a drop-off, and a change from pickup to drop-off, need a warehouse.
- The case keeps a copy of the name and address. Changing or removing a warehouse never changes an existing case.
- Staff can choose another warehouse until the buyer gives a receipt number. The deadline does not change.
- Without an address the buyer is asked to wait and cannot report a drop-off.
- Names are unique, and the last warehouse cannot be removed.
- A courier pickup names no warehouse.
- A warehouse holds no stock figures. Stock remains one location and one pool (DEC-042).

## Remedy for a confirmed fault

This applies to reports of a defective, arrival-damaged or incorrect item (DEC-231). It does not change exchanges, where the customer chooses at a shortage (DEC-066).

- **At authorization.** Staff see whether every reported unit is in stock. If so, they authorize a replacement and cannot authorize a refund. If not, they authorize a refund and cannot authorize a replacement. The buyer sees which one to expect. No stock is held yet.
- **When the inspection passes.** For a planned replacement the system checks the stock again. If the units are there, it commits them and creates the replacement parcel. If they are not, the case becomes a refund.
- **If stock comes back.** Staff can send a replacement for a case that was heading for a refund, unless a refund is already prepared. An administrator must decline that refund first.
- **Never both.** A case with a replacement has nothing to refund, and this is checked again when a refund is approved.
- **Delivery.** The store pays. The replacement is its own parcel with the normal packing, handover, courier and delivery steps, and the buyer sees them on the case. The original order and its dates do not change.

Several units reported in one case are replaced or refunded together. A refund keeps the amounts of DEC-074 and the approval by a different administrator.

## Choice of payment provider

An administrator chooses the payment provider that takes new payments and gives a reason (DEC-232).

- Only a provider that is set up can be chosen. Choosing the one already in use is refused.
- The next new order uses the choice. A payment already started finishes, expires and is refunded with the provider that began it.
- Every change is kept with the old and new provider, the reason, the administrator and the time, and appears in the audit history.
- A simulated provider can be offered in a development environment only.
- Buyers do not choose. There is no choice for each customer or region, and no automatic change during an outage.

## Provider messages as evidence

The system keeps each message it exchanges with a payment provider or a delivery company (DEC-233).

- **Kept:** the company, the direction, the purpose, the address without its query, the result, the time taken, the company's own request number, and the listed fields of the request and the answer.
- **Never kept:** credentials, names, contact details, delivery addresses and card data. A field that is not on the list is left out.
- A call without an answer is kept too. An incoming message that fails its authenticity check is kept as refused, without its content.
- The same status question with the same answer is counted, not kept again.
- An administrator sees the newest messages of every company. A buyer sees those of their own order, without payment identifiers, which stay staff-only (DEC-197). Operations staff and couriers see none.
- Messages about a replacement parcel or an exchange payment appear for the administrator only.
- A message is evidence, not a decision: it changes no payment, parcel or case. Failing to keep one never stops a payment or a handover.
- Simulated companies send nothing outside, so they leave no messages.

How long messages are kept is not decided.

## Payment provider in the fulfillment list

Operations and administrators see which payment provider took the payment of each parcel and can filter by it (DEC-234).

- Only the provider name is shown. Payment identifiers and amounts are not part of it.
- A replacement parcel shows the provider of its own payment, when the buyer paid a price difference for an exchange. A free replacement shows that it has no payment.
- The name is information only. It changes no packing or handover step, and the list still works when the payment service cannot answer.

## Customer section for staff

Operations staff and administrators can open a list of customers and the page of one customer (DEC-235). There is no separate support role, and couriers and buyers are refused.

- A customer appears after signing up, before any order (DEC-237). People without an order come last, with zero totals and no last order. Access supplies them on a call between services only; Ordering leaves out anyone who already has an order. The totals cover paid orders only: how many, how much was paid, and how much was refunded, shown apart.
- A customer with one paid order is First-time and with two or more is Repeat. A customer whose last order is more than 90 days old is also Inactive (DEC-238). The groups are worked out when the list is shown and are not stored.
- The page of one customer shows the totals, every order, and the cancellations, returns, exchanges, fault reports and delivery problems with their status.
- Administrators see the whole email address. Operations staff see it masked (DEC-236). The owner service masks it, so the whole address never reaches an operations workspace.
- A search takes part of a name or one complete email address. Part of an email address finds nobody, so a masked address cannot be guessed.
- The section is read-only. Every action stays on the page of its own case.

## Demo delivery by the courier

In the demonstration, a handed-over parcel waits for its shipper's courier to accept it. The courier then records out for delivery, a failed attempt (tried again, or returned to the warehouse for a new handover) and the delivery. Only the courier's record delivers the parcel; a delivery company's tracking updates are kept for reference. The customer's order page shows each step. This replaces the earlier timer-driven simulator (DEC-218, replaced by DEC-227).

## UBL scope

UBL 2.4 stays the semantic reference for shared commerce meanings only (DEC-144), and JSON stays the service exchange format. The field-level notes in the contracts are Proposed hints that point to the closest UBL meaning. They are not a mapping profile, no review of them is required before coding, and no conformance is claimed. A later decision may adopt a real mapping (DEC-219).

## Accepted deferrals

Three choices stay deferred and do not block the coding gate: the quality profiles wait for the hosting evidence of milestone M1 (DEC-179), the request budgets wait for measurement of normal tasks (DEC-180), and the staff authenticator window belongs to the implementation branch's security profile (DEC-190). The owner accepted these as deferrals, so each stays recorded as a deferred choice rather than an open question (DEC-220).

## Gate sign-off

The owner waived the independent human review of the baseline and signed off the coding gate of DEC-150 for the demonstration. No independent review took place, and no row was read by someone who did not write the documents. The owner accepts the remaining Partial and Drafted rows, the OPEN records and the screens beyond the demonstration path as non-blocking. The hosting proof of milestone M1 is the first build step and not a documentation prerequisite. Hosting must stay free with no payment card and no paid fallback (DEC-119), and the quality profiles and request budgets are measured there (DEC-221).

## Several products in one request

A customer may choose a whole eligible purchase, selected items or part quantities in one screen. The screen sends one ordinary return or exchange request per product line, each exchanged line with its own replacement of the same product. Every case then has its own quote, hold, inspection and refund. The screen checks every line against the eligible units first and reports the outcome of each line. The contract has no batch operation and is unchanged (DEC-222).

## Promotion edit fields

An existing promotion code may change only its minimum eligible spend, its start and end dates and its global limit. Its discount type, value and eligible products stay fixed after creation. A different rule is a new code, and the old code is disabled. Edits still apply to new purchases only, and the existing limit floor stays (DEC-223, DEC-164).
