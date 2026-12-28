# SVC-009 After-sales

Version 0.1 | October 2026 | Status: Drafted; operations and events are Proposed; evidence validation and repeat-exchange recovery contracts remain OPEN.

| Item | Value |
| --- | --- |
| Context | BC-011 After-sales |
| Code | AFT |
| Workflows | BW-009, BW-010, BW-011 (remedy); WF-RET-001, WF-EXC-001 to WF-EXC-003 |
| Operations | 30 (OP-AFT-001 to OP-AFT-030) |
| Events published | 3 (EVT-AFT-001 to EVT-AFT-003) |
| Domain record | [Returns and exchanges](../../03-domains/returns-and-exchanges.md) |

## 1. Purpose and boundary

After-sales owns return and exchange cases: the request and its structured details, authorization, recorded carrier handover, receipt, inspection findings, the separate resale decision, the accepted exchange quote, and coordination of the remedy chosen after a confirmed delivery loss.

It does not own money, stock or shipment. A timely request is not an approved claim, an inspection pass is not a stock credit, and a case decision is not a completed refund. It asks Ordering to guard purchase units, Inventory to hold and credit stock, Payments for extra payment and refunds, and Fulfillment for delivery evidence and replacement dispatch, and it keeps those facts separate. No file uploads and no discretionary deadline or condition exceptions exist in the first release (DEC-165, DEC-166).

## 2. Workflows served

| Workflow | Responsibility |
| --- | --- |
| BW-009 | Return and fault requests, authorization, handover, receipt, inspection, resale decision, refund eligibility |
| BW-010 | Same-product exchange: quote after inspection, hold, extra payment or difference refund, dispatch gates, shortage choices |
| BW-011 | Remedy after a confirmed finding: store-funded same-item replacement or eligible refund |

## 3. Owned records

| Record family | Meaning | Lifecycle |
| --- | --- | --- |
| Case | A return, exchange or delivery remedy, with its revision and the units claimed | LC-008, LC-009 |
| Request details | Reason, affected items and quantities, description | LC-008 |
| Authorization | Staff decision with audit, and the way back with the pickup company or the warehouse address and the buyer's receipt number (DEC-229, DEC-230) | LC-008 |
| Return warehouse | Name and address an administrator keeps; a return address only, never a stock location (DEC-230) | None |
| Handover, receipt, inspection | Three distinct findings, each with evidence and actor | LC-008 |
| Resale decision | Condition, saleability, quantity and identity, recorded once | LC-008 |
| Exchange quote | Accepted same-product replacement with original credit, replacement price, tax and delivery components | LC-009 |
| Remedy progress | Selected remedy and the separate stock, payment, refund and dispatch results | LC-009 |

## 4. Operations

