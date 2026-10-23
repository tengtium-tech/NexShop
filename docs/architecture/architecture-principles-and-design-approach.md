# Architecture principles and design approach

Version 0.1 | October 2026 | Status: shared DDD and Clean Architecture principles adopted under DEC-151; detailed domain/service designs remain to be completed and reviewed.

## Decision and scope

Domain-driven design (DDD) and Clean Architecture principles apply to every NexShop implementation branch. DDD guides business language, model boundaries and rules. Clean Architecture keeps business rules and use cases independent of presentation, persistence, frameworks and external providers. Branches may use different folders, packages and tools; simpler components need only the separation their responsibilities require.

This is a shared design requirement, not a framework, uniform project template or finalized domain model. Independently deployable microservices and explicit data ownership remain confirmed. The [system context](system-context.md), [business-area catalog](../domains/domain-catalog.md) and [business workflows](../workflows/journeys/README.md) supply the starting scope; they do not select the final service count, aggregates or deployment topology.

## Architectural views and their roles

| View | Question it answers | NexShop status |
| --- | --- | --- |
| System context | Who uses NexShop and which external systems interact with it? | [Context draft](system-context.md) exists for review. |
| Strategic domain design | Which business language/models belong together, and how do their boundaries relate? | DDD approach adopted; bounded contexts and context relationships remain design work. |
| Service responsibilities and ownership | Which independently deployable service owns each responsibility and authoritative record? | Candidate concerns exist; explicit service/data ownership remains unfinished. |
| Internal service architecture | How do domain rules, use cases and technical adapters depend on each other? | Clean Architecture dependency direction adopted below; concrete branch layout remains later work. |
| Collaboration and recovery | Who coordinates cross-boundary work, and what happens after failure or uncertainty? | Business policies exist; detailed coordination, message/API and recovery contracts remain open. |
| Concrete implementation/deployment | Which runtime, packages, resources and release configuration implement those decisions? | Owned by each implementation branch; application code and hosting proof remain pending. |

## Shared principles

| ID | Principle | Required application and later verification |
| --- | --- | --- |
| ARC-001 | Model the business before choosing service placement | Use the accepted roles, workflows, rules and business vocabulary to justify boundaries. Do not turn each documentation folder, screen or table into a microservice automatically. Review the ownership/context map before claiming final decomposition. |
| ARC-002 | Make business language and context boundaries explicit | Define each bounded context's language, responsibility, exclusions and relationships. Distinguish similarly named concepts when their meanings differ, and document the mapping used at a boundary. Shared specifications preserve agreed meanings across implementation branches. |
| ARC-003 | Assign authoritative ownership and protect invariants | Identify who owns a business record and which changes must remain consistent together. Aggregate/invariant choices require explicit design; a pure domain check alone does not prove competing writes are safe. Later persistence/concurrency verification must demonstrate the same rules. |
| ARC-004 | Direct source dependencies toward business policy | Domain code has no dependency on presentation, persistence frameworks, messaging clients or external-provider libraries. Application use cases depend on domain policy and inner-owned contracts, not concrete adapters. Verify branch dependency direction and independently test business behavior later. |
| ARC-005 | Coordinate work in use cases and enforce rules at their owners | Application use cases perform the authorized business action, coordinate required participants and preserve actual outcomes. Domain rules enforce their business invariants. Adapters translate/perform technical interactions; they do not become an alternative source of eligibility or approval policy. |
| ARC-006 | Keep technical mechanisms behind explicit boundaries | Define a port where the inner business/application need belongs; implement the storage, provider or message adapter outside that boundary. Wire concrete implementations at the outer composition point. A port is not a requirement for a generic repository or wrapper around every function. |
| ARC-007 | Preserve service-owned data and explicit cross-service contracts | Services use supported owner-controlled contracts rather than reading/writing another service's private records. Shared hosting does not merge credentials or ownership. Service collaboration cannot depend on importing another service's internal aggregate implementation. |
| ARC-008 | Separate local consistency from distributed outcomes | Do not assume one database transaction across independently owned services. Design authoritative admission, outcome reconciliation, duplicate protection and qualifying compensation for cross-boundary workflows. This principle does not yet select a universal orchestration/choreography mechanism. |
| ARC-009 | Keep domain facts distinct from integration and storage representations | Name domain events/facts by their business meaning. Public integration messages, JSON contracts, provider payloads and persistence representations are mapped explicitly and evolve under their own compatibility rules. A domain event is not automatically a published contract. |
| ARC-010 | Apply patterns proportionately | Use entities, value concepts, aggregates, domain services and repositories where their business responsibility justifies them. Simple projections, read queries and adapters do not require artificial rich aggregates or an identical multi-project layout. Their ownership, authorization and applicable rules still apply. |
| ARC-011 | Preserve the same business behavior across branches | Branches may change language, tooling and organization while retaining accepted rules, ownership, contracts and outcomes. Document how each branch realizes the shared dependency roles and verify applicable common acceptance scenarios later. Shared design does not mandate a single shared domain-code package. |
| ARC-012 | Keep evidence and completion boundaries explicit | Complete and review required specifications before application coding under DEC-150. Architecture diagrams, chosen patterns and folder structures do not prove implemented isolation, reliable messaging, passing tests or free hosting. Preserve the $0/no-card constraint and deferred deployment proof. |

