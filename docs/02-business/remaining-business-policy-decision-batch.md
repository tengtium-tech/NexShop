# Remaining business policies

Version 0.1 | October 2026 | Status: Confirmed under DEC-171 through DEC-176 for the six decision groups; the numeric values are product choices, not security, legal or compliance claims; listed details remain OPEN.

This document is the canonical record of the six policy groups that completed the business-policy batch. The project owner answered each group on one decision basis, and each answer is recorded as a decision (DEC-171 to DEC-176, PQA-184 to PQA-189) and a business rule (BR-062 to BR-066) where it changes behavior. The options originally drafted for review are summarized under each group as not selected. No policy was imported from another project.

Written text is authoritative; diagrams add no rule. Existing decisions stay in force. Anything not stated here stays OPEN.

## Confirmed outcomes

| Group | Decision | Rule | Outcome |
| --- | --- | --- | --- |
| Return and delivery evidence | DEC-171 | BR-062 | Controlled factual corrections by a different administrator with independent evidence; replacement-parcel windows; late arrival under staff review. Store-funded return of surplus goods stays OPEN |
| Access and recovery limits | DEC-172 | BR-063 | Numeric proof, session, invitation, recovery-code and throttling limits; password reset ends sessions; out-of-application last-administrator recovery |
| Notification routing and retention | DEC-173 | BR-064 | Fixed order recipient; no account-email change in the first release; message catalog; retention periods |
| Demonstration content and policy | DEC-174 | BR-065 | One stable scenario pack, four products per category; activity definition; 24-hour purge |
| Stock and staff exceptions | DEC-175 | BR-066 | Operations or an administrator decides post-packing cancellation and may cancel an unfulfillable paid purchase; discrepancy, suspension and approver-revocation boundaries |
| Release slicing and coding gate | DEC-176 | none | DEC-150 unchanged; milestones M0 to M9 are the build order |

## Return and delivery evidence

Decision: DEC-171. Rule: BR-062. Sources: OPEN-006, OPEN-007, GAP-EXP-003; [return evidence](return-evidence-and-eligibility-policy.md), [shipping](../03-domains/shipping-and-fulfillment.md), BW-009 through BW-011, BR-030 through BR-042 and BR-056/057/060/061. Affects SCR-014, SCR-016 and SCR-022 through SCR-024.

Existing constraints stay unchanged: no file uploads; no discretionary deadline or condition exceptions; separate fault review; non-saleable hold without disposal or repair; exact missing-unit replacement or eligible ordinary refund; distinct-administrator refund approval.

Confirmed policy:

- Staff record structured findings: affected units, condition and accessory findings where relevant, evidence references, the finding and its reason. Unknown or disputed facts remain pending.
- **Controlled factual correction.** A material correction to a delivery, handover, quantity or inspection fact must be authorized by an administrator other than the person who requested it, supported by evidence independent of the customer's own claim. Preserve the original fact, the evidence, the actor, the reason and the correction history. Preserve the original submission time and evaluate eligibility against the evidenced corrected milestone.
- A correction is not a discretionary exception. It never extends a deadline, waives a condition, fabricates a timely request or silently erases a previously timely report. This is the one stated exception to the no-factual-edit rule in BR-057: it applies only under this procedure.
- A missed authorized-return handover deadline blocks that authorization's progression. It creates no refund, extension or permission to rewrite the handover date.
- A replacement parcel's reporting windows are applied to its own recorded milestones. Its remedy links to the original unresolved entitlement. It does not create a new paid order or a second full original-order refund. Use only unresolved original entitlement and eligible paid components, and preserve prior refunds, extra payments and delivery components separately.
- Late arrival of an original parcel after a remedy started goes to staff review before further action, with no automatic charge. Do not represent a handed-off remedy as cancelled without evidence. Goods do not become returned or saleable until the existing receipt and resale gates are met.

Still OPEN: a store-funded return of surplus goods after late arrival (OPEN-006, OPEN-007). Repeat-exchange and mixed-payment refund valuation were decided later under DEC-177.

Not selected: leaving corrections, replacement-parcel and late-arrival resolution OPEN; the original proposal to offer a store-funded return of surplus goods.

## Access and recovery limits

Decision: DEC-172. Rule: BR-063. Sources: OPEN-011, OPEN-012, GAP-EXP-002/005; [access and identity](../03-domains/access-and-identity.md), [trust boundaries](../06-architecture/security-and-trust-boundaries.md), BW-002/003, BR-005 through BR-008. Affects SCR-001 through SCR-004, SCR-010, SCR-012 and SCR-018 through SCR-020.

