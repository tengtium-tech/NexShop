# Prototype conformance review

Version 0.1 | October 2026 | Status: Drafted; a partial walkthrough of a local prototype against the shared documents, not an approval of the prototype and not implementation evidence.

This page records what was seen when the local UI/UX prototype was walked in a browser and compared with the [guided demo script](../05-experience/guided-demo-script.md), the [business workflows](../04-workflows/journeys/README.md) and the decisions they cite. It adds no policy. The prototype is plain web pages with a simulated in-memory model. It is not the planned frontend framework, has no backend, and keeps nothing between page loads. It lives in the implementation branch's untracked `work/ui-ux-prototype` folder, so it is not part of this repository's history.

## How it was checked

One reviewer walked the prototype in a browser as a guest, two customers (Casey and Sam), the operations persona (Taylor) and the administrator persona (Morgan). Screen text, totals and states were read from the page and compared with the documents. The prototype's own check scripts for money, workflow, completion, experience, role review and the connected journey were also run and passed; they are the prototype author's tests and are not independent evidence. Nothing was changed in the prototype or in the shared documents.

## What matched the documents

| Area | Seen in the prototype | Source |
| --- | --- | --- |
| Search | The query shows its interpretation as removable filters, one card per product, a labeled sample response, and the sage keyboard visible but unavailable | BR-012, BR-013 |
| Basket | No stock is reserved by the basket; the basket is cleared once the purchase is ready | BR-072 |
| Checkout money | Illustrative 8% tax per net item line and on delivery; the KEY5 code gave $8.24 item tax, $0.40 delivery tax and a $116.64 total, which recompute | BR-022, BR-050, BR-051 |
| Checkout timing | The delivery choice counted down from 10 minutes with a note that refreshing does not extend it; the payment window is stated as 15 minutes | BR-071, BR-018 |
| Order timeline | Accepted, payment confirmed, packing, handed to carrier, out for delivery, delivered and received, each done only when recorded; a cancelled order shows later steps as not applicable | DEC-203, DEC-217, DEC-228 |
| Delivery and receipt | The labeled simulator advanced a handed-over order to delivered within seconds; confirming receipt was offered only after delivery, left the return deadline unchanged (30 days after the recorded delivery) and was not offered before delivery | BR-083, DEC-218 |
| Receipt | Original totals plus a separate list of completed refunds | BR-084 |
| Operations | The workspace has no stock, catalog or approval pages, and has order lookup; a shipment label is shown as prepared but not dispatched; only the recorded handover counts; the staff screen creates no delivery event | BR-026, BR-027, BR-082 |
| Administrator | Store overview with the Today and last-seven-UTC-days cohort, counts by current state and a low-stock threshold of 5; lookup by one reference or one exact email with the email masked; read-only audit history that shows a stock receipt with its reason, quantities and actor and says product history is not presented | DEC-210, DEC-211, DEC-213, DEC-214, BR-085 |
| Refund approval | A reason was required; the approval stayed "Approved, not submitted"; no staff button marks the refund successful; the customer's view showed only the status and total | BR-040, BR-077, BR-079 |
| Customer account | Change password asks for the current password and keeps the current session; saved addresses stop at five, saving never sets a default, and removing the default leaves none; checkout offers the saved addresses with the chosen default preselected | DEC-206, DEC-208, DEC-212 |
| Exchange | The quote showed the credit, replacement price and tax, delivery and the $8.64 extra payment, valid for 15 minutes, with no payment identifiers | BR-070, BR-079 |

## Defects found

1. **Stale refund text on a cancelled order.** After the refund proposal for SO-07 was approved, the order page still said the proposal "awaits approval" while its own outcome line said "Approved, not submitted". The static sample note is not updated from the recorded state.
2. **Order lookup keeps old results after an error.** An empty or invalid query shows its error message but leaves the previous matches on screen, so the page can show an error and a result list that do not belong together.
3. **Two stage lists on one exchange screen.** The exchange page shows a five-step stepper (request, inspection passed, quote accepted, financial clearance, replacement sent) above the six-step case timeline required by DEC-215. Both may be intended, but the screen does not explain how they relate.

## Offered actions that may not apply

The customer order page offers "Report a delivery problem" on a cancelled order, and the return and delivery-problem actions on an order that has not shipped. This review did not check whether those actions stop the request when submitted. The page tells the customer to check the actual state first, which puts the check on the customer. Hiding or disabling an action that cannot apply would match the other screens better.

## Not checked

The following were not walked and are not covered by this page: guest proof of ownership, the delivery investigation for the guest order, return handover and inspection for the first sample case, cancellation after packing has started, persona sign-out and "Start fresh", the private inbox and email preferences, promotions, catalog management, staff access and the normal staff sign-in with an authenticator, and a customer opening another customer's order. The five areas in the prototype's own gap audit are discussed in the next section.

## The prototype's own gap audit

The prototype folder holds a gap audit written by its author that lists five workflow areas as only partly built: the physical stock count, full factual corrections, selecting several lines at once for a return or exchange, staff continuing into the full workspace, and redacted activation recovery. It also raises two questions about the shared sources and one small feedback gap. This review read it in full and compared it with the contracts and the running prototype.

- **Its claims about the contracts are correct.** The discrepancy request requires an observed quantity, the correction requests carry a target, the exchange request has one replacement and an array of units, and the promotion update has only four fields.
- **It is older than the code.** The audit was written before the workflow model and screens that address the first three areas. In the browser, the stock discrepancy form now asks for the physical count, a count of zero pauses admission for that item, and starting to pack an affected order is refused with a clear message. The grouped selection screen offers select-all-eligible, per-line quantities and per-line replacement choices. The correction screen exists, although its recorded-fact selector was empty on a fresh visit. The prototype's own check script for these areas passes. The audit, its readme and its coverage table still call the five areas partial, so they now understate the prototype.
- **The normal staff continuation and the lost-response activation** exist in the model and are covered by the check script, but their screens were not walked.
- **Two source questions were real, and the owner has answered both.** Grouped exchange: the screen sends one ordinary request per product line and the contract stays unchanged (DEC-222). Promotion edits: an existing code changes only its minimum spend, dates and global limit, and any other rule change is a new code (DEC-223). The prototype already follows both answers, apart from the all-or-nothing behavior of its grouped submit, which should become a check of every line first with a reported outcome per line.
- **The empty-catalog feedback gap** is real: the screen details separate an empty catalog from a query with no matches, and the prototype has one fixed no-match panel.

## What this does not establish

A prototype that follows the documents is not evidence that the documents are right, and the reverse also holds. Nothing here marks a screen family, workflow or acceptance case as verified. The screen catalog and the acceptance scenarios keep their own statuses.
