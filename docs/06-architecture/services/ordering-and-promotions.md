# SVC-006 Ordering and promotions

Version 0.1 | October 2026 | Status: Drafted; operations and events are Proposed; allocation lineage and concurrent promotion contracts remain OPEN.

| Item | Value |
| --- | --- |
| Contexts | BC-007 Ordering, BC-008 Promotions |
| Code | ORD |
| Workflows | BW-006, BW-008, BW-002 (linking), BW-003 (promotions); WF-CHK-001 to WF-CHK-004, WF-CAN-001, WF-CAN-002, WF-ACC-005 |
| Operations | 30 (OP-ORD-001 to OP-ORD-030) |
| Events published | 6 (EVT-ORD-001 to EVT-ORD-006) |
| Domain records | [Checkout and payments](../../03-domains/checkout-and-payments.md), [Cancellation and refunds](../../03-domains/cancellation-and-refunds.md) |

## 1. Purpose and boundary

Ordering owns the accepted purchase: reviewed terms, line quantities, the discount, tax and delivery component snapshot, the accepted address, purchase ownership and linking, and the purchase-unit claims that stop competing cancellations, returns, exchanges and delivery remedies from consuming the same quantities. It coordinates checkout and cancellation. Promotions, in the same service, own code rules and global redemption capacity.

It coordinates rather than owns money, stock or shipping evidence. Inventory owns allocations, Payments owns payment and refund evidence, and Fulfillment owns packing and handover. An accepted order is not verified payment and not dispatch. There is no atomic cross-service transaction: admission is a recoverable sequence.

## 2. Workflows served

| Workflow | Responsibility |
| --- | --- |
| BW-006 | Review, final confirmation, all-or-nothing admission before payment, shared 15-minute deadline, zero-total acceptance, decline, uncertainty, late recovery |
| BW-008 | Cancellation of whole orders, selected items and partial quantities; claim and commit with the Fulfillment guard |
| BW-002 | Guest-order association lookup and explicit linking to a verified account |
| BW-003 | Administrator promotion management |
| BW-009 to BW-011 | Guard purchase units for after-sales claims and replacement lineage |

## 3. Owned records

| Record family | Meaning | Lifecycle |
| --- | --- | --- |
| Order | Accepted snapshot: variants, quantities, current prices at review, discounts, tax, delivery, currency, address, owner (account or guest) and association version | LC-004 |
| Checkout operation | One recoverable final confirmation, with its deadline and recorded next step | LC-004 |
| Purchase-unit claim | A conditional claim on eligible quantities for a stated purpose and case, with its resolution history | LC-004 |
| Cancellation operation | Requested quantities, route (self-service or staff review), decision and result | LC-004 |
| Promotion code | Item-discount rule: type, value, dates, minimum spend, eligible products, global limit, status | |
| Promotion use | Reserved hold or consumed use against the limit, tied to an order | LC-006 |

## 4. Operations

