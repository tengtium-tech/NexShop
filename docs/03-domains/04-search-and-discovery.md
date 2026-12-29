# Search and discovery

Version 1.0 | December 2026 | Status: first version.

This domain helps a customer find the right product. The customer can type a sentence, such as "wireless keyboards under $75", or choose filters, or do both.

The [Ordering service](../06-architecture/services/ordering.md) gives the list of products with the units that can be sold. The search itself runs in the customer's browser. Nobody has to sign in.

- [What the customer sees](#what-the-customer-sees)
- [From words to filters](#from-words-to-filters)
- [Which products match](#which-products-match)
- [One card for each product](#one-card-for-each-product)
- [The order of the results](#the-order-of-the-results)
- [When nothing matches](#when-nothing-matches)
- [Examples](#examples)
- [The model](#the-model)
- [Requirements](#requirements), [workflows](#workflows) and [test cases](#test-cases)
- [What the store does not do](#what-the-store-does-not-do)

## What the customer sees

| Part of the page | What it does |
| --- | --- |
| Search box | Takes a sentence of up to 300 characters |
| Product group | All products, or one of the six groups |
| Price range | From, to, or both |
| Connection | Any, wireless or wired |
| In stock only | Hides options that are sold out |
| On sale only | Shows only products that are in a sale now |
| Filter labels | One label for each filter that is on. A click removes it |
| Sort by | Best match, price from low to high, or price from high to low |
| Ask AI | Takes the sentence to the [AI chat](09-customer-notifications.md#the-ai-chat), for a question that a filter cannot answer |
| Results | 12 products on a page, with the number of all matches |

## From words to filters

The store reads the sentence and turns the words that it knows into filters. The customer sees each one as a label, and can remove it.

| The customer writes | The store understands |
| --- | --- |
| keyboard, mouse, headset or headphones, webcam or camera, hub or dock, charger | The product group |
| under, below or less than $75 | Less than $75.00 |
| up to or at most $75 | $75.00 or less |
| over, above or more than $75 | More than $75.00 |
| at least $75 | $75.00 or more |
| the same words with ports, DPI or watts, such as "at least 5 ports" | The number of ports, the DPI of a mouse, or the watts of a charger or hub |
| a number of ports, DPI or watts alone, such as "7 ports" or "65W" | Exactly this number |
| in stock | The option must be in stock |
| wireless, wired | The connection |
| backlit, ergonomic, noise cancelling, microphone, autofocus, privacy shutter, HDMI, Ethernet | The product must have it |
| no, not or without before one of these features, also "without a" | The product must not have it |
| black, white, gray, silver, blue, pink, sage, cream, space gray | The color of the option |
| on sale, sale, flash sale, deal, discount, offer | The product must be in a sale now |
| 4K, 1080p, 720p | The picture size of a webcam |
| USB-C, together with hub or dock | The plug of the hub |

Small words such as "the", "for" and "with" are left out.

**Every other word must be in the text of the product**: its name, brand, description or features. A part of a word is enough, so "vert" finds "Vertical". The store does not guess what a word means. "Quiet" finds the Northkey Quiet 75, because the word is in its name.

If the sentence names two groups, no group is chosen.

### Words and chosen filters together

| Case | What happens |
| --- | --- |
| The sentence says one thing and a chosen filter says another | The chosen filter wins. The label shows what counts |
| The customer removes a label | It stays removed until the next search |
| The customer searches again | The chosen filters stay, and the new sentence is read |
| The lowest price is above the highest | The page asks to change one of them, and nothing is applied |

## Which products match

**All filters must fit one option.** The store never takes the price of one option and the color of another. The Northkey Quiet 75 costs $79.00 in black and $84.00 in sage. A search for "sage keyboard under $80" does not find it.

**The price is the price of one unit today**, before tax and delivery. The page says so. During a sale, it is the sale price. So a keyboard for $79.00 with 10% off costs $71.10, and "keyboards under $75" finds it.

**Sold-out options stay in the results**, with a mark. They disappear only when the customer chooses "In stock only" or writes "in stock".

## One card for each product

A product appears once, also when several of its options match. The card shows the cheapest option that matches. If two cost the same, the one with the first code in the alphabet is shown. The store does not look at the stock for this choice.

After a search, the card also says why the product is there, for example "Matches: Wireless · 60% · Gray". These are facts from the list of products, never an opinion such as "good for work".

A product in a sale shows the discount, the sale price and the normal price. In a flash sale, the card also shows when it ends, and how many units are left at this price if there is a limit.

A click opens the product with this option already chosen.

## The order of the results

| Sort by | How it works |
| --- | --- |
| Best match | A word in the name of the product counts twice, a word elsewhere once. The highest number comes first |
| Price | The price on the card |

If two products are equal, the product code decides. So the order is always the same.

The store sorts all matches first and then cuts them into pages. Page 1 has the cheapest products of all, not only of the first twelve.

## When nothing matches

The page says "No matches this time". The sentence and the filters stay, so the customer can change them, or take the sentence to the AI chat. The store never drops a filter by itself, and never shows other products as if they matched.

This is different from a problem with the store. If the list of products cannot be read, the page shows the problem, and does not say that there are no matches.

## Examples

These are results with the products of the [sample data](../02-business/07-demonstration-sample-data.md#products), at their normal prices. A running sale can add a product to a search with a highest price.

| Search | Filters | Other words | Products found |
| --- | --- | --- | --- |
| wireless keyboards under $75 | Keyboards, wireless, up to $74.99 | None | 1: Zentri Compact 60 |
| chargers under $40 | Chargers, up to $39.99 | None | 3 |
| USB-C hubs | USB hubs, USB-C | None | 3 |
| headset without a microphone | Headsets, no microphone | None | 1: Peakwave Studio Wired |
| webcam with microphone | Webcams, microphone | None | 3 |
| gaming mouse | Mice | gaming | 1: Peakwave Pro Gaming |
| 65W charger | Chargers, 65 W | None | 1: Voltra GaN 65W |
| keyboards under $79 | Keyboards, up to $78.99 | None | 3 |
| keyboards up to $79 | Keyboards, up to $79.00 | None | 4 |
| comfortable headset | Headsets | comfortable | None. No product has this word |

## The model

The [domain model](01-domain-model.md) explains the patterns. This part shows how they look in this domain.

### A question, not a record

Search has **no records of its own**. It saves nothing, changes nothing and sends no events. So there is no aggregate here, and nothing to protect against two people at the same time.

| Part | What it is |
| --- | --- |
| **Product view** | The products and options with today's prices, the sale they are in, and the units that can be sold now. Ordering makes it new for each request |
| **Search terms** | A value: the filters and the other words that come out of one sentence. The same sentence always gives the same terms |
| **Match** | A value: one product, the option that fits, and how well the words fit |

The three steps are kept apart: read the sentence, find the matches, sort them. Each step needs only the result of the one before.

### Rules that always hold

| Rule | What protects it |
| --- | --- |
| All filters fit the same option | Each option is checked alone, against all filters |
| Best match never beats a filter | The filters run first. Sorting only sees what is left |
| A chosen filter wins over a word | The chosen filters are put on top of the ones from the sentence |
| A reason on a card is a fact | It is made from the features of the option on the card |

### Why it runs in the browser

The whole list has 24 products. The browser gets it once, and then each search and each filter answers at once, without a request to the store. It also costs the store nothing.

This stops working when the list is long. A shop with thousands of products needs a search in a service, with an index. The three steps stay the same, only the place changes.

### How it relates to the others

- **Ordering** gives the products. It works out the sale prices, and checkout uses the same ones. Search trusts its prices and codes and keeps no copy.
- **The AI chat** is a separate way to ask. It gets the sentence only when the customer presses "Ask AI", and it changes no filter and no result.
- **The basket** gets only the code of the chosen option and the quantity.
- **Checkout** trusts nothing from the search. Price and stock are read again when the order is placed.

## Requirements

### Search and filters

| Number | Requirement |
| --- | --- |
| FR-SRC-001 | Anybody can search without signing in. |
| FR-SRC-002 | Product group, price and features in a sentence become filters. The customer sees them and can remove them. |
| FR-SRC-003 | A filter is a strict rule. The order of the results never changes which products match. |
| FR-SRC-006 | When nothing matches, the page says so and keeps the sentence and the filters. It shows no other products as matches. |
| FR-SRC-007 | Search sees only the list of products. It cannot reach orders or customers. |
| FR-SRC-008 | Search holds no stock. Price and stock are checked when the order is placed. |
| FR-SRC-009 | The price filter uses today's price of one unit of the option, with its sale, before tax and delivery. |
| FR-SRC-011 | A filter that the customer chose wins over a word in the sentence. |
| FR-SRC-016 | A customer can show only products that are in a sale now, with a filter or with words such as "on sale". |
| FR-SRC-017 | A customer can take the sentence to the AI chat with one button. The results stay as they are. |

### Results

| Number | Requirement |
| --- | --- |
| FR-SRC-010 | Each product has one card, with an option that matches. A click opens the product with this option. |
| FR-SRC-013 | A card says why the product matches, only with facts about the option on the card. |
| FR-SRC-014 | Results can be sorted by best match, by lowest price or by highest price. |
| FR-SRC-015 | Sorting by price uses the price on the card. |

## Workflows

| Number | Workflow | Where to read it |
| --- | --- | --- |
| WF-SRC-001 | Search with a sentence and filters | [From words to filters](#from-words-to-filters) |
| WF-SRC-003 | Nothing matches | [When nothing matches](#when-nothing-matches) |

## Test cases

Each line says what must be true. These are descriptions of tests, not test results. The [search examples](../10-testing/search-evaluation-set.md) show what the store finds for 36 sentences.

### Search and filters

| Number | What must be true |
| --- | --- |
| TV-SRC-001 | A visitor can search without signing in. No stock is held. |
| TV-SRC-002 | "Wireless keyboards under $75" shows three labels, and each one can be removed. |
| TV-SRC-003 | Every product in the results has one option that fits all filters. |
| TV-SRC-006 | When nothing matches, the sentence and the filters stay. A problem with the store is not shown as "no matches". |
| TV-SRC-007 | After a change of the sentence or a filter, the results and the labels always belong together. |
| TV-SRC-008 | A search for an order number or an email address never shows an order or a customer. |
| TV-SRC-009 | A product that sold out after the search can still be seen, but the order is refused. |
| TV-SRC-011 | A keyboard for $79.00 matches "up to $79", also when tax makes the order more expensive. |
| TV-SRC-014 | With "wired" chosen as a filter, a search for "wireless keyboards" shows the wired ones, and the label says "Wired". |
| TV-SRC-015 | A new search does not change a filter that the customer chose. |
| TV-SRC-024 | A word such as "comfortable" is never shown as a fact. It must be in the text of the product, or the product does not match. |
| TV-SRC-026 | Every product that fits the filters and the words is in the results. No match is hidden because it is a weak one. |
| TV-SRC-028 | "On sale" shows the label "On sale" and only products whose sale runs now. After the sale ends, they no longer match. |

### Results

| Number | What must be true |
| --- | --- |
| TV-SRC-012 | A product has one card, also when all its options match. |
| TV-SRC-013 | The product opens with the option of the card. |
| TV-SRC-019 | The reason on a card names only features of the option on the card. |
| TV-SRC-020 | After a change of the filters, the price, the option and the reason on a card still belong together. |
| TV-SRC-021 | Sorting changes the order, never the number of results. |
| TV-SRC-022 | Sorted by price, the first page has the cheapest products of all pages. |
| TV-SRC-025 | The card shows the cheapest option that fits. A page has 12 products, and the order is the same each time. |

## What the store does not do

The search knows words, not meanings. These are its limits:

- **No spelling help.** "Keybord" finds nothing.
- **No opinions.** "Cheap" or "comfortable" finds a product only if the word is in its text.
- **No other numbers for features.** Ports, DPI and watts are understood. "Mouse with 20 buttons" is not.

These numbers stay in the list, so that nobody looks for something that is not there.

| Number | What is true |
| --- | --- |
| FR-SRC-004 | There is one way of searching, by words. The AI chat can answer a question about products, but it takes no part in the search. |
| FR-SRC-005 | There is no second way to change to, so no filter can get lost. |
| WF-SRC-002 | There is no step that changes to a simpler search. |
| TV-SRC-004 | The page shows no label for the kind of search. |
| TV-SRC-005 | The search works the same way every time. |
| TV-SRC-010 | There is no measured score for how good the results are. |
| FR-SRC-012 | The store asks no question when a word is not clear. |
| WF-SRC-004 | There is no step to explain a word. The customer changes the sentence. |
| TV-SRC-016 | A word that the store does not know must be in the text of the product. |
| TV-SRC-017 | The page offers no list of possible meanings. |
| TV-SRC-018 | There is no open question that a late answer could change. |
| TV-SRC-023 | "Not" works with features only. "Not black" is not understood. |
| TV-SRC-027 | Visitors do not get products of their own. All see the same list. |

**Next page:** [Checkout and payments](05-checkout-and-payments.md), from the basket to a paid order.
