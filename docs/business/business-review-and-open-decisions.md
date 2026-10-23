# Business review and open decisions

Version 0.1 | October 2026 | Status: business specification completion in progress; confirmed scope and decisions separated from remaining material policies and design/evidence work.

## Current conclusion

The shared business baseline covers all thirteen principal journeys and ten release capabilities. The [glossary](business-glossary.md) and [capability map](business-capability-map.md) consolidate meanings/scope. The [administration policies](administration-and-stock-policies.md) and [money/cancellation policies](money-allocation-and-cancellation-policies.md) close the first six management/calculation/request decisions without reopening the accepted commerce scope.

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

## Remaining material policy groups

| Group | Remaining decision / specification | Existing source and effect |
| --- | --- | --- |
| Calculation and replacement terms | Percentage-discount target rounding; exchange credit/tax/delivery settlement and replacement promotion eligibility. | OPEN-005/006/014, GAP-EXP-004; final checkout/exchange/refund examples and accepted amounts. |
| Promotion changes | Effect of edits/disabling on admitted holds and late recovery; global-limit changes versus consumed/reserved capacity. | OPEN-014; management workflow and purchase recovery. |
| Return and delivery evidence | Required evidence, inspection exceptions/disposition, corrections, partial contents/replacement-parcel handling and late-arrival resolution. | OPEN-006/007, GAP-EXP-003; staff decisions and customer remedies. |
| Access and recovery | Code/session/attempt policy, exceptional linking, initial staff setup and controlled owner recovery. | OPEN-011/012 and GAP-EXP-002/005; normal identity and lockout journeys. |
| Notification preferences | Guest/account scope, in-flight mute, changed recipient and unmute/backlog/retention behavior. | OPEN-015, GAP-EXP-009; permitted customer communications. |
| Demonstration policy and content | Activity/retirement meaning, synthetic scenarios and guide progression; exact sample catalog/stock/assets. | OPEN-002/003 and GAP-EXP-007; repeatable recruiter experience. Content can be drafted without a new decision for each fictional product. |
| Remaining stock/staff exceptions | Handling discrepancies that affect commitments, exact staff actions/corrections and already admitted work after authority changes. | OPEN-001/003/005/007/012; no unspecified override is granted. |

These are grouped completion items, not a requirement for one question per edge case. Record clear normal policy, necessary failure/denial outcomes and a bounded exception route. Ask for a new policy only when it changes accepted behavior; other details can be drafted consistently for review.

## Separate design, contract and evidence work

Supported search vocabulary/ties and evaluation fixtures, forms/navigation/accessibility, common data/UBL mappings, API/event schemas and security/operational parameters still need their proper specifications. The [architecture package](../architecture/README.md) is a complete first draft, not authority to invent business policy. Hosting/no-card proof is deferred and actual application tests have not run.

## Completion checklist

- [x] Consolidate the accepted scope, shared business meanings and capability/journey mapping.
- [x] Record the six answered administration/calculation/cancellation choices and their canonical policies.
- [ ] Resolve remaining material policy groups and update the decision/rule/domain/workflow/permission/screen sources together.
- [ ] Review normal, denied, pending, success and necessary recovery outcomes, with concrete money/quantity examples.
- [ ] Complete/review business inputs for UI/UX and shared data/contracts, then satisfy DEC-150 before application coding.

Checkmarks refer to written business artifacts and recorded decisions only. They do not establish a working store, executed acceptance test, actual tax compliance, deployment suitability or full specification readiness.
