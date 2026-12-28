# Demonstration sample data

Version 0.1 | October 2026 | Status: Proposed; drafted for review, not yet confirmed content. Every record is fictional and labeled as sample data.

Counts: 24 products, 40 variants, 7 sample orders, 4 cases

This document and its JSON files hold the scenario pack that DEC-174 requires for every demonstration visit. The JSON files in [seed data](../07-data-and-contracts/seed/catalog.json) are the machine-readable source: the validator recomputes order totals and checks every reference. Products, brands and people are fictional, specifications are properties of the sample, and no image rights are implied. Images are a separate task and must have documented reuse rights.

Day offsets are relative to visit creation (day 0), so sample cases keep working at any time. Stock shown is the saleable quantity at the start of a visit after the sample orders below. Sample records never claim that the current visitor placed an order or that a provider processed a payment.

Files: [catalog.json](../07-data-and-contracts/seed/catalog.json), [personas.json](../07-data-and-contracts/seed/personas.json), [promotions.json](../07-data-and-contracts/seed/promotions.json), [sample-cases.json](../07-data-and-contracts/seed/sample-cases.json).

## Catalog

Four products in each of six categories (DEC-174). Prices are current catalog unit prices before tax, delivery and codes. A variant with stock 0 stays visible and cannot be ordered, and CHG-04 is out of stock entirely.

### Keyboards

| Product | Brand and name | Variant | Price | Stock |
| --- | --- | --- | --- | --- |
| KEY-01 | Northkey Quiet 75 | KEY-01-BLK (black) | $79.00 | 12 |
|  |  | KEY-01-WHT (white) | $79.00 | 8 |
|  |  | KEY-01-SGE (sage) | $84.00 | 0 |
| KEY-02 | Northkey Tenkey Mech | KEY-02-LIN-BLK (black) | $69.00 | 15 |
|  |  | KEY-02-TAC-BLK (black) | $69.00 | 9 |
|  |  | KEY-02-TAC-WHT (white) | $72.00 | 3 |
| KEY-03 | Zentri Compact 60 | KEY-03-GRY (gray) | $54.00 | 20 |
|  |  | KEY-03-PNK (pink) | $54.00 | 0 |
| KEY-04 | Quillon Full Office | KEY-04-BLK (black) | $39.00 | 30 |
|  |  | KEY-04-SLV (silver) | $42.00 | 14 |

### Mice

| Product | Brand and name | Variant | Price | Stock |
| --- | --- | --- | --- | --- |
| MSE-01 | Voltra Glide | MSE-01-BLK (black) | $29.00 | 25 |
|  |  | MSE-01-BLU (blue) | $29.00 | 10 |
| MSE-02 | Voltra Ergo Vertical | MSE-02-BLK (black) | $54.00 | 7 |
|  |  | MSE-02-GRY (gray) | $54.00 | 0 |
| MSE-03 | Peakwave Pro Gaming | MSE-03-BLK (black) | $49.00 | 11 |
|  |  | MSE-03-WHT (white) | $49.00 | 6 |
| MSE-04 | Quillon Basic Wired | MSE-04-BLK (black) | $12.00 | 40 |

### Headsets

| Product | Brand and name | Variant | Price | Stock |
| --- | --- | --- | --- | --- |
| HDS-01 | Lumio Focus ANC | HDS-01-BLK (black) | $129.00 | 6 |
|  |  | HDS-01-CRM (cream) | $129.00 | 2 |
| HDS-02 | Lumio Call USB | HDS-02-BLK (black) | $49.00 | 18 |
| HDS-03 | Peakwave Studio Wired | HDS-03-BLK (black) | $79.00 | 9 |
|  |  | HDS-03-BLU (blue) | $79.00 | 0 |
| HDS-04 | Zentri Air Wireless | HDS-04-BLK (black) | $59.00 | 14 |
|  |  | HDS-04-WHT (white) | $59.00 | 5 |

### Webcams

| Product | Brand and name | Variant | Price | Stock |
| --- | --- | --- | --- | --- |
| CAM-01 | Brightfold 1080 Stream | CAM-01-BLK (black) | $59.00 | 13 |
| CAM-02 | Brightfold 4K Pro | CAM-02-BLK (black) | $129.00 | 4 |
| CAM-03 | Tessara Basic 720 | CAM-03-BLK (black) | $24.00 | 22 |
| CAM-04 | Tessara Meeting 1080 | CAM-04-BLK (black) | $44.00 | 10 |
|  |  | CAM-04-WHT (white) | $44.00 | 0 |

### USB hubs

| Product | Brand and name | Variant | Price | Stock |
| --- | --- | --- | --- | --- |
| HUB-01 | Orbix 4-Port A | HUB-01-GRY (gray) | $18.00 | 35 |
| HUB-02 | Orbix 7-in-1 USB-C | HUB-02-SLV (silver) | $59.00 | 12 |
|  |  | HUB-02-SGR (space gray) | $59.00 | 7 |
| HUB-03 | Orbix Dock Ethernet | HUB-03-BLK (black) | $99.00 | 5 |
| HUB-04 | Peakwave Mini USB-C | HUB-04-SLV (silver) | $29.00 | 20 |
|  |  | HUB-04-BLK (black) | $29.00 | 1 |

### Chargers

