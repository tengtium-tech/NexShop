# Workflow verification matrix

Version 1.0 | December 2026 | Status: first version.

## Journey coverage

Each row connects the [individual specification](../04-workflows/journeys/README.md) to shared rules, existing AS acceptance outcomes and its local VC cases. The first case covers the main outcome; the others cover material alternatives, failure, authorization, repeated-action behavior and the capabilities added later. Domain TV catalogs retain their more detailed tests. This matrix is not a claim that fifty-four cases exhaust technical testing.

| Journey | Rules | Acceptance scenarios | Planned workflow cases | Activity view | Lifecycles | Review gates |
| --- | --- | --- | --- | --- | --- | --- |
| [BW-001](../04-workflows/journeys/bw-001.md) | BR-009, BR-010, BR-011, BR-044, BR-065 | AS-001, AS-003, AS-004, AS-005, AS-029, AS-031 | VC-BW-001-01, VC-BW-001-02, VC-BW-001-03, VC-BW-001-04 | [DG-BW-001](../04-workflows/diagrams/bw-001.svg) | LC-001 | OPEN-002, OPEN-009 |
| [BW-002](../04-workflows/journeys/bw-002.md) | BR-005, BR-006, BR-007, BR-010, BR-063, BR-074 | AS-006, AS-031 | VC-BW-002-01, VC-BW-002-02, VC-BW-002-03, VC-BW-002-04 | [DG-BW-002](../04-workflows/diagrams/bw-002.svg) | LC-002 | OPEN-011, OPEN-012 |
| [BW-003](../04-workflows/journeys/bw-003.md) | BR-007, BR-008, BR-010, BR-024, BR-040, BR-047, BR-048, BR-049, BR-063, BR-066, BR-080, BR-085 | AS-007, AS-015, AS-033 | VC-BW-003-01, VC-BW-003-02, VC-BW-003-03, VC-BW-003-04 | [DG-BW-003](../04-workflows/diagrams/bw-003.svg) | LC-002 | OPEN-001, OPEN-003, OPEN-012 |
| [BW-004](../04-workflows/journeys/bw-004.md) | BR-003, BR-012, BR-013, BR-014, BR-068, BR-075 | AS-002, AS-008 | VC-BW-004-01, VC-BW-004-02, VC-BW-004-03, VC-BW-004-04 | [DG-BW-004](../04-workflows/diagrams/bw-004.svg) | Read/selection only | OPEN-003, OPEN-008 |
| [BW-005](../04-workflows/journeys/bw-005.md) | BR-014, BR-015, BR-016, BR-076 | AS-009 | VC-BW-005-01, VC-BW-005-02, VC-BW-005-03, VC-BW-005-04 | [DG-BW-005](../04-workflows/diagrams/bw-005.svg) | LC-003 | OPEN-013 |
| [BW-006](../04-workflows/journeys/bw-006.md) | BR-016 through BR-025, BR-053, BR-055, BR-071, BR-072, BR-073, BR-084 | AS-010, AS-011, AS-012, AS-013, AS-014, AS-015, AS-031, AS-032 | VC-BW-006-01, VC-BW-006-02, VC-BW-006-03, VC-BW-006-04 | [DG-BW-006](../04-workflows/diagrams/bw-006.svg) | LC-004, LC-005, LC-006 | OPEN-004, OPEN-014 |
| [BW-007](../04-workflows/journeys/bw-007.md) | BR-025, BR-026, BR-027, BR-041, BR-078, BR-083 | AS-016, AS-017, AS-032 | VC-BW-007-01, VC-BW-007-02, VC-BW-007-03, VC-BW-007-04 | [DG-BW-007](../04-workflows/diagrams/bw-007.svg) | LC-007 | OPEN-001, OPEN-007 |
| [BW-008](../04-workflows/journeys/bw-008.md) | BR-027, BR-028, BR-029, BR-040, BR-052, BR-066, BR-084 | AS-017, AS-018, AS-032 | VC-BW-008-01, VC-BW-008-02, VC-BW-008-03, VC-BW-008-04, VC-BW-008-05 | [DG-BW-008](../04-workflows/diagrams/bw-008.svg) | LC-007, LC-010 | OPEN-005, OPEN-014 |
| [BW-009](../04-workflows/journeys/bw-009.md) | BR-030 through BR-035, BR-040, BR-056, BR-057, BR-060, BR-062, BR-081 | AS-019, AS-020, AS-021, AS-022, AS-032 | VC-BW-009-01, VC-BW-009-02, VC-BW-009-03, VC-BW-009-04 | [DG-BW-009](../04-workflows/diagrams/bw-009.svg) | LC-008, LC-010 | OPEN-006, OPEN-014 |
| [BW-010](../04-workflows/journeys/bw-010.md) | BR-032, BR-036 through BR-040, BR-054, BR-067, BR-070, BR-079 | AS-023, AS-024, AS-025, AS-032 | VC-BW-010-01, VC-BW-010-02, VC-BW-010-03, VC-BW-010-04, VC-BW-010-05 | [DG-BW-010](../04-workflows/diagrams/bw-010.svg) | LC-006, LC-008, LC-009, LC-010 | OPEN-006, OPEN-014 |
| [BW-011](../04-workflows/journeys/bw-011.md) | BR-041, BR-042, BR-040, BR-061, BR-062, BR-082 | AS-027, AS-032 | VC-BW-011-01, VC-BW-011-02, VC-BW-011-03, VC-BW-011-04 | [DG-BW-011](../04-workflows/diagrams/bw-011.svg) | LC-007, LC-010 | OPEN-007 |
| [BW-012](../04-workflows/journeys/bw-012.md) | BR-020, BR-021, BR-029, BR-034, BR-038, BR-039, BR-040, BR-042, BR-077, BR-079 | AS-018, AS-021, AS-025, AS-026, AS-027, AS-032 | VC-BW-012-01, VC-BW-012-02, VC-BW-012-03, VC-BW-012-04 | [DG-BW-012](../04-workflows/diagrams/bw-012.svg) | LC-010 | OPEN-004, OPEN-005, OPEN-006, OPEN-014 |
| [BW-013](../04-workflows/journeys/bw-013.md) | BR-006, BR-010, BR-043, BR-058, BR-059, BR-064 | AS-028, AS-032 | VC-BW-013-01, VC-BW-013-02, VC-BW-013-03, VC-BW-013-04 | [DG-BW-013](../04-workflows/diagrams/bw-013.svg) | LC-011 | OPEN-015 |

