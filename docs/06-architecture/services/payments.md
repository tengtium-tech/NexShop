# SVC-007 Payments

Version 0.1 | October 2026 | Status: Drafted; operations and events are Proposed; integration capabilities and per-payment recovery contracts remain OPEN.

| Item | Value |
| --- | --- |
| Context | BC-009 Payments and refunds |
| Code | PAY |
| Workflows | BW-006 (payment), BW-012, BW-008/009/010/011 (refund and extra payment); WF-CHK-002 to WF-CHK-003 |
| Operations | 24 (OP-PAY-001 to OP-PAY-024) |
| Events published | 6 (EVT-PAY-001 to EVT-PAY-006) |
| Domain records | [Checkout and payments](../../03-domains/checkout-and-payments.md), [Cancellation and refunds](../../03-domains/cancellation-and-refunds.md) |

## 1. Purpose and boundary

Payments owns financial evidence: test-payment initiation and verified outcomes tied to an order, amount and currency; refund proposals with their preparer, approver and revision; the refundable-capacity guard; refund execution and its reconciliation; and the narrow qualified compensation.

It does not decide whether a refund is deserved. Ordering and After-sales supply the eligible purchase or case reason and components. An approved proposal is not a completed refund, and a refund does not cancel units, dispatch goods or restock. There is no store credit and no live charge. Funds return only through the original test payment.

## 2. Workflows served

| Workflow | Responsibility |
| --- | --- |
| BW-006 | Initiate and verify the test payment, reconcile unknown outcomes, report decline and late success, execute qualified compensation |
| BW-012 | Ordinary refund proposal, different-administrator approval, execution and reconciliation |
| BW-008, BW-009, BW-010, BW-011 | Refund components for cancellation, returns, exchange differences and delivery remedies; extra payment for exchanges |

## 3. Owned records

| Record family | Meaning | Lifecycle |
| --- | --- | --- |
| Payment | Bound to one order and its accepted amount and currency, with provider reference and state (pending, unknown, verified, declined) | LC-005 |
| Extra payment | The same kind of record for an exchange | LC-005 |
| Refund proposal | Preparer, reason, eligible components, current revision and eligibility reference | LC-010 |
| Approval | Approving administrator and the exact revision approved | LC-010 |
| Refundable-capacity claim | Value claimed against approved, executing, unresolved and completed refunds | LC-010 |
| Refund execution | Execution intent, provider reference and actual outcome | LC-010 |
| Compensation record | An accepted qualifying exception with its evidence | LC-010 |
| Payment provider choice | Every change of the provider for new payments, with reason, administrator and time. The newest is in use (DEC-232) | None |
| Provider message | Listed safe fields of a message exchanged with a payment provider; evidence only (DEC-233) | None |

## 4. Operations

