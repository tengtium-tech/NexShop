# Business rules catalog

Version 0.1 | October 2026 | Status: shared business baseline draft for review; not implementation evidence.

## Purpose and use

This catalog consolidates confirmed policies from the domain specifications. It applies to every implementation branch. BR identifiers are stable summary references; existing FR, WF, TV and DEC identifiers retain their meaning. These summaries do not add permissions, change policies or silently choose unresolved rounding, evidence or exception rules.

Read with the [workflow catalog](../workflows/workflow-catalog.md), [acceptance scenarios](../testing/acceptance-scenarios.md) and [product overview](product-specification.md). If records disagree, check the confirmed decision and correct all affected summaries rather than introducing a new default.

## Store and shared scope

| Rule | Confirmed policy | Detailed source |
| --- | --- | --- |
| BR-001 | Keep the operating budget at $0, with no payment card for hosting or automatic billable overages. Accept free-limit suspension; a proposal is not deployment evidence. | [DEC-001, DEC-119](../project/decisions-and-open-questions.md) |
| BR-002 | Represent one US tech-accessories retailer in USD using fictional sample products, synthetic data, test payments and test/simulated shipping; no real deliveries or live label purchases. | [Confirmed scope and constraints](product-specification.md) |
| BR-003 | Prepare 24 products across the six confirmed categories. Each sellable variant retains its own identifier, price and stock; one stock location and no backorders apply. | [FR-CAT-001, FR-CAT-002, FR-CAT-005, FR-INV-001, FR-INV-004](../domains/catalog-and-inventory.md) |
| BR-004 | Share business rules and expected outcomes across implementation branches. The complete recruiter release includes staff work, search and all confirmed post-purchase journeys; smaller milestones must state their actual scope. | [Purpose and authority; confirmed scope](product-specification.md) |

## Identity and demonstration access

| Rule | Confirmed policy | Detailed source |
| --- | --- | --- |
| BR-005 | Allow public browsing/search/basket and both guest and account checkout. Normal customers use email/password; require verified email before account checkout or guest-order linking. | [FR-ACC-001, FR-ACC-002, FR-ACC-011, FR-ACC-014](../domains/access-and-identity.md) |
| BR-006 | Guest access requires a short-lived code sent to the order's stored email. Offer eligible guest-order linking only after account-email verification and explicit customer selection; linked orders become account-only. | [FR-ACC-008, FR-ACC-009, FR-ACC-021](../domains/access-and-identity.md) |
| BR-007 | Keep normal account registration, email-code verification and password recovery. Normal staff are invited by an administrator and require password plus authenticator enrollment/sign-in; recovery codes and controlled different-administrator recovery preserve staff protection. | [FR-ACC-003, FR-ACC-017, FR-ACC-018, FR-ACC-020, FR-ACC-022, FR-ACC-024](../domains/access-and-identity.md) |
| BR-008 | Operations perform permitted fulfillment/post-purchase work. Administrators additionally manage catalog, prices, stock, promotions and staff access. Role names do not grant unrestricted overrides; ordinary refund approval requires a different administrator from the preparer. | [Actors and responsibilities; FR-ACC-012](../domains/access-and-identity.md) |
| BR-009 | Open the demo on a login screen with visible sample credentials and guest/guide/project links. Each visit provides two customer personas, one operations persona and two administrators, plus labeled sample orders/cases and free exploration. | [FR-ACC-047; optional demonstration-role boundary](../domains/access-and-identity.md) |
| BR-010 | Enforce customer ownership within each visit and isolation between visitors for every role. Demo roles cannot send real invitations, change global settings or enter another visit; role switching does not permit refund self-approval. | [FR-ACC-006, FR-ACC-007, FR-ACC-013](../domains/access-and-identity.md) |
| BR-011 | Expire demo access at the earlier of two hours idle and one day from creation. A confirmed Start fresh affects only that visitor's visit; safe retirement is distinct from immediate deletion. | [FR-ACC-015; Start fresh](../domains/access-and-identity.md) |

## Discovery, basket and purchase

