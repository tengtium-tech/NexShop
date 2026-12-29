# Search examples

Version 1.0 | December 2026 | Status: first version.

This page shows what the search finds for 36 sentences. They were run through the search of the store with the [sample products](../07-data-and-contracts/seed/catalog.json) and no sale running. The page about [search](../03-domains/04-search-and-discovery.md) explains the rules.

**In short:** the search is good with products, colors, prices and features such as wireless or HDMI. It does not understand opinions and numbers of features. When it does not know a word, it looks for the word in the text of the product.

## Sentences that work

| Number | The customer writes | The store shows | Good to know |
| --- | --- | --- | --- |
| Q01 | wireless keyboard | KEY-01, KEY-03 | |
| Q02 | keyboard under $60 | KEY-03, KEY-04 | "Under $60" is up to $59.99 |
| Q03 | tactile keyboard under $70 | KEY-02, KEY-03 | KEY-02 fits with its tactile option for $69.00 |
| Q05 | backlit wireless keyboard | KEY-01 | |
| Q06 | 60% keyboard | KEY-03 | "60%" is found as a word |
| Q07 | ergonomic mouse | MSE-02 | |
| Q08 | wireless mouse under $30 | MSE-01 | |
| Q10 | wired mouse | MSE-03, MSE-04 | |
| Q11 | mouse not wireless | MSE-03, MSE-04 | The same as "wired" |
| Q12 | noise cancelling headset | HDS-01 | |
| Q13 | wireless headset without a microphone | Nothing | Correct. The only headset without a microphone has a wire |
| Q14 | wireless headset under $60 | HDS-04 | |
| Q15 | blue headset | HDS-03 | Blue is sold out, and the card says so |
| Q17 | 4K webcam | CAM-02 | |
| Q18 | 1080p webcam with autofocus and a microphone | CAM-01 | |
| Q19 | webcam with privacy shutter under $50 | CAM-03, CAM-04 | |
| Q20 | usb-c hub with hdmi | HUB-02, HUB-03 | |
| Q21 | hub with ethernet | HUB-03 | |
| Q27 | wireless headset, with the filter "Keyboards" | KEY-01, KEY-03 | The filter that the customer chose is stronger than the sentence |
| Q29 | white keyboard | KEY-01, KEY-02 | |
| Q30 | usb-c hub under $20 | Nothing | Correct. There is no hub like this |
| Q31 | wireless keyboard, a second time | KEY-01, KEY-03 | The same search always gives the same answer |

## Sentences that the search does not understand

| Number | The customer writes | The store shows | Why |
| --- | --- | --- | --- |
| Q04 | quiet keyboard for office work | Nothing | No keyboard has "quiet", "office" and "work" in its text |
| Q09 | gaming mouse with at least 8000 dpi | Nothing | "At least 8000" is read as a price |
| Q16 | blue headset in stock | Nothing | "Stock" is looked up as a word. The filter "In stock only" does this |
| Q22 | hub with at least 5 ports under $60 | HUB-01, HUB-04 | "At least 5" is read as a price. These hubs have 4 and 3 ports. HUB-02 with 7 ports would fit |
| Q23 | 65W charger | CHG-01 | Only exactly "65W". A stronger charger fits too, but is not shown |
| Q24 | GaN charger with cable included | CHG-01 | CHG-03 fits too, but its text does not have all these words |
| Q25 | cheap charger | Nothing | "Cheap" is an opinion. Sorting by the lowest price helps |
| Q26 | charger under $20 in stock | Nothing | "Stock" is looked up as a word. CHG-02 would fit |
| Q28 | mouse with 20 buttons | Nothing | The number of buttons is not a filter |
| Q32 | keyboard, price low to high | Nothing | The order is chosen in the list, not in the sentence |
| Q33 | keyboard, price high to low | Nothing | The same |
| Q34 | wireless under $60, price low to high | Nothing | The same |
| Q35 | comfortable mouse for long hours | Nothing | "Comfortable" is an opinion |
| Q36 | headset for calls | HDS-02 | Only one text has the word "calls" |

When the search finds nothing, the customer can remove a label, or ask the AI chat with one click.

**Back to:** [Testing](README.md).
