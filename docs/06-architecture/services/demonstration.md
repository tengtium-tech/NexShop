# SVC-002 Demonstration

Version 0.1 | October 2026 | Status: Drafted; operations and events are Proposed; scenario implementation and readiness evidence remain OPEN; DEC-181 sets the retention clocks.

| Item | Value |
| --- | --- |
| Context | BC-002 Demonstration |
| Code | DEM |
| Workflows | BW-001; WF-ACC-006 |
| Operations | 10 (OP-DEM-001 to OP-DEM-010) |
| Events published | 2 (EVT-DEM-001, EVT-DEM-002) |
| Domain record | [Access and identity](../../03-domains/access-and-identity.md) |

## 1. Purpose and boundary

Demonstration owns the lifetime of an isolated visit: admission, readiness, the synthetic personas that belong to it, guide progress, reset and retirement. Demo is a mode that uses the existing business roles. It adds no role.

Demonstration does not own any commerce record. It asks each sample-data owner to initialize or retire its own scoped records through that owner's operations. It never reads or writes another service's private storage, copies normal accounts or proofs, invites real staff, or creates global settings. A demonstration administrator is not a deployment owner.

## 2. Workflows served

| Workflow | Demonstration responsibility |
| --- | --- |
| BW-001 | Start or resume an own visit; report readiness only after every required owner is ready; Start fresh; expiry; guide; busy and unavailable states |

## 3. Owned records

| Record family | Meaning | Lifecycle |
| --- | --- | --- |
| Visit | One visitor's isolated workspace: created time, last qualifying activity, state (pending initialization, active, expired, retired) | LC-001 |
| Persona membership | Which synthetic identities (two customers, one operations, two administrators) and the guest path belong to the visit, and which is selected | LC-001 |
| Initialization progress | Per-owner result of initializing the visit's sample records | LC-001 |
| Guide progress | Position in the optional guided walkthrough | |

## 4. Operations

| ID | Operation | Kind | Caller and authority | Outcome and key rules | Source |
| --- | --- | --- | --- | --- | --- |
| OP-DEM-001 | StartVisit | Command | Public | Admits a new visit or returns busy with retry and no waiting queue during detected overload. Starts owner initialization. Repeat for the same start returns the same visit | FR-ACC-035, FR-ACC-038; PERM-036 |
| OP-DEM-002 | ResumeVisit | Command | Visitor of an active visit | Resumes the same isolated data. An expired visit gets a fresh one through normal admission | FR-ACC-015 |
| OP-DEM-003 | GetVisitStatus | Query | Visitor | Factual progress, ready or not ready, busy, expired or unavailable. A visible page is not readiness. Retry offered after the 60-second target | FR-ACC-035, FR-ACC-036; PERM-041 |
| OP-DEM-004 | ValidateVisitScope | Query | Service | Live check used by every owner before a new action: valid, expired or retired. Revocation is authoritative even if a retirement event is late | FR-ACC-006, FR-ACC-015 |
| OP-DEM-005 | SwitchPersona | Command | Visitor | Selects another persona of the same visit through membership only. Does not change who prepared a refund proposal. Selecting a persona starts a persona session, a grant separate from the visit grant (DEC-207) | FR-ACC-030; PERM-037 |
| OP-DEM-006 | StartFresh | Command | Visitor, confirmed | Revokes the old visit, records retirement, then starts a fresh isolated visit. Affects only this visitor | FR-ACC-025; PERM-040 |
| OP-DEM-007 | UpdateGuideProgress | Command | Visitor | Records navigation through the guide. Never executes a commerce action or waives a guard | FR-ACC-031, FR-ACC-032; PERM-038 |
| OP-DEM-008 | GetGuide | Query | Visitor | Guide steps and current position | FR-ACC-031 |
| OP-DEM-009 | RecordVisitActivity | Internal | Internal | Extends the idle deadline on qualifying activity. It never extends the absolute one-day limit. Qualifying activity is intentional authorized actions and persona switching, never background polling, health checks or automatic retries (DEC-174) | FR-ACC-015 |
| OP-DEM-010 | ListVisitPersonas | Query | Visitor | The visit's available personas and the selected one | FR-ACC-013, FR-ACC-034 |

Operations used from other services: [OP-ACC-018](access.md) and OP-ACC-019 for persona identities; each owner's initialize and retire operation ([OP-CAT-013](catalog-and-discovery.md), [OP-INV-014](inventory.md), [OP-BSK-009](basket.md), [OP-ORD-022](ordering-and-promotions.md), [OP-PAY-017](payments.md), [OP-FUL-017](fulfillment.md), [OP-AFT-018](after-sales.md), [OP-NTF-009](notifications.md) and their retire counterparts).

## 5. Events

Published:

| ID | Event | Published when | Consumers |
| --- | --- | --- | --- |
| EVT-DEM-001 | VisitReady | Every required owner has reported its initialization | Notifications (sample inbox becomes available) |
| EVT-DEM-002 | VisitRetired | Reset or expiry retires a visit | Every sample-data owner, to retire scoped access and reconcile active sample work |

Consumed: none.

## 6. Permissions and scope

OP-DEM-001, 002, 003 are open to the visitor of that visit only. OP-DEM-005 to 008 and 010 require the visit's valid scope. OP-DEM-004 is a service query. Every demonstration role is denied real staff invitations, global settings and any other visit (BR-010).

## 7. Rules enforced here

| Rule | Enforcement in Demonstration |
| --- | --- |
| BR-009 | Login-first entry with sample credentials, guest, guide and project links; two customers, one operations, two administrators; labeled samples |
| BR-010 | Visit isolation; role switching never allows refund self-approval |
| BR-011 | Expiry at the earlier of two hours idle and one day from creation; Start fresh affects only the own visit; retirement is distinct from immediate deletion |
| BR-044 | 60-second readiness target and three-visitor verification target, neither a proven capacity or an admission cap; busy and retry without a queue; frontend overview kept when the backend is down |

## 8. Concurrency, failure and recovery

- Partial initialization is never ready. A retry reconciles existing owner work and does not duplicate sample orders.
- An uncertain initialization outcome is reconciled; a timeout does not prove nothing was initialized, and a retry never replays commerce actions.
- Expiry is checked live by each owner, so a delayed cleanup cannot keep a visit usable or revive an expired one.
- After retirement, restricted reconciliation may finish already-recorded sample work under a narrow system scope. It does not reopen the visit or place new purchases.

## 9. Verification links

AS-003, AS-004, AS-005, AS-029; VC-BW-001-01 to VC-BW-001-03; the TV-ACC family. All are Planned. The 60-second and three-visitor targets are unmeasured.

## 10. Open items

| Item | Status |
| --- | --- |
| Exact scenario content and guide steps | OPEN-002, OPEN-003, GAP-EXP-007. DEC-174 fixes the activity definition, scenario pack and twenty-four-hour purge, and DEC-181 fixes the minimal-record clocks; branch scheduling and storage remain open |
| Exact sample scenarios, guide steps and product allocation | OPEN-002, OPEN-003, GAP-EXP-007 |
| Readiness probes, measurement protocol and overload detection | OPEN-009 |
| Deployment feasibility at $0 | VERIFY-001 to VERIFY-005; deferred proof |
