# Shared documentation structure

Version 0.1 | October 2026 | Status: adopted navigation structure; content completeness is tracked separately.

## Purpose

Establish a consistent project, business, workflow, domain, architecture, foundation, data/contract, experience, security, verification, operations, delivery and traceability structure before the detailed model and implementation work. The structure follows NexShop's accepted scope and shared documentation responsibilities.

A folder/index is not a completed specification. Shared documents are maintained directly in the named sections below, with one authoritative location per document. Section indexes identify existing records and missing work. Folder names start with a number that shows the reading order: Project first, then Business.

## Sections and reading order

| Section | Purpose | Present versus planned |
| --- | --- | --- |
| [01-project](README.md) | Purpose, scope, actors, budget, decisions and delivery constraints establish the baseline before module or service design. | Each index identifies current sources and work still needed. |
| [02-business](../02-business/README.md) | This area answers how the store operates independently of runtime, database, deployment or transport details. | Each index identifies current sources and work still needed. |
| [03-domains](../03-domains/README.md) | Organize commerce knowledge into cohesive documentation areas with responsibilities, exclusions, business records and handoffs. | Each index identifies current sources and work still needed. |
| [04-workflows](../04-workflows/README.md) | Connect customer, operations and administrator activity to observable business outcomes and shared rules. | Each index identifies current sources and work still needed. |
| [05-experience](../05-experience/README.md) | Translate accepted journeys into screens and navigation while preserving actual business state, role permissions and synthetic/test labels. | Each index identifies current sources and work still needed. |
| [06-architecture](../06-architecture/README.md) | Record technology-neutral system boundaries, responsibilities, service collaboration and data ownership after the business baseline. | Each index identifies current sources and work still needed. |
| [07-data-and-contracts](../07-data-and-contracts/README.md) | Preserve common business meanings across variants. JSON is the selected service exchange format; UBL 2.4 is the semantic reference for applicable commerce definitions. | Each index identifies current sources and work still needed. |
| [08-platform-foundation](../08-platform-foundation/README.md) | Make shared identity/session scope, authorization, audit, reliable asynchronous work, configuration and operational expectations explicit without assigning libraries. | Each index identifies current sources and work still needed. |
| [09-security](../09-security/README.md) | Apply customer ownership, staff-role boundaries and visitor isolation to every business and later service operation. | Each index identifies current sources and work still needed. |
| [10-testing](../10-testing/README.md) | Trace expected business behavior to implementation evidence without equating document validation with application tests. | Each index identifies current sources and work still needed. |
| [11-operations](../11-operations/README.md) | Track quota/sleep/restart behavior, test integrations, durable recovery and availability under the strict $0/no-card constraint. | Each index identifies current sources and work still needed. |
| [12-traceability](../12-traceability/README.md) | Connect decisions, rules, workflow outcomes, diagrams, verification and later service/data contracts using stable identifiers. | Each index identifies current sources and work still needed. |
| [13-delivery](../13-delivery/README.md) | Keep the shared baseline, implementation work and recruiter publication evidence traceable in the repository and Projects. | Each index identifies current sources and work still needed. |
| [14-reference](../14-reference/README.md) | Record the sources behind shared definitions and distinguish a referenced standard, a project choice and verified implementation behavior. | Each index identifies current sources and work still needed. |

## Shared business-area structure

The `03-domains` section contains the detailed access/identity, catalog/inventory, checkout/payment, shipping/fulfillment, cancellation/refund, return/exchange, search and notification specifications. Cross-area journeys and lifecycle models belong in `04-workflows`; planned acceptance scenarios belong in `10-testing`, and their crosswalk belongs in `12-traceability`. This separates detailed area behavior from connected journeys and verification mappings without duplicating their rules.

Use the [business-area catalog](../03-domains/domain-catalog.md) as the starting coverage map. Each future area specification follows the same pattern: purpose and exclusions; actors/actions; business records and vocabulary; rules/lifecycles/workflows; incoming/outgoing facts and authoritative sources; permissions/audit/consistency; experience/verification links; current status and unresolved gates.