AS-001 supplies cross-implementation scope/budget coverage; AS-029 is deferred deployment measurement; AS-030 is later UBL semantic-mapping review. Neither the 60-second/three-visitor target nor data-model alignment has been executed or proven by the workflow documents.

The [checkout and payment page](../06-architecture/checkout-and-payment-collaboration.md#when-it-does-not-go-well) describes the behavior that VC-BW-006-01/02/03 and the TV-CHK cases check. The 39 planned workflow cases and 24 source/render diagram pairs remain unchanged and unexecuted.

The [architecture all-journey coverage matrix](../06-architecture/architecture-review-and-completion.md#all-principal-journeys-and-interaction-owners) now maps BW-001 through BW-013 to canonical collaborations and adopted owners. These views add service-level evidence expectations without changing the 39 planned workflow cases, 34 domain WF references or existing 24 activity/lifecycle source/render pairs.

## Existing domain workflow crosswalk

Every existing WF identifier remains attached to its original domain document. Several smaller workflows compose one business journey; a mapping does not erase their separate proof, authority or state boundaries.

| Existing domain workflow | Shared journey specification | Original domain source |
| --- | --- | --- |
| WF-ACC-006 | [BW-001](../04-workflows/journeys/bw-001.md) | [Domain requirements and TV cases](../03-domains/02-access-and-identity.md) |
| WF-ACC-002 | [BW-002](../04-workflows/journeys/bw-002.md) | [Domain requirements and TV cases](../03-domains/02-access-and-identity.md) |
| WF-ACC-003 | [BW-002](../04-workflows/journeys/bw-002.md) | [Domain requirements and TV cases](../03-domains/02-access-and-identity.md) |
| WF-ACC-004 | [BW-002](../04-workflows/journeys/bw-002.md) | [Domain requirements and TV cases](../03-domains/02-access-and-identity.md) |
| WF-ACC-005 | [BW-002](../04-workflows/journeys/bw-002.md) | [Domain requirements and TV cases](../03-domains/02-access-and-identity.md) |
| WF-ACC-007 | [BW-003](../04-workflows/journeys/bw-003.md) | [Domain requirements and TV cases](../03-domains/02-access-and-identity.md) |
| WF-ACC-008 | [BW-003](../04-workflows/journeys/bw-003.md) | [Domain requirements and TV cases](../03-domains/02-access-and-identity.md) |
| WF-ACC-009 | [BW-003](../04-workflows/journeys/bw-003.md) | [Domain requirements and TV cases](../03-domains/02-access-and-identity.md) |
| WF-CAT-002 | [BW-003](../04-workflows/journeys/bw-003.md) | [Domain requirements and TV cases](../03-domains/03-catalog-and-inventory.md) |
| WF-CAT-001 | [BW-004](../04-workflows/journeys/bw-004.md) | [Domain requirements and TV cases](../03-domains/03-catalog-and-inventory.md) |
| WF-INV-001 | [BW-004](../04-workflows/journeys/bw-004.md) | [Domain requirements and TV cases](../03-domains/03-catalog-and-inventory.md) |
| WF-SRC-001 | [BW-004](../04-workflows/journeys/bw-004.md) | [Domain requirements and TV cases](../03-domains/04-search-and-discovery.md) |
| WF-SRC-002 | [BW-004](../04-workflows/journeys/bw-004.md) | [Domain requirements and TV cases](../03-domains/04-search-and-discovery.md) |
| WF-SRC-003 | [BW-004](../04-workflows/journeys/bw-004.md) | [Domain requirements and TV cases](../03-domains/04-search-and-discovery.md) |
| WF-SRC-004 | [BW-004](../04-workflows/journeys/bw-004.md) | [Domain requirements and TV cases](../03-domains/04-search-and-discovery.md) |
| WF-ACC-001 | [BW-005](../04-workflows/journeys/bw-005.md) | [Domain requirements and TV cases](../03-domains/02-access-and-identity.md) |
| WF-CHK-001 | [BW-006](../04-workflows/journeys/bw-006.md) | [Domain requirements and TV cases](../03-domains/05-checkout-and-payments.md) |
| WF-CHK-002 | [BW-006](../04-workflows/journeys/bw-006.md) | [Domain requirements and TV cases](../03-domains/05-checkout-and-payments.md) |
| WF-CHK-003 | [BW-006](../04-workflows/journeys/bw-006.md) | [Domain requirements and TV cases](../03-domains/05-checkout-and-payments.md) |
| WF-CHK-004 | [BW-006](../04-workflows/journeys/bw-006.md) | [Domain requirements and TV cases](../03-domains/05-checkout-and-payments.md) |
| WF-INV-002 | [BW-006](../04-workflows/journeys/bw-006.md) | [Domain requirements and TV cases](../03-domains/03-catalog-and-inventory.md) |
| WF-INV-003 | [BW-006](../04-workflows/journeys/bw-006.md) | [Domain requirements and TV cases](../03-domains/03-catalog-and-inventory.md) |
| WF-SHP-001 | [BW-007](../04-workflows/journeys/bw-007.md) | [Domain requirements and TV cases](../03-domains/06-shipping-and-fulfillment.md) |
| WF-SHP-002 | [BW-007](../04-workflows/journeys/bw-007.md) | [Domain requirements and TV cases](../03-domains/06-shipping-and-fulfillment.md) |
| WF-CAN-001 | [BW-008](../04-workflows/journeys/bw-008.md) | [Domain requirements and TV cases](../03-domains/07-cancellation-and-refunds.md) |
| WF-CAN-002 | [BW-008](../04-workflows/journeys/bw-008.md) | [Domain requirements and TV cases](../03-domains/07-cancellation-and-refunds.md) |
| WF-RET-001 | [BW-009](../04-workflows/journeys/bw-009.md) | [Domain requirements and TV cases](../03-domains/08-returns-and-exchanges.md) |
| WF-EXC-001 | [BW-010](../04-workflows/journeys/bw-010.md) | [Domain requirements and TV cases](../03-domains/08-returns-and-exchanges.md) |
| WF-EXC-002 | [BW-010](../04-workflows/journeys/bw-010.md) | [Domain requirements and TV cases](../03-domains/08-returns-and-exchanges.md) |
| WF-EXC-003 | [BW-010](../04-workflows/journeys/bw-010.md) | [Domain requirements and TV cases](../03-domains/08-returns-and-exchanges.md) |
| WF-SHP-003 | [BW-011](../04-workflows/journeys/bw-011.md) | [Domain requirements and TV cases](../03-domains/06-shipping-and-fulfillment.md) |
| WF-SHP-004 | [BW-011](../04-workflows/journeys/bw-011.md) | [Domain requirements and TV cases](../03-domains/06-shipping-and-fulfillment.md) |
| WF-NTF-001 | [BW-013](../04-workflows/journeys/bw-013.md) | [Domain requirements and TV cases](../03-domains/09-customer-notifications.md) |
| WF-NTF-002 | [BW-013](../04-workflows/journeys/bw-013.md) | [Domain requirements and TV cases](../03-domains/09-customer-notifications.md) |
| WF-NTF-003 | [BW-013](../04-workflows/journeys/bw-013.md) | [Domain requirements and TV cases](../03-domains/09-customer-notifications.md) |

BW-012 is the connected ordinary-refund journey across access, cancellation, returns, exchanges and delivery problems. It references existing FR-RFD/FR-ACC and domain verification records without inventing a competing WF-RFD identifier.

## Diagram registry

The sources are repository-native Mermaid files. Rendered SVGs are provided beside them. Diagrams illustrate written specifications and do not add rules. Source/render checks are recorded in the [package review](../13-delivery/workflow-package-review.md).

| Diagram ID | Kind | Source | Rendered view | Written authority |
| --- | --- | --- | --- | --- |
| DG-BW-001 | Activity | [Source](../04-workflows/diagrams/bw-001.mmd) | [SVG](../04-workflows/diagrams/bw-001.svg) | [BW-001](../04-workflows/journeys/bw-001.md) |
| DG-BW-002 | Activity | [Source](../04-workflows/diagrams/bw-002.mmd) | [SVG](../04-workflows/diagrams/bw-002.svg) | [BW-002](../04-workflows/journeys/bw-002.md) |
| DG-BW-003 | Activity | [Source](../04-workflows/diagrams/bw-003.mmd) | [SVG](../04-workflows/diagrams/bw-003.svg) | [BW-003](../04-workflows/journeys/bw-003.md) |
| DG-BW-004 | Activity | [Source](../04-workflows/diagrams/bw-004.mmd) | [SVG](../04-workflows/diagrams/bw-004.svg) | [BW-004](../04-workflows/journeys/bw-004.md) |
| DG-BW-005 | Activity | [Source](../04-workflows/diagrams/bw-005.mmd) | [SVG](../04-workflows/diagrams/bw-005.svg) | [BW-005](../04-workflows/journeys/bw-005.md) |
| DG-BW-006 | Activity | [Source](../04-workflows/diagrams/bw-006.mmd) | [SVG](../04-workflows/diagrams/bw-006.svg) | [BW-006](../04-workflows/journeys/bw-006.md) |
| DG-BW-007 | Activity | [Source](../04-workflows/diagrams/bw-007.mmd) | [SVG](../04-workflows/diagrams/bw-007.svg) | [BW-007](../04-workflows/journeys/bw-007.md) |
| DG-BW-008 | Activity | [Source](../04-workflows/diagrams/bw-008.mmd) | [SVG](../04-workflows/diagrams/bw-008.svg) | [BW-008](../04-workflows/journeys/bw-008.md) |
| DG-BW-009 | Activity | [Source](../04-workflows/diagrams/bw-009.mmd) | [SVG](../04-workflows/diagrams/bw-009.svg) | [BW-009](../04-workflows/journeys/bw-009.md) |
| DG-BW-010 | Activity | [Source](../04-workflows/diagrams/bw-010.mmd) | [SVG](../04-workflows/diagrams/bw-010.svg) | [BW-010](../04-workflows/journeys/bw-010.md) |
| DG-BW-011 | Activity | [Source](../04-workflows/diagrams/bw-011.mmd) | [SVG](../04-workflows/diagrams/bw-011.svg) | [BW-011](../04-workflows/journeys/bw-011.md) |
| DG-BW-012 | Activity | [Source](../04-workflows/diagrams/bw-012.mmd) | [SVG](../04-workflows/diagrams/bw-012.svg) | [BW-012](../04-workflows/journeys/bw-012.md) |
| DG-BW-013 | Activity | [Source](../04-workflows/diagrams/bw-013.mmd) | [SVG](../04-workflows/diagrams/bw-013.svg) | [BW-013](../04-workflows/journeys/bw-013.md) |
| DG-LC-001 | Business lifecycle | [Source](../04-workflows/diagrams/lc-001.mmd) | [SVG](../04-workflows/diagrams/lc-001.svg) | [LC-001](../04-workflows/business-lifecycles.md#lc-001) |
| DG-LC-002 | Business lifecycle | [Source](../04-workflows/diagrams/lc-002.mmd) | [SVG](../04-workflows/diagrams/lc-002.svg) | [LC-002](../04-workflows/business-lifecycles.md#lc-002) |
| DG-LC-003 | Business lifecycle | [Source](../04-workflows/diagrams/lc-003.mmd) | [SVG](../04-workflows/diagrams/lc-003.svg) | [LC-003](../04-workflows/business-lifecycles.md#lc-003) |
| DG-LC-004 | Business lifecycle | [Source](../04-workflows/diagrams/lc-004.mmd) | [SVG](../04-workflows/diagrams/lc-004.svg) | [LC-004](../04-workflows/business-lifecycles.md#lc-004) |
| DG-LC-005 | Business lifecycle | [Source](../04-workflows/diagrams/lc-005.mmd) | [SVG](../04-workflows/diagrams/lc-005.svg) | [LC-005](../04-workflows/business-lifecycles.md#lc-005) |
| DG-LC-006 | Business lifecycle | [Source](../04-workflows/diagrams/lc-006.mmd) | [SVG](../04-workflows/diagrams/lc-006.svg) | [LC-006](../04-workflows/business-lifecycles.md#lc-006) |
| DG-LC-007 | Business lifecycle | [Source](../04-workflows/diagrams/lc-007.mmd) | [SVG](../04-workflows/diagrams/lc-007.svg) | [LC-007](../04-workflows/business-lifecycles.md#lc-007) |
| DG-LC-008 | Business lifecycle | [Source](../04-workflows/diagrams/lc-008.mmd) | [SVG](../04-workflows/diagrams/lc-008.svg) | [LC-008](../04-workflows/business-lifecycles.md#lc-008) |
| DG-LC-009 | Business lifecycle | [Source](../04-workflows/diagrams/lc-009.mmd) | [SVG](../04-workflows/diagrams/lc-009.svg) | [LC-009](../04-workflows/business-lifecycles.md#lc-009) |
| DG-LC-010 | Business lifecycle | [Source](../04-workflows/diagrams/lc-010.mmd) | [SVG](../04-workflows/diagrams/lc-010.svg) | [LC-010](../04-workflows/business-lifecycles.md#lc-010) |
| DG-LC-011 | Business lifecycle | [Source](../04-workflows/diagrams/lc-011.mmd) | [SVG](../04-workflows/diagrams/lc-011.svg) | [LC-011](../04-workflows/business-lifecycles.md#lc-011) |

## Review and execution status

All workflow pages are drafted for business review; none is labelled approved or implemented. Specific OPEN gates remain in the pages/register. Proposed lifecycle labels require consistency review and do not decide wire values. Implementation branches must later record actual VC/AS/domain-TV results with revision, environment and evidence. Failed/unknown outcomes cannot be replaced by a planning pass mark.
