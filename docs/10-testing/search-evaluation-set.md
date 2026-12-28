# Search evaluation set

Version 0.1 | October 2026 | Status: Proposed; a judged query set for the sample catalog, drafted for review. No search has been run against it.

Counts: 36 queries

This set supports the evaluation required by the [search specification](../03-domains/search-and-discovery.md#evidence-and-evaluation-direction) and the search defaults in DEC-178. The machine-readable file is [search-queries.json](fixtures/search-queries.json). The validator recomputes every expected product list and price order from the [sample catalog](../07-data-and-contracts/seed/catalog.json), so the expectations cannot drift from the data.

## How to read it

Each query has the shopper text, any explicit filters, the structured constraints a correct interpretation produces, and the expected hard-filter result. The expected products are every product with at least one variant that satisfies all constraints together. The order is stated only for the two price sorts and uses the featured variant price, with ties by product identifier. Relevance order is judged, not fixed.

Judgments use a three-point scale: 0 not suited, 1 partly suited, 2 well suited. They apply only to products that already pass the hard filters, so a high judgment can never justify a hard-filter violation.

## What a run must report

| Measure | Rule |
| --- | --- |
| Hard-filter correctness | Exact for every query in both modes: the returned set equals the expected set |
| Clarification queries | Ask the stated question, apply nothing silently and list no results |
| Empty results | Reported as a genuine empty result, never as an outage |
| Mode label | The result shows the mode actually used; fallback runs state keyword mode |
| Ranking quality | Precision at five and mean graded rank on judged queries, for semantic and keyword mode separately |
| Latency | Measured separately; targets are not set here |

No improvement over keyword search is claimed before it is measured.

## Queries

| ID | Query | Constraints | Expected products | Note |
| --- | --- | --- | --- | --- |
| Q01 | wireless keyboard | keyboards, wireless yes | KEY-01, KEY-03 |  |
| Q02 | keyboard under $60 | keyboards, price <= $60.00 | KEY-03, KEY-04 | Bound is inclusive |
| Q03 | tactile keyboard under $70 | keyboards, price <= $70.00, switch_type = tactile | KEY-02, KEY-03 | KEY-02 qualifies through its tactile black variant at $69.00, not through the linear variant |
| Q04 | quiet keyboard for office work | keyboards | KEY-01, KEY-02, KEY-03, KEY-04 | Quiet is subjective: it ranks results and is never a hard filter or a stated product fact |
| Q05 | backlit wireless keyboard | keyboards, backlit yes, wireless yes | KEY-01 |  |
| Q06 | 60% keyboard | keyboards, layout = 60% | KEY-03 |  |
| Q07 | ergonomic mouse | mice, ergonomic yes | MSE-02 |  |
| Q08 | wireless mouse under $30 | mice, price <= $30.00, wireless yes | MSE-01 |  |
| Q09 | gaming mouse with at least 8000 dpi | mice, dpi_max >= 8000 | MSE-03 | Gaming is subjective; the dpi bound is the hard filter |
| Q10 | wired mouse | mice, wireless no | MSE-03, MSE-04 |  |
| Q11 | mouse not wireless | mice, wireless no | MSE-03, MSE-04 | Negation applies to a yes/no attribute |
| Q12 | noise cancelling headset | headsets, noise_cancelling yes | HDS-01 |  |
| Q13 | wireless headset without a microphone | headsets, wireless yes, microphone no | none (empty result) | Genuine empty result: the only headset without a microphone is wired |
| Q14 | wireless headset under $60 | headsets, price <= $60.00, wireless yes | HDS-04 |  |
| Q15 | blue headset | headsets, color = blue | HDS-03 | The blue variant is out of stock; the product stays visible because no in-stock filter was set |
| Q16 | blue headset in stock | headsets, in stock, color = blue | none (empty result) | Genuine empty result with an in-stock filter |
| Q17 | 4K webcam | webcams, resolution = 4k | CAM-02 |  |
| Q18 | 1080p webcam with autofocus and a microphone | webcams, resolution = 1080p, autofocus yes, built_in_mic yes | CAM-01 |  |
| Q19 | webcam with privacy shutter under $50 | webcams, price <= $50.00, privacy_shutter yes | CAM-03, CAM-04 |  |
| Q20 | usb-c hub with hdmi | usb-hubs, host_connection = usb_c, hdmi yes | HUB-02, HUB-03 |  |
| Q21 | hub with ethernet | usb-hubs, ethernet yes | HUB-03 |  |
| Q22 | hub with at least 5 ports under $60 | usb-hubs, price <= $60.00, ports >= 5 | HUB-02 |  |
| Q23 | 65W charger | chargers, wattage >= 65 | CHG-01, CHG-03 | A bare number with a unit means at least |
| Q24 | GaN charger with cable included | chargers, gan yes, cable_included yes | CHG-01, CHG-03 |  |
| Q25 | cheap charger | clarify price | none (clarification) |  |
| Q26 | charger under $20 in stock | chargers, price <= $20.00, in stock | CHG-02 |  |
| Q27 | wireless headset | keyboards, wireless yes | KEY-01, KEY-03 | The explicit category filter wins and the conflict is shown; the wireless constraint is kept |
| Q28 | mouse with 20 buttons | clarify buttons | none (clarification) |  |
| Q29 | white keyboard | keyboards, color = white | KEY-01, KEY-02 |  |
| Q30 | usb-c hub under $20 | usb-hubs, price <= $20.00, host_connection = usb_c | none (empty result) | Genuine empty result |
| Q31 | wireless keyboard | keyboards, wireless yes; keyword mode | KEY-01, KEY-03 | Semantic mode unavailable: the same hard filters apply and the keyword mode label is shown |
| Q32 | keyboard, price low to high | keyboards | KEY-04, KEY-03, KEY-02, KEY-01 | Order uses the featured qualifying variant price, ties by product identifier |
| Q33 | keyboard, price high to low | keyboards | KEY-01, KEY-02, KEY-03, KEY-04 |  |
| Q34 | wireless under $60, price low to high | price <= $60.00, wireless yes | MSE-01, KEY-03, MSE-02, HDS-04 | No category: only categories that define the wireless attribute can match. KEY-03 and MSE-02 tie at $54.00 and are ordered by product identifier |
| Q35 | comfortable mouse for long hours | mice | MSE-01, MSE-02, MSE-03, MSE-04 | Comfortable is subjective and ranks only |
| Q36 | headset for calls | headsets | HDS-01, HDS-02, HDS-03, HDS-04 | Calls is subjective and ranks only |

Judged queries: Q04, Q09, Q35, Q36.

## Remaining work

Run each query in both modes once search exists and record the results in the implementation branch. The query set can grow, but removing a query that fails is not allowed without a recorded reason.
