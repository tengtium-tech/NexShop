# Business requirements

Version 0.1 | October 2026 | Status: Partial; business completion in progress, with twenty-three confirmed business-policy decisions recorded (DEC-156 through DEC-178) and the remaining items listed as OPEN.

This area answers how the store operates independently of runtime, database, deployment or transport details.

## Current NexShop records

| Record | Shared coverage |
| --- | --- |
| [Business glossary](business-glossary.md) | Shared customer/staff/catalog/stock/money/case meanings; no schema or UBL conformance claim |
| [Business capability map](business-capability-map.md) | Existing CAP-001 through CAP-010 mapped to actors, all thirteen journeys and remaining business work |
| [Administration and stock policies](administration-and-stock-policies.md) | Confirmed lifecycle, ordinary stock authority and controlled staff management tasks |
| [Money allocation and cancellation policies](money-allocation-and-cancellation-policies.md) | Confirmed discount/tax rounding and allocation, exchange settlement, admitted promotion terms and protected unresolved-payment cancellation |
| [Return evidence and eligibility](return-evidence-and-eligibility-policy.md) | Structured submission/inspection information, no uploads, no discretionary policy exceptions and recorded non-saleable goods holds |
| [Customer notification policy](../03-domains/customer-notifications.md#preference-scope-and-sending-boundary) | Account-wide customer/per-order guest commerce preferences, pre-send checks and no catch-up on re-enable |
| [Business review and open decisions](business-review-and-open-decisions.md) | Current completion status, twenty-three decisions and the remaining OPEN items |
| [Contract and lifecycle decisions](contract-and-lifecycle-decisions.md) | The owner's answers to the seventeen open questions: validity windows, basket clearing and quantity edits, callback trust, lost responses, catalog scope, refund outcome view, stock at handover and retention clocks (DEC-179 through DEC-195) |
| [Remaining business policies](remaining-business-policy-decision-batch.md) | Confirmed policies for return and delivery corrections, access limits, notification retention, demonstration content, staff and stock exceptions, and the build order (DEC-171 through DEC-176) |
| [Demonstration sample data](demonstration-sample-data.md) | Proposed 24-product catalog, personas, promotions, sample orders and cases, with JSON seed files |
| [Notification message catalog](notification-message-catalog.md) | Proposed entries and wording for the six milestone groups and the confidential messages |
| [Product specification](product-specification.md) | Actors, commerce scope, entry experience and confirmed requirements |
| [Business rules](business-rules.md) | Shared policies for shopping, money, stock and post-purchase work |
| [Business-area catalog](../03-domains/domain-catalog.md) | Documentation grouping and current coverage for each commerce area |

## Work still needed

Glossary and capability mapping are written; administration/calculation/cancellation policies now expand the confirmed baseline. Resolve the remaining material policy groups in the review register and align affected workflows/permissions/screens before claiming business completion. Existing scope and rules remain authoritative.

Use the [documentation structure](../01-project/documentation-structure.md) for the common writing standard, current-versus-planned status and separation of shared/implementation material. Each linked document is maintained in its section as the authoritative record for that topic.