| Rule | Confirmed policy | Detailed source |
| --- | --- | --- |
| BR-012 | Show interpreted category/price/attribute filters, enforce confirmed constraints in every search mode, retain explicit selections over conflicting inferred values, and clarify unresolved ambiguity. Never silently relax constraints for matches. | [FR-SRC-002, FR-SRC-003, FR-SRC-005, FR-SRC-006, FR-SRC-011, FR-SRC-012](../domains/search-and-discovery.md) |
| BR-013 | Label keyword fallback, explain matches using catalog facts, show one qualifying variant per product card, and open that variant. Search budgets and price sorting use its current unit price before tax, delivery or codes; offer relevance and both price directions. | [FR-SRC-004, FR-SRC-009, FR-SRC-010, FR-SRC-013, FR-SRC-014, FR-SRC-015](../domains/search-and-discovery.md) |
| BR-014 | Basket items reserve no stock. At sign-in add guest/account quantities for the same variant once, save the combined result before retiring the guest source, and show it for review. Preserve newer edits and reconcile uncertain saves before retrying. | [Basket continuity at sign-in; FR-ACC-016, FR-ACC-044, FR-ACC-045](../domains/access-and-identity.md) |
| BR-015 | Retain and explain shortages or discontinued variants without silently capping, removing or substituting them. Require correction before checkout. If merging cannot finish, retain signed-in browsing/retry but block checkout until resolved. | [FR-ACC-046; basket continuity at sign-in](../domains/access-and-identity.md) |
| BR-016 | Review authoritative variants, quantities, prices, delivery, discounts and totals before Place order. Changed terms require review; preserve the accepted commercial snapshot for later adjustments. | [FR-CHK-002, FR-CHK-003, FR-CHK-008, FR-CHK-018](../domains/checkout-and-payments.md) |
| BR-017 | At final confirmation, admit all exact stock and any limited promotion capacity before payment. A definitive shortage rejects the whole attempt without charge or retained partial holds; preserve the basket for revision. | [FR-CHK-004, FR-CHK-005, FR-CHK-006, FR-CHK-023](../domains/checkout-and-payments.md) |
| BR-018 | Pending-payment stock and promotion holds share a fixed 15-minute checkout deadline. Refresh cannot extend it; release failed/expired unpaid holds without releasing valid committed stock. | [FR-CHK-009, FR-CHK-024, FR-CHK-027](../domains/checkout-and-payments.md) |
| BR-019 | Verify payment outcomes. A timeout is uncertain, not a decline or success; reconcile before another payment. Definitive decline releases holds and requires fresh review/admission for a new order rather than reopening the declined order. | [FR-CHK-007, FR-CHK-013, FR-CHK-014](../domains/checkout-and-payments.md) |
| BR-020 | After verified late payment, recover the exact original stock and required promotion capacity at accepted prices. If recovery fails, cancel fulfillment and apply only qualifying audited, duplicate-protected compensation; ambiguous outcomes need review. | [FR-CHK-010, FR-CHK-011, FR-CHK-012, FR-CHK-028](../domains/checkout-and-payments.md) |
| BR-021 | Accept an authoritatively zero-total order after normal admission, commit its stock and consume applicable promotion use once, without a provider charge or invented transaction. | [FR-CHK-029](../domains/checkout-and-payments.md) |
| BR-022 | Apply clearly labeled illustrative 8% tax to net items and customer-paid outbound delivery. Preserve accepted components for adjustments; this is not a real US tax calculation. | [FR-CHK-016, FR-CHK-018](../domains/checkout-and-payments.md) |
| BR-023 | Allow one percentage or fixed-amount item code, no stacking or delivery discount. Cap a fixed discount at eligible subtotal. Support configured dates, eligible products, global use limit and minimum eligible spend before the code discount, excluding tax/delivery. | [FR-CHK-017, FR-CHK-020, FR-CHK-021, FR-CHK-026](../domains/checkout-and-payments.md) |
| BR-024 | Only administrators manage promotions, with audit history. Successful payment consumes the reserved use once; later cancellation/refund does not restore it. Failed unpaid holds release safely; uncertain outcomes require reconciliation. | [FR-CHK-022, FR-CHK-024, FR-CHK-025](../domains/checkout-and-payments.md) |

## Fulfillment and cancellation

| Rule | Confirmed policy | Detailed source |
| --- | --- | --- |
| BR-025 | Accept synthetic destinations only in the contiguous US and Washington, DC. Show test delivery quotes or labeled simulator fallback. Preserve the accepted original address; changes require eligible cancellation and a separately reviewed new order. | [FR-SHP-001, FR-SHP-002, FR-SHP-008, FR-SHP-018](../domains/shipping-and-fulfillment.md) |
| BR-026 | Ship all remaining original-order items together in one parcel. Dispatch requires recorded test/simulated carrier handover; label creation alone is not dispatch. Replacement/return shipments are separate journeys. | [FR-SHP-009, FR-SHP-010](../domains/shipping-and-fulfillment.md) |
| BR-027 | Allow customer self-service cancellation before packing starts; after packing and before dispatch require staff review. After dispatch use the return or delivery-problem route. Recheck the actual milestone at commitment. | [FR-CAN-001, FR-CAN-002, FR-CAN-003, FR-CAN-004](../domains/cancellation-and-refunds.md) |
| BR-028 | Cancellation supports whole orders, selected items and partial quantities. Preserve remaining purchases and original prices; repeated/competing adjustments cannot cancel units, release stock or refund the same value twice. | [FR-CAN-006, FR-CAN-007](../domains/cancellation-and-refunds.md) |
| BR-029 | Whole-order pre-dispatch cancellation refunds the full amount paid including original delivery and associated illustrative tax, with no fee. Partial cancellation refunds eligible original net item value and tax, retaining delivery while items remain. Reconcile previous/pending refunds. | [FR-RFD-005, FR-RFD-006](../domains/cancellation-and-refunds.md) |