| ID | Operation | Kind | Caller and authority | Outcome and key rules | Source |
| --- | --- | --- | --- | --- | --- |
| OP-PAY-001 | InitiatePayment | Command | Service (Ordering) | Resolves or starts the one test-payment operation for the accepted amount and currency. A timeout is reconciled against the same operation, never a second charge. Not called for a zero total | FR-CHK-008, FR-CHK-029 |
| OP-PAY-002 | GetPaymentStatus | Query | Service, staff | Verified, declined, pending or unknown, stated factually | FR-CHK-007; PERM-012 |
| OP-PAY-003 | ReconcilePayment | Internal | Internal | Queries provider evidence for an unresolved payment. Absence of a response is not absence of an effect | BR-019 |
| OP-PAY-004 | ReceiveProviderCallback | Integration | Integration adapter for the external test environment | Accepts only the adapter's authenticated handoff of normalized evidence (DEC-187), then verifies order association, amount, currency and replay before recording a result. A forged or replayed callback or a browser success page creates nothing | FR-CHK-007 |
| OP-PAY-005 | InitiateExtraPayment | Command | Service (After-sales) | The bound extra-payment operation for an accepted exchange quote | FR-EXC-004 |
| OP-PAY-006 | PrepareRefundProposal | Command | Operations or administrator | Binds the eligibility reference, components, reason and remaining capacity into a revision, with one line for each funding payment (DEC-177). Operations may prepare; it cannot approve | FR-ACC-010, FR-RFD-001; PERM-028 |
| OP-PAY-007 | ReviseRefundProposal | Command | Preparer | A material change creates a new revision that needs fresh approval | FR-ACC-010 |
| OP-PAY-008 | ApproveRefundProposal | Command | A different administrator | Approves the exact current revision. Rechecks role, different identity, eligibility and remaining value. A preparer who switches roles stays the preparer | FR-ACC-012, FR-RFD-001; PERM-029 |
| OP-PAY-009 | RejectRefundProposal | Command | A different administrator | Records rejection with reason. Dependent cases stay open | PERM-029 |
| OP-PAY-010 | SubmitRefundExecution | Internal | Internal | Records execution intent before calling the provider, then submits the same logical original-method test refund. A lost response is reconciled, not resubmitted as new | FR-RFD-003, FR-RFD-004 |
| OP-PAY-011 | ReconcileRefund | Internal | Internal | Resolves an unresolved refund against provider evidence. Capacity is released only from verified evidence of a definitively failed or never-executed claim | FR-RFD-003 |
| OP-PAY-012 | GetRefundProposal | Query | Operations, administrator | Proposal, preparer, approver, funding lines and actual outcome. The customer reads OP-PAY-019 instead (DEC-193) | PERM-028, PERM-029 |
| OP-PAY-013 | ListRefundProposals | Query | Operations, administrator | The proposal queue. Approval actions appear only for administrators other than the preparer | PERM-028, PERM-029 |
| OP-PAY-014 | RequestQualifiedCompensation | Command | Service (Ordering, After-sales) | Independently validates verified captured funds, reason evidence, blocked conflicting fulfillment, prior resolution and unrefunded value. Only for the two accepted cases: failed exact late checkout recovery, and a late exchange extra payment whose replacement cannot be recovered. A staff label "technical failure" is not enough. Original exchange-item credit is excluded | FR-RFD-002, FR-CHK-011, FR-EXC-009 |
| OP-PAY-015 | GetRefundableCapacity | Query | Service | Remaining refundable value by order, component and funding payment, net of prior and pending operations. A refund never moves to another payment | FR-RFD-003, FR-RFD-005 to FR-RFD-009 |
| OP-PAY-016 | GetRefundProgress | Query | Service | Requested, authorized, submitted, unresolved, failed and completed, as separate states, for composition into order and case pages | LC-010 |
| OP-PAY-017 | InitializeVisitPayments | Command | Service (Demonstration) | Creates the visit's labeled sample financial records. No provider evidence is implied | BR-011 |
| OP-PAY-018 | RetireVisitPayments | Command | Service (Demonstration) | Retires the visit's scoped records. Recorded unresolved effects are reconciled first | BR-011 |
| OP-PAY-019 | GetRefundOutcome | Query | Order owner (own outcome only) | The customer view of a refund on their own order or case: status and total. Preparer, approver and per-payment funding detail are never shown (DEC-193, BR-077) | PERM-014 |
| OP-PAY-020 | GetPaymentProviders | Query | Administrator | Active provider, connected providers with whether each is set up, and changes | FR-CHK-040; PERM-055 |
| OP-PAY-021 | ChangePaymentProvider | Command | Administrator | Chooses a provider that is set up, with a reason. New payments only; earlier payments and refunds keep their provider | FR-CHK-040; PERM-055 |
| OP-PAY-022 | ListPaymentProviderMessages | Query | Administrator | Newest messages with payment providers, listed safe fields only | FR-CHK-041; PERM-056 |
| OP-PAY-023 | ListOrderPaymentMessages | Query | Order owner | Messages about the owner's order without payment identifiers (DEC-197). Another customer's order answers as not found | FR-CHK-041; PERM-056 |
| OP-PAY-024 | GetOrderPaymentProviders | Query | Operations, administrator | Provider name for each paid order or exchange in a list of up to 500; the others are left out. No payment identifier (DEC-234) | FR-CHK-042; PERM-023 |

