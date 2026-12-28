# Business workflow catalog

Version 0.1 | October 2026 | Status: shared workflow draft for review; no implemented behavior claimed.

## How to read this catalog

These workflows connect the confirmed [business rules](../02-business/business-rules.md) to observable [acceptance scenarios](../10-testing/acceptance-scenarios.md). BW identifiers describe complete business journeys; existing domain WF identifiers retain their detailed scope. The diagrams summarize written rules and do not define service boundaries, database tables, wire formats or new permissions.

Every journey requires authorized customer/staff access and the correct demonstration workspace where applicable. Recheck actual eligibility when committing an action. Preserve history and reconcile unknown outcomes rather than repeating money or stock effects. Audit privileged decisions and compensation without exposing secrets. Domain documents retain detailed FR/WF/TV references and known design gaps.

The [individual workflow package](journeys/README.md) supplies a consistent specification for every BW journey, with activity sources/rendered views, [business lifecycles](business-lifecycles.md) and a [workflow verification matrix](../12-traceability/workflow-verification-matrix.md). All 34 existing domain WF identifiers remain mapped to their original sources. This catalog is the overview, not a substitute for those detailed business pages.

## BW-001: enter and explore a demonstration

[Individual business specification](journeys/bw-001.md) · [Verification mapping](../12-traceability/workflow-verification-matrix.md) · Status: drafted for business review.

**Actors and trigger:** a recruiter opens the public entry. No registration is required for sample access or guest browsing.

1. Show the login screen, clearly labeled sample credentials, Browse as guest, Guided demo and About this project.
2. Start or resume a valid isolated visit and offer its two customer, one operations and two administrator personas.
3. Explore prepared, labeled orders/cases or create new purchases. Guide navigation and persona switching do not perform business actions by themselves.
4. Apply each customer's ownership and each staff persona's permissions within that visit.
5. On confirmed Start fresh, retire only that visitor's old workspace safely and open fresh sample data. Expired access uses a fresh workspace.

**Alternatives and outcomes:** access expires at two hours idle or one day absolute, whichever comes first. During detected overload, show busy/retry without a waiting queue. If the frontend is reachable but the backend is unavailable, show project/status links and retry. Startup within 60 seconds and three simultaneous visitors remain unverified deployment targets.

