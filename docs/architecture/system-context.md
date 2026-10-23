# NexShop system context

Version 0.1 | October 2026 | Status: shared outside-context draft; adopted service baseline linked separately, no deployment verified.

## Purpose and boundary

NexShop is one retailer's commerce system for physical tech accessories. Its boundary includes the customer storefront, staff workspace, commerce behavior and isolated demonstration experience. This context shows the people and external systems that interact with NexShop as the outside view alongside the adopted internal service-boundary baseline.

The NexShop box is a logical system boundary, not one application process, database or deployable service. Independently deployable microservices and service-owned data remain the accepted architectural direction; their adopted responsibilities/grouping are recorded in the separate boundary baseline. This context does not define detailed collaboration contracts.

The [architecture principles and design approach](architecture-principles-and-design-approach.md) retains shared DDD and independently deployable microservices, with internal component architecture chosen in each branch under DEC-152. The context remains the outside view; the adopted context/service map is recorded separately, while branch-specific internal design and detailed contracts remain unfinished.

Sources: [project discovery](../project/concept-and-project-discovery.md), [product specification](../business/product-specification.md), [role/interaction coverage](../experience/role-and-interaction-coverage.md) and [decision register](../project/decisions-and-open-questions.md). This diagram summarizes those records and adds no new permission or external integration scope.

## System-context diagram

```mermaid
flowchart LR
    Guest["Guest shopper"] -->|"Browse, search, basket, guest checkout and proved order access"| NexShop
    Customer["Registered customer"] -->|"Own account, purchases and post-purchase cases"| NexShop
    Operations["Operations staff"] -->|"Permitted fulfillment and post-purchase work"| NexShop
    Administrator["Store administrator"] -->|"Permitted management and distinct-identity refund approval"| NexShop
    Visitor["Recruiter / demonstration visitor"] -->|"Isolated sample access, guide and permitted personas"| NexShop
    NexShop["NexShop commerce system"] -->|"Test payment and refund requests"| Payments["External payment test environment"]
    Payments -->|"Verified test payment / refund outcomes"| NexShop
    NexShop -->|"Test delivery quote and shipment / tracking requests"| Shipping["External shipping test environment"]
    Shipping -->|"Available test shipping facts"| NexShop
    NexShop -->|"Normal account, invitation and commerce messages"| Email["External transactional email service"]
    Email -->|"Available sending / delivery evidence"| NexShop
    NexShop -->|"Project, source and delivery-board links"| Repository["Repository and project boards"]
```

Arrows describe logical interactions, not selected APIs, transports, webhook contracts or deployment routes. External test access and application email sending remain subject to verification. A response is authoritative only for the fact it actually proves; a request or accepted send is not automatically a successful payment, dispatch, refund or inbox delivery.

The shipping simulator and demonstration sample inbox belong inside NexShop's logical boundary. They are not live external shipping/email services and cannot establish that an external integration works.

## People and entry points

| Person or access context | Interaction with NexShop | Boundary |
| --- | --- | --- |
| Guest shopper | Browse/search, select variants, prepare a basket, use guest checkout and access an unlinked order through its stored-email proof. | An order reference alone grants no purchase access. A linked order requires its owning account. |
| Registered customer | Normal email/password account journeys, verification/recovery, own purchases/cases, eligible guest-order linking and commerce-email preferences. | Verified email is required before account checkout/linking; account ownership applies to order/case work. |
| Operations staff | Dedicated normal staff sign-in, then permitted packing/fulfillment, inspection, delivery findings, refund preparation and separate resale checks. | Required staff factors and action permissions apply; operations has no general administrator or ordinary-refund approval grant. |
| Store administrator | The same staff workspace and common task screens, plus permitted catalog, prices, stock, promotions, staff access and refund approvals. | Normal staff proof is required; ordinary refunds need an approver different from the preparer. Unspecified lifecycle/override powers remain gaps. |
| Recruiter/demonstration visitor | Login-first sample access or guest browsing, optional guide/free exploration, prepared cases, permitted persona switching, private synthetic messages and own-visit reset. | Demo is a mode using existing roles, not a new permission role. Two customers, one operations persona and two administrators stay in the current visit; no real invitations, global settings or cross-visitor access. |

The customer storefront is separate from one shared staff workspace with role-based sections. Normal staff sign-in is dedicated. Exact screen labels and navigation detail remain in the [screen catalog](../experience/screen-and-navigation-catalog.md); action authority remains in the [permission matrix](../security/role-permission-matrix.md). Deployment ownership and last-administrator recovery are not additional storefront/dashboard roles.

## Responsibilities inside the boundary