| ID | Operation | Kind | Caller and authority | Outcome and key rules | Source |
| --- | --- | --- | --- | --- | --- |
| OP-ORD-001 | PrepareCheckoutReview | Query | Guest or verified customer | Resolves basket and merge state, scope, current prices, delivery quote, promotion and the accepted-total preview. A change from what was reviewed requires renewed review. Enforces the contiguous-US and DC destination. Account checkout needs verified email The selected delivery choice must still be valid: ten minutes from issue or the source's earlier expiry (DEC-184) | FR-CHK-001 to FR-CHK-003, FR-CHK-015, FR-CHK-019 |
| OP-ORD-002 | EvaluatePromotionCode | Query | Guest or customer | Checks one code against dates, products, minimum eligible spend and remaining capacity. At most one code per order, no delivery discount | FR-CHK-017, FR-CHK-020, FR-CHK-021, FR-CHK-026 |
| OP-ORD-003 | ConfirmPurchase | Command | Guest or verified customer | Records one recoverable operation, then admits stock through [OP-INV-002](inventory.md) and any limited promotion use under the same deadline, before payment. A positive total goes to [OP-PAY-001](payments.md); a server-derived zero total skips payment. Commits stock and consumes promotion use once, and records readiness only when every required result is known. A definitive shortage rejects the whole attempt with no charge. Repeats return the same outcome | FR-CHK-004 to FR-CHK-009, FR-CHK-029; PERM-011 |
| OP-ORD-004 | GetOrder | Query | Order owner, guest with grant, staff | Accepted terms and authoritative progress, combined from owners' facts. Staff see only scoped operational facts. Includes the customer-facing order timeline composed from recorded facts (DEC-203). Only events of the original parcel move the shipping steps; an order closed after a decline or an expired payment window ends on a closed step (DEC-217). Includes the estimated delivery range while the order is on its way (DEC-228) | FR-ACC-007; PERM-012, PERM-014 |
| OP-ORD-005 | ListOrders | Query | Customer | Own account history. Each order carries its current timeline step (DEC-203) and estimated delivery range (DEC-228) | PERM-014 |
| OP-ORD-006 | ReconcilePurchase | Internal | Internal | Resumes incomplete admission, payment, expiry and late recovery from the recorded next step and owners' actual results. Only one current resolution may advance a purchase | FR-CHK-010, FR-CHK-011, FR-CHK-028 |
| OP-ORD-007 | LookupGuestOrderAssociation | Query | Service (Access) | Confidential lookup of the stored recipient for a guest order. Returns a safe denial that discloses nothing about other purchases | FR-ACC-008 |
| OP-ORD-008 | ListLinkableGuestOrders | Query | Verified customer | Same-verified-email unlinked orders, offered for explicit selection | FR-ACC-009; PERM-009 |
| OP-ORD-009 | LinkGuestOrders | Command | Verified customer | Conditionally commits the owning account and revokes the guest authorization version together. Linking to another owner is denied. A lost acknowledgement resumes the same operation. Linked orders become account-only | FR-ACC-021; BR-006 |
| OP-ORD-010 | ValidateOrderAccess | Query | Service | Current owner and authorization version for an order, so stale guest proof is denied | FR-ACC-021 |
| OP-ORD-011 | ClaimPurchaseUnits | Command | Service (Ordering itself, After-sales) | Serializes competing claims for a purchase lineage. Overlapping active or resolved claims are denied. Same operation identity returns the prior claim | FR-RET-012, FR-CAN-007; BR-028, BR-032 |
| OP-ORD-012 | FinalizePurchaseUnitClaim | Command | Service | Finalizes a claim from the case owner's recorded decision | BR-028 |
| OP-ORD-013 | ReleasePurchaseUnitClaim | Command | Service | Releases a claim only from a recorded terminal outcome. A timeout never proves a competing remedy did not happen | BR-028 |
| OP-ORD-014 | GetPurchaseEligibility | Query | Service | Remaining eligible units, accepted terms and prior and pending remedy lineage | BR-016 |
| OP-ORD-015 | RequestCancellation | Command | Order owner | Self-service before packing starts; a staff-review request after packing starts and before handover; denied after handover. Requests the Fulfillment guard through [OP-FUL-009](fulfillment.md), then commits cancellation once with retained prices and terms. Releases allocations and establishes ordinary refund eligibility. A stale page cannot cancel past the recorded milestone | FR-CAN-001 to FR-CAN-007; PERM-015 |
| OP-ORD-016 | DecideCancellationReview | Command | Operations or administrator (DEC-175) | Decides a post-packing, pre-handover cancellation request after rechecking the authoritative phase. Grants no financial approval and no role-name override | FR-CAN-002; BR-027 |
| OP-ORD-017 | GetCancellation | Query | Order owner, staff | Cancellation progress, kept separate from refund progress | FR-CAN-005 |
| OP-ORD-018 | CreatePromotion | Command | Administrator | Creates a code rule with audit | FR-CHK-022; PERM-033 |
| OP-ORD-019 | UpdatePromotion | Command | Administrator | Edits apply to new admission. Valid holds keep original terms. A limit below consumed plus held uses is rejected. Changes only the minimum eligible spend, the dates and the global limit (DEC-223) | FR-CHK-034, DEC-164 |
| OP-ORD-020 | SetPromotionStatus | Command | Administrator | Activates or disables a code, with the same effect on holds | FR-CHK-022, FR-CHK-034 |
| OP-ORD-021 | ListPromotions | Query | Administrator | Rules, status and use. Operations may view applied discounts on authorized orders only | PERM-033 |
| OP-ORD-022 | InitializeVisitOrders | Command | Service (Demonstration) | Creates the visit's labeled sample orders. Safe to repeat | FR-ACC-033 |
| OP-ORD-023 | RetireVisitOrders | Command | Service (Demonstration) | Retires the visit's orders | BR-011 |
| OP-ORD-024 | InitiateStaffCancellation | Command | Operations or administrator (DEC-175) | Cancels the affected units of a paid purchase that cannot be fulfilled, for example after a stock discrepancy. Uses the same unit claim, Fulfillment guard and release steps as customer cancellation, then establishes ordinary refund eligibility. Adds no automatic compensation reason | FR-CAN-008; BR-066; PERM-024 |
| OP-ORD-025 | GetOrderReceipt | Query | Order owner, guest with grant | Available once the purchase has reached readiness (payment verified or no payment required). The accepted terms and component amounts, with committed cancellations and completed refunds listed apart. Labeled a test purchase and not a tax invoice (DEC-209) | FR-CHK-035; PERM-045 |
| OP-ORD-026 | SearchOrders | Query | Operations, administrator | Finds an order by exactly one of its reference or the exact customer email, within the staff member's scope. Neither or both is refused. The email is masked in results (DEC-210) | FR-CHK-036; PERM-046 |
| OP-ORD-027 | GetOrderActivitySummary | Query | Operations, administrator | Counts of the orders accepted in the chosen period (DEC-226), with their current state, and the sum of their accepted totals, for the store overview (DEC-211) | FR-ACC-054; PERM-047 |
| OP-ORD-028 | ConfirmReceipt | Command | Order owner, guest with grant | Confirms that the order arrived, only after the carrier's delivery is recorded (consumed from Fulfillment). A status step only: it never changes a deadline, eligibility or evidence. A repeat is harmless. Only the original parcel's delivery makes it available | FR-CHK-038; PERM-049 |
| OP-ORD-029 | ListCustomers | Query | Operations, administrator | Customers with paid totals, newest order first, then people who signed up but never ordered (DEC-237); Access supplies those on a service call. A search takes part of a name or one complete email. The email is masked for operations and whole for administrators (DEC-236) | FR-CHK-043; PERM-057 |
| OP-ORD-030 | GetCustomer | Query | Operations, administrator | One customer with paid totals and every order, or none yet. Cases and delivery problems come from their own services (DEC-235) | FR-CHK-043; PERM-057 |