**Rules:** BR-009, BR-010, BR-011, BR-044. **Source:** [WF-ACC-006 and demo lifecycle](../03-domains/access-and-identity.md#optional-demonstration-role-boundary-wf-acc-006).

```mermaid
flowchart TD
    A["Open login and sample accounts"] --> B{"Choose access"}
    B -->|Sample account| C["Start or resume isolated visit"]
    B -->|Guest| D["Browse and prepare basket"]
    B -->|About project| E["View project and status"]
    C --> F["Explore permitted persona"]
    F --> G{"Reset or access expired?"}
    G -->|No| F
    G -->|Confirmed reset or expired| H["Retire own visit safely and start fresh"]
```

Normal account sign-in is covered separately below. Diagram wording does not select initialization, cleanup or staff-factor implementation.

## BW-002: register, recover access and prove order ownership

[Individual business specification](journeys/bw-002.md) · [Verification mapping](../12-traceability/workflow-verification-matrix.md) · Status: drafted for business review.

**Actors and preconditions:** guest or customer chooses a normal account or order-access journey. The requested identity/order must be within authorized scope.

1. Register or sign in with email/password. Allow signed-in browsing while email is unverified.
2. Verify email using its purpose-specific code before account checkout or offering matching guest orders for linking.
3. For an unlinked guest order, require order reference plus a code sent to the stored order email.
4. After verified account-email matching, offer eligible guest orders for explicit linking. Link only selected eligible orders and make those orders account-only.
5. For a forgotten password, verify the requested recovery code before setting a new password.

**Alternatives and outcomes:** invalid proof grants no access. Order reference alone is insufficient. Linked orders reject old and new guest-access routes. Demo-persona messages remain in the private sample inbox; normal customer email is a distinct capability.

**Rules:** BR-005, BR-006, BR-007, BR-010. **Source:** [WF-ACC-002 through WF-ACC-005](../03-domains/access-and-identity.md). Exact proof/session limits remain design work.

## BW-003: access staff work and administer the store

[Individual business specification](journeys/bw-003.md) · [Verification mapping](../12-traceability/workflow-verification-matrix.md) · Status: drafted for business review.

**Actors and preconditions:** an invited normal staff member, or an explicitly selected demo staff persona, acts within their permitted role.

1. A normal administrator invites staff with a role; the recipient sets a password and enrolls an authenticator before staff access.
2. Normal staff sign in with password plus authenticator. Use single-use recovery codes or controlled authorization by another administrator when needed.
3. Operations perform permitted fulfillment, return/exchange inspection, delivery investigation and refund-proposal work.
4. Administrators also manage catalog, prices, stock, promotions and staff access. Changes retain required audit/history and do not rewrite accepted purchases.
5. Route ordinary refund proposals to a different administrator under BW-012.

**Alternatives and outcomes:** demo roles cannot issue real invitations, alter global settings or access another visitor. Lost-factor owner recovery and exact action/override permissions remain explicit design gaps; do not infer an unrestricted override.

**Rules:** BR-007, BR-008, BR-010, BR-024, BR-040. **Sources:** [WF-ACC-007 through WF-ACC-009](../03-domains/access-and-identity.md), [catalog administration](../03-domains/catalog-and-inventory.md), [promotion authority](../03-domains/checkout-and-payments.md).

## BW-004: discover a product and choose a variant

[Individual business specification](journeys/bw-004.md) · [Verification mapping](../12-traceability/workflow-verification-matrix.md) · Status: drafted for business review.

**Actors and trigger:** a shopper browses or searches without needing an account.

1. Show sample catalog products and selectable variant facts.
2. Interpret supported query constraints as visible editable filters. Keep explicit selections when an inferred value conflicts.
3. Ask for clarification when a possible constraint remains ambiguous; preserve the query and confirmed filters.
4. Enforce confirmed filters and show a qualifying variant on each product card, with catalog-backed match details.
5. Offer relevance and both price sorts; open the matching variant when selected.

**Alternatives and outcomes:** semantic unavailability uses labeled keyword fallback with unchanged filters. No matches offer filter editing without silent relaxation. Unavailable stock remains visible but cannot be ordered; discovery reserves nothing.

**Rules:** BR-003, BR-012, BR-013, BR-014. **Sources:** [WF-CAT-001](../03-domains/catalog-and-inventory.md#product-selection-wf-cat-001), [WF-SRC-001 through WF-SRC-004](../03-domains/search-and-discovery.md).

## BW-005: prepare a basket and continue after sign-in

[Individual business specification](journeys/bw-005.md) · [Verification mapping](../12-traceability/workflow-verification-matrix.md) · Status: drafted for business review.

**Actors and preconditions:** guest or customer selects variants/quantities; a sign-in may bring a guest basket to an existing saved basket.

1. Preserve variant identities and requested quantities without reserving stock.
2. On sign-in, combine same-variant quantities by addition and keep distinct variants separate.
3. Use the latest account basket, save the combined result once, and retire the guest source only after saving succeeds.
4. Present the result for review of quantities, current prices and availability.
5. Keep explained shortage/discontinued lines until the customer corrects or removes them before checkout.

**Alternatives and outcomes:** a newer account edit requires recalculation. Failed or uncertain merge keeps sign-in and browsing available but blocks checkout until resolved. Preserve recoverable data and reconcile before retrying; never add the same contribution twice.

**Rules:** BR-014, BR-015, BR-016. **Source:** [WF-ACC-001](../03-domains/access-and-identity.md#basket-continuity-at-sign-in-wf-acc-001). Retry mechanics and storage choices belong to later design.

## BW-006: confirm a purchase and resolve payment

[Individual business specification](journeys/bw-006.md) · [Verification mapping](../12-traceability/workflow-verification-matrix.md) · Status: drafted for business review.

**Actors and preconditions:** guest or verified customer has a reviewed, eligible basket and synthetic destination. Basket-merge problems and unavailable lines are resolved.

1. Review authoritative item prices, quantities, delivery service/source, one eligible item code if used, illustrative tax and total.
2. At final Place order, admit all exact stock and any limited promotion capacity. Reject a definitive shortage without charge and release provisional partial holds.
3. Preserve accepted terms. A zero-total purchase commits stock and applicable promotion use without a provider transaction.
4. A positive-total purchase uses test payment within the shared fixed 15-minute hold window.
5. Verified success coordinated with valid admission commits the purchase resources. Definitive decline releases holds and requires a new checkout/order for retry.
6. Reconcile uncertain results before another payment. After verified late success and released holds, recover exact stock and promotion capacity at accepted prices or route qualifying compensation.

**Alternatives and outcomes:** changed terms require review rather than a silent higher charge. Expired holds do not establish payment failure; refresh does not extend them. A rejected attempt preserves the basket. Successful paid promotion use stays consumed after a later refund/cancellation.

**Rules:** BR-016 through BR-025. **Sources:** [WF-CHK-001 through WF-CHK-004](../03-domains/checkout-and-payments.md), [WF-INV-002](../03-domains/catalog-and-inventory.md#concurrent-stock-wf-inv-002).

```mermaid
flowchart TD
    A["Review purchase terms"] --> B["Final Place order"]
    B --> C{"All stock and promotion admission succeeds?"}
    C -->|No| D["Release provisional holds; preserve basket; no charge"]
    C -->|Yes| E{"Total is zero?"}
    E -->|Yes| F["Accept without charge; commit stock and promotion"]
    E -->|No| G["Test payment; fixed 15-minute holds"]
    G --> H{"Verified outcome"}
    H -->|Success| I["Commit valid admitted resources"]
    H -->|Definitive decline| J["Release holds; fresh checkout required"]
    H -->|Unknown| K["Reconcile before further payment"]
    H -->|Late success after release| L{"Recover exact stock and promotion?"}
    L -->|Yes| I
    L -->|No| M["Cancel fulfillment; qualifying compensation"]
```

The diagram describes outcomes, not a distributed transaction or final state enumeration.

## BW-007: fulfill and track an original order

[Individual business specification](journeys/bw-007.md) · [Verification mapping](../12-traceability/workflow-verification-matrix.md) · Status: drafted for business review.

**Actors and preconditions:** authorized operations/admin handles an order eligible for fulfillment under its recorded payment/stock outcome. Unresolved payment does not establish fulfillment eligibility.

1. Review remaining uncancelled items and accepted address/delivery terms.
2. Start packing under the authoritative cancellation boundary.
3. Prepare one parcel containing all remaining original-order items.
4. Create supported test/simulated shipping records; label creation alone leaves the order undispatched.
5. Record test/simulated carrier handover to mark dispatch, then record authorized tracking/delivery evidence.

**Alternatives and outcomes:** simulator mode is labeled. Requests arriving after packing go to staff review; after dispatch use the appropriate post-purchase route. Address changes require cancellation/new purchase. Delivery records do not automatically dismiss non-receipt reports.

**Rules:** BR-025, BR-026, BR-027, BR-041. **Source:** [WF-SHP-001 and WF-SHP-002](../03-domains/shipping-and-fulfillment.md). Exact origin, parcel constraints and tracking corrections remain design work.

## BW-008: cancel all or part of a purchase

[Individual business specification](journeys/bw-008.md) · [Verification mapping](../12-traceability/workflow-verification-matrix.md) · Status: drafted for business review.

**Actors and preconditions:** owning customer or verified guest requests eligible remaining quantities.

1. Check actual fulfillment progress and requested units.
2. Before packing, allow self-service cancellation; after packing but before handover, require staff review.
3. Commit approved cancellation once, preserving the remaining purchase and original accepted prices.
4. For paid value, calculate eligible refund components and route the ordinary proposal/approval/completion flow under BW-012.
5. Show cancellation and refund progress separately.

**Alternatives and outcomes:** after dispatch use return or delivery-problem workflows. A request is not a confirmed cancellation. Whole pre-dispatch cancellation includes original delivery/tax; partial cancellation retains delivery while items remain. Reconcile prior/pending adjustments and unknown financial outcomes before further effects.

**Rules:** BR-027, BR-028, BR-029, BR-040. **Source:** [WF-CAN-001 and WF-CAN-002](../03-domains/cancellation-and-refunds.md).

```mermaid
flowchart TD
    A["Request eligible quantities"] --> B{"Actual fulfillment milestone"}
    B -->|Before packing| C["Self-service cancellation"]
    B -->|Packing; not handed over| D["Staff review"]
    B -->|Handed over| E["Return or delivery-problem route"]
    D --> F{"Approved?"}
    F -->|Yes| C
    F -->|No| G["Record decision; purchase not cancelled by request"]
    C --> H["Preserve remaining purchase and adjustment history"]
    H --> I["Paid value follows separate refund workflow"]
```

## BW-009: return received items and inspect condition

[Individual business specification](journeys/bw-009.md) · [Verification mapping](../12-traceability/workflow-verification-matrix.md) · Status: drafted for business review.

**Actors and preconditions:** owning customer or verified guest submits eligible units; operations/admin reviews and inspects.

1. Submit the request at or before delivery plus 30 elapsed days, selecting change of mind or the relevant delivered-item fault reason.
2. Check ownership, quantities and overlapping claims. Operations/admin authorizes the request and records its decision.
3. Record return-carrier handover within 14 days of authorization, separately from warehouse receipt and inspection.
4. Receive and inspect returned units. Assess reasonable-tryout condition/accessories for standard returns, and fault evidence separately.
5. Route accepted refund work to BW-012 or an eligible exchange to BW-010.
6. Make a separate audited resale decision before any saleable-stock credit.

**Alternatives and outcomes:** staff delay or later transit does not make timely submission/handover late. A label alone does not prove handover. Mixed/failed inspection or evidence exceptions retain recorded findings for policy review; this draft grants no automatic deduction or override.

**Rules:** BR-030 through BR-035, BR-040. **Source:** [WF-RET-001 and inspection boundaries](../03-domains/returns-and-exchanges.md).

## BW-010: exchange inspected goods for a same-product variant

[Individual business specification](journeys/bw-010.md) · [Verification mapping](../12-traceability/workflow-verification-matrix.md) · Status: drafted for business review.

**Actors and preconditions:** customer accepts a replacement after authorized return and passed inspection; operations/admin coordinates the case.

1. Offer same-product variants. Present original net paid item and recorded tax credit, replacement item/tax and separate customer-paid delivery/tax for review under DEC-163; accept no new promotion.
2. Obtain customer quote acceptance, then reserve the exact replacement before collecting extra payment.
3. If extra payment is due, verify it within the fixed 15-minute hold. If no extra payment is due but difference-refund approval is required, use the fixed 24-hour hold.
4. Commit stock and verify any required extra payment; obtain different-administrator approval of any required difference refund.
5. Dispatch only when all applicable gates hold. Continue tracking an approved-but-incomplete refund separately.

**Alternatives and outcomes:** shortage offers another available same-product variant or eligible refund. Expiry releases uncommitted replacement stock while preserving the case. Late verified extra payment attempts exact recovery while eligible, otherwise compensates only that extra payment; original-item value remains separate. Exact allocation and retry details remain design work.

**Rules:** BR-032, BR-036 through BR-040. **Source:** [WF-EXC-001 through WF-EXC-003](../03-domains/returns-and-exchanges.md).

```mermaid
flowchart TD
    A["Passed inspection"] --> B["Customer accepts same-product replacement quote"]
    B --> C{"Exact replacement stock available?"}
    C -->|No| D["Choose another variant or eligible refund"]
    C -->|Yes| E["Reserve replacement"]
    E --> F{"Settlement required"}
    F -->|Extra payment| G["Verify payment; fixed 15-minute hold"]
    F -->|Difference-refund approval; no extra payment| H["Obtain distinct-admin approval; fixed 24-hour hold"]
    F -->|Neither| I["Commit valid stock"]
    G --> J{"Payment verified and hold valid?"}
    J -->|Yes| I
    J -->|No| K["Reconcile or release expired hold; preserve case"]
    H --> L{"Approval and stock commitment valid?"}
    L -->|Yes| I
    L -->|No| K
    I --> M["Dispatch when all inspection and settlement gates hold"]
    M --> N["Track approved difference refund to completion if outstanding"]
```

The diagram does not impose the 24-hour approval hold on every exchange or define a general packing deadline.

## BW-011: investigate non-delivery and resolve confirmed loss

[Individual business specification](journeys/bw-011.md) · [Verification mapping](../12-traceability/workflow-verification-matrix.md) · Status: drafted for business review.

**Actors and preconditions:** owning customer/verified guest reports a parcel problem; operations/admin investigates evidence.

1. Check report timing: recorded delivery plus 30 elapsed days, or handover plus 60 elapsed days when no delivery exists.
2. Record the report and evidence without treating timely reporting as proof of loss.
3. Operations/admin records an audited confirmed finding.
4. Offer store-funded same-purchased-item replacement when stock permits or an eligible refund under BW-012.
5. For a whole-original-parcel refund, include the remaining actual paid affected items, delivery and tax, reconciling earlier/pending remedies.

**Alternatives and outcomes:** no invented delivery timestamp; do not require a standard goods return for a parcel not received. If the original later arrives after a remedy starts, record it and route staff review before further action, without an automatic charge.

**Rules:** BR-041, BR-042, BR-040. **Source:** [WF-SHP-003 and WF-SHP-004](../03-domains/shipping-and-fulfillment.md).

## BW-012: prepare, approve and complete a refund

[Individual business specification](journeys/bw-012.md) · [Verification mapping](../12-traceability/workflow-verification-matrix.md) · Status: drafted for business review.

**Actors and preconditions:** an eligible cancellation, accepted return, exchange difference or confirmed delivery problem establishes a refund basis. Technical compensation uses only its explicitly qualifying policy.

1. Operations or an administrator prepares an ordinary refund proposal using eligible unrefunded value and the accepted purchase/adjustment history.
2. A different administrator reviews and authorizes that proposal. Changed material terms require approval of the current proposal.
3. Submit the approved amount through its original test payment method.
4. Record verified completion or failure; reconcile unknown outcomes before attempting further refunds.
5. Keep authoritative progress and the audit trail. Approval is not proof of returned money, and cancellation is not refund completion.

**Alternatives and outcomes:** deny self-approval, caller-selected destinations, store credit and excess/duplicate refunds. Qualified technical compensation remains audited and duplicate-protected; staff cannot bypass approval by labeling an ordinary refund as technical. Zero-value purchases do not invent captured funds.

**Rules:** BR-020, BR-021, BR-029, BR-034, BR-038, BR-039, BR-040, BR-042. **Sources:** [refund authority](../03-domains/access-and-identity.md#refund-authority-boundary), [refund amount rules](../03-domains/cancellation-and-refunds.md#refund-destination-and-amount-rules).

```mermaid
flowchart TD
    A["Eligible ordinary refund basis"] --> B["Operations or admin prepares proposal"]
    B --> C{"Different administrator approves current proposal?"}
    C -->|No| D["Remain pending or record review outcome; do not execute"]
    C -->|Yes| E["Submit to original test payment method"]
    E --> F{"Verified provider outcome"}
    F -->|Completed| G["Record refund completion"]
    F -->|Failed| H["Record failure and follow-up"]
    F -->|Unknown| I["Reconcile; avoid duplicate execution"]
```

This diagram covers ordinary refunds. Qualified system compensation is the separate accepted exception.

## BW-013: communicate actual business progress

[Individual business specification](journeys/bw-013.md) · [Verification mapping](../12-traceability/workflow-verification-matrix.md) · Status: drafted for business review.

**Actors and trigger:** a recorded business milestone requires an authorized customer update.

1. Keep actual progress on the authorized order/case page.
2. Prepare in-app and permitted email updates for acceptance, verified payment outcome, dispatch/delivery, confirmed cancellation, return/exchange decisions, and refund completion/failure.
3. Respect the effective commerce-email preference, initially enabled. Demo-persona email equivalents remain in the private sample inbox.
4. Track actual notification outcomes; follow links only after normal account/guest access checks.

**Alternatives and outcomes:** mute preserves pages/in-app progress and separately requested verification/recovery. Failed/uncertain sending cannot replay commerce or imply email delivery/read status. Delayed messages do not replace current business state.

**Rules:** BR-006, BR-010, BR-043. **Source:** [WF-NTF-001 and WF-NTF-002](../03-domains/customer-notifications.md).

## Shared business records and later design

Across these workflows, preserve the meanings of customer/party identity, product variant, order/line reference, requested and resolved quantities, unit, currency, accepted price/discount/tax/delivery, shipment reference and recorded milestone times. These are business concepts, not finalized column names.

DEC-143 separates service-data serialization from EDI-aligned business semantics. DEC-144 selects UBL 2.4 as the reference for applicable shared commerce definitions. Detailed field mappings and constraints remain later shared domain-model work; no external partner/file-transfer journey or UBL-document conformance is added by this choice. Architecture, schemas, endpoints, messages and persistence design follow the business review.

Use the [acceptance scenarios](../10-testing/acceptance-scenarios.md) to review outcomes now. The [completeness review](../13-delivery/specification-completeness-review.md) keeps remaining design work and deployment evidence distinct.

