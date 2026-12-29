# Data and contracts

Version 1.0 | December 2026 | Status: first version.

NexShop has five services. They ask each other questions, send each other events, and talk to outside companies. This folder writes down what is in those messages, and what each service saves. It is for the person who builds a page, changes a service or connects a new company.

## The pages

| Page | It answers |
| --- | --- |
| [Common rules](common-rules.md) | How do we write money, time and numbers? What happens when a request comes twice, or is refused? |
| [Requests](requests.md) | What can I ask each service, what do I send, and what comes back? |
| [Events](events.md) | Which 14 events do the services send, and what is in them? |
| [Records](records.md) | What does each service save, field by field? |
| [Outside companies](outside-companies.md) | What do we send to payment, shipping, email, text and AI services, and what do we read back? |

The folder also has the [product catalog](seed/catalog.json) of the sample store: 24 products in six categories.

## Three kinds of messages

| Kind | When it is used | Example |
| --- | --- | --- |
| **Request** | Somebody needs the answer now | The checkout page places an order |
| **Event** | Something happened, and other services may want to know | A payment is verified |
| **Outside message** | A company outside NexShop does a part of the work | A payment gateway takes the money |

The rule behind them: each fact has one owner. Only Payments can say that money arrived, and only Fulfillment can say where a parcel is. The [ownership table](../06-architecture/bounded-contexts-and-service-boundaries.md#who-owns-which-fact) lists who owns what.

## Related pages

- The [service pages](../06-architecture/services/README.md) say what each service decides and protects.
- [Messaging and recovery](../06-architecture/messaging-reliability-and-recovery.md) shows how an event is saved, sent and repeated.
- [Privacy and data lifecycle](../09-security/privacy-and-data-lifecycle.md) covers personal data.

**Next page:** [Common rules](common-rules.md).
