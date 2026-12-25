# Operations, observability and architectural qualities

Version 0.1 | October 2026 | Status: shared operational architecture draft; branch runbooks, numerical limits and actual deployment evidence pending.

## Operational boundary

This is the shared operational design for the ten adopted service responsibilities. Provider/runtime configuration, resource topology, executable commands, secret values and measured results belong to implementation branches. One public demo is planned initially, with local/CI development checks and explicit manual releases of tested revisions. No hosted staging environment, paid monitoring or automatic billable scaling is selected.

## Startup and unavailable behavior

```mermaid
flowchart TD
    Open["Open the reachable frontend"] --> Backend{"Backend usable?"}
    Backend -->|"No"| Overview["Project overview, source / docs links, factual status and retry"]
    Backend -->|"Yes"| Admission{"New visit can be admitted?"}
    Admission -->|"Temporarily busy"| Busy["Busy message and retry without waiting queue"]
    Admission -->|"Yes"| Init["Initialize / reconcile scoped required participants"]
    Init --> Ready{"Required owner readiness confirmed?"}
    Ready -->|"Yes"| Usable["Usable isolated visit"]
    Ready -->|"Not yet"| Progress["Factual progress and retry if 60-second target exceeded"]
    Progress --> Init
```

A process-health response is not proof of visit readiness. Demonstration checks required owner initialization and scoped dependencies. Recoverable replay resumes initialization, never automatically places orders or repeats money/stock effects. A reachable frontend cannot promise offline checkout while backend authority is unavailable.

Idle sleep is allowed. The confirmed end-to-end startup acceptance target remains at most 60 seconds; the target is unmeasured. Three simultaneous independent visitors is a verification target, not a hard cap. New-visit overload detection/admission thresholds still need measured design under OPEN-009. Existing sessions and pending recovery remain protected; retry does not silently extend stock or visit deadlines.

## Quality requirements and evidence plan

| Quality | Architecture response | Evidence / unfinished parameter |
| --- | --- | --- |
| Correctness and recoverability | Owner-conditional transitions, durable operation/publication history, single resolution and financial/allocation guards. | Inject duplicate, loss, reordering, restart, stale generation and partial completion; no executed results yet. |
| Isolation and confidentiality | Owner-private data, authenticated scope/role/resource checks, confidential proof delivery and live visit revocation. | Cross-owner storage denial and adversarial customer/visit/role/provider tests. |
| Availability and honest degradation | Keyword fallback, labeled shipping simulation, truthful frontend status and bounded visit admission. | Cold starts, dependency suspension, provider loss and recovery; no invented availability percentage. |
| Performance and capacity | Read projections, conditional authoritative admission, bounded background concurrency and startup readiness. | Measure 60-second startup and three-visitor workload; search/interaction latency thresholds remain OPEN-008/009. |
| Change compatibility | Independent service revisions, explicit contract compatibility and backward-compatible release progression. | Consumer/provider contract tests and rollback/recovery rehearsal; exact versioning policy belongs to contracts. |
| Operability | Correlated diagnostics, owner-level outcome/audit records, alerts on stuck/uncertain work and scoped replay. | Executable branch runbooks and operational authority/retention parameters remain pending. |
| Cost | Strict $0/no-card eligibility, finite budgets and suspension instead of paid overages. | VERIFY-001 through VERIFY-010; logical separation is not proof of a viable free resource footprint. |

## Diagnostics and monitoring

Carry safe correlation across customer action, purchase/case, owner operation, publication and external reference. Each owner records actor/system responsibility, outcome/revision, relevant deadline, approval/policy basis and recovery association. Never log passwords, authenticator secrets, recovery/email codes, provider credentials or raw card data. Audit/financial history is authoritative; telemetry is a diagnostic view.

Monitor at least: readiness and initialization progress; pending/old outgoing work; failed/duplicate processing; expired-but-unresolved allocation work; unknown payment/refund operations; active cancellation/change guards; case replacement/refund gates; notification backlog/failure; owner data/connectivity and free-resource limits. Alerts and dashboards are operational aids, not new staff financial authority. Exact alert thresholds, storage retention and external tooling remain branch/security inputs, with no paid service assumed.

The demonstration branch (December 2026) monitors within free limits: each service and the gateway send requests and correlated traces to a capped telemetry store; the hosting platform emails the owner when an app or database becomes unavailable; and each service reports its own problems (outgoing work stuck for over five minutes, messages that could not be handled, refunds waiting on the payment provider for over an hour, disputes needing a response). A checker in Notifications looks every five minutes and emails administrators, and texts them when a phone number is set, once when a problem starts and once when it clears. Paid alert rules and availability probes are not used.

## Backup, restore and dependency recovery

Each owner exports/restores its authoritative records, operation identities, approval/claim history and outstanding publication/recovery intent with protected access. Shared-host backup must preserve owner isolation rather than grant a combined application credential. Search/read projections can be rebuilt; financial/claim/proof history cannot be recreated by guessing from projections.

For a restore affecting commerce consistency: block unsafe new writes, restore owner data with recorded provenance/checkpoints, reconcile cross-owner operations and external payment/shipping outcomes, rebuild derived views, verify guards/duplicate histories and then resume admission. An old backup cannot authorize replaying a payment/refund whose external effect may already exist. Reconcile uncertain operations before resuming fulfillment. No numerical recovery-time/data-loss guarantee or destructive retention/deletion policy is invented here.

After sleep/suspension, reconcile outstanding work before new effects, enforce original deadlines and inspect actual owner outcomes. An expired visit remains inaccessible while restricted background retirement reconciles its synthetic work. Quota exhaustion must block/suspend without enabling billing or switching to shared credentials.

## Release and rollback sequence

Select an explicit tested revision, review the shared/branch compatibility and secrets, execute required branch checks, prepare owner-specific compatible data/config changes, deploy deliberately, verify actual health/readiness and smoke behavior, then record evidence. Ordinary commits do not update the live demo. Keep repository/boards private until the accepted recruiter-ready publication milestone; documentation publication to the private repository is not a public release.

Rollback must consider already changed data/contracts and external effects. Prefer compatible revisions and forward recovery where an irreversible effect exists; do not roll back a financial ledger to erase a real test-provider transaction. The branch runbook must specify migration compatibility, restore provenance, paused work handling and owner checks before claiming safe rollback.

## Required branch proof

The deferred small deployment proof must measure actual no-card provisioning, secure connectivity, separate ownership, resource/worker budgets, cold startup, suspension and recovery, and the three-visitor workload. It must verify test integrations and normal email separately from simulators/sample inboxes. Public quotas/account screens alone are insufficient. No host, domain purchase, new resource or live label/payment is authorized by this document.

Use [architecture review](architecture-review-and-completion.md) and the existing [hosting verification register](../project/decisions-and-open-questions.md#hosting-and-external-provider-verification) to keep design, runbooks and measured evidence distinct.