Operations used from other services: [OP-BSK-007](basket.md) and OP-BSK-008; [OP-CAT-003](catalog-and-discovery.md); [OP-INV-002](inventory.md) to OP-INV-005; [OP-PAY-001](payments.md), OP-PAY-014 and OP-PAY-015; [OP-FUL-001](fulfillment.md), OP-FUL-002, OP-FUL-009 and OP-FUL-010; [OP-ACC-006](access.md) and OP-ACC-017; [OP-DEM-004](demonstration.md).

## 5. Events

Published:

| ID | Event | Published when | Consumers |
| --- | --- | --- | --- |
| EVT-ORD-001 | PurchaseAccepted | Admission succeeded and the order awaits payment, or a zero-total order is accepted | Notifications |
| EVT-ORD-002 | PurchaseReady | Verified payment or zero total, committed stock and applicable promotion use are all confirmed | Fulfillment |
| EVT-ORD-003 | PurchaseClosedAfterDecline | A definitive decline closes the order's payment admission | Notifications |
| EVT-ORD-004 | PurchaseAdmissionExpired | Unused holds reached the fixed deadline without verified payment | Payments (reconcile payment evidence) |
| EVT-ORD-005 | CancellationCommitted | A cancellation is committed with its new remaining revision. Includes cancellation after failed late recovery | Fulfillment, Inventory, Payments, Notifications |
| EVT-ORD-006 | OrderLinkedToAccount | A guest order is linked | Access, Notifications |