## Returns, exchanges and refunds

| Rule | Confirmed policy | Detailed source |
| --- | --- | --- |
| BR-030 | Accept standard return requests and delivered-item fault reports at or before recorded delivery plus 30 elapsed days. Staff processing later does not make timely submission late; missing parcels use the delivery-problem policy. | [FR-RET-001, FR-RET-002, FR-RET-013](../domains/returns-and-exchanges.md) |
| BR-031 | Allow reasonable tryout for a standard return if inspection finds the item undamaged with required accessories. Review defects, arrival damage and incorrect items under their separate evidence rules. | [FR-RET-003, FR-RET-013](../domains/returns-and-exchanges.md) |
| BR-032 | Support whole eligible purchases, selected lines and partial quantities for returns/exchanges; prevent overlapping active/resolved claims on the same units. Enforce owning-account or unlinked-guest proof. | [FR-RET-005, FR-RET-012](../domains/returns-and-exchanges.md) |
| BR-033 | Operations/admin may authorize requests and record inspection with audit history. Require recorded return-carrier handover within 14 days of authorization; timely handover remains valid through later transit/receipt. Inspection acceptance and resale eligibility are separate findings. | [FR-RET-006, FR-RET-010, FR-RET-011, FR-RET-014](../domains/returns-and-exchanges.md) |
| BR-034 | For change of mind, customer pays return postage and original outbound delivery is retained; accepted items refund original net paid value plus tax. For confirmed faults the store pays return postage; refund original delivery only if all purchased items qualify for the fault refund. | [FR-RET-007, FR-RET-009, FR-RET-015](../domains/returns-and-exchanges.md) |
| BR-035 | Restock only eligible received goods after a separate resale check; operations/admin record condition, saleability, quantity and identity. Receipt or refund approval does not automatically restore saleable stock. | [FR-INV-012](../domains/catalog-and-inventory.md) |
| BR-036 | Exchange only for the same product's variants. An identical variant has no item-price difference; another variant uses original net paid credit against accepted current replacement price. Customer pays change-of-mind replacement delivery; store pays it for confirmed faults. | [FR-EXC-001, FR-EXC-004, FR-EXC-011](../domains/returns-and-exchanges.md) |
| BR-037 | Reserve replacement stock only after passed inspection and customer quote acceptance, before extra payment. Extra-payment holds last 15 fixed minutes; with no extra payment but required refund approval, the hold lasts 24 fixed hours. Expiry releases uncommitted stock and preserves the case. | [FR-EXC-003, FR-EXC-007, FR-EXC-010](../domains/returns-and-exchanges.md) |
| BR-038 | Dispatch replacements only with passed inspection, committed stock, verified extra payment when due and required difference-refund approval. Approved refunds may complete separately; unavailable replacements offer another same-product variant or an eligible refund. | [FR-EXC-005, FR-EXC-006, FR-EXC-008](../domains/returns-and-exchanges.md) |
| BR-039 | For verified late exchange extra payment, recover the exact accepted replacement only while the case remains eligible. Otherwise compensate only the qualifying extra payment, preserving the case and original-item value separately. | [FR-EXC-009](../domains/returns-and-exchanges.md) |
| BR-040 | Ordinary refunds may be prepared by operations or an administrator and require a different administrator's approval. Refund only eligible unrefunded value through the original test method; no store credit. Approval, cancellation and provider completion remain distinct; technical compensation applies only to accepted qualifying failures. | [Refund authority boundary; FR-ACC-010, FR-ACC-012](../domains/access-and-identity.md) |

## Delivery problems, communication and release

