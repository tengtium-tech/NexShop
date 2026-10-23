# Business lifecycles

Version 0.1 | October 2026 | Status: shared business-state model for review; not a database or API state schema.

## Meaning and authority

These models make workflow handoffs and guards explicit. Names are proposed business vocabulary for review; the underlying ownership, deadlines, money and approval rules come from the confirmed domain policies. A diagram adds no permission or automatic exception. Separate status dimensions must not be flattened into one implementation enum merely because they appear on the same page.

Each transition table names the actor/trigger and required condition. The [individual workflow specifications](workflows/README.md) retain main paths and verification cases; the [verification matrix](workflow-verification-matrix.md) connects them. Concrete transactions, retry schedules, endpoints and database columns remain later design.

## LC-001

**Demonstration visit access.** Pending initialization, Active access, Expired access and Retired visit are distinct business outcomes. Unavailable startup does not prove an active visit exists. Labels describe access, not physical deletion.

Workflows: [BW-001](workflows/bw-001.md).

![LC-001 business lifecycle](workflows/diagrams/lc-001.svg)

[Diagram source](workflows/diagrams/lc-001.mmd); diagram ID DG-LC-001.

| From / situation | Result | Actor or trigger | Required business condition |
| --- | --- | --- | --- |
| Pending | Active | Visitor/sample initialization | Authorized isolated personas and records are usable. |
| Pending | Unavailable | Startup failure or overload | Show truthful status/retry; reconcile an uncertain earlier start. |
| Active | Expired | Access timer | Earlier of two hours idle and one day absolute. |
| Active | Retired | Visitor confirms Start fresh | Only the own old visit retires; a separate new visit is initialized. |
| Expired / Retired | No renewed old grant | Any later request | Fresh access cannot revive the retired/expired workspace grant. |

Retirement is not immediate deletion. Existing test financial/events work needs safe handling under OPEN-002; no new cleanup schedule is selected.

## LC-002

**Account and staff eligibility.** Customer email verification, staff invitation/enrollment and purpose-specific proof are separate status dimensions. Verified email is not a staff role; sign-in alone does not verify email or guest-order ownership.

Workflows: [BW-002](workflows/bw-002.md), [BW-003](workflows/bw-003.md).

![LC-002 business lifecycle](workflows/diagrams/lc-002.svg)

[Diagram source](workflows/diagrams/lc-002.mmd); diagram ID DG-LC-002.

| From / situation | Result | Actor or trigger | Required business condition |
| --- | --- | --- | --- |
| Customer account unverified | Email verified | Customer provides valid email proof | Permit account-checkout/linking gate only after successful proof. |
| Staff invited | Staff access eligible | Invitee and administrator-scoped invitation | Password/authenticator setup and role eligibility are satisfied. |
| Proof requested | Purpose verified or not verified | Correct recipient/purpose proof | No cross-purpose proof reuse or order-reference-only access. |
| Eligible unlinked guest order | Account-owned / guest access disabled | Verified account customer selects linking | Ownership changes only for explicitly selected eligible orders. |
| Lost staff factor | Controlled recovery required | Recovery-code holder or different administrator | Required proofs/checks remain; owner lockout procedure is separate. |

No invitation expiry, suspension transition or emergency identity rule is invented. OPEN-001/OPEN-011/OPEN-012 retain detailed policies.

## LC-003

**Basket merge and review.** Merge outcome and line availability are separate facts. A saved basket may still need customer corrections; successful sign-in does not establish successful merging.

Workflows: [BW-005](workflows/bw-005.md).

![LC-003 business lifecycle](workflows/diagrams/lc-003.svg)

[Diagram source](workflows/diagrams/lc-003.mmd); diagram ID DG-LC-003.

