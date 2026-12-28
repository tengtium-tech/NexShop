# Domain model and consistency boundaries

Version 0.1 | October 2026 | Status: shared conceptual model and invariant design draft; concrete dictionary/UBL mappings, schemas and implementation tests remain pending.

## Modeling scope

This document refines the owners adopted under DEC-155 into conceptual consistency boundaries. These are business record families and guards, not database tables, classes, mandatory rich aggregates or selected internal code layers. Each branch chooses suitable implementation patterns under DEC-152. Exact fields, identifiers, precision, rounding and validation rules belong to [data and contracts](../07-data-and-contracts/README.md); the selected UBL 2.4 reference guides applicable business meanings without making JSON a conformant UBL document.

## Proposed record families and local invariants

| Owner | Conceptual record / consistency boundary | Invariant enforced locally |
| --- | --- | --- |
| Access | Account/staff identity; purpose-bound proof/recovery grant. | Use proof for its intended recipient/purpose once under its validity rules; normal staff activation/sign-in needs the required factors. An email reset cannot silently remove staff verification. |
| Demonstration | Visit lifecycle and persona membership; owner-initialization progress. | One visitor cannot acquire another visit's data/personas; reset/expiry revokes old access and does not grant global administration. |
| Catalog | Product/variant identity and current commercial facts; catalog revision. | Variant identity remains distinct; permitted current edits cannot rewrite accepted purchase history. Draft/active/archive and reversible restoration follow DEC-156; permanent deletion is excluded. |
| Discovery | Query/confirmed constraints and derived matching view. | Confirmed hard filters cannot be relaxed silently; displayed variant must qualify, explicit filter wins, ambiguous constraints require clarification and fallback is labeled. |
| Inventory | Variant/location stock ledger and allocation operation. | Competing holds/commitments cannot exceed saleable availability; the same operation cannot credit/debit stock twice. Expiry affects only unused holds. |
| Basket | Basket revision and merge operation bound to its source. | Add same-variant quantities once against the latest account version; never discard a guest source before successful durable saving. |
| Ordering | Accepted purchase snapshot; purchase-unit claim/resolution history. | Accepted terms/address remain fixed; competing cancellation, return/exchange and delivery-remedy claims cannot consume the same eligible quantities or duplicate a resolved remedy. |
| Promotions | Code rules/revision, reserved capacity and consumed-use history. | Active reservations plus consumed uses cannot exceed the authorized limit; accepted consumed use is not restored by a later paid refund/cancellation. |
| Payments | Payment-bound financial operation, proposal/approval revision and refund-capacity claim. | Verified amount/currency/reference association; one financial effect per operation; prior and pending authorized refunds prevent overspending refundable capacity. Ordinary approver differs from preparer. |
| Fulfillment | Order fulfillment revision, change guard, parcel/evidence and investigation. | Packing and cancellation cannot both proceed from incompatible remaining quantities; recorded handover defines dispatch; only actual authorized evidence establishes delivery/finding. |
| After-sales | Case/request revision, inspection, exchange quote and remedy progress. | Approved units/quote/inspection stay bound to their purchase claim; receipt, saleability, stock adjustment, payment and refund approval remain separate facts. |
| Notifications | Recipient-scoped notification intent, commerce preference and channel result. | Only authorized recipients receive the recorded fact; duplicate delivery work cannot create new commerce state or expose normal proof codes in a demo inbox. |

Money/currency, quantity/unit, party/address, item/variant, order-line and shipment references retain shared meanings at boundaries. A service can represent them internally differently, but it cannot reinterpret an accepted amount or unit to bypass an invariant. Persist references and accepted snapshots rather than shared mutable entity objects.

## Purchase-unit and remedy claims

Ordering is the common admission authority for claims on purchased quantities. A claim is scoped to the purchase/line lineage, case or cancellation operation, requested quantities, purpose and current revision. Those are conceptual requirements, not a chosen payload schema.