| Responsibility | Existing business source |
| --- | --- |
| Product/variant catalog, public discovery and stock availability/reservations | [Catalog/inventory](../domains/catalog-and-inventory.md), [search](../domains/search-and-discovery.md) |
| Basket continuity, reviewed purchase admission, promotions, accepted totals and test-payment reconciliation | [Access/basket](../domains/access-and-identity.md), [checkout/payment](../domains/checkout-and-payments.md) |
| Original-order fulfillment, test/simulated delivery information and delivery-problem investigation | [Shipping/fulfillment](../domains/shipping-and-fulfillment.md) |
| Cancellation, return/inspection, exchange, refund approval and qualified technical compensation | [Cancellation/refunds](../domains/cancellation-and-refunds.md), [returns/exchanges](../domains/returns-and-exchanges.md) |
| Customer/guest/staff authorization, visit isolation, synthetic persona access and audited privileged work | [Identity](../domains/access-and-identity.md), [role permissions](../security/role-permission-matrix.md) |
| Authoritative customer progress, commerce preferences and isolated synthetic notification presentation | [Notifications](../domains/customer-notifications.md) |

These responsibilities summarize the outside-context scope. The business-area catalog organizes documentation; the adopted boundary baseline separately assigns service ownership and cross-area responsibilities. Detailed contracts remain unfinished.

## External systems and evidence limits

| External system | Facts or exchanges | What remains inside NexShop or unverified |
| --- | --- | --- |
| Payment test environment | Test payment/refund requests and verified outcomes for reconciliation. | NexShop owns purchase eligibility, accepted money history, refund proposal/approval and duplicate protection. Provider success cannot create stock or waive policy. Account/API delivery and hosted integration remain unverified. |
| Shipping test environment | Available test rates/services and supported test shipment/tracking facts. | NexShop owns permitted destinations, accepted delivery choice/address, packing/handover meaning and investigation/remedy decisions. Test labels are not postage. A clearly labeled internal simulator is the fallback; no live label purchase or real delivery. |
| Transactional email service | Normal customer verification/recovery, staff invitation and commerce messages, with actual available sending/delivery evidence. | NexShop owns proof purpose/expiry, preferences, recipient/ownership checks and actual business state. Demo personas use the private synthetic inbox instead. One editor test is partial evidence, not application integration or sustained free delivery suitability. |
| Repository and project boards | Source, documentation and delivery references reached through project links. | These are engineering/recruiter resources, not commerce data authorities. They remain private until the reviewed recruiter-ready release; no live demo is established by a repository link. |

Concrete technology/provider candidates and account observations belong to the [implementation profile](https://github.com/tengtium-tech/NexShop/blob/nexshop-react-csharp/docs/implementation/implementation-profile.md). This context selects no provider, resource footprint, region or hosting topology. All dependencies remain subject to the strict $0/no-card requirements; free-limit suspension is accepted and deployment proof remains deferred.

## Trust and data boundaries

- Client inputs, displayed credentials, role selectors and stale screens cannot establish authority. The system must check the eligible identity, owner/visit scope, action and current business state.
- Shared demo membership does not expose another customer's purchase, and role switching does not change a refund proposal's preparer identity. Normal customer proofs never appear in the sample inbox.
- External evidence must be validated and reconciled before consequential state changes. Unknown outcomes remain unknown until resolved; repeated messages/requests cannot duplicate stock, orders or money effects.
- Future services own their private data. Shared hosting never grants direct access to another service's private records; supported owner-controlled contracts are required.
- JSON is the selected service exchange format and UBL 2.4 the semantic reference for applicable commerce concepts. Exact field mappings, schemas and validation belong to later shared data/contract design; no UBL-document conformance is claimed here.

The [bounded-context and service-boundary baseline](bounded-contexts-and-service-boundaries.md) records the adopted inside view: context/service grouping, authoritative facts and journey handoffs under DEC-153 through DEC-155. Detailed contracts remain unfinished; this context diagram does not select a provider/resource topology.

The [checkout/payment collaboration draft](checkout-and-payment-collaboration.md) expands the adopted inside view for BW-006. Its logical sequences do not change this outside-context view or establish provider/deployment verification.

The [complete shared architecture draft](README.md) now supplies the component, model, collaboration, reliability, trust and operational views. The [completion review](architecture-review-and-completion.md) records what is written versus accepted, implemented or measured. The following items remain review/contract/verification work rather than missing overview documents.

## Remaining architecture work

1. Refine the adopted service responsibilities and ownership into detailed invariants, models and contracts using the domains and workflows.
2. Specify allowed dependencies, immediate versus asynchronous collaboration and coordination ownership for normal, failed and uncertain outcomes.
3. Produce cross-service sequences/recovery designs and connect them to shared identity, audit, security, data and contract specifications.
4. Review unresolved workflow/permission/screen gaps before treating architecture or prototype inputs as complete. Preserve the [documentation-before-coding gate](../experience/role-and-interaction-coverage.md#review-gate-and-next-work) under DEC-150.

The context draft is a starting view for review. It does not by itself establish completed boundary contracts, security/technical specifications, a working prototype, executed application tests or verified deployment.