| From / situation | Result | Actor or trigger | Required business condition |
| --- | --- | --- | --- |
| Guest/account sources | Merge pending | Customer signs in | Authorized sources; retain recoverable originals. |
| Merge pending | Saved for review | Successful saving | Latest account state used; guest contribution applied once. |
| Merge pending | Outcome uncertain | Save failure/unknown result | Keep sign-in/browsing; block checkout until resolution. |
| Outcome uncertain | Reconciled merge outcome | Recovery under BW-005 | Do not duplicate a possibly saved contribution. |
| Saved for review | Ready for checkout review or attention required | Customer and authoritative line review | Shortages/discontinued lines require correction; no reservation is implied. |

Guest source retires only after saving. Retry/version mechanics remain OPEN-013; ready for review is not a stock or price guarantee.

## LC-004

**Purchase admission and accepted quantities.** A rejected attempt, a purchase awaiting payment and an accepted purchase are distinct. Partial cancellation/returns adjust eligible unit histories rather than pretending the whole purchase is cancelled.

Workflows: [BW-006](workflows/bw-006.md).

![LC-004 business lifecycle](workflows/diagrams/lc-004.svg)

[Diagram source](workflows/diagrams/lc-004.mmd); diagram ID DG-LC-004.

| From / situation | Result | Actor or trigger | Required business condition |
| --- | --- | --- | --- |
| Reviewed intent | Admission rejected | Final confirmation | Any definitive stock/promotion admission failure: no charge/partial hold. |
| Reviewed intent | Awaiting payment | Successful admission | Positive total; preserve accepted snapshot and fixed holds. |
| Reviewed intent | Accepted without provider charge | Successful zero-total admission | Commit stock/consume promotion once; no fabricated transaction. |
| Awaiting payment | Accepted for fulfillment | Verified payment and valid admission/recovery | Actual resources and payment satisfy the agreed guards. |
| Awaiting payment | Cannot fulfill / compensation route | Verified captured payment, failed exact recovery | Do not fulfill or silently increase accepted price. |
| Accepted quantities | Partly adjusted or all eligible units cancelled | Authorized cancellation/post-purchase work | Preserve uncancelled units and prior financial history. |

A timeout is not rejected payment. Cancellation and refund completion remain separate; no generic closed-order policy or new terminal-state override is selected.

## LC-005

**Test payment outcome.** Pending, Unknown, Verified success and Definitive decline describe financial evidence. A late success is verified success with timing/resource recovery consequences, not a new customer charge.

Workflows: [BW-006](workflows/bw-006.md).

![LC-005 business lifecycle](workflows/diagrams/lc-005.svg)

[Diagram source](workflows/diagrams/lc-005.mmd); diagram ID DG-LC-005.

| From / situation | Result | Actor or trigger | Required business condition |
| --- | --- | --- | --- |
| Pending | Verified success | Authoritative payment evidence | Link to the accepted purchase/quote; use fulfillment resource guards. |
| Pending | Definitive decline | Authoritative failure evidence | Release unpaid holds; original declined order cannot accept another payment. |
| Pending | Unknown | Timeout or uncertain result | Reconcile before another independent payment. |
| Unknown | Verified success or definitive decline | Reconciliation evidence | Do not guess the outcome from hold expiry or browser display. |
| Verified late success | Exact resource recovery or qualifying compensation | Relevant purchase/exchange workflow | Do not alter verified payment history or charge again. |

Refund status is tracked separately in LC-010. Fresh checkout after definitive decline creates a new order/attempt rather than reviving this payment.

## LC-006

**Stock and limited-promotion allocations.** Held, Released and Committed allocations are distinct. A released hold is not revived by refresh or stale approval; reacquisition is a newly validated allocation under the same accepted business case.

Workflows: [BW-006](workflows/bw-006.md), [BW-010](workflows/bw-010.md).

![LC-006 business lifecycle](workflows/diagrams/lc-006.svg)

[Diagram source](workflows/diagrams/lc-006.mmd); diagram ID DG-LC-006.

