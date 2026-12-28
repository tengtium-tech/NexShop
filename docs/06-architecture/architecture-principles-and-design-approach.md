# Architecture principles and design approach

Version 0.1 | October 2026 | Status: shared DDD principles retained; internal architecture belongs to implementation branches under DEC-152; detailed domain/service designs remain to be completed and reviewed.

## Decision and scope

Domain-driven design (DDD) applies to every NexShop implementation branch to guide business language, model boundaries and rules. Each branch chooses the internal architecture of its components, including Clean Architecture, vertical slices, minimal organization or modules where appropriate. These choices may be combined and need not be uniform across components. DEC-152 supersedes the shared Clean Architecture mandate in DEC-151 while retaining DDD.

The shared requirements cover business meaning, boundaries, behavior and ownership; no internal layering or universal source-dependency rule is mandated. Independently deployable microservices and explicit data ownership remain confirmed. Modules inside a service are permitted; replacing the whole system with a modular monolith is outside this decision. The [system context](system-context.md), [business-area catalog](../03-domains/domain-catalog.md) and [business workflows](../04-workflows/journeys/README.md) supply the starting scope; they do not select the final service count, aggregates or deployment topology.

## Architectural views and their roles

| View | Question it answers | NexShop status |
| --- | --- | --- |
| System context | Who uses NexShop and which external systems interact with it? | [Context draft](system-context.md) exists for review. |
| Strategic domain design | Which business language/models belong together, and how do their boundaries relate? | DDD approach adopted; bounded contexts and context relationships remain design work. |
| Service responsibilities and ownership | Which independently deployable service owns each responsibility and authoritative record? | Context/service grouping and authoritative ownership adopted under DEC-153 through DEC-155; aggregate/invariant and contract detail remains unfinished. |
| Internal component architecture | How is each component organized, and how are its rules, dependencies and integrations verified? | Each branch selects and records suitable patterns; no shared Clean Architecture mandate or default component pattern. |
| Collaboration and recovery | Who coordinates cross-boundary work, and what happens after failure or uncertainty? | Business policies exist; detailed coordination, message/API and recovery contracts remain open. |
| Concrete implementation/deployment | Which runtime, packages, resources and release configuration implement those decisions? | Owned by each implementation branch; application code and hosting proof remain pending. |

## Shared principles

| ID | Principle | Required application and later verification |
| --- | --- | --- |
| ARC-001 | Model the business before choosing service placement | Use the accepted roles, workflows, rules and business vocabulary to justify boundaries. Do not turn each documentation folder, screen or table into a microservice automatically. Review the ownership/context map before claiming final decomposition. |
| ARC-002 | Make business language and context boundaries explicit | Define each bounded context's language, responsibility, exclusions and relationships. Distinguish similarly named concepts when their meanings differ, and document the mapping used at a boundary. Shared specifications preserve agreed meanings across implementation branches. |
| ARC-003 | Assign authoritative ownership and protect invariants | Identify who owns a business record and which changes must remain consistent together. Aggregate/invariant choices require explicit design; a pure domain check alone does not prove competing writes are safe. Later persistence/concurrency verification must demonstrate the same rules. |
| ARC-004 | Make internal architecture an explicit branch decision | Record the selected approach for each component, its rationale, relevant dependencies and planned verification. Clean Architecture, vertical slices, minimal organization and modular internals are options, not mandatory layers. Preserve shared business and ownership requirements with whichever approach is chosen. |
| ARC-005 | Keep business decisions authoritative | Identify where each authorized action, invariant and outcome is enforced. Screens and integrations cannot invent eligibility, approval exceptions or completion. Branches may organize enforcement through domain objects, use-case handlers, feature slices or simpler structures as justified by the responsibility. |
| ARC-006 | Specify integration responsibilities and failure handling | Explain how storage, messaging and external-provider interactions preserve accepted business outcomes and support verification. Ports/adapters and inward source dependencies are available design choices; they are required only where the branch adopts them, not a universal shared template. |
| ARC-007 | Preserve service-owned data and explicit cross-service contracts | Services use supported owner-controlled contracts rather than reading/writing another service's private records. Shared hosting does not merge credentials or ownership. Service collaboration cannot depend on importing another service's internal aggregate implementation. |
| ARC-008 | Separate local consistency from distributed outcomes | Do not assume one database transaction across independently owned services. Design authoritative admission, outcome reconciliation, duplicate protection and qualifying compensation for cross-boundary workflows. This principle does not yet select a universal orchestration/choreography mechanism. |
| ARC-009 | Keep domain facts distinct from integration and storage representations | Name domain events/facts by their business meaning. Public integration messages, JSON contracts, provider payloads and persistence representations are mapped explicitly and evolve under their own compatibility rules. A domain event is not automatically a published contract. |
| ARC-010 | Apply patterns proportionately | Use entities, value concepts, aggregates, domain services and repositories where their business responsibility justifies them. Simple projections, read queries and adapters do not require artificial rich aggregates or an identical multi-project layout. Their ownership, authorization and applicable rules still apply. |
| ARC-011 | Preserve the same business behavior across branches | Branches may change language, tooling and internal organization while retaining accepted rules, ownership, contracts and outcomes. Document component choices and verify applicable common acceptance scenarios later. Shared design does not mandate a single shared domain-code package or identical layers. |
| ARC-012 | Keep evidence and completion boundaries explicit | Complete and review required specifications before application coding under DEC-150. Architecture diagrams, chosen patterns and folder structures do not prove implemented isolation, reliable messaging, passing tests or free hosting. Preserve the $0/no-card constraint and deferred deployment proof. |

