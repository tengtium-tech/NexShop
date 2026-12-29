# Local UBL mapping review

Version 1.0 | December 2026 | Status: first version.

This is a review of the current local field annotations and dictionary against NexShop's own business meanings. It is not an independent validation against the full UBL specification, an adopted profile or evidence of conformance. DEC-144 selects the reference; OPEN-016 and DEC-186 keep the field-level mapping Proposed until this review is done.

## Sources and observed scope

The [data dictionary](data-dictionary.md) is derived from the ten OpenAPI component sets. [Common definitions](schemas/common.json) define shared exchange values. The [contract conventions](contract-conventions.md) state JSON format, whole cents, USD and whole units. [Product data scope](../02-business/01-product-specification.md#the-words-the-store-uses) does not require UBL document serialization or trading-partner messages.

A local inspection found sixty-one x-ubl annotations on top-level component/common-definition properties. That is an annotation inventory, not a count of correct mappings or an exhaustive nested-field coverage result. The machine-readable annotations remain authoritative for the current provisional notes; this document does not copy or edit them.

## Review questions by field meaning

| Existing field family / example | Local review finding | Owner review and evidence still needed |
| --- | --- | --- |
| Account customer identifier and email | Account fields reference party/contact concepts, while the order refers to its buyer. A normal identity record is not automatically a document accounting party. | Choose the applicable commerce-document context and distinguish application identity, buyer and contact. Retain confidentiality and ownership. |
| SKU, product and line references | Variant identifiers and ordered-line references are distinct in NexShop. Existing annotations must not imply that a product card is itself an ordered line. | Document each identifier's owner, external meaning and applicability; identify internal-only fields without forcing a commerce mapping. |
| Whole quantities | Basket requests, purchased units, stock adjustments and returned quantities have different contexts despite sharing a positive whole-unit representation. | Define unit meaning and any required unit code per context. Do not infer complete semantic alignment from the same field name or integer type. |
| Amounts in cents | Source values are whole cents, while a commerce amount reference also needs its currency and value scale. Discount, line, tax, paid and payable components differ. | Record explicit scale/currency transformation and reconcile accepted component totals. A copied integer is not automatically the intended reference amount. |
| ExchangeQuote.settlement_cents | The value is signed: extra payment, difference refund or neither. It currently has a payable-amount note. | Review whether one reference is appropriate for all signs/purposes or whether separate semantic notes are needed. Preserve DEC-177 funding and refund limits. |
| UTC instants and issue-date notes | A full recorded instant and a document issue date have different precision. Eligibility uses authoritative instants, not a visitor date. | State any date projection and preserve the original instant/time basis; do not alter elapsed-day deadlines. |
| Addresses | The common address records a synthetic supported destination, not proof of postal/carrier validity. Some fields carry provisional address-element notes. | Review optionality, country/region meaning and service-specific address context. Mapping cannot expand the existing destination boundary. |
| Tax and discount totals | Accepted per-unit allocations and delivery tax are preserved for partial adjustments. A document-level total cannot erase those meanings. | Review component and allocation examples under the existing rounding policy; keep original and replacement funding contexts distinct. |
| Visit, session, proof, operation and audit fields | These are application/security/recovery concepts. A missing commerce annotation may be appropriate. | Mark applicability and rationale rather than fabricate a UBL equivalent or expose confidential values. |

## Proposed review procedure

DEC-186 keeps the notes Proposed and calls for this review before adoption of any mapping; DEC-219 narrows the scope so that the review is not required before coding. For each applicable field, record the exact source field, owner, business meaning, proposed reference context, scale/unit/currency/time transformation, optionality and evidence. Record non-applicability for internal fields. Review representative order, cancellation, return/exchange and per-payment refund examples before adopting the profile.

Any approved change to machine-readable notes must also update the derived dictionary and affected contract/service catalogs as required by the hand-maintained process. A source example or schema validator cannot settle the semantic choice. No x-ubl annotation, schema count or business rule changes in this batch.

Until the owner review and field evidence are complete, keep OPEN-016, AS-030 and TV-DAT-001 Planned and the mapping Partial. This document makes no serialization, external-integration or conformance claim.