| From / situation | Result | Actor or trigger | Required business condition |
| --- | --- | --- | --- |
| No hold | Held | Final purchase or accepted inspected-exchange admission | Basket browsing/selection does not reserve resources. |
| Held | Committed | Verified eligible settlement/admission | Protect valid commitment from stale expiry/release. |
| Held | Released | Definitive unpaid failure or expiry | Release once without increasing balances twice. |
| Released | New validated allocation or recovery fails | Late verified payment recovery | Exact stock and applicable promotion admission must pass again. |
| Consumed paid promotion use | Remains consumed | Later cancellation/refund | Do not restore global redemption capacity. |
| Received returned goods | New saleable stock credit only after resale check | Permitted operations/admin | Separate condition/saleability audit; not revival of an old hold. |

Checkout stock/promotion: shared fixed 15 minutes. Exchange extra payment: 15 minutes. No extra payment but required difference-refund approval: 24 hours. These are not general shipment deadlines.

## LC-007

**Original shipment milestones.** Preparation, Packing, Ready for handover, Dispatched and Delivered describe recorded shipment progress. A delivery investigation/remedy is a separate case dimension and does not erase shipment evidence.

Workflows: [BW-007](workflows/bw-007.md), [BW-008](workflows/bw-008.md), [BW-011](workflows/bw-011.md).

![LC-007 business lifecycle](workflows/diagrams/lc-007.svg)

[Diagram source](workflows/diagrams/lc-007.mmd); diagram ID DG-LC-007.

| From / situation | Result | Actor or trigger | Required business condition |
| --- | --- | --- | --- |
| Preparing | Packing | Permitted staff starts packing | Actual milestone ends customer self-service cancellation. |
| Packing | Ready for handover | Permitted staff prepares one parcel | Include all remaining original-order units; accepted address fixed. |
| Ready for handover | Dispatched | Recorded test/simulated carrier handover | A label alone is insufficient. |
| Dispatched | Delivered | Recorded delivery evidence | May start delivery-based reporting window; does not dismiss non-receipt. |
| Any relevant shipment progress | Separate delivery investigation | Authorized customer/staff | Use applicable report deadline/evidence; no fabricated delivery state. |

No split original-order shipments. Exact tracking correction and replacement-parcel models remain OPEN-007; no automatic backwards transition is defined.

## LC-008

**Return authorization, receipt and inspection.** Requested, Authorized, Handover recorded, Received and Inspected are separate findings. Refund/exchange resolution and saleability are not inferred merely from warehouse receipt.

Workflows: [BW-009](workflows/bw-009.md), [BW-010](workflows/bw-010.md).

![LC-008 business lifecycle](workflows/diagrams/lc-008.svg)

[Diagram source](workflows/diagrams/lc-008.mmd); diagram ID DG-LC-008.

| From / situation | Result | Actor or trigger | Required business condition |
| --- | --- | --- | --- |
| Requested | Authorized or review/not authorized | Operations/admin | Ownership, timely submission and eligible non-overlapping units checked. |
| Authorized | Handover recorded | Recorded return-carrier evidence | Within 14 days of authorization; label alone does not prove it. |
| Handover recorded | Received | Warehouse receipt evidence | Later transit does not make timely handover late. |
| Received | Inspection recorded | Operations/admin inspector | Record condition/accessories or fault evidence by applicable reason. |
| Eligible inspected units | Refund or exchange resolution | Permitted case handling | Apply separate financial/replacement gates. |
| Received units | Separate resale disposition | Permitted operations/admin | Audit saleability before any saleable-stock credit. |

Request/fault reporting is inclusive delivery plus 30 elapsed days. Failed/mixed inspection and exceptions retain review rather than an invented automatic deduction.

## LC-009

**Replacement exchange readiness.** Inspection eligibility, accepted replacement quote, replacement allocation and settlement are separate readiness facts. Case-open status after expiry does not authorize dispatch.

Workflows: [BW-010](workflows/bw-010.md).

![LC-009 business lifecycle](workflows/diagrams/lc-009.svg)

[Diagram source](workflows/diagrams/lc-009.mmd); diagram ID DG-LC-009.

