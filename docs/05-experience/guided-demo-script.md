# Guided demo script

Version 0.1 | October 2026 | Status: Proposed; a step-by-step walkthrough of the demonstration, not yet reviewed. Nothing here has been run.

This script turns the guide outline in the [demonstration sample data](../02-business/demonstration-sample-data.md) into a walkthrough that a recruiter or reviewer can follow. It connects the sample personas, orders and cases to the screens, operations and rules they show, including the order timeline, the receipt, saved addresses and the staff tools. It adds no policy. Step order, wording and length are Proposed and can change without a new decision.

## Ground rules for the guide

- The guide is navigation only (DEC-115, FR-ACC-031, FR-ACC-032). It opens the right screen and says what to look for. It never places an order, approves a refund or skips a gate. Every action is done by the visitor under the normal rules.
- Guided progress and free exploration use the same visit. Skipping or replaying a step changes nothing in the business records.
- Everything is fictional and test-mode. No real payment, shipment or email is involved. Delivery is recorded by the shipper's sample courier, who accepts each handed-over parcel and later marks it delivered (DEC-227).
- The sample password is `sample-only-123` and opens only the current visit.

## People and data used

| Persona | Role | Used for |
| --- | --- | --- |
| Casey Rivera (cust-1) | Customer | Shopping, checkout, SO-01, SO-02, SO-06, cases C-01 and C-02 |
| Sam Okafor (cust-2) | Customer | Ownership denial, SO-03, SO-04, SO-07 |
| Taylor Brooks (ops-1) | Operations | Dashboard (store overview), fulfillment, cancellation decision, return handling, findings, preparing refund R-01 |
| Morgan Hale (admin-1) | Administrator | Approving R-01, store overview, lookup, audit views |
| Jamie Quinn (admin-2) | Administrator | The second administrator, to show that the preparer is never the approver |

Sample orders SO-01 to SO-07, cases C-01 to C-03 and refund proposal R-01 are described in the sample data. Order totals use the illustrative 8% test tax.

## Part 1: start and shop

| Step | Who | What to do | What to look for | Rules and decisions | Screens and operations |
| --- | --- | --- | --- | --- | --- |
| 1 Enter | Visitor | Open the demo. See the sample credentials, guest browsing, the guide and the project links. Start a visit and wait until it is ready. | Readiness comes only after every owner has initialized its sample records. A busy answer offers a retry and never a queue. | BR-044, BR-065, FR-ACC-035 | SCR-001, SCR-032, SCR-035; OP-DEM-001, OP-DEM-003, OP-DEM-010 |
| 2 Browse and search | Guest | Search for a quiet keyboard under $80. Open Northkey Quiet 75 and look at its variants. | The interpretation of the query, one card per product, a labeled keyword fallback if semantic search is unavailable. The sage variant has no stock: it stays visible and cannot be ordered. | BR-012, BR-013, BR-068, BR-047 | SCR-005, SCR-006; OP-CAT-001, OP-CAT-002, OP-CAT-004, OP-INV-001 |
| 3 Basket and checkout | Casey | Sign in. Add the black Northkey Quiet 75 and a Voltra Glide mouse. Change a quantity, then add the same keyboard again from its page. Use the limited code KEY5. Add a delivery address and choose it as the default yourself. Place the order. | Editing a quantity sets the total, adding from the page adds, and nothing is the default until you choose it. The delivery choice carries a test or simulated label and a validity time. Totals show the illustrative tax. The order is accepted first and the test payment is confirmed afterwards. | BR-076, BR-071, BR-072, BR-050, BR-051, BR-053, DEC-212 | SCR-007, SCR-008, SCR-009, SCR-036; OP-BSK-002, OP-ORD-001, OP-ORD-002, OP-ORD-003, OP-FUL-001, OP-FUL-002, OP-ACC-022, OP-ACC-023 |
| 4 Follow an order | Casey | Open SO-02, which is paid and waiting to be packed, and the order you just placed. Open the progress messages in the private inbox. | One timeline from accepted to received, with each step done only when recorded. Messages state facts and never create them. The order receipt is available once the purchase is ready. | BR-083, BR-084, BR-043, DEC-203 | SCR-011, SCR-017, SCR-033, SCR-037; OP-ORD-004, OP-ORD-005, OP-ORD-025, OP-NTF-001, OP-NTF-004 |
| 5 Ownership denial | Casey | Try to open Sam's order SO-03. | The order is reported as not found. Knowing a reference grants nothing. | BR-010 | SCR-011; OP-ORD-004 |

## Part 2: fulfillment and delivery

| Step | Who | What to do | What to look for | Rules and decisions | Screens and operations |
| --- | --- | --- | --- | --- | --- |
| 6 Pack and hand over | Taylor (switch persona) | Open the fulfillment queue. Start packing SO-02, prepare the test shipment and record the handover. | One parcel for all remaining items. A label is not dispatch: only the recorded handover is. Casey's timeline moves to handed to the carrier. | BR-026, BR-027, BR-082 | SCR-021; OP-FUL-003, OP-FUL-004, OP-FUL-005, OP-FUL-006, OP-FUL-007 |
| 7 Delivery and receipt | Courier, then Casey | As the shipper's courier, accept the parcel, mark it out for delivery, then delivered. As Casey, watch each step and choose that the order arrived. | Delivered appears only from the courier's record. The arrival confirmation is a status step and changes no deadline: the 30-day return window still counts from the recorded delivery. | BR-030, BR-083, DEC-204, DEC-205, DEC-227 | SCR-011; OP-FUL-008, OP-ORD-028 |
| 8 Cancel after packing started | Sam, then Taylor | As Sam, request cancellation of SO-03, which already started packing. As Taylor, decide the request. | Before packing a customer cancels alone. After packing starts, operations or an administrator decides. The refund is a separate fact. | BR-027, BR-066, DEC-175 | SCR-013, SCR-021; OP-ORD-015, OP-ORD-016 |
| 9 Track a parcel | Sam | Open SO-04, which is in transit. | Tracking is labeled simulated. The timeline stops at handed to the carrier until the courier goes out for delivery, and the page shows the estimated delivery range. | BR-026, DEC-203, DEC-228 | SCR-011; OP-ORD-004 |