Area grouping is not service deployment design. Ten documentation areas do not imply ten backend services. Establish explicit shared ownership/collaboration boundaries before deciding service placement. NexShop services access another service's private data through its owner-controlled contracts rather than direct database access.

## Whole-system coverage standard

Call documentation complete for the planned system only after:

- Every accepted capability is mapped to a business area and actual specification, with no unowned workflow or policy hidden inside a general catalog.
- Each area defines responsibilities/exclusions, authoritative business records, rules, lifecycles, permissions and verification outcomes.
- Cross-area journeys name the facts/decisions each participant supplies and who coordinates normal, failed, uncertain and compensating outcomes.
- Later shared data/API/event contracts define schema meanings, errors, compatibility and consistency boundaries; implementation variants preserve them.
- Cross-cutting identity, audit, messaging/recovery, security, operational and delivery requirements have explicit owners and verification.
- Review status, implementation evidence, executed tests and deployment results are distinguishable. Neither a folder count nor a rendered diagram proves these outcomes.

The current workflow package is a structured business-journey draft. It does not yet meet this whole-system standard. See the [coverage assessment](../13-delivery/documentation-coverage-assessment.md).

## Shared versus implementation-specific material

Main owns the accepted project scope, business/domain semantics, rules, workflows, shared architecture responsibilities, standards and contracts. JSON exchange and UBL 2.4-based commerce semantics are selected directions; exact mappings remain later design.

The [architecture principles and design approach](../06-architecture/architecture-principles-and-design-approach.md) retains shared DDD, microservices and service-owned data under DEC-152. Each implementation branch selects its components' internal architecture, such as Clean Architecture, vertical slices, minimal organization or modular internals, and records the rationale and verification. Patterns may be combined where compatible. Shared business behavior and contracts remain required; a whole-system modular monolith is not selected.

Implementation branches own concrete languages/frameworks, package versions, resource/provider selections, setup/source, release configuration and implementation/deployment evidence. See the [first implementation profile](https://github.com/tengtium-tech/NexShop/blob/nexshop-react-csharp/docs/implementation/implementation-profile.md). No infrastructure choice or domain/service boundary is finalized merely by this section structure.

An implementation branch keeps its concrete profile under `docs/implementation/`, alongside the shared sections. Shared architecture and capability requirements remain in the shared sections; implementation-specific choices do not belong in the default branch.

The shared [architecture index](../06-architecture/README.md) and [coverage review](../06-architecture/architecture-review-and-completion.md) now form the complete first architecture package. Concrete dictionary/contracts, security parameters, branch internals, executable runbooks and measured evidence remain canonical work in their respective sections rather than additional placeholder architecture folders.

## Standard and validation

The [documentation standard](documentation-standard.md) defines the status vocabulary, the identifier register and the workflow template. Run `python -I scripts/validate-docs.py --write-report` before committing documentation changes; the result is the [validation report](../13-delivery/validation-report.md).

## Revisions and canonical copy

Documents carry a baseline version and month-only date in their header. Per-document change history is not repeated in each file: Git history records revisions, and the [decision register](decisions-and-open-questions.md) records the date, reason and superseded decision when a policy changes. Raise the header version only for a deliberate baseline, such as an approved review, not for each edit.

Only `docs/` on the default branch is canonical for shared material. A local `implementations/` directory is git-ignored workspace content, may hold an older copy of these documents, and must not be edited or cited as shared documentation. Implementation-specific material belongs on its implementation branch.

For current coverage and status, use the [readiness dashboard](../13-delivery/readiness-dashboard.md) as the single summary. The other review documents keep their own scope and link to it rather than restating overall status.

## Maintenance

Use a neutral, professional tone focused on the product, decisions and evidence. State individual project ownership in the root README rather than repeating first-person claims throughout the documentation. Use explicit customer, staff and service actors in requirements and workflows. Distinguish planned work, completed documentation, implemented behavior and verified deployment.

Create substantive documents when their content exists; do not populate the structure with blank templates. Preserve existing identifiers and links. Update affected indexes and traceability when adding or relocating canonical material. Record accepted decisions and mark proposals/open gates. Keep October 2026 month-only stamps and the existing publication requirements.