Existing constraints stay unchanged: email and password customer sign-in; purpose-specific emailed codes; mandatory normal-staff authenticator; one-use recovery codes; different-administrator factor recovery; no public owner-recovery bypass. Demonstration expiry stays at two hours idle and one day absolute. The limits below apply to normal sign-in only. DEC-224 later added external sign-in; the session, invitation and failed sign-in limits still apply to it.

| Normal-access parameter | Confirmed value |
| --- | --- |
| Email proof | Six digits, single use, ten-minute expiry, bound to its purpose and to the intended account or order |
| Wrong proof attempts | Five attempts invalidate that code. The account is not locked because a code was guessed |
| Resend | At least sixty seconds between issues; at most five issues per recipient and purpose per hour. A replacement code invalidates the older code |
| Customer session | Thirty-minute idle limit; twenty-four-hour absolute limit |
| Staff session | Fifteen-minute idle limit; eight-hour absolute limit |
| Staff invitation | Twenty-four-hour expiry. Reissue invalidates the previous unaccepted invitation |
| Staff recovery codes | Ten single-use codes at enrollment. A replacement set invalidates the previous set |
| Failed sign-in | After five failed sign-ins within fifteen minutes, further attempts for that identity are delayed progressively up to fifteen minutes. There is no indefinite account lockout. Source-based controls are engineering detail |
| Password reset | A successful reset ends all of that account's sessions |

**Last-administrator recovery.** When no other administrator can authorize factor recovery, recovery is an owner procedure outside the application. It uses separately held offline recovery material, records its reason and evidence, ends affected staff sessions and factor grants, and requires fresh enrollment. If proof is unavailable, access stays blocked. It grants no refund, stock or customer-data override and adds no application role, endpoint or dashboard control. Where another administrator is available, the existing different-administrator procedure still applies.

Still OPEN: changed-email and already-linked-order guest cases (OPEN-011). The numbers are product choices, not security or compliance claims.

Not selected: leaving all limits and owner recovery OPEN.

## Notification routing, templates and retention

Decision: DEC-173. Rule: BR-064. Sources: OPEN-015, GAP-EXP-009; [notifications](../03-domains/customer-notifications.md), BW-013, BR-043/058/059, SCR-017, SCR-033.

Existing constraints stay unchanged: account-wide customer and per-order verified-guest commerce preferences; pre-send check; no muted backlog or catch-up summary; no recall after handoff; verification and recovery messages remain separate.

Confirmed policy:

- Each accepted order's notification recipient stays fixed. There is no account-email change in the first release, so no profile edit can reroute an order's messages. Customers keep authorized in-app progress.
- Write a message catalog for the six existing milestone groups. Each entry names its actor, recipient authority, recorded trigger, required business facts, safe link and the status it may not claim. Packing and refund-approval emails are not new milestones.
- Keep message content for thirty days, redacted delivery metadata for ninety days and diagnostic logs for seven days. These are demonstration-product choices, not legal retention guidance.
- Remove an expired or consumed proof secret from active use immediately. Retain only the redacted evidence the access and audit policy requires.
- A demonstration inbox ends with its visit. Purge its synthetic content within twenty-four hours after retirement, subject to the minimal recovery records in the demonstration policy below.
- Notification retention must not delete financial, approval, ownership, idempotency or unresolved reconciliation records. Their lifecycle stays OPEN for the privacy and data specification.
- Uncertain delivery stays distinct from delivery and reading. Retention never authorizes a resend or a commerce action.

Not selected: a verified recipient-change workflow.

## Demonstration content and policy

Decision: DEC-174. Rule: BR-065. Sources: OPEN-002, OPEN-003, GAP-EXP-007; [access](../03-domains/access-and-identity.md), [catalog and inventory](../03-domains/catalog-and-inventory.md), BW-001/004, BR-003/009/010/011, SCR-001, SCR-032 through SCR-034.

Existing constraints stay unchanged: twenty-four fictional products in six categories; two customer personas, one operations persona and two administrators per visit; isolated guest shopping; labeled sample orders and cases; optional guide; two-hour idle and one-day absolute expiry; own-visit reset.

Confirmed policy:

- One stable scenario pack for every visit: four fictional products in each of the six categories, with repeatable variants, prices and stock, and named sample cases. Anchor case dates relative to visit creation.
- The pack includes available and unavailable variants, a limited promotion, a fulfillment case, a delivery investigation, a return, an exchange, a refund awaiting a different administrator, and ownership-denial examples that never disclose another customer's record. All prepared records are labeled as samples.
- Use fictional assets with documented reuse rights. Do not import another project's data, credentials or policies.
- Intentional authorized navigation, search, basket or case actions and deliberate persona switching count as activity. Background polling, health checks and automatic retries do not extend idle access.
- Reset or retirement revokes old interactive access immediately. A new visit cannot revive old authority. Restricted reconciliation of already recorded operations may continue and places no new purchases.
- Purge retired synthetic content within twenty-four hours where safe. Preserve minimal redacted operation and financial evidence until recorded external outcomes are reconciled. The exact retention of those recovery records stays OPEN.
- Normal account and staff proof journeys stay separate from synthetic personas. The scenario pack does not waive normal-staff authenticator protection.