## Domain-driven design in NexShop

The conceptual reference is Eric Evans's [Domain-Driven Design Reference](https://www.domainlanguage.com/wp-content/uploads/2016/05/DDD_Reference_2015-03.pdf): explicit business language and model contexts, with modeling building blocks chosen for the domain. The following is NexShop's application of the adopted approach.

### Strategic design before deployment boundaries

Treat the ten documentation areas as business concerns; their count does not determine the service count. The adopted baseline separately maps twelve contexts to ten service responsibilities. Refine each context's purpose, language, authoritative business facts, dependencies and exclusions, and preserve the rationale for its deployment boundary. Context relationships and service deployment are related decisions rather than interchangeable labels.

For example, a basket records shopping intent, an accepted purchase records reviewed terms, and payment records describe financial outcomes. Sharing a variant reference does not make their lifecycles or authority identical. Catalog price changes cannot rewrite an accepted order, and a provider payment outcome cannot create stock or waive refund policy. These distinctions come from the existing business rules; context/service assignments are now adopted in the boundary baseline; detailed aggregates and contracts remain open.

### Tactical modeling where it protects business behavior

When a responsibility has meaningful identity, lifecycle or invariants, document the entities, value concepts, aggregate boundary, allowed operations and relevant business facts. Explain what must be consistent locally and what requires coordination with another owner. Use domain services only for business policy that does not naturally belong to the selected entity/value concepts; application coordination remains a use-case concern.

Candidate value concepts include monetary amount/currency or quantity/unit, but exact models, precision, rounding and UBL mappings remain later shared design. No class, schema, table or generic repository catalog is selected by these examples. Read-only search views need not reuse a transactional aggregate or expose its internal representation.

## Branch-owned component architecture

Choose internal patterns in the implementation branch after the component's responsibility is understood. Clean Architecture is language-independent; making it optional allows each component to use an approach proportionate to its needs. DDD supplies business modeling guidance rather than a fixed folder structure.

| Option | Meaning and possible application | Branch decision to record |
| --- | --- | --- |
| Clean Architecture | Keep business policy inside source-dependency boundaries, with technical mechanisms outside. May suit components with substantial business rules and external integrations. | Define logical roles, permitted dependencies and how the dependency rule will be verified. |
| Vertical slices | Organize related work by feature/use case rather than requiring every feature to pass through identical layers. For example, a refund-proposal slice groups the behavior needed for that task. | Define slice boundaries, shared rule ownership and the checks that prevent policy duplication. |
| Minimal organization | Use a small, direct structure for a simple responsibility, such as a read projection, without adding layers solely for consistency with other components. This is not a named framework requirement. | Explain how applicable ownership, permissions, correctness and verification remain explicit. |
| Modular internals | Group responsibilities into modules inside a service where that improves clarity. Internal modules are not automatically separate services. | Record module boundaries and interactions while retaining the service's independently deployable boundary and private data ownership. |

