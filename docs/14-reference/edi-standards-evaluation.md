# Where the business words come from

Version 1.0 | December 2026 | Status: first version.

Companies have sent orders and invoices to each other by computer for many years. For this, they need standards that say exactly what an order, a line or an amount is. NexShop takes the meaning of its business words from one of them: **UBL 2.4**.

## Why use a standard for words

"Order", "item" and "amount" sound simple, but two teams can mean different things. Is the amount of a line before or after the discount? Is an order still an order when nobody paid? A public standard already has careful answers, and other developers can look them up.

## Three standards compared

| Standard | What it is | Free to use? | Fits NexShop? |
| --- | --- | --- | --- |
| [X12](https://x12.org/products/transaction-sets) | Numbered messages, for example 850 for an order and 856 for a parcel that is on its way | No. A license for developers has a [yearly fee](https://x12.org/products/licensing-program) | No. The project must cost nothing |
| [UN/EDIFACT](https://unece.org/trade/uncefact/introducing-unedifact) | Messages from the United Nations with short codes, for example ORDERS and INVOIC | The lists of messages are public | Less. It is made for sending messages, and its codes are hard to read |
| [UBL 2.4](https://docs.oasis-open.org/ubl/os-UBL-2.4/UBL-2.4.html) | Business documents with full English names, such as Order and Item, and a definition for each part | Yes. It is public | **Yes.** The words are clear and can be used without the documents |

## The words side by side

| In NexShop | In UBL 2.4 | The same? |
| --- | --- | --- |
| Order | Order: a document to order goods and services | Nearly. In NexShop, an order is also the record that follows the purchase until the delivery |
| Order line | Order Line, with a Line Item | Yes |
| Product and option | Item | Nearly. UBL has one item. NexShop has a product with options, and the option is what the customer buys |
| Code of an option (`sku`) | The seller's identification of an item | Yes |
| Quantity | Quantity, with a unit such as box or kilogram | Nearly. NexShop always counts pieces |
| Price | Price Amount: the price of one unit | Yes, without tax |
| Discount | Allowance Charge: one part for discounts and for extra costs | Nearly. NexShop has only discounts, and keeps the coupon and the free delivery apart |
| Tax | Tax Total | Nearly. NexShop has one sample tax |
| Total to pay | Payable Amount | Yes |
| Cancellation | Order Cancellation: stops the whole order | **No.** In NexShop, a customer can also cancel one item or some units |
| Parcel | Shipment, with packages in it | Nearly. In NexShop, an order has one parcel, and a replacement has its own |
| Tracking number | Tracking ID of a delivery | Yes |
| Refund | Credit Note: says that the customer gets money back | **No.** A refund in NexShop is the money itself, and the payment gateway confirms it |

## What NexShop does not do with it

- **It does not read or send UBL documents.** The services send [their own events and requests](../07-data-and-contracts/README.md) as JSON.
- **It does not claim to conform to UBL.** For that, complete documents would have to follow all rules of the standard.
- **It is not connected to other companies through such a standard.** Payment gateways and shippers have [their own messages](../07-data-and-contracts/outside-companies.md).
- **No automatic test compares the words.** The table above was made from the published definitions of UBL 2.4.

The rule behind this page is [BR-046](../02-business/04-business-rules.md), and the requirement is FR-DAT-001 in the [product specification](../02-business/01-product-specification.md#the-words-the-store-uses).

**Back to:** [All documents](../README.md).
