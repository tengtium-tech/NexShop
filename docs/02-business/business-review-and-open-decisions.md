# Business review and open decisions

Version 0.1 | October 2026 | Status: business specification completion in progress; confirmed scope and decisions separated from remaining material policies and design/evidence work.

This review covers business policy only. For overall readiness by area and layer, use the [readiness dashboard](../13-delivery/readiness-dashboard.md). The six policy groups that completed the batch are recorded in [remaining business policies](remaining-business-policy-decision-batch.md).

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
| DEC-171 | Controlled factual correction of return and delivery evidence by a different administrator with independent evidence, replacement-parcel windows and staff review of late arrival; store-funded return of surplus goods stays OPEN. | PQA-184 |
| DEC-172 | Numeric proof, session, invitation, recovery-code and throttling limits for normal access; password reset ends sessions; owner recovery outside the application. | PQA-185 |
| DEC-173 | Fixed order recipient, no account-email change in the first release, message catalog and retention periods. | PQA-186 |
| DEC-174 | One stable demonstration scenario pack, four products per category, activity definition and twenty-four-hour purge. | PQA-187 |
| DEC-175 | Operations or an administrator decides post-packing cancellation and may cancel an unfulfillable paid purchase; discrepancy, suspension and approver-revocation boundaries. | PQA-188 |
| DEC-176 | DEC-150 unchanged; milestones M0 to M9 are the build order with the deployment proof at M1. | PQA-189 |
| DEC-177 | Unit funding records, pro-rata credits and refunds across payments, and uncapped repeat exchanges with windows from each replacement's own delivery. | PQA-190 |
| DEC-178 | Search vocabulary, negation, subjective words, featured variant, twelve-card pages and the empty-result rule. | PQA-191 |

## Remaining OPEN items

DEC-171 through DEC-178 answered the six material policy groups, the exchange and refund valuation, and the search defaults. What remains is narrower and is mostly design detail:

| Item | Remaining decision or specification | Source |
| --- | --- | --- |
| Return and delivery | Store-funded return of surplus goods after late arrival; detailed evidence validation and resale criteria; quote validity and parcel limits | OPEN-006, OPEN-007 |
| Access | Changed-email and already-linked-order guest cases; exact identity checks and enrollment details | OPEN-011, OPEN-012 |
| Notifications | Exact event and template mapping, deduplication, retries, concurrent preference and handoff contracts; retention of financial and approval records | OPEN-015 |
| Demonstration content | Exact product names, attributes, assets, quantities and guide steps; retention of minimal recovery records | OPEN-002, OPEN-003, GAP-EXP-007 |
| Search and readiness | Clarification wording, latency and release thresholds; readiness probes and measurement | OPEN-008, OPEN-009 |
| Money lineage | Concurrency and recovery contracts for adjustments; DEC-177 fixes the valuation | OPEN-004, OPEN-005 |

These are grouped completion items, not a requirement for one question per edge case. Record clear normal policy, necessary failure/denial outcomes and a bounded exception route. Ask for a new policy only when it changes accepted behavior; other details can be drafted consistently for review.

## Separate design, contract and evidence work

Supported search vocabulary/ties and evaluation fixtures, forms/navigation/accessibility, common data/UBL mappings, API/event schemas and security/operational parameters still need their proper specifications. The [architecture package](../06-architecture/README.md) is a complete first draft, not authority to invent business policy. Hosting/no-card proof is deferred and actual application tests have not run.

## Completion checklist

- [x] Consolidate the accepted scope, shared business meanings and capability/journey mapping.
- [x] Record the twenty-three answered business-policy choices (DEC-156 through DEC-178) and their canonical policies.
- [x] Resolve the six remaining material policy groups and record them in the decision, rule, domain, permission and acceptance sources.
- [ ] Align per-screen detail and close or schedule the remaining OPEN items above.
- [ ] Review normal, denied, pending, success and necessary recovery outcomes. Concrete money examples now exist in the money policy and the sample orders; your review is still outstanding.
- [ ] Complete/review business inputs for UI/UX and shared data/contracts, then satisfy DEC-150 before application coding.

Checkmarks refer to written business artifacts and recorded decisions only. They do not establish a working store, executed acceptance test, actual tax compliance, deployment suitability or full specification readiness.