## Part 3: returns, exchanges, findings and refunds

| Step | Who | What to do | What to look for | Rules and decisions | Screens and operations |
| --- | --- | --- | --- | --- | --- |
| 10 Return a delivered order | Casey, then Taylor | Open case C-01, a return of SO-01 that was authorized for a change of mind with a buyer drop-off (DEC-229). As Casey, give a sample drop-off receipt number. As Taylor, confirm it by recording the carrier handover, the receipt and the inspection, then the separate resale decision. | The case timeline shows requested, authorized, handed over, received, inspected and resolved, each when recorded. Handover has a 14-day deadline. A change-of-mind refund keeps the original delivery. Restocking is its own decision. | BR-031, BR-033, BR-034, BR-035, DEC-215, DEC-229 | SCR-014, SCR-023, SCR-024; OP-AFT-022, OP-AFT-004, OP-AFT-005, OP-AFT-006, OP-AFT-007, OP-AFT-015 |
| 11 Exchange | Casey | Open case C-02, an exchange of the black office keyboard for the silver one, and review the quote. Accept it. | The quote shows the credit, the replacement price and tax, replacement delivery and an extra payment of $8.64, valid for fifteen minutes. There are no payment identifiers anywhere. The replacement stock is held before the extra payment starts. | BR-054, BR-070, BR-079, DEC-177, DEC-183 | SCR-015; OP-AFT-010, OP-AFT-011, OP-PAY-005, OP-FUL-016 |
| 12 Delivery investigation | Taylor, then Sam | Open case C-03 for the guest order SO-05. As Taylor, record the finding with evidence. As Sam, prove ownership with the order reference and the code in the private inbox, then choose a remedy. | A report starts an investigation and confirms nothing. Only a staff finding allows the store-funded replacement or an eligible refund. The guest proves ownership first. | BR-041, BR-042, BR-061, BR-006 | SCR-010, SCR-016, SCR-022; OP-ORD-007, OP-ACC-003, OP-ACC-004, OP-FUL-013, OP-AFT-013, OP-AFT-014 |
| 13 Approve a refund | Taylor, then Morgan | Open refund proposal R-01, which Taylor prepared. Try to approve it as Taylor, then as Morgan. As Sam, open the refund outcome. | The preparer cannot approve. A different administrator approves the exact revision. Approval is not completion, and the customer sees only the status and the total. | BR-040, BR-067, BR-079, DEC-193 | SCR-025, SCR-026, SCR-011; OP-PAY-008, OP-PAY-012, OP-PAY-013, OP-PAY-019 |

## Part 4: store tools and leaving

| Step | Who | What to do | What to look for | Rules and decisions | Screens and operations |
| --- | --- | --- | --- | --- | --- |
| 14 Lookup, overview and audit | Morgan | Find SO-04 by its reference, then by the customer email. Open the store overview and the audit views. | A lookup needs exactly one of reference or email, and the email is masked. The overview, which is also Taylor's home page, counts orders accepted in the chosen period with their current states, and warns about low stock at five units. The audit views are read-only. There is no product change history. | BR-085, DEC-211, DEC-213, DEC-214, DEC-226 | SCR-038, SCR-039, SCR-040; OP-ORD-026, OP-ORD-027, OP-INV-016, OP-INV-017, OP-ACC-025 |
| 15 Restock a low item | Morgan | Record an ordinary receipt for a low-stock variant with a reason. | Only an administrator records ordinary receipts. The adjustment appears in the history with its reason and actor. Real invitations and global settings stay disabled in the demo. | BR-048, DEC-157 | SCR-029; OP-INV-007, OP-INV-017 |
| 16 Sign out and reset | Visitor | Sign out of a persona, select another, then start fresh. | Signing out of a persona ends only that persona session. Start fresh retires only this visit. Old grants do not work afterwards. | BR-065, DEC-206, DEC-207 | SCR-032, SCR-034; OP-ACC-020, OP-DEM-005, OP-DEM-006 |

## What the walkthrough proves

The walkthrough exercises every release capability: access and ownership, catalog and basket, checkout and payment, fulfillment and tracking, cancellation and refund, returns and exchanges, search, notifications and the isolated visit. It deliberately does not prove performance, real provider behavior or the sixty-second startup. Those need the deployment evidence of milestone M1.

## Open points

- The courier role is a demonstration role: it has sample accounts only and one page, SCR-041 (DEC-227, FR-ACC-057).
- Copy for each step, how progress is stored (OP-DEM-007 and OP-DEM-008) and whether steps can be reordered are Proposed.
- The walkthrough has not been run. It can only be checked once an implementation exists, and until then it is reviewed against the sample data, the contracts and the screens.
