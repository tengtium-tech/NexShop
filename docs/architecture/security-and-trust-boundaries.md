# Security and trust boundaries

Version 0.1 | October 2026 | Status: shared architecture threat/control draft; detailed security parameters, recovery policy and executed verification pending.

## Trust model

The [system context](system-context.md), [role-permission matrix](../security/role-permission-matrix.md), [Access requirements](../domains/access-and-identity.md) and adopted ownership map are authoritative. The four business roles remain guest/customer/operations/administrator. Demo is a mode; deployment ownership is an operational responsibility, not an automatic commerce role.

```mermaid
flowchart LR
    Public["Untrusted browser / displayed sample credentials"] --> Entry["Authenticated authorized entry"]
    Provider["External test and email evidence"] --> Verify["Relevant owner integration verification"]
    Entry --> Owner["Business owner with action / resource / visit checks"]
    Verify --> Owner
    Owner --> Private["Owner-private records and secrets"]
    Owner --> Contracts["Scoped authenticated service contracts"]
    Contracts --> Other["Other owner repeats its own checks"]
    Ops["Controlled deployment / recovery operations"] --> Audit["Restricted configuration and audit"]
```

## Boundary enforcement

| Boundary / threat | Required architecture control | Verification to obtain |
| --- | --- | --- |
| Browser or forged role/persona | Server-side identity/action/resource checks; a visible menu, order number or caller role claim is not authority. | Direct requests, identifier substitution and forged persona membership are denied. |
| Normal staff access | Dedicated staff entry and required password/authenticator enrollment/sign-in; single-use recovery evidence; controlled different-admin recovery. | Incomplete enrollment and password-only/reset bypass attempts cannot obtain staff actions. |
| External sign-in evidence | Access validates signature, issuer, intended application, expiry and one-time use, then maps the permanent identifier. Email never links accounts by itself and a provider role claim is not authority (DEC-224). | Forged, replayed, wrong-application and matching-email attempts open or connect no account. |
| Guest ownership and account linking | Purpose-bound stored-recipient proof; current order association/version controls every access; linked orders are account-only. | Stale guest grant, changed-email and foreign-order attempts do not leak/access records. Exceptional eligibility remains specified separately. |
| Cross-customer / cross-visit data | Owner validates current subject/customer ownership and live visit scope for reads, writes and inbox delivery. | Two customers in one visit and separate visitors cannot access one another's purchases/messages. |
| Service caller impersonation | Authenticate the calling workload and permit only its contracted actions, scope and original-actor delegation. Recheck owner state; forwarding headers alone are untrusted. | Wrong workload, altered resource/visit and overbroad delegated operations are denied. |
| Callback / provider evidence | Relevant owner validates authenticity, association, accepted amount/currency where applicable, replay and current operation state. | Forged/replayed callbacks or browser success cannot create payment, shipment or refund completion. |
| Refund self-approval or value replay | Payments binds preparer, different approver, exact proposal revision and refundable capacity; system compensation requires independently verified qualifying evidence. | Role switching, reason-label spoofing and concurrent refund replay cannot bypass limits. |
| Private data / storage access | Separate owner credentials and least privilege; browser/other service has no private-store authority, even on a shared host. | Cross-owner read/write denial and migration/export isolation. |
| Secret leakage | Runtime-injected secrets, restricted proof/channel data, redacted diagnostics and no credentials in source/publication artifacts. | Repository/config/log review, proof/inbox exposure and access to diagnostic endpoints. |
| Service access that bypasses the web experiences, or request floods | A single entry gateway admits only calls carrying the experiences' entry credential or the internal service credential, and limits each visitor per minute by the address the hosting platform adds; addresses a client sends itself are ignored. Services refuse calls without either credential. | Direct calls to the gateway or any service are refused; one visitor over the limit is refused without affecting others, including when it sends made-up address headers. |
| Recovery/replay abuse | Separate restricted operational control, operation-bound replay and audit; no staff dashboard global bypass. | Unauthorized replay cannot resurrect a retired visit, repeat payment or rewrite history. |

Use protected transport on all exposed/authenticated paths and internal provider/service links; concrete identity/token/key mechanisms are branch/security design choices. A signed token still needs correct audience, purpose, validity and resource/visit checks. Secrets are not configuration values displayed to recruiters. Shared sample credentials authorize synthetic personas only and never embed normal staff or provider credentials.

## Confidential proofs versus commerce facts

Access alone issues/validates normal proof secrets and staff recovery material. A confidential delivery path may carry the minimum needed proof content under restricted access; public/general commerce events, logs, traces, guides and sample inboxes must not contain it. Diagnostic evidence uses safe references/outcomes. A synthetic proof belongs only to the authorized sample persona/visit.

Clients receive the least progress/data needed for the authorized task. Owner-controlled recipient lookup avoids turning recovery or guest-order search into an account/order enumeration interface. Exact uniform response, code lifetime, attempt/rate limits, session expiry/invalidation, factor recovery checks and retention remain required security inputs under OPEN-011/012 and GAP-EXP-002/005; these are not guessed values.

## Revocation, administrative gaps and residual risk

Resource ownership and live demo validity are checked authoritatively at consequential access. Stale caches cannot preserve guest access after linking or visit access after retirement. Long-running system reconciliation uses a narrow recorded operation scope, never a renewed customer session or unbounded operator role.

DEC-156/158 now select catalog activation/archive/restoration and controlled other-staff role/suspension/restoration. No permanent catalog deletion, self staff-role/suspension change or last-active-admin removal is allowed. Initial-admin bootstrap, last-admin recovery and exact security/execution parameters remain policy gates. No generic superuser, owner-recovery endpoint or unrestricted override is introduced. Existing actions still require audit and current permission; UI sections cannot grant more than the matrix.

Transport/configuration tests, threat walkthroughs, dependency/security scanning, private-store denial and adversarial role/visit/proof/provider tests are required evidence later. Architecture constraints reduce intended risk; they do not prove deployed isolation, regulatory compliance, safe retention or successful email/provider integration. See [review status](architecture-review-and-completion.md) for the exact downstream gates.
