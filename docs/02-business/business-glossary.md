# Business glossary

Version 0.1 | October 2026 | Status: shared business meanings consolidated from confirmed requirements; not a database dictionary or UBL mapping specification.

Use these meanings consistently across workflows, screens and implementation branches. The [business rules](business-rules.md), [product specification](product-specification.md) and [decision register](../01-project/decisions-and-open-questions.md) are authoritative. Concrete fields/types, code lists and applicable UBL mappings remain in later data/contract work.

## People and access

| Term | Business meaning | Important distinction |
| --- | --- | --- |
| Guest | Shopper using the guest purchase path without a registered-account requirement. | An order reference alone does not prove ownership. |
| Customer account | Registered identity with email/password access and its own purchases. | Signed-in browsing may be unverified; account checkout/linking needs verified email. |
| Verified email | Email ownership established through the accepted purpose-specific code journey. | It does not automatically attach matching guest orders. |
| Operations staff | Staff permitted to perform fulfillment and post-purchase work. | General stock corrections and ordinary refund approval are not included. |
| Store administrator | Staff with the accepted management and ordinary refund-authorization responsibilities. | No self-approval of a prepared refund or unrestricted override. |
| Active administrator | Activated, unsuspended staff member with administrator authority and required staff protection. | An unaccepted invitation does not protect against last-administrator lockout. |
| Demonstration visit | Visitor-isolated synthetic workspace with a fixed maximum and idle expiry. | A visit is not a business role or normal customer account. |
| Persona | One visit-bound synthetic customer, operations or administrator identity. | Switching personas preserves the identity recorded on prior actions. |
| Staff suspension | Removal of a staff member's active staff authority until permitted restoration. | It does not erase history or silently remove authenticator requirements. |

## Catalog and stock

| Term | Business meaning | Important distinction |
| --- | --- | --- |
| Product | Group of related sellable configurations shown on a product page. | The 24-product scope counts products, not variants. |
| Variant | Specific sellable configuration with its own stable identity, price and stock. | Another color/layout is not an automatic substitute. |
| Draft | Product/variant being prepared privately before activation. | Not publicly offered for purchase. |
| Active | Catalog lifecycle state allowing public offering when all other saleability conditions hold. | Active does not guarantee available stock. |
| Archived | Reversibly retired product/variant, blocked from new purchase admission. | No permanent deletion; historical purchase/case references survive. |
| Saleability | Whether the product/variant may be offered and admitted for a new purchase. | Separate from how many units are in stock. |
| Stock receipt | Recorded incoming ordinary stock for a variant/location. | Administrator action, distinct from inspected-return resale credit. |
| Stock correction | Audited manual correction of a stock balance. | Cannot bypass reservations or manufacture a second receipt/restock. |
| Saleable stock | Goods eligible for sale at the confirmed single stock location. | Receipt of returned goods alone does not establish saleability. |
| Available quantity | Saleable stock not already committed to valid holds/allocations. | A search display or basket does not allocate this quantity. |
| Reservation / hold | Temporary admitted stock or limited promotion capacity. | Has a fixed expiry; refresh does not extend it. |
| Committed allocation | Stock earmarked for an accepted eligible purchase/replacement. | Not an unused hold or a selected physical consumption timestamp. |

## Purchase and money

| Term | Business meaning | Important distinction |
| --- | --- | --- |
| Basket | Requested variants and quantities representing shopping intent. | No stock hold or guaranteed price. |
| Reviewed terms | Purchase amounts, quantities, delivery and other terms shown for customer confirmation. | Changed terms require renewed review. |
| Accepted snapshot | Preserved purchase terms after admission, including original component allocations/address. | Later catalog or promotion edits do not rewrite it. |
| Admission | Authoritative acceptance of all exact stock and applicable promotion capacity. | A price/stock lookup alone is insufficient. |
| Promotion reservation | Temporarily held use of limited code capacity. | Paid/zero-total consumption is a separate recorded outcome. |
| Consumed promotion use | Use committed to an accepted paid or zero-total purchase. | Later paid cancellation/refund does not restore capacity. |
| Net paid item value | Original accepted item value after its allocated discount. | Refunds do not use today's catalog price. |
| Illustrative tax | Clearly labeled 8% demonstration calculation on net items and customer-paid outbound delivery. | Not actual US sales-tax determination. |
| Zero-total purchase | Normally admitted purchase whose authoritative final amount is zero. | No provider charge or fabricated transaction/refund. |
| Unknown payment | Payment outcome not yet established by verified evidence. | Neither decline nor success; no independent repeat charge. |
| Protected cancellation request | Eligible cancellation request recorded while payment needs reconciliation, with conflicting fulfillment paused. | Request, final cancellation and refund completion remain separate. |
| Refund proposal | Recorded eligible reason, amount/components and preparer submitted for ordinary authorization. | Preparation does not authorize execution. |
| Refund approval | Different administrator's authorization of the current ordinary proposal. | Not proof that the provider returned money. |
| Compensation | Narrow accepted system refund for a qualifying technical failure. | Not a generic exception for normal cancellations/returns. |

## Delivery and post-purchase

| Term | Business meaning | Important distinction |
| --- | --- | --- |
| Label | Test/simulated shipping preparation record. | Does not establish dispatch or purchase live postage. |
| Handover / dispatch | Recorded authorized carrier handover. | Establishes the dispatch boundary; not merely packing/label creation. |
| Order receipt | The proof-of-purchase document for a purchase that has reached readiness, with committed cancellations and completed refunds listed apart. | It is a test purchase and not a tax invoice. It is not the customer's confirmation that the order arrived. |
| Receipt confirmation | The customer's confirmation that the order arrived, allowed only after the carrier's delivery is recorded. | It is a status step only and never changes a deadline, eligibility or evidence. It is not the order receipt. |
| Order timeline | The customer's view of an order from accepted to received, built from facts the owning services recorded, with closed and held states. | A step is done only when its fact is recorded. |
| Case timeline | The customer's view of a return, exchange or delivery remedy from requested to resolved, with the inspection result once recorded. | Steps that do not apply to the case show as not applicable. |
| Recorded delivery | Authoritative delivery evidence used for applicable request windows. | A non-receipt claim can still require investigation. |
| Return authorization | Permitted staff decision allowing the return journey. | Different from timely carrier handover, warehouse receipt and inspection. |
| Inspection | Recorded condition/evidence assessment of received goods. | Refund eligibility and separate resale eligibility are distinct findings. |
| Resale check | Separate audited decision that eligible returned units may re-enter saleable stock. | Operations/admin may perform this narrow action; it is not ordinary stock-management authority. |
| Exchange | Same-product variant replacement following accepted inspection/quote/stock/financial gates. | No unrelated-product swap or store-credit balance. |
| Original-item credit | Original eligible net paid item value plus its recorded tax used in exchange settlement; keep both components visible. | Not new payment, a new promotion or reusable wallet credit. |
| Delivery finding | Staff's evidence-based conclusion about loss/non-receipt. | A timely customer report alone is not confirmation. |
| Remedy | Authorized replacement/refund resolution for an eligible case. | Prior/pending remedies must prevent duplicate quantities/value. |
| Commerce notification | Recipient-scoped message about an actual recorded milestone. | Failed delivery never completes or repeats the commerce action. |

See the [capability map](business-capability-map.md) for which actors and journeys use these concepts. Existing technical terms such as operation/version/transport belong to architecture/contracts rather than customer-facing business definitions.