These options address different concerns and may be combined where their rules are compatible. For example, feature slices can retain a separate business model and inward dependencies when a branch deliberately selects both. A modular monolith describes a single deployment containing modules; it is not a replacement for NexShop's confirmed microservices structure. The accepted scope here is modular organization within services.

The conceptual reference for feature-oriented organization is Jimmy Bogard's [Vertical Slice Architecture](https://www.jimmybogard.com/vertical-slice-architecture/). It is an option reference, not adoption of every pattern or tool in that article.

For each component, the branch record must identify its responsibility, selected pattern or compatible combination, rationale/tradeoffs, code/dependency organization, data/contract implications and planned checks. Distinguish proposed choices from reviewed decisions and implemented evidence. No pattern is automatically assigned to the first implementation branch by this shared document.

## Clean Architecture dependency rule

The conceptual reference is Robert C. Martin's [The Clean Architecture](https://blog.cleancoder.com/uncle-bob/2012/08/13/the-clean-architecture.html): source dependencies point toward higher-level policy, with external mechanisms outside the business core. The following is an optional example for components whose branch selects Clean Architecture. Its dependency roles and restrictions do not apply automatically to other component designs.

```mermaid
flowchart TD
    Wiring["Outer composition / runtime wiring"] --> Entry["Presentation and inbound adapters"]
    Wiring --> Adapters["Persistence, provider and message adapters"]
    Wiring --> Application["Application use cases and inner-owned ports"]
    Entry --> Application
    Adapters --> Application
    Application --> Domain["Domain model and business rules"]
    Adapters -->|"Where the domain owns the needed contract"| Domain
```

For this optional Clean Architecture example, the arrows describe **source-code dependencies**, not the runtime order of calls or network topology. An application use case can call a port it owns, while outer wiring supplies a concrete adapter. The port belongs with the inner responsibility that needs it; an infrastructure implementation depends on that contract rather than requiring the inner code to import the provider/storage library.

| Logical responsibility | Owns | Must not own or depend on |
| --- | --- | --- |
| Domain | Business meaning, rules, invariants and the model's permitted behavior; domain-owned contracts when justified. | UI navigation, HTTP handlers, database-driver records, broker clients or payment/shipping provider payloads. |
| Application | Use cases, action/ownership checks at the application boundary, coordination and inner-defined ports/results. | Concrete storage/provider frameworks or business rules duplicated as adapter-specific exceptions. |
| Presentation/inbound adapters | Translate authorized input into a use-case request and translate its outcome for the interface or incoming integration. | Alternative approval rules, caller-supplied assertions of payment success or authority inferred solely from visible menus. |
| Infrastructure/outbound adapters | Implement storage, messaging and external-provider ports, including the technical checks needed to obtain valid evidence. | Redefining eligibility, changing accepted amounts, inventing completion or bypassing inner policy on an integration error. |
| Composition | Choose and wire branch-specific implementations and runtime configuration outside the inner policy. | Making business code locate/import a concrete provider or read deployment secrets directly. |

In a component that adopts this example, logical roles may share a project/package where source dependencies remain correct. This is not a browser-to-backend class dependency diagram: the [customer/staff interfaces](../05-experience/screen-and-navigation-catalog.md) communicate through later service contracts, and the backend remains authoritative for identity, ownership and consequential actions. Client validation improves the experience but cannot substitute for the owning business checks.

## Domain models and exchange contracts

DDD model boundaries and the UBL 2.4 semantic reference must be reconciled explicitly. A context may have its own internal representation while preserving agreed meanings at its boundary. JSON is the selected service exchange format; it does not require exposing domain entities directly or using transport/provider records as inner business types.