Operations used from other services: [OP-ORD-014](ordering-and-promotions.md) and [OP-AFT-008](after-sales.md) for eligibility; [OP-ACC-017](access.md) for staff authority; [OP-DEM-004](demonstration.md).

## 5. Events

Published:

| ID | Event | Published when | Consumers |
| --- | --- | --- | --- |
| EVT-PAY-001 | PaymentVerified | Verified payment evidence is recorded (order or exchange extra payment, stated in its purpose) | Ordering, After-sales, Notifications |
| EVT-PAY-002 | PaymentDeclined | A definitive decline is verified | Ordering, Notifications |
| EVT-PAY-003 | RefundApproved | A different administrator approves a proposal revision. Approval, not completion | After-sales (dispatch gate for a difference refund) |
| EVT-PAY-004 | RefundCompleted | A verified refund completion | Ordering, After-sales, Notifications |
| EVT-PAY-005 | RefundFailed | A verified refund failure | Ordering, After-sales, Notifications |
| EVT-PAY-006 | RefundRejected | A proposal is rejected | After-sales |

Consumed: EVT-ORD-004 PurchaseAdmissionExpired, EVT-ORD-005 CancellationCommitted, EVT-ACC-002 StaffAuthorityChanged, EVT-DEM-002 VisitRetired.

## 6. Permissions and scope

Operations or administrator: OP-PAY-006, 007, 012, 013, 024. Order owner: 019, 023. Administrator: 020, 021 (DEC-232), 022 (DEC-233). A different administrator only: 008, 009. Services: 001, 005, 014, 015, 016. Services or staff: 002. Internal: 003, 010, 011. Integration (authenticated adapter): 004. The staff dashboard has no generic replay, refund or data-edit override (BW-012). Demo role switching never erases the original preparer identity.

## 7. Rules enforced here

| Rule | Enforcement |
| --- | --- |
| BR-019 | Verify payment outcomes; unknown is not decline or success; reconcile before another payment |
| BR-020 | Qualified compensation only; duplicate-protected and audited; consumed promotion use stays consumed |
| BR-021 | No provider charge and no fabricated transaction for a zero total |
| BR-029, BR-034, BR-054, BR-061 | Refund components follow the accepted allocation: original net item values and tax, delivery rules per case, no repricing of retained items |
| BR-040 | Operations or administrator prepares; a different administrator approves; original test method only; no store credit; approval, cancellation and provider completion stay distinct |

## 8. Concurrency, failure and recovery

- Refundable capacity is claimed serially across approved, executing, unresolved and completed operations. Another request cannot spend the same value while earlier work is unresolved.
- Retries and replays resolve the same logical refund. A lost response never starts a second one.
- Approval binds the proposal revision. A changed amount or reason needs approval of the current revision.
- If an approver loses authority after approval but before handoff, the proposal waits for fresh approval by a different eligible administrator (DEC-175). Work already handed off is reconciled against the existing operation and never repeated or silently reversed.
- Provider unavailability blocks new financial effects and shows a truthful status. It is never reported as a payment or refund failure.

## 9. Verification links

AS-012, AS-013, AS-014, AS-018, AS-021, AS-024, AS-025, AS-026; VC-BW-006-02, VC-BW-012-01 to VC-BW-012-03; the TV-CHK, TV-RFD and TV-EXC families. All are Planned.

## 10. Open items

| Item | Status |
| --- | --- |
| Provider initiation, query, callback and refund capabilities at $0, including cold-start callbacks | VERIFY-009 |
| Concurrency and recovery contracts for per-payment refund lines | OPEN-004, OPEN-005; DEC-177 fixes the valuation |
| Pending-adjustment lineage | OPEN-005, GAP-EXP-004 |
| Authority loss after approval and before handoff | DEC-175: fresh approval by a different eligible administrator; work already handed off is reconciled |