| From / situation | Result | Actor or trigger | Required business condition |
| --- | --- | --- | --- |
| Passed inspection | Quote accepted | Customer | Same-product replacement and current terms accepted. |
| Quote accepted | Replacement held or choice required | Exact stock admission | Reserve before collecting extra payment; shortage offers allowed choices. |
| Replacement held | Settlement pending | Applicable settlement branch | Extra payment or required refund approval uses its applicable hold timer. |
| Replacement held / settlement pending | Case open, allocation released | Uncommitted hold expires | Preserve case and financial history; no automatic refund approval. |
| Valid replacement resources | Dispatch permitted | Authorized staff | Inspection passed, stock committed, extra payment verified and required refund approved. |
| Dispatch permitted | Dispatched with refund tracked if outstanding | Recorded shipment action | Approved difference refund may finish separately; dispatch does not complete it. |

Exact late extra-payment recovery/compensation follows BW-010 and original-item value stays separate. Final quote/tax allocations and reacquisition details remain OPEN-006/OPEN-014.

## LC-010

**Ordinary refunds and technical compensation.** Proposed, Approved, Submitted, Completed, Failed and Uncertain describe distinct refund evidence. Cancellation, return acceptance and approval are not refund completion. Exact status labels are proposed vocabulary.

Workflows: [BW-008](workflows/bw-008.md), [BW-009](workflows/bw-009.md), [BW-010](workflows/bw-010.md), [BW-011](workflows/bw-011.md), [BW-012](workflows/bw-012.md).

![LC-010 business lifecycle](workflows/diagrams/lc-010.svg)

[Diagram source](workflows/diagrams/lc-010.mmd); diagram ID DG-LC-010.

| From / situation | Result | Actor or trigger | Required business condition |
| --- | --- | --- | --- |
| Eligible basis | Proposed | Operations or administrator | Only eligible unrefunded value and original test method. |
| Proposed | Approved | Different administrator | No self-approval; approval must match current material terms. |
| Approved | Submitted | Authorized processing | Do not exceed remaining eligible payment value or repeat an earlier effect. |
| Submitted | Completed or failed | Verified provider evidence | Notify actual outcome rather than assuming completion. |
| Submitted | Uncertain | Unknown provider result | Reconcile before another refund effect. |
| Explicit qualifying technical failure | Authorized compensation submission | Qualified system policy | Separate approved exception with audit/duplicate protection, not staff relabeling. |

Uncertain/failed follow-up is not automatically another independent refund. Original returned-item credit and late exchange extra payment remain separately bounded.

## LC-011

**Notification attempt and authoritative progress.** Notification preparation/attempt and actual success/failure/uncertainty are separate from commerce state. In-app progress remains available; email preference and demo inbox routing are independent channel decisions.

Workflows: [BW-013](workflows/bw-013.md).

![LC-011 business lifecycle](workflows/diagrams/lc-011.svg)

[Diagram source](workflows/diagrams/lc-011.mmd); diagram ID DG-LC-011.

| From / situation | Result | Actor or trigger | Required business condition |
| --- | --- | --- | --- |
| Recorded milestone | Prepared in-app update | Authorized notification handling | Use selected groups and ownership scope. |
| Prepared update | Email attempt or channel suppressed | Effective preference | Commerce mute retains in-app/progress and requested proof/recovery. |
| Demo email equivalent | Private inbox recorded | Demo scope | No external send or normal-customer proof exposure. |
| Normal attempt | Actual sending outcome | Delivery evidence | Requested send is not verified receipt/read. |
| Failed / uncertain notification | Notification reconciliation | Bounded future delivery design | Never replay payment/refund/dispatch to recreate an update. |
| Any notification link | Current authorized business progress | Customer access check | Late content cannot regress the authoritative state. |

No guaranteed delivery time or read receipt is claimed. Event/recipient mappings, in-flight preference cutoff and retention remain OPEN-015.

## Boundary for completion

These eleven models cover the shared workflow status distinctions needed for review, not every future technical state. Pending policy gates remain in the workflow specifications and decision register. Actual code, executed verification and deployment evidence are separate deliverables.