| ID | Operation | Kind | Caller and authority | Outcome and key rules | Source |
| --- | --- | --- | --- | --- | --- |
| OP-AFT-001 | GetEligibleUnits | Query | Order owner | Units eligible for return or exchange, from Ordering and recorded delivery evidence | FR-RET-012; PERM-016 |
| OP-AFT-002 | SubmitReturnRequest | Command | Order owner | Standard return or fault report with reason, items, quantities and description. Accepted at or before delivery plus 30 elapsed days, measured by recorded delivery, not by later staff processing. Claims the units through [OP-ORD-011](ordering-and-promotions.md); overlapping claims are denied | FR-RET-001, FR-RET-002, FR-RET-013, FR-RET-016; PERM-016 |
| OP-AFT-003 | DecideReturnAuthorization | Command | Operations, administrator | Authorizes or rejects the request with audit. No policy-override authority. Authorization starts the 14-day handover requirement and sets the way back: buyer drop-off, the default, or pickup by the delivery company that [OP-FUL-011](fulfillment.md) names for the delivered original parcel, refused when there is none (DEC-229). A drop-off needs a warehouse, whose name and address are copied to the case (DEC-230). A fault report is authorized for a replacement while its units are in stock, otherwise for a refund (DEC-231) | FR-RET-011, FR-RET-017; PERM-025 |
| OP-AFT-004 | RecordReturnHandover | Command | Operations, administrator | Records carrier handover evidence within 14 days of authorization. Later transit, receipt or inspection does not make timely handover late. A label alone proves no handover. For a drop-off it confirms the buyer's receipt number, whose recorded time counts for the deadline; it is refused while a pickup waits for its courier (DEC-229) | FR-RET-014, FR-RET-020 |
| OP-AFT-005 | RecordReturnReceipt | Command | Operations, administrator | Records physical receipt as its own fact | FR-RET-006 |
| OP-AFT-006 | RecordInspection | Command | Operations, administrator | Findings before any refund is prepared. Reasonable tryout is allowed for change of mind if undamaged with accessories. Faults use separate review. A fault is not confirmed by the claim alone. A passed fault commits the replacement through [OP-INV-002](inventory.md) and makes its dispatch eligible, or becomes a refund when the stock has run out (DEC-231) | FR-RET-003, FR-RET-004, FR-RET-016; PERM-025 |
| OP-AFT-007 | RecordResaleDecision | Command | Operations, administrator | Records condition, saleability, quantity and identity once. Eligible quantity goes to [OP-INV-010](inventory.md); failed-resale units go to OP-INV-011. Repeated facts cannot credit twice | FR-RET-010, FR-RET-018; PERM-026 |
| OP-AFT-008 | GetRefundEligibility | Query | Service (Payments) | The authoritative eligible components for a case, with their funding payments: net item values and tax, and delivery only where the case rule says so. Change of mind retains the delivering parcel's delivery (DEC-177). A replaced fault has none, and Payments asks again before a refund is approved (DEC-231) | FR-RET-007, FR-RET-009, FR-RET-015, FR-RET-022 |
| OP-AFT-009 | RequestExchange | Command | Order owner | Same product only: the same variant or another variant of that product. Selection does not reserve stock or freeze a price. Several products at once are several requests, one per product line (DEC-222) | FR-EXC-001, FR-EXC-002; PERM-017 |
| OP-AFT-010 | GetExchangeQuote | Query | Order owner | Available after passed inspection and valid for fifteen minutes from issue; a new quote is needed after that, and refreshing never extends a stock hold (DEC-183). Credits the returned unit's accepted value (original, or the replacement's recorded value in a repeat exchange, with no cap on repeats), split by funding payment. An identical variant keeps those recorded item and tax values in the quote; another variant uses the accepted current price and new illustrative tax. No new promotion. Change-of-mind replacement delivery is customer-paid and store-covered for confirmed fault. The split across payments stays inside Payments and is never shown to the customer (DEC-197) | FR-EXC-004, FR-EXC-011, FR-EXC-012; BR-054 |
| OP-AFT-011 | AcceptExchangeQuote | Command | Order owner | Reserves the replacement through [OP-INV-002](inventory.md) before collecting any extra payment. Hold is 15 minutes with extra payment, 24 hours awaiting refund approval, with no refresh extension. Then uses [OP-PAY-005](payments.md) or a difference-refund proposal | FR-EXC-003, FR-EXC-007, FR-EXC-010; PERM-017 |
| OP-AFT-012 | SelectReplacementAlternative | Command | Order owner | At shortage, chooses another available same-product variant or an eligible refund. No backorder | FR-EXC-008 |
| OP-AFT-013 | GetDeliveryRemedyOptions | Query | Order owner | After a confirmed loss, non-receipt or missing-unit finding: store-funded same-item replacement when stock permits, or an eligible refund | FR-SHP-011, FR-SHP-019 |
| OP-AFT-014 | SelectDeliveryRemedy | Command | Order owner | Chooses the remedy. Guards the original units against overlapping and prior remedies through Ordering so one entitlement is never both replaced and refunded | FR-SHP-013, DEC-170 |
| OP-AFT-015 | GetCase | Query | Order owner, staff | The case with its customer timeline and inspection result (DEC-215). Stock, payment, refund and shipment progress come from the owners' own reads, not from the case | PERM-014 |
| OP-AFT-016 | ListCases | Query | Order owner, staff | Own cases, or the staff queue; existing view authority is traced separately from case decisions | PERM-014, PERM-025 |
| OP-AFT-017 | ReconcileCase | Internal | Internal | Resumes incomplete coordination from owners' actual results after expiry or restart. One current resolution generation per case. Replacement dispatch is eligible only when inspection, quote, committed stock, verified extra payment when due and any required refund approval all hold | FR-EXC-005, FR-EXC-006 |
| OP-AFT-018 | InitializeVisitCases | Command | Service (Demonstration) | Creates the visit's labeled sample cases and return warehouses. Safe to repeat | FR-ACC-033 |
| OP-AFT-019 | RetireVisitCases | Command | Service (Demonstration) | Retires the visit's scoped cases and return warehouses | BR-011 |
| OP-AFT-020 | RequestCaseCorrection | Command | Operations, administrator | Requests correction of a recorded handover, receipt, inspection or claimed-quantity fact using evidence independent of the customer's claim. The original fact and history are kept and no deadline is extended | DEC-171; PERM-025 |
| OP-AFT-021 | DecideCaseCorrection | Command | An administrator other than the requester | Approves or rejects the correction with a recorded reason. Eligibility is then evaluated against the evidenced milestone, and a completed external effect is never silently undone | DEC-171; PERM-025 |
| OP-AFT-022 | RecordReturnDropOff | Command | Order owner | Takes the buyer's receipt number and records when it was given. Correctable until the handover is recorded. It is not proof of handover | FR-RET-020; PERM-016 |
| OP-AFT-023 | SetReturnWarehouse | Command | Operations, administrator | Chooses or changes the warehouse of an authorized drop-off until the buyer gives a receipt number, and turns a pickup that was not collected into a drop-off. The deadline does not change | FR-RET-020, FR-RET-021; PERM-025 |
| OP-AFT-024 | ListReturnPickups | Query | Courier (demonstration) | Pickups of the courier's own delivery company, until the warehouse receipt. Another company's pickup is never listed | FR-RET-020; PERM-053 |
| OP-AFT-025 | RecordReturnCollection | Command | Courier (demonstration) | Records the collection as the return handover, once and within the deadline. Another company's pickup answers as not found | FR-RET-020; PERM-053 |
| OP-AFT-026 | ListReturnWarehouses | Query | Operations, administrator | Names and addresses, for staff to choose from | FR-RET-021; PERM-025, PERM-054 |
| OP-AFT-027 | AddReturnWarehouse | Command | Administrator | Adds a warehouse with a unique name | FR-RET-021; PERM-054 |
| OP-AFT-028 | ChangeReturnWarehouse | Command | Administrator | Changes a name or address. Existing cases keep their copy | FR-RET-021; PERM-054 |
| OP-AFT-029 | RemoveReturnWarehouse | Command | Administrator | Removes a warehouse, never the last one. Existing cases keep their copy | FR-RET-021; PERM-054 |
| OP-AFT-030 | SendFaultReplacement | Command | Operations, administrator | Sends a replacement for a confirmed fault that was heading for a refund, when stock is back. Refused while a refund is prepared. One replacement per case | FR-RET-022; PERM-025 |