| Rule | Confirmed policy | Detailed source |
| --- | --- | --- |
| BR-041 | Accept non-receipt reports through delivery plus 30 elapsed days, or handover plus 60 elapsed days if no delivery is recorded. Operations/admin investigate and audit confirmed findings; reporting alone confirms neither loss nor refund authority. | [FR-SHP-014, FR-SHP-015, FR-SHP-016](../domains/shipping-and-fulfillment.md) |
| BR-042 | After confirmed loss/non-receipt offer store-funded same-item replacement when stock permits or an eligible refund. A whole-original-parcel refund includes remaining paid affected items, delivery and tax, with ordinary approval. Late arrival after remedy starts requires staff review and no automatic charge. | [FR-SHP-011, FR-SHP-012, FR-SHP-013, FR-SHP-017](../domains/shipping-and-fulfillment.md) |
| BR-043 | Keep authoritative progress on authorized order/case pages. Notify recorded key milestones in-app and via permitted email; failed/uncertain sending cannot replay commerce. Demo messages stay in the visit's private inbox. Commerce email starts enabled and can be muted; requested verification/recovery remains separate. | [FR-NTF-001, FR-NTF-002, FR-NTF-003, FR-NTF-005, FR-NTF-007, FR-NTF-008](../domains/customer-notifications.md) |
| BR-044 | Verify demo usability within 60 seconds and three simultaneous isolated visitors as deployment targets, not proven capacity or a three-visitor cap. During detected overload offer busy/retry without a queue; reachable frontend retains project/status links when backend is unavailable. | [Startup acceptance target; backend-unavailable entry point](../delivery/documentation-and-github-plan.md) |
| BR-045 | Complete shared business rules, workflows and acceptance outcomes before detailed architecture and data contracts. Implementation variants preserve the same business meanings, ownership, quantities, money and milestone distinctions. | [DEC-142](../project/decisions-and-open-questions.md) |
| BR-046 | Use UBL 2.4 as the semantic reference for applicable shared commerce fields and meanings; keep that separate from JSON service exchange. Exact mappings/constraints and evidence follow the shared business review. Familiar column names or JSON payloads alone do not establish UBL-document conformance or require an external partner integration. | [DEC-143, DEC-144](../project/decisions-and-open-questions.md) |

## Administration and calculation completion

| Rule | Confirmed policy | Detailed source |
| --- | --- | --- |
| BR-047 | Products/variants use draft, active and archived states. Archive/restore is reversible; new admission requires the appropriate active catalog context. Preserve historical references and provide no permanent deletion in the first release. | [Administration policies](administration-and-stock-policies.md), DEC-156 |
| BR-048 | Ordinary stock receipts/corrections are administrator-only with reason/audit; operations retains the narrow inspected-return resale/restocking journey. Protect reservations/commitments and prevent duplicate stock credits. | [Stock authority](administration-and-stock-policies.md#ordinary-stock-receipts-and-corrections), DEC-157 |
| BR-049 | Administrators manage other staff invitations, roles and suspension/restoration with audit; no self role/suspension changes or removal of the last active administrator. Required factors and demo restrictions remain. | [Staff management](administration-and-stock-policies.md#staff-invitation-role-change-and-suspension), DEC-158 |
| BR-050 | Distribute accepted item discount proportionally to eligible pre-discount values, allocate leftover cents by largest fractional remainder/deterministic order and preserve accepted per-unit shares. | [Discount allocation](money-allocation-and-cancellation-policies.md#promotion-discount-distribution), DEC-159 |
| BR-051 | Round illustrative tax separately for each net item line and customer-paid delivery, nearest cent/half-up; preserve accepted component totals and unit allocations for later adjustments. | [Tax allocation](money-allocation-and-cancellation-policies.md#illustrative-tax-rounding-and-unit-allocation), DEC-160 |
| BR-052 | Protect an eligible cancellation request and pause conflicting fulfillment while payment is reconciled. No new charge; verified paid ordinary cancellation uses distinct-administrator refund approval, without late-recovery fulfillment or technical-compensation bypass. | [Unresolved-payment cancellation](money-allocation-and-cancellation-policies.md#eligible-cancellation-while-payment-is-unresolved), DEC-161 |


## Boundaries for the next design pass

Accepted discount/unit allocation, line/delivery tax rounding, catalog lifecycle and controlled stock/staff authority are now recorded above. Percentage-discount target rounding, exchange valuation, remaining action/evidence/recovery rules and identity-proof policy remain explicit work in the [decision register](../project/decisions-and-open-questions.md). Do not infer policy overrides from an omitted diagram branch. Group material choices for review when needed; routine implementation mechanisms do not require a new discovery question.

This catalog records the agreed demonstration-store policies. It does not claim production deployment, executed tests, measured capacity or real payment/shipping activity. Data-format and contract design follows the shared business phase; it must preserve these rules.