| Product | Brand and name | Variant | Price | Stock |
| --- | --- | --- | --- | --- |
| CHG-01 | Voltra GaN 65W | CHG-01-WHT (white) | $39.00 | 16 |
|  |  | CHG-01-BLK (black) | $39.00 | 11 |
| CHG-02 | Voltra Wall 20W | CHG-02-WHT (white) | $15.00 | 50 |
| CHG-03 | Zentri Travel 100W | CHG-03-BLK (black) | $69.00 | 8 |
| CHG-04 | Quillon Desk 4-Port | CHG-04-WHT (white) | $24.00 | 0 |

Attribute vocabulary for each category is the schema in `catalog.json` and the [search defaults](../03-domains/search-and-discovery.md#confirmed-search-defaults-dec-178).

## Personas

Each visit has two customers, one operations persona and two administrators (DEC-114, DEC-117). Sample credentials open only the current isolated visit and never real staff access. The sample password is `sample-only-123`.

| Persona | Role | Name | Email |
| --- | --- | --- | --- |
| cust-1 | customer | Casey Rivera | casey.rivera@demo.test |
| cust-2 | customer | Sam Okafor | sam.okafor@demo.test |
| ops-1 | operations | Taylor Brooks | taylor.brooks@demo.test |
| admin-1 | administrator | Morgan Hale | morgan.hale@demo.test |
| admin-2 | administrator | Jamie Quinn | jamie.quinn@demo.test |

## Promotions

| Code | Rule | Minimum eligible spend | Eligible | Limit | Consumed |
| --- | --- | --- | --- | --- | --- |
| SAVE10 | 10% off | $50.00 | all products | 25 | 1 |
| KEY5 | $5.00 off | $30.00 | KEY-01, KEY-02, KEY-03, KEY-04 | 3 | 0 |

KEY5 is the limited code: three uses in total, so a recruiter can exhaust it and see the capacity rule. Both codes are active from day 0 to day 30.

## Sample orders

Totals use the illustrative 8% tax per net line and per delivery component with half cents rounded up, and a $5.00 test delivery charge with $0.40 tax (BR-050, BR-051, BR-053).

| Order | Owner | State | Lines | Net items | Item tax | Delivery and tax | Total | Timeline (days) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| SO-01 | cust-1 | delivered | KEY-02-LIN-BLK x1; MSE-01-BLK x1 | $98.00 | $7.84 | $5.40 | $111.24 | placed -20, handover -17, delivered -14 |
| SO-02 | cust-1 | paid, awaiting packing | HDS-04-BLK x1; CHG-02-WHT x1 (SAVE10, -$7.40) | $66.60 | $5.33 | $5.40 | $77.33 | placed -1 |
| SO-03 | cust-2 | packing started | CAM-01-BLK x1 | $59.00 | $4.72 | $5.40 | $69.12 | placed -3, packing started -1 |
| SO-04 | cust-2 | dispatched, in transit | HUB-02-SLV x1; CHG-01-WHT x1 | $98.00 | $7.84 | $5.40 | $111.24 | placed -5, handover -2 |
| SO-05 | guest:sam.okafor@demo.test | dispatched, no delivery recorded | HDS-02-BLK x1 | $49.00 | $3.92 | $5.40 | $58.32 | placed -40, handover -38 |
| SO-06 | cust-1 | delivered | KEY-04-BLK x1 | $39.00 | $3.12 | $5.40 | $47.52 | placed -12, handover -9, delivered -7 |
| SO-07 | cust-2 | cancelled before packing | CHG-03-BLK x1 | $69.00 | $5.52 | $5.40 | $79.92 | placed -2, cancelled -1 |

## Sample cases

| Case | Type | Order | State | What it demonstrates |
| --- | --- | --- | --- | --- |
| C-01 | return | SO-01 | authorized, awaiting carrier handover | A return authorized for a change of mind. The 14-day handover clock started on day -10, and the refund is the original net value plus tax with delivery retained |
| C-02 | exchange | SO-06 | inspection passed, quote ready | An exchange of KEY-04-BLK for KEY-04-SLV after passed inspection. Credit $39.00 + $3.12 tax; replacement $42.00 + $3.36 tax + $5.40 delivery; extra payment $8.64 |
| C-03 | delivery investigation | SO-05 | reported, awaiting staff finding | A guest order handed over on day -38 with no delivery recorded. The report window is handover plus 60 days, and staff have not yet recorded a finding |
| R-01 | refund proposal | SO-07 | awaiting approval by a different administrator | A full refund of $79.92 prepared by the operations persona and waiting for a different administrator. The preparer cannot approve it |

Ownership denial needs no stored record. In the guided demo, customer 1 opens an order of customer 2 and is denied without seeing it. The same applies across visits.

## Guide outline

The [guided demo script](../05-experience/guided-demo-script.md) expands this outline into sixteen steps. The optional guide (DEC-115) is navigation only and never performs a commerce action. Proposed steps: browse and search the catalog; add to the basket and check out with a code; pack and hand over SO-02 as the operations persona; cancel SO-03 as a decision by operations; follow SO-04 tracking; request the return in C-01; accept the exchange quote in C-02; record the finding in C-03; approve R-01 as the second administrator. Exact wording and progress display are screen work (GAP-EXP-006, GAP-EXP-007).

## Status

All of this content is Proposed until you review it. Names, quantities and prices can change without a new decision; the validator rechecks the arithmetic and references each time. Exact retention of the minimal recovery records stays OPEN (DEC-174).