The [shared data/contract work](../07-data-and-contracts/README.md) must define applicable UBL concept mappings, identifiers, units/currency, constraints, errors and compatibility. Persistence columns and adapter mappings belong to their later designs. Domain facts become integration messages only through explicitly designed publication/versioning rules; no event schema or delivery guarantee is introduced here. Shared contract meaning does not grant direct cross-service database access.

## Applying the principles to existing workflows

| Existing behavior | Responsibility to preserve during design |
| --- | --- |
| [BW-006: checkout/payment](../04-workflows/journeys/bw-006.md) | The reviewed purchase and authoritative stock/promotion owners determine admission. The use case coordinates the accepted outcome and recovery; payment adapters provide verified test evidence. Timeout is not a new charge authorization. Service responsibilities are adopted in the boundary baseline; exact aggregate and coordination protocols remain open. |
| [BW-008: cancellation](../04-workflows/journeys/bw-008.md) | Eligibility uses authoritative packing/dispatch state and eligible quantities. The screen or persistence adapter cannot extend the cutoff, while cancelled units and refund completion remain different outcomes. |
| [BW-012: ordinary refund](../04-workflows/journeys/bw-012.md) | Preserve proposal/preparer/approver identity and authorized terms independently of a particular UI or provider. A different administrator authorizes the proposal; external execution/reconciliation never turns approval into assumed financial success. |
| [BW-009/010: return and exchange](../04-workflows/journeys/README.md) | Inspection, saleability, replacement stock, extra payment and difference-refund approval retain their separate owners/guards. Passing inspection does not automatically restock, pay a refund or dispatch a replacement. |
| [BW-004: discovery](../04-workflows/journeys/bw-004.md) | A proportionate query/read design may serve catalog-backed matches without inventing aggregate complexity. Hard filters, variant price basis and honest fallback remain business requirements in every implementation. |

The [bounded-context and service-boundary baseline](bounded-contexts-and-service-boundaries.md) records the context/service map, ownership and workflow coordination adopted under DEC-153 through DEC-155. It completes baseline selection while final aggregates, complete contracts and deployment feasibility remain unfinished.

The [checkout/payment collaboration draft](checkout-and-payment-collaboration.md) applies the adopted ownership to admission, settlement, decline, expiry and eligible late recovery. Its logical interactions leave transports, contract schemas and branch component patterns to their own designs.

The [architecture completion review](architecture-review-and-completion.md) now records the complete first architecture draft: components, conceptual model/invariants, all principal collaborations, reliability, trust and operational qualities. The designs remain subject to review and their explicit business/contract/evidence dependencies.

## Required next designs and verification

1. Use the context/service responsibility and data-ownership map adopted under DEC-153 through DEC-155; refine its model language and invariant boundaries. Resolve relevant business/permission gaps from the [interaction gap register](../05-experience/role-and-interaction-coverage.md#remaining-specification-gaps) rather than letting architecture invent policy.
2. Define the selected aggregate/invariant and authoritative update boundaries, followed by shared business/data meanings and API/event/recovery contracts. Write normal, denied, duplicate, competing, failed and uncertain outcomes where they affect accepted behavior.
3. Record each branch's selected component architecture and rationale, including how rules, dependencies and integrations are organized. Use the roles and checks appropriate to that choice; only components selecting Clean Architecture need to demonstrate its specific inward dependency rule.
4. Plan business-rule, use-case/permission, integration/contract and actual competing-request/recovery verification using boundaries appropriate to the selected approach. Add architecture/dependency checks where the branch decision calls for them. Neither a pattern label nor a static dependency pass proves commercial correctness.
5. Keep implementation and deployment evidence separate from these planned checks. The current work is documentation; no application source, API schema, database migration or architecture enforcement has been implemented by this decision.

The service responsibility baseline is adopted and shared model/collaboration drafts are now written. Review those designs, complete downstream models/contracts and select branch-specific layouts before implementation. Event sourcing, a universal command/query split, a particular cross-service coordinator and additional pattern catalogs are not selected by adopting DDD or listing internal architecture options.