Operations used from other services: [OP-ORD-011](ordering-and-promotions.md) to OP-ORD-014; [OP-FUL-011](fulfillment.md) and OP-FUL-016; [OP-INV-002](inventory.md) to OP-INV-004, OP-INV-010 and OP-INV-011; [OP-PAY-005](payments.md), OP-PAY-006, OP-PAY-014 and OP-PAY-016; [OP-ACC-017](access.md); [OP-DEM-004](demonstration.md).

## 5. Events

Published:

| ID | Event | Published when | Consumers |
| --- | --- | --- | --- |
| EVT-AFT-001 | CaseDecisionRecorded | A return or exchange authorization, rejection, inspection result or resolution is recorded | Notifications |
| EVT-AFT-002 | ReplacementDispatchEligible | Every dispatch gate for a replacement holds | Fulfillment |
| EVT-AFT-003 | CaseResolved | A case reaches a terminal outcome | Ordering (finalizes or releases the unit claim) |

Consumed: EVT-FUL-002, EVT-FUL-003, EVT-FUL-004, EVT-FUL-005, EVT-INV-001 to EVT-INV-003, EVT-INV-005, EVT-PAY-001, EVT-PAY-003 to EVT-PAY-006, EVT-DEM-002.

## 6. Permissions and scope

Order owner (account or proved guest): OP-AFT-001, 002, 009 to 016, 022. Operations or administrator: 003 to 007, 015, 016, 020, 023, 026, 030. Administrator: 027 to 029 (DEC-230). Courier, in the demonstration and only for their own delivery company's pickups: 024 and 025 (DEC-229). A different administrator decides 021. Services: 008, 018, 019. Internal: 017. Neither staff role may grant a discretionary exception or execute a refund. Refund approval stays with a different administrator in Payments.

## 7. Rules enforced here

| Rule | Enforcement |
| --- | --- |
| BR-030, BR-031 | 30-elapsed-day inclusive window from recorded delivery; reasonable tryout; separate fault review |
| BR-032, BR-033 | Whole, selected and partial quantities without overlapping claims; authorization by operations or an administrator; 14-day handover |
| BR-034 | Refund components and postage responsibility by case type |
| BR-035, BR-060 | Separate resale check, once; non-saleable hold for failures |
| BR-036 to BR-039, BR-054 | Same-product exchange, quote, fixed holds, dispatch gates, late extra-payment recovery or narrow compensation |
| BR-056, BR-057 | Structured details and findings without uploads; no discretionary exceptions and no factual-edit bypass |
| BR-042, BR-061 | Remedies after confirmed loss or missing units, with duplicate-remedy protection |

## 8. Concurrency, failure and recovery

- Claims on units are conditional and serialized by Ordering. A lost acknowledgement resumes the same claim.
- Expiry of an exchange hold releases unpaid stock and leaves the case open. Approval alone cannot revive a released allocation.
- A verified extra payment after the hold was released recovers the exact accepted replacement if the case is still eligible, or compensates only that extra payment through Payments. The returned item's credit is never part of that compensation.
- A failed or unknown refund does not invent another replacement or an automatic reversal.
- Late arrival of an original parcel after a started remedy is recorded and reviewed by staff (see [Fulfillment](fulfillment.md)). Completed external effects are never silently undone.

## 9. Verification links

AS-019 to AS-027; VC-BW-009-01 to 04, VC-BW-010-01 to 05, VC-BW-011-01 to 04; the TV-RET, TV-EXC and TV-SHP families. All are Planned.

## 10. Open items

| Item | Status |
| --- | --- |
| Evidence validation beyond the controlled correction procedure of DEC-171, and a store-funded return of surplus goods | OPEN-006, OPEN-007 |
| Concurrency and recovery contracts for repeat exchanges | OPEN-006; DEC-177 fixes the valuation |
| Recovery transitions after an expired quote or hold | OPEN-006. DEC-183 fixes the fifteen-minute quote validity |
| Detailed resale criteria | OPEN-006 |
