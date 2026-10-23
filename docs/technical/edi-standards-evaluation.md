# EDI standards evaluation

Version 0.1 | October 2026 | Status: UBL 2.4 selected as semantic reference; detailed mappings and validation pending.

**Selected scope — DEC-144 / PQA-157:** I selected UBL 2.4 as the reference for applicable shared order, party, item, quantity, amount and shipment definitions. I retain JSON as the service exchange format under DEC-143. I will complete my shared business review before detailed field mappings and constraints. The document-exchange examples below remain research history, not approved import/export, partner-integration or transport scope. I do not claim that NexShop's JSON payloads are conformant UBL documents; see the [current product requirement](../product/product-specification.md#edi-conformance-requirement).

## Requirement and decision boundary

DEC-140 introduced EDI conformance; DEC-143 clarifies domain-model alignment alongside JSON service exchange. DEC-141 requested evaluation without a preselected partner standard; DEC-144 now selects UBL 2.4 as the semantic reference. The [product requirement](../product/product-specification.md#edi-conformance-requirement) remains authoritative. OPEN-016 retains detailed mappings, constraints and evidence. The comparison records the research basis rather than an implemented technical design.

This comparison concerns shared business-document standards, independent of an implementation language or hosting provider. Public documentation access is evidence of availability, rather than proof of a tested integration or unrestricted redistribution.

## Candidate comparison

| Candidate | Documentation and licensing observations | Validation approach to evaluate | Assessment for NexShop |
| --- | --- | --- | --- |
| X12 | Official transaction descriptions include 850 Purchase Order, 855 Purchase Order Acknowledgment, 856 Ship Notice/Manifest and 810 Invoice. The publisher lists paid licensing categories, including development use. A qualifying $0 route for this project has not been established. | Select a version and partner guide, then assess access to permitted definitions, parser/validator tooling and message rules. No tool has been selected. | Relevant candidate for partner-driven transaction requirements; do not commit to it while budget feasibility is unresolved. |
| UN/EDIFACT | UNECE publishes an international message standard and public directories. Public message definitions include ORDERS, DESADV and INVOIC. Full applicable syntax, implementation resources and their terms still require review. | Pin a directory release and usage profile; evaluate parser, syntax and business-rule validation. No tool has been selected. | Strong candidate if traditional EDIFACT messaging is the desired demonstration; public directories alone do not establish the entire implementation path as verified free. |
| OASIS UBL 2.4 | The OASIS Standard publishes business-document schemas, examples and validation resources. It uses the RF on Limited Terms IPR mode and includes document-use notices. | Use normative schemas plus additional document constraints and the agreed profile; schema validity alone is insufficient for full conformance. Actual validator choice and execution remain pending. | Recommended candidate for a focused demonstration of structured business-document exchange without a paid standards subscription. It does not establish X12 or EDIFACT compatibility. |

Evidence: [X12 transaction sets](https://x12.org/products/transaction-sets), [X12 licensing program](https://x12.org/products/licensing-program), [UNECE introduction](https://unece.org/trade/uncefact/introducing-unedifact), [UNECE directories](https://unece.org/trade/untdid/welcome.htm), and [OASIS UBL 2.4 Standard](https://docs.oasis-open.org/ubl/os-UBL-2.4/UBL-2.4.html), particularly its artifacts, status, conformance and notices sections.

## Selection and earlier scope proposals

UBL 2.4 was recommended based on its published schemas, examples and explicit conformance rules. DEC-144 accepts it as the shared commerce semantic reference. This does not approve every dependency or the original file-exchange proposals below. Version 2.4 is the selected release, not a claim to be the newest release.

Proposed document scope: Order, OrderResponse, DespatchAdvice, Invoice and CreditNote. Map an accepted synthetic purchase to an explicitly defined buyer/seller exchange; map shipment data to dispatch advice and approved financial adjustments to credit documents as appropriate. A credit document does not itself prove payment-provider refund completion.

Use a synthetic partner profile for the demonstration if accepted. File generation, validation and an import/export walkthrough are a proposed scope; transport, acknowledgments and any incoming-message actions still require definition. No external partner connection, procurement subsystem, paid exchange network or business workflow expansion is approved here.

## Later shared model work

1. **Business review first:** finish the shared rules, workflows/diagrams and acceptance review under DEC-142. No detailed schema is required to record this selection.
2. **Data dictionary and mappings:** map applicable references, parties, variant identifiers, quantities/units, currency, prices, discounts, illustrative tax, delivery and adjustment concepts to UBL 2.4 definitions. Preserve accepted business values and agreed rounding.
3. **Profile constraints and contracts:** define required/optional concepts and validation constraints, then preserve those meanings in JSON service contracts. Internal database representations belong to later design; no document transport or partner workflow is added.
4. **Validation evidence:** review representative and intentionally invalid synthetic domain/exchange data against the agreed mappings and business constraints. Record results before claiming semantic alignment; this is separate from UBL document conformance.

Retain required notices for any included third-party artifacts. No standards files, validator dependencies, credentials or external accounts were added by this evaluation. Hosting proof remains deferred.
