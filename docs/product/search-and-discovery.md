# Search and discovery

Version 0.1 | 22 October 2026 | Status: specification in progress, not implementation evidence.

References: DEC-004, DEC-005, DEC-007, DEC-014, DEC-020, DEC-041, DEC-043, DEC-089 through DEC-091; PQA-005, PQA-008, PQA-009, PQA-017, PQA-043, PQA-045, PQA-092 through PQA-094. Delivery tasks: [search evaluation and shipping workflows](https://github.com/tengtium-tech/NexShop/issues/4) and [search implementation](https://github.com/tengtium-tech/NexShop/issues/14).

## Confirmed product behavior

Product search is available without sign-in. Natural-language requests can express shopping intent, such as a quiet keyboard for office work. Extract supported category, price, and catalog-attribute filters, show the interpreted constraints for review/editing, and enforce confirmed constraints as hard rules. Relevance ranking must not override them.

If semantic search is temporarily unavailable, automatically fall back to keyword search and clearly show the active mode. Preserve the same confirmed filters. When no products match the current query/filters, explain the empty result and offer editable constraints. The shopper explicitly changes constraints; do not silently broaden the search or present outside-filter alternatives as matches.

Use the strict $0 baseline with no paid inference dependency first. An optional free hosted capability still requires verification. No model, runtime, provider, deployment feasibility, relevance score, or latency result is selected or proved here; implementation choices and evidence belong on implementation branches.

## Requirements

| ID | Requirement |
| --- | --- |
| FR-SRC-001 | Permit public product search without requiring account sign-in. |
| FR-SRC-002 | Extract supported category, price, and catalog-attribute constraints from clear natural-language requests and show the interpretation for review/editing. |
| FR-SRC-003 | Enforce confirmed filters authoritatively as hard constraints in both semantic and keyword modes; ranking cannot override them. |
| FR-SRC-004 | Automatically use keyword fallback when semantic search is unavailable and visibly label the actual mode used for the returned result. |
| FR-SRC-005 | Preserve confirmed filters across mode changes; do not silently drop or weaken a constraint to produce results. |
| FR-SRC-006 | Explain empty matching results and offer explicit filter editing, without inserting outside-filter alternatives as matches. |
| FR-SRC-007 | Use catalog evidence for constraints and respect authorized catalog/workspace scope; a natural-language request cannot access orders, credentials, or another visitor's data. |
| FR-SRC-008 | Search and product discovery do not reserve stock or promotion capacity; checkout separately revalidates current prices and availability. |

## WF-SRC-001: interpret and search

1. Accept the shopper's query and any explicit filter controls in the authorized catalog context.
2. Interpret supported category, price, and catalog-attribute expressions. Present the supported interpretation visibly and allow the shopper to review/edit it. Detailed filter vocabulary, confirmation interaction, and conflict/ambiguity rules remain open.
3. Resolve confirmed constraints against authoritative catalog fields and validate their supported values. Unsupported or uncertain language must not become an invented catalog fact. If a constraint cannot be interpreted reliably, retain existing confirmed filters and seek clarification/manual input rather than claiming it was applied.
4. Search and rank only within the confirmed constraint boundary, using semantic mode when available or the labeled keyword fallback.
5. Show results associated with the current query, confirmed filters, and actual mode. An older response or a mode change must not silently replace the current search interpretation.
6. If there are no matching results, follow WF-SRC-003. Opening a result still requires the correct selected-variant and current-price/availability behavior in [catalog and inventory](catalog-and-inventory.md).

Confirmed constraints must be satisfied together by a valid catalog match. Do not claim a product satisfies a price from one variant and an incompatible attribute from another. Exact result grouping, displayed matching variant, and price basis remain product decisions. An item being visible in search is not a promise of stock: out-of-stock visibility follows the catalog policy unless the shopper's confirmed availability filter excludes it.

## WF-SRC-002: labeled keyword fallback

When semantic mode cannot serve the request, use keyword search automatically, retaining confirmed constraints and showing that keyword mode produced the result. Do not label a fallback result as a successful semantic search. The same query/filter boundary and catalog/workspace access checks apply.

If interpretation, filtering, or both search modes cannot be performed reliably, present that unavailable/clarification state instead of claiming that the catalog has no matching products. Keyword mode returning no query matches does not prove that semantic mode was evaluated. Exact failure detection, retry/wake behavior, restoration to semantic mode, and mixed in-flight responses require design and verification.

Fallback keeps discovery usable; it does not establish that the required semantic feature was delivered or evaluated. The recruiter-facing release must disclose actual capability and include separate evidence for semantic and fallback operation.

## WF-SRC-003: no matching products

Explain that the active query and confirmed filters produced no matching results. Keep the query/filters visible and editable. Let the shopper explicitly remove or change a constraint and submit the revised search. Do not silently increase a budget, change a category/attribute, remove availability constraints, or insert related outside-filter alternatives into the matching list.

A genuine empty result differs from a failed service or unavailable interpretation. Do not erase the shopper's intent or describe an outage as proof that nothing matches. Relevance thresholds and exact wording remain open.

## Evidence and evaluation direction

The baseline requires a judged query set and comparison with keyword search. Record queries, catalog/variant evidence, expected constraints, relevance judgments, active mode, and actual outcomes when evaluation is implemented. Separate hard-filter correctness from ranking quality: a constraint violation cannot be justified by a strong relevance score.

The exact query set, judgment scale, ranking metrics, result count, no-match threshold, latency/startup targets, and release acceptance thresholds remain open. Do not publish improvements or performance figures before measurement. Concrete model/runtime research and free deployment verification belong to the implementation branch.

## Verification catalog

These are planned cases, not executed tests:

- **TV-SRC-001:** A guest can search the authorized catalog without sign-in or creating stock/promotion holds.
- **TV-SRC-002:** Supported query constraints are visible and editable; unsupported or ambiguous language is not represented as a confirmed catalog fact.
- **TV-SRC-003:** Every returned match satisfies confirmed constraints in either mode, including compatible price/attribute evidence on the matching variant.
- **TV-SRC-004:** Semantic unavailability triggers clearly labeled keyword fallback with unchanged confirmed filters.
- **TV-SRC-005:** Fallback, high relevance scores, and a failed interpretation cannot silently weaken constraints or mislabel the actual search mode.
- **TV-SRC-006:** No-match results preserve intent and offer explicit editing without outside-filter alternatives; outages are not presented as genuine empty catalog results.
- **TV-SRC-007:** Query/filter edits and out-of-order responses cannot display results under another request's interpretation or mode label.
- **TV-SRC-008:** Search text cannot access another workspace's mutable catalog, private order records, messages, or credentials.
- **TV-SRC-009:** Search results create no stock guarantee; product selection and checkout still use authoritative variant, price, and availability checks.
- **TV-SRC-010:** Evaluation distinguishes hard-filter violations, semantic relevance, keyword fallback, and unavailable outcomes without claiming unmeasured improvements.

## Next decisions

Define search price basis, product/variant grouping, supported attributes/operators, explicit versus inferred filter precedence, ambiguity/negation behavior, match explanations, query judgments, rank/no-match thresholds, and latency/startup acceptance. Confirm the actual free implementation independently of this product specification.
