# Contract conventions

Version 0.1 | October 2026 | Status: Proposed; conventions for the machine-readable contracts, applied to all ten services. They are engineering designs for review, not accepted decisions.

These conventions make the [service specifications](../06-architecture/services/README.md) precise. They follow DEC-143 (JSON service exchange), DEC-144 (UBL 2.4 as the semantic reference) and the [reliability protocol](../06-architecture/messaging-reliability-and-recovery.md). They select no language, framework, provider or transport for events.

## What is selected

| Choice | Detail |
| --- | --- |
| Operation contracts | OpenAPI 3.1 documents, one per service, in `openapi/`. A document describes the business operations of its service over request and response messages. It does not choose hosts, gateways or token formats |
| File format | The OpenAPI files are JSON so the standard-library validator can read them. A YAML copy is a mechanical conversion and has no extra content |
| Event contracts | One JSON Schema 2020-12 file per service in `schemas/`, plus the common [event envelope](schemas/event-envelope.json). Event transport and ordering are owned by the implementation branch |
| Shared definitions | [common.json](schemas/common.json): money, quantity, identifiers, address, record references, problem details |
| Provisional UBL mapping | Fields that carry order, party, item, quantity, price, tax or payment meaning have an `x-ubl` note. It states the semantic reference only and claims no UBL document conformance (OPEN-016) |

## Data conventions

- **Money.** Whole US cents as integers. Field names end in `_cents`. Currency is USD only in the first release and appears as a constant where a document needs it. Item, tax and delivery components keep the rounding of the money policy and are never recomputed from a rounded total.
- **Quantity.** Whole units, one or more where a quantity is requested.
- **Time.** RFC 3339 instants in UTC. Elapsed-day windows count from recorded instants and never use the visitor's time zone.
- **Identifiers.** Opaque strings assigned by the owning service. They are never reused and carry no meaning. The customer-facing order reference has the form `NX-` plus six digits and proves nothing about ownership.
- **Revisions.** Every mutable record has an integer revision starting at 1.
- **Confidential fields.** A field marked `x-confidential` (the guest order's stored email) travels only on the service-to-service call that needs it and is never logged or published.

## Command conventions

1. **Operation identity.** Every state-changing command that can be retried carries an `Operation-Id` header. Repeating it returns the recorded outcome with the outcome class `AlreadyApplied`. Reusing it with different terms returns `ERR-CMN-005` and creates no second effect.
2. **Revision guard.** A command that changes an existing record carries `If-Match` with the revision the caller read. A stale revision returns `ERR-CMN-006`.
3. **Terms digest.** Checkout review returns a digest of the reviewed terms. Confirming returns `ERR-ORD-001` if the current authoritative terms differ, so a changed price, quote or promotion can never be charged silently.
4. **Scope.** Every call carries the authenticated caller, the original actor and, for demonstration data, the visit. The owner checks the action, the resource owner and the live visit. Another customer's or visit's record is reported as not found.

## Outcome classes and HTTP

| Outcome class | Meaning | HTTP |
| --- | --- | --- |
| Applied | The command took effect | 200 or 201 |
| AlreadyApplied | The recorded outcome of an earlier identical command | 200 |
| Rejected | A business rule refused it, with a specific code | 400 or 422 |
| Denied | Authentication, authorization, ownership or visit scope refused it | 401, 403 or 404 |
| Conflict | A stale revision, changed terms or a competing claim | 409 |
| Unresolved | The effect may or may not have happened; reconcile through the same operation | 202 |
| Unavailable | The service or a dependency cannot serve now | 503 |

Errors are `application/problem+json` (RFC 9457) with the code, outcome class and a retryable flag. See the [error catalog](error-catalog.md). An unresolved outcome is never retried as a new effect and never reported as a failure.

## Lists, versions and compatibility

- **Paging.** Cursor paging with `limit` from 1 to 100 (default 20) and an opaque `cursor`. A page is a slice of one stable ordering.
- **Versions.** The path prefix carries the major version (`/ordering/v1`). Adding an optional field, a response field or an enum value a consumer must tolerate is compatible. Removing or renaming a field, tightening a rule or changing a meaning needs a new major version. Events carry an integer `event_version` and follow the same rule.
- **Consumers.** Ignore unknown fields. Deduplicate on `event_id`. Never overwrite a newer terminal decision with a late fact.

## Security

Four API security schemes are named: `visitorAuth` (guest or customer), `staffAuth`, `serviceAuth` (workload identity with the original actor delegated) and `adapterAuth` (the integration adapter that verified a provider callback's original signature and hands the result over, DEC-187). `callbackSignature` is the provider-side signature the adapter checks, and no service operation declares it. The contract names what each operation requires. Token formats, key handling and transport protection belong to the implementation branch and the security specification.

## Verification

The [validation report](../13-delivery/validation-report.md) checks that every operation in these documents belongs to a service specification, every error code exists, every reference resolves, every property has a description and every event example validates against its schema. These are document checks. No service exists and no contract test has run.

## Not covered yet

- Basket and Notifications publish no events, so they have no event schema. A consumer of their records reads the owning service's operations.
- The open contract inputs are settled (DEC-183 to DEC-185). The field-level UBL notes are Proposed hints with no review required (DEC-219), and the staff authenticator window belongs to the branch security profile (DEC-190).
- Quality requirements (latency and capacity), the threat model and numeric rate limits. `ERR-CMN-010` reserves the response.
- Exact request validation limits beyond those stated, and concrete provider adapters. The [provider-neutral port draft](integration-ports.md) maps payment, shipping and email to the existing operations; it does not amend the JSON contracts.
