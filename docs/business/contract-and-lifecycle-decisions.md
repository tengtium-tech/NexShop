# Contract and lifecycle decisions

Version 0.1 | October 2026 | Status: Confirmed under DEC-179 through DEC-223, the owner's answers to the questions in the owner decision queue (seventeen first, then six follow-ups from an independent review); the numeric values are product choices, not security, legal or compliance claims.

This document is the canonical record of the owner's answers to the questions that the contract review and the continuous documentation pass left open. The project owner answered each question separately and accepted the recommended option every time. Each answer is recorded as one decision (DEC-179 to DEC-223, PQA-192 to PQA-236, with DEC-196 and PQA-209 recording the added actor features) and, where it is a rule, as a business rule (BR-069 to BR-085). Where an answer defers a choice, the decision says so and the choice stays with the named owner of that work.

Written text is authoritative; diagrams add no rule. Existing decisions stay in force, including DEC-150, and anything not stated here stays OPEN. The [owner decision queue](../delivery/owner-decisions-needed.md) keeps each question with its options, and the [decision application plans](../delivery/decision-application-plans.md) say what each answer changed.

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
| Demo tracking pace | DEC-218 | None | The labeled simulator advances tracking on a timer |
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

The storefront shows each customer one order timeline: order accepted, payment confirmed, packing, handed to the carrier, delivered and received. The timeline is built from the facts that the owning services have recorded, and a step is done only when its fact is recorded. Payment confirmed does not apply to a zero total, and once an order is cancelled the later steps do not apply (DEC-203).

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

The administrator's store overview counts the orders accepted today (the current UTC day) or in the last seven UTC days, and reports their current state at the time shown. Each order is in one state. The accepted value is the sum of the accepted totals of those orders before any later cancellation or refund (DEC-211).

## Saved address default

A saved address becomes the default only when the customer chooses it. Saving an address never sets the default by itself, whether it is the first address or the latest one saved. If the customer has not chosen a default, checkout shows the saved addresses without a preselected one (DEC-212).

## Low-stock default

The store overview's low-stock warning uses a default threshold of five saleable units. The administrator may change the threshold in the view (DEC-213).

## Product management history

Administrators see every product, including drafts and archived ones, with its current state and revision. No change history of products, variants or prices is provided in the first release. Stock adjustments and staff-access actions keep their own audit histories (DEC-214).

## Case timeline

Every return, exchange and delivery-remedy case shows the customer a timeline: requested, authorized, handed over, received, inspected and resolved. A step is done only when its fact is recorded, and the inspection result is shown once it is recorded. Steps that do not apply to a case, such as handover and receipt for a delivery remedy, or any step after a rejection, show as not applicable (DEC-215).

## Receipt wording

The order receipt is the proof-of-purchase document, and the receipt confirmation is the customer's confirmation that the order arrived. Both names stay, and the [glossary](business-glossary.md) distinguishes them. Neither operation is renamed (DEC-216).

## Closed and held orders

The order timeline also covers orders that do not run to delivery. An order whose payment was declined, or whose payment window expired, ends on a closed step, and nothing is charged. A step that is current but paused, for example during a protected cancellation or a blocked fulfillment, shows as held (DEC-217).

## Demo tracking pace

In the demonstration, the labeled simulator advances a new order's tracking by itself on a short timer after handover: in transit, out for delivery, then delivered, all marked simulated. It uses the same tracking input a real provider would. The pace is simulator configuration and is not decided here (DEC-218).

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
