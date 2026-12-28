# Search and discovery

Version 0.1 | October 2026 | Status: specification in progress, not implementation evidence.

References: DEC-004, DEC-005, DEC-007, DEC-014, DEC-020, DEC-041, DEC-043, DEC-089 through DEC-097; PQA-005, PQA-008, PQA-009, PQA-017, PQA-043, PQA-045, PQA-092 through PQA-100. Delivery tasks: [search evaluation and shipping workflows](https://github.com/tengtium-tech/NexShop/issues/4) and [search implementation](https://github.com/tengtium-tech/NexShop/issues/14).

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
| FR-SRC-009 | Evaluate budget filters against the matching sellable variant's current catalog unit price before illustrative tax, delivery, or promotion codes. |
| FR-SRC-010 | Show one result card per product using a qualifying variant's price/options and open the product with that matching variant selected. |
| FR-SRC-011 | Keep explicit shopper-selected filter values when they conflict with inferred values and show the conflict; do not silently overwrite them during interpretation, fallback, or delayed responses. |
| FR-SRC-012 | If a possible query constraint remains ambiguous without an explicit filter resolving it, preserve the query/confirmed filters and ask for clarification before treating it as resolved. |
| FR-SRC-013 | Show match details grounded in stored catalog attributes and satisfied filters for the displayed qualifying variant; do not invent product qualities or unsupported satisfaction claims. |
| FR-SRC-014 | Offer relevance, price low-to-high, and price high-to-low ordering of matching product cards, preserving hard filters and one-card-per-product grouping. |
| FR-SRC-015 | Price ordering uses the qualifying variant unit price shown on each card before tax/delivery/codes; changing sort cannot substitute a nonmatching variant or silently alter query/filter context. |

## WF-SRC-001: interpret and search

1. Accept the shopper's query and any explicit filter controls in the authorized catalog context.
2. Interpret supported category, price, and catalog-attribute expressions. Present the interpretation visibly for review/editing. An explicit selected filter wins over a conflicting inferred value, with the conflict shown. If a possible constraint remains ambiguous without such a selection, use WF-SRC-004 to ask for clarification. Detailed vocabulary and confirmation interactions remain open.
3. Resolve confirmed constraints against authoritative catalog fields and validate their supported values. Unsupported or uncertain language must not become an invented catalog fact. If a constraint cannot be interpreted reliably, retain existing confirmed filters and seek clarification/manual input rather than claiming it was applied.
4. Search and rank only within the confirmed constraint boundary, using semantic mode when available or the labeled keyword fallback.
5. Apply the selected relevance/price sort to matching product cards, using each card's qualifying variant price for price ordering. Show catalog-backed match details and associate the response with the current query, filters, sort, and actual mode. Older responses or mode changes cannot silently replace that context.
6. If there are no matching results, follow WF-SRC-003. Opening a result still requires the correct selected-variant and current-price/availability behavior in [catalog and inventory](catalog-and-inventory.md).

Confirmed constraints must be satisfied together by a valid catalog match. Do not claim a product satisfies a price from one variant and an incompatible attribute from another. Use the matching variant's current catalog unit price before tax/delivery/codes and one product card with that variant selected, as detailed below. Visibility is not a promise of stock: out-of-stock policy still applies unless a confirmed availability filter excludes the item.

### Price basis and matching product cards

Budget filters use current catalog unit price for the qualifying sellable variant, before illustrative tax, delivery, and promotion codes. Make this price basis clear. A catalog variant priced $49.00 can satisfy a budget above $49.00 even if its eventual checkout total is higher after tax/delivery; a possible code does not make an otherwise over-budget catalog price qualify. No search result promises a final delivered order total.

Group qualifying variants into one result card per product. The card's displayed price/options refer to a variant that satisfies the effective confirmed filters together. Do not display a nonmatching variant's lower price as the selected match. If multiple variants qualify, selecting which one to feature needs a defined ranking/tie rule; it must remain a valid match.

Opening the card selects its qualifying variant on the product page. Preserve the variant identity rather than silently switching to a cheaper or default configuration. If catalog price/options/availability changed since the search response, show current product information and explain the changed condition instead of pretending the old match is still current. Checkout independently revalidates admission. Exact unavailable/deleted-variant presentation and within-product tie-breaking remain open. See [catalog and inventory](catalog-and-inventory.md).

### Catalog-backed match details

Explain matches using stored catalog attributes and satisfied confirmed filters for the displayed qualifying variant. A detail such as a stored wireless attribute or a price within the shopper's confirmed budget must be supported by that variant and effective search context. Do not borrow another variant's attribute, invent a budget the shopper did not confirm, or present the query's requested quality as a verified product fact.

Subjective qualities such as quietness or suitability cannot be asserted merely because semantic ranking returned the product; use only supported catalog evidence. The explanation does not prove every subjective preference is satisfied or guarantee stock, price duration, or final checkout total. Exact presentation and subjective-preference vocabulary remain open.

Keep details consistent with the query, filters, displayed variant, catalog evidence, and actual search mode. Keyword fallback may show supported match facts but cannot claim semantic processing succeeded. Do not invent relevance/performance figures or present an unverified score as evidence of product quality.

### Result sorting

Offer relevance, price low to high, and price high to low. Apply the chosen ordering to the matching product result set while preserving confirmed hard filters and one card per product. In keyword fallback, relevance refers to that active mode's ranking; the mode label remains visible.

Price sorting uses the current qualifying variant catalog unit price actually shown on each card, before illustrative tax, delivery, or codes. Do not use a cheaper nonmatching variant, a possible coupon price, or an estimated checkout total as the sort key. Changing sort does not authorize relaxing filters or inserting unrelated products.

Associate responses with the requested sort as well as query/filter context. Sorting only an already fetched page must not be presented as ordering the entire matching result set. Exact qualifying-variant selection, deterministic ties, pagination, result snapshots during catalog changes, and ranking/no-match thresholds remain design work. Sorting is not evidence of measured semantic relevance improvement.

### Explicit versus inferred filters

Explicit shopper-selected filters take precedence over conflicting inferred values. Show that conflict and the effective selected value. Retain other compatible confirmed constraints; a conflict in one field does not authorize dropping unrelated filters or broadening results. Inferred values are not all authoritative merely because the query produced them.

Reinterpretation, semantic-to-keyword fallback, and delayed responses must not silently overwrite the explicit selection. A shopper may intentionally edit or clear it through visible controls. If no explicit selection resolves an ambiguous possible constraint, ask for clarification. Detailed provenance/state handling, unsupported values, and multiple explicit conditions still require design.

## WF-SRC-002: labeled keyword fallback

When semantic mode cannot serve the request, use keyword search automatically, retaining confirmed constraints and showing that keyword mode produced the result. Do not label a fallback result as a successful semantic search. The same query/filter boundary and catalog/workspace access checks apply.

If interpretation, filtering, or both search modes cannot be performed reliably, present that unavailable/clarification state instead of claiming that the catalog has no matching products. Keyword mode returning no query matches does not prove that semantic mode was evaluated. Exact failure detection, retry/wake behavior, restoration to semantic mode, and mixed in-flight responses require design and verification.

Fallback keeps discovery usable; it does not establish that the required semantic feature was delivered or evaluated. The recruiter-facing release must disclose actual capability and include separate evidence for semantic and fallback operation.

## WF-SRC-003: no matching products

Explain that the active query and confirmed filters produced no matching results. Keep the query/filters visible and editable. Let the shopper explicitly remove or change a constraint and submit the revised search. Do not silently increase a budget, change a category/attribute, remove availability constraints, or insert related outside-filter alternatives into the matching list.

A genuine empty result differs from a failed service or unavailable interpretation. Do not erase the shopper's intent or describe an outage as proof that nothing matches. Relevance thresholds and exact wording remain open.

## WF-SRC-004: clarify an ambiguous constraint

1. Identify a possible query constraint with unresolved meaning and no explicit filter that already determines the selected value.
2. Preserve the query and confirmed filters, and ask a focused clarification question about that constraint. Ground any offered choices in supported catalog/filter values rather than inventing attributes.
3. Keep the clarification state distinct from no matches or service unavailability. Do not guess, silently omit the constraint, or switch search mode to pretend it was resolved.
4. Bind the response to the current query/filter context. The shopper may clarify the value or explicitly edit/remove the uncertain expression. Show the resulting interpretation and enforce the resulting confirmed constraints when searching.
5. If the query or explicit filters changed meanwhile, a stale reply cannot overwrite the newer context or select another request's constraint.

This rule concerns an ambiguous possible constraint; it does not establish that every free-text preference must become a hard catalog filter. Exact ambiguity detection, wording, supported negation, and subjective-preference treatment remain design work. Confirmed match explanations and sorting still require resolved constraints and the selected search context.

## Evidence and evaluation direction

The baseline requires a judged query set and comparison with keyword search. Record queries, catalog/variant evidence, expected constraints, relevance judgments, active mode, and actual outcomes when evaluation is implemented. Separate hard-filter correctness from ranking quality: a constraint violation cannot be justified by a strong relevance score.

Use the confirmed [initial sample catalog](catalog-and-inventory.md#initial-sample-catalog): twenty-four fictional products across keyboards, mice, headsets, webcams, USB hubs, and chargers, with variants counted separately. Interpret and explain against its stored sample facts; do not present those specifications as measured real-product claims. Exact product/attribute data, evaluation queries, and judgments still need preparation. Catalog size alone does not prove ranking quality or search coverage.

The exact query set, judgment scale, ranking metrics, result count, no-match threshold, latency/startup targets, and release acceptance thresholds remain open. Do not publish improvements or performance figures before measurement. Concrete model/runtime research and free deployment verification belong to the implementation branch.

## Confirmed search defaults (DEC-178)

DEC-178 and BR-068 fix the vocabulary and result rules below. They apply to both semantic and keyword mode, and the sample catalog in [demonstration sample data](../02-business/demonstration-sample-data.md) is the evidence base.

**Supported filters.** Category, price range, in-stock and the attributes of the chosen category. Price bounds are inclusive and use the current catalog unit price of a qualifying variant. A query with no category may use an attribute only against categories that define it, so another category's products never match through an attribute they do not have.

| Category | Yes/no attributes | Listed values | Numeric minimums |
| --- | --- | --- | --- |
| Keyboards | wireless, backlit | layout (60%, 75%, tenkeyless, full), switch type (linear, tactile, membrane), color | none |
| Mice | wireless, ergonomic | color | maximum dpi |
| Headsets | wireless, noise cancelling, microphone | color | none |
| Webcams | autofocus, built-in microphone, privacy shutter | resolution (720p, 1080p, 4K), color | none |
| USB hubs | HDMI, Ethernet | host connection (USB-A, USB-C), color | ports, power delivery watts |
| Chargers | USB-C, GaN, cable included | color | wattage, ports |

**Numbers.** A bare number with a unit, such as "65W", means at least that value. "Under $50" means at most $50.00.

**Negation.** The words not, without and no apply only to yes/no attributes ("without a microphone" sets microphone to no). Negating a listed value or a number is not supported and triggers a clarification.

**Subjective words.** Words such as quiet, comfortable, gaming or good for calls never become hard filters and never appear as product facts. In semantic mode they influence ranking only. Match details still use only stored catalog facts and satisfied filters.

**Unsupported constraints.** A constraint outside this vocabulary, such as a number of mouse buttons, is not applied and is not claimed as applied. Ask for clarification or manual input and keep the confirmed filters.

**Featured variant.** All hard filters must hold on one variant. The featured variant is the lowest-priced qualifying variant, and ties go to the earlier variant in catalog order. Out-of-stock variants qualify unless an in-stock filter is set.

**Order and paging.** Show twelve cards per page from one stable ordering of the whole matching set. Relevance, price low to high and price high to low are computed over the whole set, never over a single page, and ties break by ascending product identifier. Show the total match count.

**Empty results.** A result is empty only when the hard filters match nothing. No relevance cutoff hides a product that satisfies them. An outage or an unresolved clarification is never shown as an empty catalog.

**Evaluation.** The [search evaluation set](../10-testing/search-evaluation-set.md) holds judged queries. Hard-filter correctness must be exact in both modes. Ranking quality uses judgments of 0, 1 and 2 and reports precision at five and mean graded rank for semantic and keyword mode separately. No improvement or latency figure is claimed before measurement. Latency and startup targets stay open for the quality requirements.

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
- **TV-SRC-011:** Price constraints use matching variant catalog unit price; illustrative tax, delivery estimates, or potential codes cannot silently change eligibility.
- **TV-SRC-012:** Each product appears once with a qualifying variant's price/options; a cheaper nonmatching variant cannot supply the displayed matched price.
- **TV-SRC-013:** Opening a result selects the matching variant; later catalog changes are visible and do not trigger silent variant substitution or stale-price guarantees.
- **TV-SRC-014:** A conflict keeps the explicit filter and visibly identifies the effective choice while preserving compatible constraints in both modes.
- **TV-SRC-015:** Query reinterpretation, fallback, replay, and out-of-order responses cannot silently replace explicit selections with conflicting inferred values.
- **TV-SRC-016:** An ambiguous possible constraint without an explicit resolution triggers clarification while preserving query/confirmed filters; no value is guessed or silently dropped.
- **TV-SRC-017:** Clarification choices use supported values, remain distinct from empty/unavailable search, and cannot be bypassed through mode changes.
- **TV-SRC-018:** Clarification resolves only the current query/filter context; stale replies cannot overwrite newer explicit selections or results under a different interpretation.
- **TV-SRC-019:** Match details are supported by the displayed variant's catalog facts and satisfied confirmed filters; missing evidence, another variant's qualities, or requested subjective traits cannot become invented product claims.
- **TV-SRC-020:** Explanation, price, selected variant, filters, and actual search mode remain consistent across fallback and catalog/query changes without unmeasured quality/performance claims.
- **TV-SRC-021:** Relevance and ascending/descending price sorts preserve hard filters and one card per product, using displayed qualifying-variant pre-tax/code/delivery prices for price ordering.
- **TV-SRC-022:** A changed sort or delayed response cannot silently replace the active context, use a nonmatching variant's price, or misrepresent page-local sorting as ordering the matching result set.
- **TV-SRC-023:** Negation applies only to yes/no attributes; negating a listed value or a number triggers a clarification.
- **TV-SRC-024:** Subjective words rank results but never filter them or appear as product facts.
- **TV-SRC-025:** The featured variant is the lowest-priced qualifying variant with ties by catalog order, and pages hold twelve cards in one stable order with ties by product identifier.
- **TV-SRC-026:** A result is empty only when the hard filters match nothing, and no relevance cutoff hides a match.
- **TV-SRC-027:** Before a visit starts a read returns the baseline catalog. Once a visit exists every catalog and search read returns only that visit's data and never another visit's changes (DEC-191).

## Next decisions

DEC-178 fixes the supported attributes, negation, subjective words, qualifying-variant choice, ties and pagination. Still to define: exact clarification wording, unavailable/deleted-variant presentation, explanation presentation, and latency and startup acceptance. Catalog-backed match details and relevance/price sorting are confirmed alongside clarification, price basis, grouping, and explicit-filter precedence. Confirm the actual free implementation independently of this product specification.
