# Request coverage

Version 1.0 | December 2026 | Status: first version.

This page connects every [request](../07-data-and-contracts/requests.md) of the store with the workflows that use it and the test cases that describe it. Use it to find what to check again after a change.

**What it does not say.** A test case tells what must be true. It is not a test result, and a row here does not mean that an automatic test runs. The connection was made by hand, by reading both sides. The [test strategy](../10-testing/test-strategy.md) says what the automatic tests do.

"None" means that no written test case names this request. An automatic test can still use it. The [last section](#requests-without-a-test-case) shows this.

## Ordering

| Request | Workflows | Test cases |
| --- | --- | --- |
| `GET /catalog` | BW-004 | TV-CAT-001, TV-CAT-004, TV-CAT-005, TV-SRC-028 |
| `GET /catalog/search` | BW-013 | TV-NTF-017 |
| `GET /products` | BW-004, BW-005 | TV-CAT-005, TV-INV-005 |
| `GET /coupon-offers` | BW-006 | TV-CHK-057 |
| `GET /free-delivery` | BW-006 | TV-CHK-055 |
| `POST /coupon-checks` | BW-006 | TV-CHK-022, TV-CHK-025 |
| `POST /purchases` | BW-006 | TV-CHK-002, TV-CHK-003, TV-CHK-005, TV-CHK-007, TV-INV-001 |
| `POST /orders/{id}/payment` | BW-006 | TV-CHK-006, TV-CHK-030 |
| `GET /orders` | BW-007 | TV-CHK-047 |
| `GET /orders/{id}` | BW-006, BW-007 | TV-ACC-033, TV-CHK-042, TV-CHK-044 |
| `POST /orders/{id}/receipt-confirmation` | BW-007 | TV-CHK-043, TV-RET-025 |
| `GET /order-settings`, `PUT /order-settings` | BW-008 | None |
| `POST /orders/{id}/cancellations` | BW-008 | TV-CAN-001, TV-CAN-003, TV-CAN-008, TV-CAN-009 |
| `POST /orders/{id}/after-sales-cases` | BW-009, BW-010 | TV-RET-002, TV-RET-005, TV-RET-006, TV-RET-015, TV-RET-022, TV-EXC-001 |
| `POST /orders/{id}/after-sales-cases/{caseId}/drop-off` | BW-009 | TV-RET-027 |
| `POST /orders/{id}/after-sales-cases/{caseId}/quote` | BW-010 | TV-EXC-005, TV-EXC-017, TV-EXC-020 |
| `POST /orders/{id}/after-sales-cases/{caseId}/quote/acceptance` | BW-010 | TV-EXC-006, TV-EXC-007, TV-EXC-020, TV-EXC-022 |
| `POST /orders/{id}/delivery-remedies` | BW-011 | TV-SHP-014, TV-SHP-015, TV-SHP-017 |
| `GET /orders/{id}/remedies` | BW-010, BW-011 | TV-EXC-021 |
| `GET /store-overview` | BW-003 | TV-ACC-063, TV-ACC-068, TV-INV-015 |
| `GET /order-lookup` | BW-003 | TV-CHK-041, TV-CHK-045 |
| `GET /customers`, `GET /customers/{id}` | BW-003 | TV-CHK-051 |
| `GET /cancellation-reviews`, `POST /cancellations/{id}/decision` | BW-008 | TV-CAN-002, TV-CAN-004 |
| `GET /after-sales-cases`, `POST /after-sales-cases/{id}/steps` | BW-009, BW-010 | TV-RET-004, TV-RET-014, TV-RET-020, TV-RET-024, TV-INV-012 |
| `POST /after-sales-cases/{id}/warehouse` | BW-009 | TV-RET-029 |
| `POST /after-sales-cases/{id}/replacement` | BW-009 | TV-RET-030 |
| `GET /refund-candidates` | BW-012 | TV-CAN-005 |
| `GET /courier/pickups`, `POST /courier/pickups/{id}/collection` | BW-009 | TV-RET-028 |
| `GET /stock` | BW-003 | TV-INV-013 |
| `GET /stock-movements` | BW-003 | TV-INV-016 |
| `POST /stock/{sku}/receipts`, `POST /stock/{sku}/counts` | BW-003 | TV-INV-014 |
| `GET /warehouses`, `POST /warehouses`, `PUT /warehouses/{id}`, `DELETE /warehouses/{id}` | BW-003 | TV-RET-029 |
| `GET /sales`, `POST /sales`, `POST /sales/{id}/end` | BW-003 | TV-CHK-052, TV-CHK-053, TV-CHK-054 |
| `GET /coupons`, `POST /coupons` | BW-003 | TV-CHK-023 |
| `PUT /coupons/{id}` | BW-003 | TV-CHK-023, TV-CHK-038 |
| `POST /coupons/{id}/end` | BW-003 | TV-CHK-023, TV-CHK-037 |
| `GET /free-delivery/offers`, `POST /free-delivery/offers` | BW-003 | TV-CHK-055 |
| `GET /order-details/{id}`, `GET /replacement-details/{id}` | BW-007, BW-013 | TV-SHP-011, TV-SHP-029 |
| `POST /order-references` | BW-012 | None |
| `GET /refund-eligibility/{kind}/{id}` | BW-012 | TV-RFD-003, TV-RFD-009 |

## Payments

| Request | Workflows | Test cases |
| --- | --- | --- |
| `POST /payments` | BW-006 | TV-CHK-005, TV-CHK-006 |
| `GET /payments/{id}` | BW-006 | TV-CHK-015 |
| `POST /payments/{id}/refunds` | BW-012 | TV-RFD-001, TV-RFD-003 |
| `POST /payment-providers` | BW-006 | TV-CHK-050 |
| `GET /payment-gateways/current` | BW-013 | None |
| `GET /refund-prepared/{kind}/{id}` | BW-012 | None |
| `GET /refund-proposals`, `POST /refund-proposals` | BW-012 | TV-ACC-029, TV-RFD-004 |
| `POST /refund-proposals/{id}/decision` | BW-012 | TV-ACC-012, TV-ACC-014, TV-CHK-011 |
| `POST /paid-with` | BW-003 | TV-CHK-050 |
| `GET /disputes` | BW-012 | None |
| `POST /disputes/{id}/tracking` | BW-012 | None |
| `POST /disputes/{id}/refund`, `POST /disputes/{id}/refund/decision` | BW-012 | None |
| `GET /money-ledger` | BW-003 | TV-CHK-058 |
| `GET /payment-gateways`, `POST /payment-gateways/switches` | BW-003 | TV-CHK-048 |
| `POST /provider-callbacks/{provider}` | BW-006, BW-012 | TV-CHK-014, TV-CHK-039 |

## Access

| Request | Workflows | Test cases |
| --- | --- | --- |
| `GET /sessions/current` | BW-002, BW-003 | TV-ACC-052 |
| `DELETE /sessions/{kind}` | BW-002 | TV-ACC-059, TV-ACC-066 |
| `POST /staff-sessions` | BW-001, BW-003 | TV-ACC-051, TV-ACC-073 |
| `GET /staff-sign-in-options` | BW-001, BW-003 | TV-ACC-051 |
| `GET /staff-sign-in`, `GET /staff-sign-in-result` | BW-003 | TV-ACC-020, TV-ACC-073 |
| `GET /saved-addresses`, `POST /saved-addresses` | BW-002 | TV-ACC-061, TV-ACC-069 |
| `PATCH /saved-addresses/{id}` | BW-002 | TV-ACC-061, TV-ACC-067 |
| `DELETE /saved-addresses/{id}` | BW-002 | TV-ACC-061, TV-ACC-067 |
| `GET /staff-members` | BW-003 | TV-ACC-062 |
| `POST /session-checks` | BW-002, BW-003 | TV-ACC-004, TV-ACC-059 |
| `POST /customer-accounts` | BW-003 | TV-CHK-051 |

## Fulfillment

| Request | Workflows | Test cases |
| --- | --- | --- |
| `POST /delivery-quotes` | BW-006 | TV-SHP-003, TV-SHP-010, TV-SHP-028 |
| `GET /orders/{orderId}/tracking`, `GET /orders/{orderId}/tracking/{parcel}` | BW-007 | None |
| `POST /orders/{orderId}/non-delivery-reports` | BW-011 | TV-SHP-013, TV-SHP-015, TV-SHP-018, TV-SHP-020, TV-SHP-025 |
| `GET /orders/{orderId}/investigations` | BW-011 | TV-SHP-019 |
| `GET /fulfillment-orders` | BW-007 | TV-SHP-005 |
| `POST /fulfillment-orders/{id}/packing` | BW-007 | TV-SHP-006 |
| `POST /fulfillment-orders/{id}/shipments` | BW-007 | TV-SHP-012 |
| `POST /fulfillment-orders/{id}/handover` | BW-007 | TV-SHP-012, TV-INV-013 |
| `POST /fulfillment-orders/{id}/simulated-delivery` | BW-007 | None |
| `GET /investigations`, `POST /investigations/{id}/finding` | BW-011 | TV-ACC-028, TV-SHP-021 |
| `GET /shipper-counts` | BW-003 | None |
| `GET /delivery-providers`, `PUT /delivery-providers/default` | BW-003 | None |
| `GET /courier/parcels` | BW-007 | TV-ACC-074, TV-SHP-031 |
| `POST /courier/parcels/{id}/acceptance` | BW-007 | TV-SHP-030 |
| `POST /courier/parcels/{id}/pickup`, `POST /courier/parcels/{id}/delivery` | BW-007 | TV-SHP-030 |
| `POST /courier/parcels/{id}/failed-attempts` | BW-007 | TV-SHP-031 |
| `POST /orders/{orderId}/remaining-units` | BW-008 | TV-SHP-006, TV-SHP-011, TV-CAN-004 |
| `GET /orders/{orderId}/shipper` | BW-009 | TV-RET-028 |
| `GET /orders/{orderId}/sent-parcels` | BW-012 | None |
| `GET /investigations/{id}/facts` | BW-011 | TV-SHP-013 |
| `GET /shippers/{shipper}/orders` | BW-013 | TV-NTF-020 |
| `POST /delivery-callbacks/{provider}` | BW-007 | TV-SHP-027 |

## Notifications

| Request | Workflows | Test cases |
| --- | --- | --- |
| `GET /chat` | BW-013 | None |
| `POST /chat/questions` | BW-013 | TV-NTF-016, TV-NTF-017, TV-NTF-018, TV-NTF-019 |
| `POST /staff-chat/questions` | BW-013 | None |
| `GET /chats`, `GET /chats/{id}` | BW-013 | None |
| `GET /courier/chat-questions` | BW-013 | TV-NTF-020 |
| `GET /commerce-preference`, `PUT /commerce-preference` | BW-013 | TV-NTF-008, TV-NTF-010, TV-NTF-011 |
| `GET /message-services`, `POST /message-services/switches` | BW-003, BW-013 | TV-NTF-014, TV-NTF-015 |
| `POST /message-services/{kind}/{id}/tries` | BW-013 | TV-NTF-015 |
| `GET /sample-data`, `POST /sample-data/resets` | BW-001 | TV-ACC-027 |
| `POST /confidential-deliveries` | BW-002 | None |

## Requests without a test case

| Request | What it is for | In an automatic test |
| --- | --- | --- |
| `GET /order-settings`, `PUT /order-settings` | A customer chooses what happens when an item is missing. See scenario [AS-040](../10-testing/acceptance-scenarios.md#cancellations-returns-and-exchanges) | Yes |
| `POST /order-references` | Gives the order numbers for lists | Not by itself |
| `GET /payment-gateways/current` | Gives the name of the payment gateway to the AI chat | No |
| `GET /refund-prepared/{kind}/{id}` | Tells if a refund was prepared, so that nobody also gets a replacement | Yes, as a part of a replacement |
| `GET /disputes` | Shows what the payment gateway reported | Yes |
| `POST /disputes/{id}/tracking` | Sends the tracking number as proof | Partly: the message to each gateway, and the refusal without a parcel |
| `POST /disputes/{id}/refund`, `POST /disputes/{id}/refund/decision` | Gives the disputed money back | Partly: the message to each gateway, and that one person cannot do it alone |
| `GET /orders/{orderId}/sent-parcels` | Gives the tracking numbers for a dispute | Partly: an order without a sent parcel |
| `GET /orders/{orderId}/tracking`, `GET /orders/{orderId}/tracking/{parcel}` | Shows the steps of a parcel | Partly: who may see it |
| `POST /fulfillment-orders/{id}/simulated-delivery` | Delivers a parcel of the stand-in shipper | Yes. It exists only while the tests run |
| `GET /shipper-counts` | Counts the parcels for the dashboard | Yes |
| `GET /delivery-providers`, `PUT /delivery-providers/default` | Shows and changes the shipper that is chosen first | Yes |
| `POST /staff-chat/questions` | Staff ask the AI chat | Partly: the answers and what each role may see, with a prepared AI answer |
| `GET /chat`, `GET /chats`, `GET /chats/{id}` | Show the questions to the AI chat | No |
| `POST /confidential-deliveries` | Sends a code, only with the password sign-in on a developer's computer | Yes |

The requests that [every service has](../07-data-and-contracts/requests.md#in-every-service) are not in these tables, because they do not belong to one workflow.

**Back to:** [Traceability](README.md).
