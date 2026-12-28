# Return evidence and eligibility policy

Version 0.1 | October 2026 | Status: structured evidence and no discretionary return-policy exceptions confirmed under DEC-165/166; non-saleable hold confirmed under DEC-169; factual correction and remaining delivery-case rules stay separate.

## Scope and authority

Apply this policy to standard returns and received-item fault reports, with exchanges entering through the same applicable return eligibility and inspection journey. It supplements [return/exchange requirements](../03-domains/returns-and-exchanges.md), [BW-009](../04-workflows/journeys/bw-009.md) and [money/settlement rules](money-allocation-and-cancellation-policies.md). Missing or undelivered parcels follow [delivery investigation](../03-domains/shipping-and-fulfillment.md), not an invented receipt/return.

The purchaser must pass existing account or unlinked-guest ownership checks; a reference alone grants no access. Operations staff or administrators may authorize returns and record inspection in the permitted store/workspace. Normal and demonstration permissions remain the same; demonstration facts/messages are synthetic and isolated. No new role, general override or financial authority is introduced.

## Customer details and staff findings

The first release collects structured details without file uploads (DEC-165). Do not require photos, attachments or a third-party upload link to submit a return or received-item fault report. This is not automatic confirmation of a defect or permission to submit claims for another customer's units.

| Business information | Purpose and interaction |
| --- | --- |
| Authorized purchase and selected original items/quantities | Identify the requested eligible units and prevent overlapping active/resolved claims. Show the selected variant and relevant accepted purchase information. |
| Reason and customer description | Distinguish change of mind from claimed defect, arrival damage or incorrect item. Request the description with the selected reason; explain missing required information before submission. Do not ask the customer to invent an inspection finding. |
| Recorded delivery and submission facts | Determine the applicable inclusive reporting/request deadline using authoritative facts. A draft or client-edited clock does not establish timely submission. |
| Authorization and return-carrier handover evidence | Keep permission to send and the fourteen-day handover deadline distinct from label creation, transit and warehouse receipt. Evidence is recorded as business facts, not a customer-upload requirement. |
| Physical receipt and inspection findings | Staff records received quantities, observed condition, accessory completeness where applicable, finding/reason, actor and case context. A claim, authorization or receipt alone is not an accepted inspection result. |
| Decision and customer explanation | Record the permitted eligibility/inspection outcome and reason. Show actual next steps or the reason the request cannot progress; do not display refund completion without financial evidence. |

Detailed form validation, reason values, accessory lists, handover evidence validation and controlled correction contracts are later specifications. They must preserve this business policy; missing detail is not authority to require files or grant an exception.

## Normal return and fault-review flow

1. Verify purchaser/workspace access and show the relevant owned purchase, recorded delivery context, available quantities and applicable deadline/condition information.
2. Collect the selected eligible units, reason and description. Validate required details and reconcile competing claims before recording the submission once.
3. Check the appropriate confirmed policy. Standard returns allow reasonable tryout when inspection finds undamaged goods with all required accessories. Opening alone does not reject a return. Claimed faults use fault-specific review rather than requiring a defective item to meet the change-of-mind undamaged rule.
4. Operations or an administrator records the authorization/decision and explanation. Authorization supplies the confirmed fourteen-day carrier-handover requirement; it is neither physical receipt nor approval to refund money.
5. Record actual handover/receipt and inspect received quantities. Preserve a timely handover through later carrier transit and staff-processing delay. Unknown or disputed facts require review; they must not become an invented delivery, handover or favorable finding.
6. Route accepted inspected units to the customer's permitted refund/exchange resolution. Ordinary refund proposals still require a different administrator's approval. Route received goods through a separate resale check before any saleable-stock credit.

Preserve original submission facts and audit decisions so staff delay does not make a timely report late. A declined inspection/eligibility finding needs a clear reason; it does not silently dispose of physical goods. DEC-169 selects a non-saleable hold for goods that fail the separate resale check; detailed resale criteria and permitted factual corrections remain explicit review work.

## Goods that fail the resale check

DEC-169 keeps the customer remedy and physical-goods outcome separate. An item may qualify for refund/exchange while failing its separate resale check. Operations staff or an administrator records the received variant, affected quantity, observed condition, non-saleable finding and reason, with staff identity, case context and audit history. Keep those units unavailable for purchase; neither return acceptance nor completed money movement credits them to saleable stock.

For example, a confirmed faulty keyboard can progress through an approved refund while its received unit remains recorded and held as non-saleable. In a mixed receipt, record the quantities separately: only units that pass the separate resale check may receive the existing once-only saleable-stock credit. Do not classify every received unit from the financial outcome of the case.

Disposal, repair and a disposition-management workflow are outside the first release. The prototype records and displays the hold; it does not add a destroy, repair, write-off or unrestricted release-from-hold action. This decision grants no ordinary stock-correction power to operations. An administrator's general stock action cannot silently relabel a failed-resale return as new stock or erase its finding; genuine corrections still need the controlled procedure tracked separately.

Preserve non-saleable quantity/condition/reason even after the customer refund or exchange progresses. Repeated inspection, refund completion or case closure cannot duplicate received units or create saleable availability. Detailed evidence validation and resale criteria still need review, but the first-release failed-resale outcome is fixed.

## No discretionary policy exceptions

DEC-166 selects no discretionary exceptions in the first release. Enforce the confirmed thirty-elapsed-day request/fault-report deadline, fourteen-day authorized-return carrier-handover deadline and change-of-mind condition rules. Neither operations nor administrators may extend those deadlines or waive those conditions through a dashboard action, role switch, note or refund proposal.

For example, a standard return submitted on day 31 is outside its request window, while a request submitted exactly at the deadline is within it. An authorized return handed over on time remains timely even if the carrier delivers it later. A faulty item is reviewed under the separate fault policy, not rejected solely because the fault makes it damaged. This separate policy is not a discretionary exception.

This decision does not authorize editing delivery/submission/handover facts to achieve eligibility. Genuine factual corrections follow the controlled procedure confirmed under DEC-171 and BR-062 (a different administrator, independent evidence, preserved history, never extending a deadline); it is the only permitted route. Wider evidence disputes still need specification. Keep those cases unresolved/reviewable rather than inventing an override, deleting history or treating an uncertain fact as proven.

## Screen and verification inputs

Customer screens need owned quantities, reason/description, policy/deadline information, field validation, submission progress and actual case/decision feedback. Staff screens need scoped evidence, findings, required reasons and downstream actions permitted by the existing matrix. Provide no upload control or discretionary deadline/condition override in the first-release prototype. Staff resale screens show non-saleable quantity, condition, reason and hold outcome under DEC-169, separately from financial resolution; no disposal/repair controls.

Planned checks cover missing required details, another customer's units, overlapping claims, synthetic visit isolation, submission exactly at/after the deadline, timely handover followed by late transit, opened-but-otherwise-eligible goods, separate fault review, denied administrator override and distinct-administrator refund approval. These are written scenarios; no application tests have been executed.