1. The initiating owner obtains current purchase eligibility and requests a conditional claim for the intended action.
2. Ordering serializes competing claims for that purchase lineage. Already applied operations return the previous outcome; an incompatible active/resolved claim denies overlap instead of double-allocating units.
3. The case owner records its own decision and supplies evidence to finalize or release the claim. An acknowledgement loss resumes the same claim; it does not create a second request.
4. Failed or abandoned requests are released only from a recorded terminal decision and reconciliation. A timeout alone cannot prove a competing remedy never occurred.
5. Replacement and returned-unit lineage is retained so a later eligible journey uses the correct entitlement. This is not a rule that units are forever ineligible after any claim; exact policy for exceptional or replacement-parcel cases remains with the existing business gaps.

Ordering does not thereby own inspection, physical evidence or refund execution. Eligibility evidence from Fulfillment/After-sales and the financial guard in Payments remain required. See [post-purchase collaboration](returns-exchanges-and-delivery-collaboration.md).

## Conditional mutation and cross-owner consistency

Each authoritative change must bind the operation to the expected current record/version and permitted lifecycle transition. One local transaction records the owner's decision, relevant duplicate/claim state and required publication intent. A losing competing update reloads the actual outcome; it cannot keep acting on an old read. No global database transaction is assumed.

The coordinator records its next required action before sending it, associates responses with the same operation/generation and advances only from verified owner evidence. A stale response cannot overwrite a newer terminal resolution. Recovery reuses the recorded action identity and owner outcome. Concrete version/locking/fencing representation is branch-owned; the externally observable guards are shared.

| Cross-owner boundary | Required guard / authoritative handoff |
| --- | --- |
| Stock and promotion admission | Both must be admitted at the original shared deadline before payment; partial/unknown results remain recoverable and cannot silently become a purchase. |
| Payment and purchase readiness | Verified money is necessary for a positive total but not sufficient for fulfillment; stock and applicable promotion commitment must also be confirmed. |
| Cancellation and packing/handover | Fulfillment serializes a durable change guard against physical progress; Ordering finalizes the quantity decision before Fulfillment resumes incompatible work. See the cancellation protocol. |
| Return/exchange and stock | Inspection/saleability is case evidence; Inventory applies the separate eligible adjustment or exact replacement allocation once. |
| Eligibility and financial value | Ordering/After-sales establish eligible components; Payments separately reserves the remaining refundable value against prior and pending operations. Rounding/component allocation requires the shared dictionary, not an invented arithmetic default. |
| Business outcome and notification | Owner decision/publication intent is durable together; delayed or failed notification never reverses the business outcome. |

The [shared business money/cancellation policy](../02-business/money-allocation-and-cancellation-policies.md) now defines accepted discount/unit distribution, line/delivery tax rounding and protected unresolved-payment cancellation under DEC-159 through DEC-161. DEC-162/163 now select percentage-target rounding and first-exchange item/tax/no-new-code policy; DEC-164 preserves admitted promotion eligibility within capacity. Concrete schemas/contracts and repeat-adjustment lineage remain separate.

## Persistence and lifecycle distinctions

Accepted purchase/quote terms, proof outcomes, financial evidence, staff decisions, claim histories and active recovery records are authoritative. Search/read projections can be rebuilt from their owners. A basket cache loss is not permission to invent a saved merge outcome; the selected storage design must preserve promised continuity or expose an unresolved/recoverable failure.

Existing [LC-001 through LC-011](../04-workflows/business-lifecycles.md) retain business lifecycle meaning. Operational states such as awaiting acknowledgement, retry pending and reconciliation required describe processing progress rather than new business permissions. Detailed retention/deletion, code time limits, stock-consumption timing, partial-return valuation and exceptional remedy eligibility remain explicitly external inputs under OPEN-001 through OPEN-016 as applicable.

The [architecture review](architecture-review-and-completion.md) distinguishes drafted conceptual boundaries from accepted product policy, final schemas and executed invariant/concurrency tests.