Consumed: EVT-PAY-001 PaymentVerified, EVT-PAY-002 PaymentDeclined, EVT-INV-001 to EVT-INV-003, EVT-FUL-001 PackingStarted, EVT-FUL-002 ParcelHandedOver, EVT-FUL-003 DeliveryRecorded, EVT-FUL-006 CourierProgressRecorded (the courier step shown on the order, DEC-227), EVT-PAY-004 RefundCompleted, EVT-PAY-005 RefundFailed (progress shown on the order), EVT-ACC-001 CustomerEmailVerified, EVT-ACC-003 GuestOrderGrantsRevoked, EVT-AFT-003 CaseResolved, EVT-CAT-002, EVT-DEM-002 VisitRetired.

## 6. Permissions and scope

Guest checkout or verified customer: OP-ORD-001 to 003 (002 also for an ordinary customer). Guest with grant or customer: 004, 015, 017. Customer only: 005, 008, 009. Administrator only: 018 to 021. Operations or administrator: 004, 016, 017, 024. Services: 007, 010 to 014, 022, 023. Operations cannot manage promotions (FR-ACC-028). Account checkout and guest-order linking require verified email.

Added under DEC-196 (details Proposed): OP-ORD-025 order owner or guest with proof; OP-ORD-026 operations and administrator; OP-ORD-027 administrator.

Added under DEC-203 to DEC-205: OP-ORD-028 order owner or guest with proof, only after delivery is recorded.

Added under DEC-235 and DEC-236: OP-ORD-029 and OP-ORD-030 operations and administrator, with the email masked for operations.

## 7. Rules enforced here

| Rule | Enforcement |
| --- | --- |
| BR-016 | Review before Place order; changed terms need renewed review; accepted snapshot preserved |
| BR-017, BR-018 | All stock and promotion admitted before payment; shared fixed 15-minute deadline set once from first creation |
| BR-019, BR-020, BR-021 | Decline closes the order and needs a new order; late recovery of exact stock and promotion or qualifying compensation; zero-total acceptance |
| BR-022, BR-050, BR-051, BR-053 | Illustrative 8% tax, proportional discount allocation, line and delivery rounding, percentage-target rounding, all preserved per unit |
| BR-023, BR-024, BR-055 | One item code, caps, dates, products, minimum, global limit; administrator-only; paid use stays consumed; edits affect new admission only |
| BR-025 | US and DC destination only; accepted address fixed |
| BR-027, BR-028, BR-029, BR-052 | Cancellation route by actual milestone; whole, selected and partial quantities once; protected request while payment is unresolved |
| BR-006 | Guest proof and linking, account-only after linking |

## 8. Concurrency, failure and recovery

- Checkout follows the recoverable sequence in the [checkout collaboration](../checkout-and-payment-collaboration.md). Only one current resolution may advance a purchase, so an obsolete generation cannot both fulfill and compensate.
- Cancellation and packing are serialized by a durable Fulfillment guard plus Ordering's unit claim. The two outcomes are "packing wins" or "cancellation wins", never both ([fulfillment collaboration](../fulfillment-and-cancellation-collaboration.md)).
- A lost acknowledgement from Inventory, Payments or Fulfillment is reconciled against that owner's operation. It is never a guessed abort.
- If stock commits but promotion finalization is unresolved, fulfillment stays blocked and the same purchase is reconciled without inventing a refund reason.
- A protected cancellation request pauses conflicting fulfillment and reconciles the existing payment without another charge (DEC-161).

## 9. Verification links

AS-010 to AS-015, AS-017, AS-018, AS-006; VC-BW-006-01 to VC-BW-006-03, VC-BW-008-01 to VC-BW-008-03, VC-BW-002-01 to VC-BW-002-03; the TV-CHK and TV-CAN families. All are Planned.

## 10. Open items

| Item | Status |
| --- | --- |
| Concurrent edit and admission contracts | OPEN-004, OPEN-014. DEC-184 fixes delivery-choice validity |
| Prior-adjustment lineage and concurrency/recovery contracts for mixed-payment and repeat-exchange funding | OPEN-005, OPEN-006, GAP-EXP-004; DEC-177 supplies the valuation policy |
| Exact promotion code time and product mapping | OPEN-014 |
| Changed-email and already-linked-order linking cases | OPEN-011 |
