# Privacy and data lifecycle

Version 0.1 | October 2026 | Status: Drafted; the clocks of DEC-181 and the account procedure of DEC-182 are Confirmed, branch storage and backup detail stays OPEN

This document classifies the data in the existing design and proposes a safe retirement/purge process. It does not add a deletion endpoint. The clocks and the protected-history period come from DEC-181 and BR-069, and account retirement from DEC-182. Branch storage and backup detail stays OPEN.

## Authority and scope

DEC-173 and BR-064 are the authoritative source for message, delivery-metadata and diagnostic retention and removal of consumed/expired proof from active use. DEC-174 and BR-065 govern retired synthetic content and the exception for minimal unresolved recovery evidence. Read their [canonical policy](../02-business/remaining-business-policy-decision-batch.md) instead of duplicating numerical periods here.

The [data dictionary](../07-data-and-contracts/data-dictionary.md), [owner boundaries](../06-architecture/services/README.md), [threat model](threat-model.md) and [integration ports](../07-data-and-contracts/integration-ports.md) supply record and access context. The shared dictionary describes exchange fields; it is not a chosen storage or backup design.

Commerce fixtures are synthetic. Normal account email, password/factor material, proof delivery and operational credentials can still be confidential actual data. Never publish them in samples, source, logs, screenshots, documents or evidence. A test-mode transaction is not permission to disclose its associated recipient or credentials.

## Classification and ownership

| Data class | Owner and permitted use | Lifecycle authority / unresolved input |
| --- | --- | --- |
| Fictional catalog, sample personas and labelled scenarios | Each sample-data owner holds its own visit copy. The visitor sees only permitted persona/task data. | DEC-174; retirement revokes interactive scope before cleanup. Global fixture definitions are separate from mutable visit copies. |
| Normal identity/contact and staff-access records | Access owns identities, factors and sessions. Ordering owns purchase association; Notifications uses the fixed authorized recipient. | DEC-172/173; normal account retirement follows the owner-reviewed request of DEC-182. |
| Proof and recovery secrets | Access issues/validates; Notifications carries the confidential message only to its intended recipient. No commerce-event or diagnostic publication. | DEC-172/173. Invalidation/removal from active use is not permission to disclose plaintext in audit or backup. |
| Commerce notification body, redacted delivery metadata and diagnostics | Notifications owns messages/attempts; each owner limits its diagnostic information. | Existing periods remain under DEC-173. Clocks start at creation or at the recorded terminal attempt (DEC-181). |
| Purchase, per-unit funding, stock and remedy history | Ordering, Inventory, Payments, Fulfillment and After-sales retain their own authoritative facts. | Minimal redacted history is kept ninety days after safe resolution, and longer while a replay horizon or unresolved reference remains (DEC-181). Do not apply message expiry to these records. |
| Callback/source evidence and operation identities | The effect owner records minimum source/reference, outcome and association needed for replay protection or reconciliation. Raw evidence access is restricted. | Required content follows existing contracts. Raw payload retention, source replay horizons and protected-history purge follow DEC-181 and need branch capability evidence. |
| Published fixture/source files and sanitized evidence | Documentation authors maintain synthetic examples; execution evidence excludes secrets and private recipient details. | Git history is a revision record, not a privacy deletion mechanism. Do not commit actual confidential values in the first place. |

Confidentiality follows the business rule even when a schema lacks an annotation. An opaque identifier is not anonymous if it can be joined back to a person. Do not introduce cross-owner private-store reads to simplify cleanup or export.

## Clock and retention handling

DEC-181 (BR-069) sets the clocks and the minimal protected history, and the existing numerical periods stay unchanged. Protected-record deletion is allowed only for a record that is outside the ninety-day period with no replay horizon or unresolved reference remaining. Access revocation, secret invalidation and cleanup of safely separable synthetic content continue under the existing rules.

Do not reset a retention clock because of background polling, repeated callbacks, a new visit or reading a message. A terminal-outcome clock must distinguish a genuinely unresolved effect from a settled operation receiving duplicate evidence. Do not invent a callback age after which money evidence is ignored.

DEC-182 covers normal account retirement/deletion: an authenticated, owner-reviewed request with no automatic period. No existing operation may be treated as a new customer-account erase function. Staff suspension is access revocation, not deletion of staff identity or approval history. A retired demo persona is not a normal account-deletion request.

## Proposed retirement and purge procedure

1. Revoke the old interactive visit/session grants through the existing owners. Keep the original retirement decision and ensure delayed events cannot revive it.
2. Inventory owner records by class and outstanding references. Separate presentation content from minimal unit, financial, approval, operation and callback history. Cleanup has no general commerce override.
3. Remove secrets from active use and restrict confidential delivery/history. Record a redacted purge reason and reference, never the secret itself. Apply only the already-decided periods and any later expressly adopted clocks.
4. Reconcile or preserve unresolved external effects and pending owner-to-owner work. Retain the minimum safe reference/outcome evidence. Unavailable dependencies or an old backup do not prove an effect never happened.
5. Purge eligible owner-controlled synthetic/message/diagnostic content without deleting another owner's records. Record counts/class and outcome in a restricted cleanup audit. A failed purge remains pending; do not claim deletion.
6. Before restoring a checkpoint or replaying work, reapply retirement and available purge decisions, reconcile external references and prevent duplicate effects. Restoring an old file cannot revive a retired visitor or a consumed proof.

If free quotas prevent safe preservation and cleanup, suspend unsafe new work under the existing $0 policy and record the limitation. Do not silently shorten protected retention, discard unknown financial effects or activate billing. Exact purge scheduling, tombstone representation and maximum replay windows require owner/branch design; this document chooses no schema.

## Proposed access, evidence and correction boundaries

Only the relevant owner and a restricted operational process can inspect raw confidential history needed for a task. Customer/staff screens expose their existing permitted view; there is no new export, bulk search, erase or administrator bypass. A material business-evidence correction retains the existing different-administrator process and original history; a privacy cleanup cannot rewrite an accepted amount or deadline.

A future privacy request procedure must authenticate the requester, identify affected owner references and record which data can safely be removed or must remain restricted. Its scope and retained normal-account evidence follow DEC-182. Do not imply that an accepted request has already removed data from backups, delivery channels or external test systems. Those capabilities require branch evidence and an explicit procedure.

## Planned verification and remaining gates

Use controlled secret sentinels and fictional identities. Check cross-visit/account reads, stale grants, expired proof, removal from active use, purge/recovery races, callbacks after retirement, checkpoint restore and a source outage during cleanup. Compare owner records and confirm that restricted recovery cannot create a fresh purchase or repeat a payment/refund. Do not place secret values in the evidence.

All cases remain Planned. Exact branch storage/backup behavior and a reviewed execution procedure block claims of a complete privacy lifecycle. This document claims neither legal compliance nor actual removal of any data. Keep the [dashboard](../13-delivery/readiness-dashboard.md) explicit about these gates.
