# Administration and stock policies

Version 0.1 | October 2026 | Status: catalog lifecycle, ordinary stock authority and controlled staff management confirmed under DEC-156 through DEC-158; task details below apply with existing scope/permission rules.

## Authority and scope

This document expands administration in [BW-003](../04-workflows/journeys/bw-003.md), [catalog/inventory](../03-domains/catalog-and-inventory.md) and [Access](../03-domains/access-and-identity.md). Administrators manage catalog/prices/promotions, ordinary stock and other staff. Operations retain their accepted fulfillment/post-purchase permissions, including separate resale checks/restocking. All changes are scoped/audited; demo staff cannot change global settings, invite real staff or affect another visitor.

## Product and variant lifecycle

| State | Public/new-purchase behavior | Administrator action |
| --- | --- | --- |
| Draft | Private preparation; not a public purchasable offering. | Create/edit permitted product/variant facts, review and activate when ready. |
| Active | Eligible public offering subject to active parent product, valid variant facts and available quantity. | Edit permitted current facts or archive through an explicit reviewed change. |
| Archived | Reversibly retired; no new purchase admission. Historical purchases/cases remain accessible under ownership rules. | Review and restore deliberately to an appropriate draft/active state with current validation. |

No permanent product/variant deletion is available in the first release. Product lifecycle gates its variants: an active variant under a draft/archived product is not newly purchasable. A parent state change does not erase each variant's own state/history or stock. Archive/restoration cannot revive an individually archived/draft variant silently.

**Create and edit.** An administrator selects the product/variant context, enters or changes permitted business facts and current prices, reviews validation/impact, then saves the scoped change with audit. New catalog preparation uses draft; activation is a separate explicit action. Stable variant references remain intact. A rejected or competing change returns the actual validation/conflict outcome rather than silently replacing newer work.

**Activate.** Review the exact product/variant facts and current state. Activate only the intended records; activation is not stock receipt and cannot create available quantity. Out-of-stock active products may remain visible under the confirmed no-backorder policy.

**Archive and restore.** Review the selected scope and effect on new purchasing. Archive stops new admission; existing basket selections remain explained unavailable lines requiring correction. Existing accepted purchase terms, paid allocations and eligible post-purchase work are preserved and continue under their own workflows; archive is not order cancellation or product-recall authority. Restoration does not rewrite past orders or automatically increase stock.

**Price changes.** Change current variant price with audit; checkout shows changed amounts for renewed review before acceptance. Preserve already accepted purchase/quote component history under its existing rules. Product images/specification fields, form validation, asset rights and exact sample content remain design/data work; the lifecycle grants no arbitrary unsupported field or deletion action.

## Ordinary stock receipts and corrections

Administrators alone record ordinary incoming stock and manual balance corrections (DEC-157). Each action identifies the variant, confirmed single location, quantity/effect, reason/reference and responsible identity. Show the relevant existing balance and protected holds/commitments, review the proposed change and record its actual result/history. A correction is not a second receipt; retries/repeated evidence cannot add or remove quantity twice.

Ordinary management cannot oversell, release another order's commitment, create negative saleable availability or silently relabel unsaleable returned goods as new stock. If a discrepancy would invalidate existing commitments, record the discrepancy for permitted resolution rather than bypass the protected stock rules. The shortage/exception resolution policy remains distinct from permission to make a correction.

Operations may view authorized stock facts needed for their tasks and perform the already confirmed received-return resale/restocking journey. That narrow permission requires its separate condition/saleability decision and audit; it does not grant ordinary receipt, manual correction or catalogue-price authority. Inventory receives the same resale decision only once.

## Staff invitation, role change and suspension

| Action | Permitted business flow | Denied / incomplete outcome |
| --- | --- | --- |
| Invite other staff | Administrator selects the permitted operations/admin role and records an invitation. Recipient sets a password and enrolls an authenticator, or completes external staff sign-in (DEC-224), before staff activation. | No real invitations from public demo personas; incomplete enrollment grants no staff authority. |
| Change another staff role | Administrator reviews target/current role and intended permitted role, then confirms a scoped audited change. Subsequent staff actions use current authority. | No self-directed role change; cannot remove the last active administrator. |
| Suspend other staff | Administrator reviews the target and records suspension/reason; deny active staff authority thereafter. | No self-suspension and no suspension that removes the last active administrator. No history deletion. |
| Restore other staff | Administrator reviews the suspended staff context and restores permitted authority, retaining required password/authenticator protection. | Restoration cannot bypass enrollment/factor recovery or create global demo authority. |

Invitation, activated and suspended are access states rather than additional roles. An invitation does not count as an active administrator. Concurrent staff changes must preserve at least one activated, unsuspended administrator; counting an unaccepted invitation or stale screen is insufficient. These protections do not replace the separately required owner recovery procedure if all access factors are lost.

Block the acting administrator's own role and suspension changes. Normal permitted self-service credential/profile journeys remain separate and do not become staff-management overrides. Staff credentials, factor secrets and recovery codes never appear in audit/history or sample credentials.

Role/suspension changes affect future authority; they do not rewrite a refund preparer's identity or recorded history. Treatment of already admitted external financial execution and exact session revocation/recovery parameters still belongs to the security/financial specifications; no automatic undo of an external payment is introduced.

## Feedback, audit and planned verification

Show successful recorded changes, validation problems, stale/conflicting updates, permission denial, unavailable dependencies and unresolved saving truthfully. An uncertain save is reconciled before presenting success or applying the same stock/staff mutation again. Proposed screen labels/layout remain UI/UX work.

Record action, actor, target, prior/new permitted facts, reason where required and actual outcome without secrets. Preserve historical purchase/case references and staff decision identity. Planned acceptance examples include archived-product purchase denial, active-child/inactive-parent denial, preserved accepted orders, denied operations stock correction, duplicate receipt, last-admin protection, self-role/suspension denial and restored staff still needing factors. These are written scenarios, not executed tests.