## Domain-driven design in NexShop

The conceptual reference is Eric Evans's [Domain-Driven Design Reference](https://www.domainlanguage.com/wp-content/uploads/2016/05/DDD_Reference_2015-03.pdf): explicit business language and model contexts, with modeling building blocks chosen for the domain. The following is NexShop's application of the adopted approach.

### Strategic design before deployment boundaries

Review the ten documentation areas as business concerns, not ten approved services. For each proposed context, record its purpose, language, authoritative business facts, dependencies and exclusions. Then explain how those model boundaries map to independently deployable responsibilities. Context relationships and service deployment are related decisions rather than interchangeable labels.

For example, a basket records shopping intent, an accepted purchase records reviewed terms, and payment records describe financial outcomes. Sharing a variant reference does not make their lifecycles or authority identical. Catalog price changes cannot rewrite an accepted order, and a provider payment outcome cannot create stock or waive refund policy. These distinctions come from the existing business rules; final context/service assignments remain open.

### Tactical modeling where it protects business behavior

When a responsibility has meaningful identity, lifecycle or invariants, document the entities, value concepts, aggregate boundary, allowed operations and relevant business facts. Explain what must be consistent locally and what requires coordination with another owner. Use domain services only for business policy that does not naturally belong to the selected entity/value concepts; application coordination remains a use-case concern.

Candidate value concepts include monetary amount/currency or quantity/unit, but exact models, precision, rounding and UBL mappings remain later shared design. No class, schema, table or generic repository catalog is selected by these examples. Read-only search views need not reuse a transactional aggregate or expose its internal representation.

## Clean Architecture dependency rule

The conceptual reference is Robert C. Martin's [The Clean Architecture](https://blog.cleancoder.com/uncle-bob/2012/08/13/the-clean-architecture.html): source dependencies point toward higher-level policy, with external mechanisms outside the business core. NexShop adopts that dependency principle without prescribing an exact number of projects or folders.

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

The arrows describe **source-code dependencies**, not the runtime order of calls or network topology. An application use case can call a port it owns, while outer wiring supplies a concrete adapter. The port belongs with the inner responsibility that needs it; an infrastructure implementation depends on that contract rather than requiring the inner code to import the provider/storage library.

| Logical responsibility | Owns | Must not own or depend on |
| --- | --- | --- |
| Domain | Business meaning, rules, invariants and the model's permitted behavior; domain-owned contracts when justified. | UI navigation, HTTP handlers, database-driver records, broker clients or payment/shipping provider payloads. |
| Application | Use cases, action/ownership checks at the application boundary, coordination and inner-defined ports/results. | Concrete storage/provider frameworks or business rules duplicated as adapter-specific exceptions. |
| Presentation/inbound adapters | Translate authorized input into a use-case request and translate its outcome for the interface or incoming integration. | Alternative approval rules, caller-supplied assertions of payment success or authority inferred solely from visible menus. |
| Infrastructure/outbound adapters | Implement storage, messaging and external-provider ports, including the technical checks needed to obtain valid evidence. | Redefining eligibility, changing accepted amounts, inventing completion or bypassing inner policy on an integration error. |
| Composition | Choose and wire branch-specific implementations and runtime configuration outside the inner policy. | Making business code locate/import a concrete provider or read deployment secrets directly. |

