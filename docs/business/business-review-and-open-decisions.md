# Business review and open decisions

Version 0.1 | October 2026 | Status: business specification completion in progress; confirmed scope and decisions separated from remaining material policies and design/evidence work.

## Current conclusion

The shared business baseline covers all thirteen principal journeys and ten release capabilities. The [glossary](business-glossary.md) and [capability map](business-capability-map.md) consolidate meanings/scope. The [administration policies](administration-and-stock-policies.md) and [money/cancellation policies](money-allocation-and-cancellation-policies.md) record the management/calculation/request decisions, including percentage rounding, exchange settlement and admitted promotion terms. The [return evidence/eligibility policy](return-evidence-and-eligibility-policy.md) additionally specifies structured evidence without uploads and no discretionary deadline/condition exceptions without reopening the accepted commerce scope.

Business writing/review is not complete yet. Existing product choices must be resolved where they change permission, eligibility, customer value, accepted outcomes or demonstration behavior. Routine retries, storage/version representation and branch patterns are engineering work rather than more discovery questions.

## Confirmed in this completion pass

| Decision | Confirmed policy | Source |
| --- | --- | --- |
| DEC-156 | Draft/active/archived product and variant lifecycle, reversible archive and no first-release permanent deletion. | PQA-169 |
| DEC-157 | Administrator-only ordinary stock receipts/corrections with reason/audit; operations retains narrow fulfillment/inspected-return restocking. | PQA-170 |
| DEC-158 | Administrators invite, change roles and suspend/restore other staff, with audit, no self role/suspension change and last-active-admin protection. | PQA-171 |
| DEC-159 | Proportional eligible-item discount allocation, largest fractional remainder for leftover cents and preserved unit allocations. | PQA-172 |
| DEC-160 | Illustrative tax rounded per net item line and delivery component, nearest cent/half-up, with preserved unit/component totals. | PQA-173 |
| DEC-161 | Protect an eligible cancellation request and pause fulfillment during payment reconciliation; no new charge, ordinary paid refund approval remains. | PQA-174 |
| DEC-162 | Percentage-discount target rounds nearest cent/half-up before cap and proportional allocation. | PQA-175 |
| DEC-163 | Exchange credit includes original net item/tax; identical replacement retains values, alternate variant uses current price/new tax, no new exchange promotion. | PQA-176 |
| DEC-164 | Promotion changes affect new admission; valid holds and eligible late recovery honor admitted rules within current capacity; consumed-plus-held limit floor. | PQA-177 |
| DEC-165 | Structured return/fault reason, items/quantities and description, with staff inspection findings and no file uploads. | PQA-178 |
| DEC-166 | No discretionary first-release deadline/condition exceptions; separate fault policy and ordinary refund approval remain. | PQA-179 |
| DEC-167 | Account-wide customer commerce-email preference; verified guests control only their proved order. | PQA-180 |
| DEC-168 | Check before sending/retrying; suppress unsent muted commerce updates, re-enable future milestones only without backlog/catch-up, no recall after handoff. | PQA-181 |
| DEC-169 | Failed-resale goods remain recorded/held as non-saleable with quantity/condition/reason; disposal/repair outside the first release; financial progress separate. | PQA-182 |
| DEC-170 | Confirmed partial missing contents: store-funded exact-unit replacement when available or ordinary original-net-item/tax refund, retaining original delivery and preventing duplicate remedies. | PQA-183 |

## Remaining material policy groups

| Group | Remaining decision / specification | Existing source and effect |
| --- | --- | --- |
| Return and delivery evidence | Structured evidence/no-upload and no-discretionary-exception policies are selected under DEC-165/166. DEC-169/170 additionally select non-saleable hold without disposal/repair and partial missing-unit replacement/refund terms. Detailed evidence validation, factual corrections/disputes, resale criteria, replacement-parcel/mixed-remedy handling and late-arrival resolution remain. | OPEN-006/007, GAP-EXP-003; staff decisions and customer remedies. |
| Access and recovery | Code/session/attempt policy, exceptional linking, initial staff setup and controlled owner recovery. | OPEN-011/012 and GAP-EXP-002/005; normal identity and lockout journeys. |
| Notification routing and records | DEC-167/168 fix preference scope, pre-send check and no-backlog resumption. Recipient changes, concrete concurrent handoff contracts and retention still need specification. | OPEN-015, GAP-EXP-009; permitted customer communications. |
| Demonstration policy and content | Activity/retirement meaning, synthetic scenarios and guide progression; exact sample catalog/stock/assets. | OPEN-002/003 and GAP-EXP-007; repeatable recruiter experience. Content can be drafted without a new decision for each fictional product. |
| Remaining stock/staff exceptions | Handling discrepancies that affect commitments, exact staff actions/corrections and already admitted work after authority changes. | OPEN-001/003/005/007/012; no unspecified override is granted. |

These are grouped completion items, not a requirement for one question per edge case. Record clear normal policy, necessary failure/denial outcomes and a bounded exception route. Ask for a new policy only when it changes accepted behavior; other details can be drafted consistently for review.

## Separate design, contract and evidence work

Supported search vocabulary/ties and evaluation fixtures, forms/navigation/accessibility, common data/UBL mappings, API/event schemas and security/operational parameters still need their proper specifications. The [architecture package](../architecture/README.md) is a complete first draft, not authority to invent business policy. Hosting/no-card proof is deferred and actual application tests have not run.

## Completion checklist

- [x] Consolidate the accepted scope, shared business meanings and capability/journey mapping.
- [x] Record the fifteen answered business-policy choices and their canonical policies.
- [ ] Resolve remaining material policy groups and update the decision/rule/domain/workflow/permission/screen sources together.
- [ ] Review normal, denied, pending, success and necessary recovery outcomes, with concrete money/quantity examples.
- [ ] Complete/review business inputs for UI/UX and shared data/contracts, then satisfy DEC-150 before application coding.

Checkmarks refer to written business artifacts and recorded decisions only. They do not establish a working store, executed acceptance test, actual tax compliance, deployment suitability or full specification readiness.