Still OPEN: exact product names, attributes, assets, quantities and guide steps (OPEN-003, GAP-EXP-007).

Not selected: varying catalogs, stock and cases per visit with a recorded seed.

## Remaining stock and staff exceptions

Decision: DEC-175. Rule: BR-066. Sources: OPEN-001, OPEN-005; [administration policies](administration-and-stock-policies.md), [cancellation and refunds](../03-domains/cancellation-and-refunds.md), [permissions](../09-security/role-permission-matrix.md), BW-003/007/008/012, PERM-015, PERM-024, SCR-013.

Existing constraints stay unchanged: self-service cancellation ends at packing; no cancellation after handover; administrator-only ordinary stock corrections; no self staff-role or suspension change and no removal of the last active administrator; distinct-administrator ordinary refund approval.

Confirmed policy:

- Operations staff or an administrator may authorize an eligible cancellation after packing starts and before handover. The decision rechecks the authoritative packing and handover state and is serialized with fulfillment. A stale screen cannot cancel a dispatched parcel. Record the selected units, reason, actor and outcome. This grants no financial approval.
- Operations staff or an administrator may also initiate cancellation of the affected units of a paid purchase that cannot be fulfilled, followed by an ordinary refund under the existing approval rule. No automatic technical-compensation reason is added.
- A physical stock discrepancy that conflicts with reserved or committed stock is recorded and pauses unsafe affected admission or fulfillment. It never silently overwrites commitments, creates stock, substitutes variants or introduces backorders. An administrator resolves it under the existing ordinary-stock rule.
- Staff suspension or loss of role denies new staff actions and ends that person's staff sessions. Prior facts and audit history are preserved.
- A refund proposal not yet handed off needs current, eligible authorization bound to its unchanged proposal. If its approver loses authority, it waits for a fresh approval by a different eligible administrator. Financial work already handed off is reconciled against the existing operation and is never repeated or silently reversed.
- System recovery keeps narrowly scoped authority for recorded work. It borrows no suspended person's session and gains no general staff override.

Not selected: administrator-only authorization of post-packing cancellation.

## Release slicing and the coding gate

Decision: DEC-176. Sources: OPEN-010, DEC-150, DEC-132; [delivery plan](../13-delivery/documentation-and-github-plan.md#milestones-and-initial-backlog), [readiness dashboard](../13-delivery/readiness-dashboard.md), [capability map](business-capability-map.md).

Confirmed policy:

- DEC-150 is unchanged: complete and review the required specifications before application coding.
- The build order is the delivery plan's milestones M0 through M9, refined as follows. M0 is the reviewed business and specification baseline. M1 is the free deployment proof, before any application work. M2 is the executable foundation, including demonstration entry and isolation (BW-001) and staff sign-in and access administration (BW-003). M3 adds catalog, basket and staff catalog and stock tools (BW-004 keyword search, BW-005, BW-003). M4 is reliable checkout with proof and linking and administrator promotions (BW-006, BW-002, BW-003). M5 is messaging and recovery, where customer notifications (BW-013) begin and then grow as each source milestone exists. M6 is shipping and fulfillment (BW-007). M7 is cancellations, returns, exchanges, delivery remedies and refunds (BW-008 through BW-012). M8 is evaluated semantic search. M9 is the complete recruiter release.
- Thin slices are internal increments with accurate scope labels. The recruiter-ready release M9 retains the full accepted scope. Ten service responsibilities and independent deployability are unchanged.
- The deployment proof stays Deferred under DEC-132 until it is planned for M1. No hosting, capacity or public-release claim follows from this order.

Not selected: replacing DEC-150 with a per-slice coding gate; the original seven-step order with the hosting proof last.

## Remaining dependencies

- Data dictionaries, service contracts, quality targets, privacy and security detail, per-screen specifications, message and fixture catalogs and traceability still need substantive writing and review.
- Affected workflows, permissions, screens and Planned scenarios are aligned in the documents listed in the [documentation changelog](../01-project/documentation-changelog.md); screen-level detail remains GAP-EXP-006.
- Store-funded return of surplus goods and exact retention of minimal recovery records remain OPEN. Repeat-exchange and mixed-payment valuation are decided under DEC-177, and the search defaults under DEC-178.
- Group acceptance is not evidence of correct implementation, reviewed architecture, executed scenarios, UBL conformance, measured performance or deployment.