Logical roles may share a project/package where source dependencies remain correct. This is not a browser-to-backend class dependency diagram: the [customer/staff interfaces](../experience/screen-and-navigation-catalog.md) communicate through later service contracts, and the backend remains authoritative for identity, ownership and consequential actions. Client validation improves the experience but cannot substitute for the owning business checks.

## Domain models and exchange contracts

DDD model boundaries and the UBL 2.4 semantic reference must be reconciled explicitly. A context may have its own internal representation while preserving agreed meanings at its boundary. JSON is the selected service exchange format; it does not require exposing domain entities directly or using transport/provider records as inner business types.

The [shared data/contract work](../data-and-contracts/README.md) must define applicable UBL concept mappings, identifiers, units/currency, constraints, errors and compatibility. Persistence columns and adapter mappings belong to their later designs. Domain facts become integration messages only through explicitly designed publication/versioning rules; no event schema or delivery guarantee is introduced here. Shared contract meaning does not grant direct cross-service database access.

## Applying the principles to existing workflows

| Existing behavior | Responsibility to preserve during design |
| --- | --- |
| [BW-006: checkout/payment](../workflows/journeys/bw-006.md) | The reviewed purchase and authoritative stock/promotion owners determine admission. The use case coordinates the accepted outcome and recovery; payment adapters provide verified test evidence. Timeout is not a new charge authorization. Exact aggregate/service assignments remain open. |
| [BW-008: cancellation](../workflows/journeys/bw-008.md) | Eligibility uses authoritative packing/dispatch state and eligible quantities. The screen or persistence adapter cannot extend the cutoff, while cancelled units and refund completion remain different outcomes. |
| [BW-012: ordinary refund](../workflows/journeys/bw-012.md) | Preserve proposal/preparer/approver identity and authorized terms independently of a particular UI or provider. A different administrator authorizes the proposal; external execution/reconciliation never turns approval into assumed financial success. |
| [BW-009/010: return and exchange](../workflows/journeys/README.md) | Inspection, saleability, replacement stock, extra payment and difference-refund approval retain their separate owners/guards. Passing inspection does not automatically restock, pay a refund or dispatch a replacement. |
| [BW-004: discovery](../workflows/journeys/bw-004.md) | A proportionate query/read design may serve catalog-backed matches without inventing aggregate complexity. Hard filters, variant price basis and honest fallback remain business requirements in every implementation. |

## Required next designs and verification

1. Produce the context/service responsibility and data-ownership map, with explicit model language and boundary rationale. Resolve relevant business/permission gaps from the [interaction gap register](../experience/role-and-interaction-coverage.md#remaining-specification-gaps) rather than letting architecture invent policy.
2. Define the selected aggregate/invariant and authoritative update boundaries, followed by shared business/data meanings and API/event/recovery contracts. Write normal, denied, duplicate, competing, failed and uncertain outcomes where they affect accepted behavior.
3. Record each branch's concrete mapping of domain, application, adapters and composition; explain proportionate simplifications and future dependency checks. No package/runtime or identical folder template is required by this shared document.
4. Plan business-rule tests independent of external frameworks, use-case/permission checks through controlled ports, adapter/contract tests and actual competing-request/recovery verification. Architectural dependency checks complement these tests; a static dependency pass alone cannot prove commercial correctness.
5. Keep implementation and deployment evidence separate from these planned checks. The current work is documentation; no application source, API schema, database migration or architecture enforcement has been implemented by this decision.

Service decomposition, tactical models, detailed coordination and branch-specific layouts remain to be completed and reviewed. Event sourcing, a universal command/query split, a particular cross-service coordinator and additional pattern catalogs are not selected by adopting DDD and Clean Architecture principles.
