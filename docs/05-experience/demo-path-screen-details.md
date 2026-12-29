# Demonstration path screen details

Version 1.0 | December 2026 | Status: first version.

Scope: the existing BW-001 through BW-013 paths exercised by the [sample pack](../02-business/07-demonstration-sample-data.md). This is a bounded task specification, not a replacement for all forty-five screen families. Existing [permissions](../09-security/role-permission-matrix.md), [screen catalog](screen-and-navigation-catalog.md) and written workflows remain authoritative. Unanswered behavior stays OPEN in the [owner-decision queue](../13-delivery/owner-decisions-needed.md).

The [wireframes](demo-path-wireframes.md) illustrate these details and add no rule. No application UI or complete prototype is built here. Full staff-management/catalog forms, all recovery variants and unrelated screens remain outside this batch.

## Shared presentation and feedback

Show the selected visit/persona and synthetic/test labels on the relevant task. Customer work and staff work remain separate surfaces; staff use one workspace with permitted sections. Role switching changes only the authorized persona context. The guide navigates; it never submits a purchase, decision or refund.

Each task needs loading, empty, field-validation, denied, pending/unresolved, success and failure presentation where applicable. Preserve entered values after a correctable rejection. For an uncertain mutation, show its recorded operation progress and retry/reconcile path, not a fresh effect. A late response cannot overwrite another persona's current screen.

Use associated field labels, readable error summaries, keyboard traversal, visible focus, descriptive headings and status announcements. Do not rely on color alone. Move focus to a result/error summary after submission without losing the task context. At narrow width, stack summary and action regions while preserving reading order. Exact styling and viewport values are design choices; none is a new business policy.

## Entry, guide and identity

### Start or resume the visit — BW-001

Families: SCR-001/032/034/035; PERM-036 through PERM-040. Use OP-DEM-001/002/003/005/006/007/008/010 and existing sample credentials from the fixture source. Present sample access, Browse as guest, Guided demo and About this project. Never reuse these values for normal staff or provider access.

Action: start the original scoped visit, show owner initialization and enable task navigation only when ready. Busy offers retry without a queue; unavailable entry retains project/source links when the frontend is reachable. Expired or retired grants cannot resume old records. Start fresh requires explicit confirmation that it retires only this visit. Keep original startup timing through retry.

The selected persona and guide step remain visible in the task header. The persona selector lists only this visit's existing membership. Empty membership or initialization errors do not produce a fabricated persona or ready state. The Proposed source-throttle copy differs from actual admitted-startup delay.

### Customer or guest proof — BW-002

Families: SCR-003/004/010/012/033; PERM-007/008/009/013. Use OP-ACC-003/004/005, OP-ORD-008/009 and the private synthetic inbox operations for synthetic personas only. Keep normal proof delivery outside the sample inbox.

Inputs: order reference for the guest route, purpose-bound code, or selected linkable purchases after account verification. Show generic request feedback and the applicable existing proof limits through the canonical access policy. Do not reveal a stored recipient before ownership proof. Invalid/expired/consumed proof offers the permitted next step; a pending send is not a valid grant.

Linking is explicit selection, not an automatic consequence of matching email. Show the selected order references and account-only consequence before the link command. After commitment, deny the old guest route. Use the sample guest order only under its existing scope; changed-email or already-linked exceptional behavior remains OPEN.

### Staff entry and workspace — BW-003

Families: SCR-018/021/025/026/032, with existing administrator sections reachable only under their defined permissions. Normal staff entry uses OP-ACC-010 and the existing factors; a customer sign-in cannot open staff tasks. Demo persona selection remains synthetic and does not modify normal staff authentication.

The task shell offers fulfillment, cases and refund preparation to operations, plus permitted approvals/management to administrators. Show denied action feedback if an owner rejects stale authority. Real invitations/global settings remain disabled in the public demo. This path does not invent bootstrap, owner-recovery or complete administration forms.

## Shopping and purchase

### Browse, search and select a variant — BW-004

Families: SCR-005/006; PERM-001/002/003. Use OP-CAT-001/002/004, with sourced availability from OP-INV-001. Display query, explicit filters, interpretation/conflict or clarification, actual search mode, stable sort and one qualifying variant per product card. The card opens that variant; details show current facts, price and sourced availability.

Inputs: shopper query, existing supported filters/sort, selected variant and requested quantity. Unsupported/ambiguous input asks for clarification without silently choosing a hard constraint. Empty catalog, genuine no matches and dependency unavailability have different feedback. Out-of-stock variants stay visible but cannot be admitted to purchase. Do not invent an image asset or usage right.

### Basket and merge review — BW-005

Family: SCR-007; PERM-004/010. Use OP-BSK-001 through OP-BSK-006. Show variant, requested quantity, current price, shortage/discontinued flags and saved/merge status. A basket holds no stock or accepted price.

Actions: edit/remove a line, sign in and review the recorded combined basket, retry the same unresolved merge. Preserve requested shortages; block checkout until the existing corrective conditions hold. A merge error leaves browsing and recoverable data intact. After an accepted purchase the basket is cleared only if it is unchanged; otherwise it stays and the screen says the earlier purchase completed (DEC-185).

### Checkout review and recorded outcome — BW-006

Families: SCR-008/009; PERM-011/012. Use OP-ORD-001/002/003, delivery choices from OP-FUL-001/002 and owner progress reads. Show selected variants/quantities, eligible synthetic address, chosen service/source, one promotion, component amounts and final total. Inputs must match the existing request fields; a new screen label cannot add a contract field.

Final Place order explicitly submits reviewed terms. While unresolved, retain operation context and show pending progress. Changed terms require renewed review. Definitive rejection identifies the issue and preserves shopping intent. Zero total shows no payment required. Verified test-payment outcome and purchase readiness remain separate. A browser return page cannot prove payment success.

A delivery choice is valid for ten minutes or until its source expires (DEC-184), and an exchange quote for fifteen minutes (DEC-183). The review screen shows the remaining validity and asks for renewed review when it ends. The basket is cleared only when unchanged (DEC-185).

## Staff and post-purchase work

### Pack and hand over — BW-007

Family: SCR-021; PERM-023. Use OP-FUL-003/004/005/006/007. The pack's awaiting-packing order supplies the walkthrough. Show remaining purchased units, authoritative phase, cancellation guard state and test/simulated shipment source.

Actions: start packing, prepare the same test shipment and record authorized handover. Keep label/packing/handover distinct. Disable an incompatible action while a change guard is unresolved; a failed owner recheck reloads actual state. Never claim a label is dispatch or silently split the original order.

### Cancel permitted units — BW-008

Families: SCR-013/021; PERM-015/024. Use OP-ORD-015/016/017/024. Show original remaining eligible quantities, current packing/handover boundary, cancellation decision and separate refund progress.

Before packing, an owning customer/guest can request the eligible cancellation. The sample packing-started order demonstrates operations/administrator review before handover. Inputs are selected quantities and the required recorded reason/context from the existing operation. A stale phase is denied or pending; do not show completed cancellation from a request alone. Protected pending-payment cancellation retains the existing reconciliation path. Ordinary refunds still require their separate approval.

### Return, receipt, inspection and resale — BW-009

Families: SCR-014/023/024; PERM-016/025/026. Use OP-AFT-001 through OP-AFT-007 and OP-AFT-022 through OP-AFT-026 and OP-AFT-030. The pack's authorized return is a resume path, not a second overlapping request for the same units. For a new eligible request, show reason, affected quantities and description with no file-upload control.

The staff view distinguishes authorization, recorded handover, physical receipt and inspection findings. Show recorded timestamps and applicable deadline, condition/accessory findings and a reasoned outcome. Do not enable discretionary deadline/condition overrides. A separate resale action records eligible or non-saleable quantities and reason; refund progress cannot automatically restock. No disposal/repair controls exist.

Authorizing also sets how the items come back, with drop-off preselected (DEC-229). A drop-off also needs a warehouse; none is preselected, and the address the buyer will see is shown once one is chosen (DEC-230). For a fault the action names what the stock allows, replacement or refund (DEC-231). After a passed inspection the view shows the replacement parcel and its status, or the pending refund with the choice to send a replacement when stock is back. For a pickup the staff view names the delivery company that delivered the order, waits for its courier and offers only the change to a drop-off. For a drop-off the buyer's receipt number is filled in for staff to confirm.

Material factual correction uses OP-AFT-020 for the requester and OP-AFT-021 for the different-administrator decision; a handover, delivery or tracking fact uses OP-FUL-019 and OP-FUL-020. Show original fact, requested change and decision history without fabricating supporting evidence. Detailed disputed-evidence criteria remain OPEN.

### Review and accept an exchange — BW-010

Family: SCR-015 with permitted staff case work; PERM-017/025. Use OP-AFT-009/010/011/012 and existing case progress. The pack's inspection-passed case supplies its same-product replacement and settlement example; read its values from the fixture/case source rather than another price table.

Show original recorded credit and funding, replacement variant, item/tax/delivery components, signed settlement and actual hold/payment/refund progress. No new promotion field. Acceptance rechecks the owner facts and admits stock before extra payment. Shortage offers another available same-product variant or an eligible ordinary refund. A required approved difference refund may remain outstanding after dispatch; show both facts accurately. The quote shows its fifteen-minute validity (DEC-183), and a new quote is reviewed after it ends.

### Investigate a delivery report — BW-011

Families: SCR-016/022; PERM-018/027. Use OP-FUL-012/013/014/015 and OP-AFT-013/014. The sample unlinked guest investigation requires guest proof before customer access. Show recorded parcel milestones, report, affected missing units where relevant, staff finding and remedy progress separately.

Staff records evidence/reason before confirming loss, non-receipt or missing contents. After the finding, the customer chooses the existing exact-unit replacement/refund option. Show stock shortage and retained delivery for a partial missing-content refund without proposing a new amount rule. Late arrival pauses further consequential work for review; the still-OPEN surplus-return policy supplies no automatic action.

### Prepare, approve and follow a refund — BW-012

Families: SCR-025/026; PERM-028/029. Use OP-PAY-006/007/008/009/012/013, and show progress from those reads. OP-PAY-016 is service-only, so no screen calls it. The pack's waiting proposal supplies the refund walkthrough. Show preparer, current proposal revision, eligible components/per-payment funding, prior/pending refunds and requested amount before approval.

Operations or an administrator prepares. Only a different current administrator can approve/reject the exact revision; persona switching never removes preparer identity. If authority is lost before handoff, show fresh-approval required under the existing policy. A changed proposal needs renewed approval. Submitted, unresolved, completed and failed financial outcomes remain separate. Provide no mark-success, generic replay or live-payment control.

## Progress and private inbox — BW-013

Families: SCR-011/017/033; PERM-014/019/039. Use OP-NTF-001 through OP-NTF-005 and owning order/case reads. Show authoritative current progress even if email is muted or fails. The synthetic inbox shows only this persona's visit-scoped messages, with their actual historical meaning.

The preference form names its account-wide customer or proved guest-order scope, current enabled/muted value and save outcome. Re-enabling resumes future milestones without catch-up; handed-off messages cannot be recalled. Requested verification/recovery is separate. A message link repeats ownership checks and opens current state rather than an old milestone snapshot.

## Added capabilities (DEC-196 and DEC-203 to DEC-217)

These tasks were added after the first path details. Each uses only existing permissions and the Proposed contracts.

### Sign out, password and saved addresses — BW-001, BW-002, BW-006

Families: SCR-036; PERM-042 through PERM-044. Use OP-ACC-020 to OP-ACC-024 and OP-ACC-026. Every signed-in actor sees a sign-out control in the shared header. Signing out of a demonstration persona ends only the persona session and returns to the persona choice; the visit stays. A repeat sign-out shows the signed-out state. Account settings let a customer change the password with the current password, after which the account's other sessions end, and keep up to five saved addresses: add, update, remove and choose the default. Saving never chooses a default; with none chosen, checkout lists the saved addresses without preselecting one. An edit that conflicts with a newer change shows a renewed review.

### Follow an order from acceptance to receipt — BW-006, BW-007, BW-013

Families: SCR-011, SCR-037; PERM-045 and PERM-049. Use OP-ORD-004, OP-ORD-005, OP-ORD-025 and OP-ORD-028. The order page and the order list show one timeline: accepted, payment confirmed, packing, handed to the carrier, out for delivery, delivered, received. Both also show the estimated delivery range while the order is on its way (DEC-228). A step is done only when its fact is recorded. Payment confirmed does not apply to a zero total. A cancelled order shows the later steps as not applicable, a declined or expired order ends on closed, and a paused step shows as held. Only the original parcel moves the shipping steps. After the carrier's delivery is recorded, the customer can choose that the order arrived; this is a status step and shows no change to any deadline. The order receipt is available once the purchase has reached readiness and lists only committed cancellations and completed refunds, labeled a test purchase and not a tax invoice. Pending payments and proposed refunds stay on the order page.

### Follow a return, exchange or delivery remedy — BW-009, BW-010, BW-011

Families: SCR-014, SCR-015, SCR-016. Use OP-AFT-015 and OP-AFT-016. The case page shows a timeline: requested, authorized, handed over, received, inspected, resolved, with the inspection result once recorded. A delivery remedy shows handover, receipt and inspection as not applicable, and a rejected request shows the later steps as not applicable. The customer never sees payment identifiers or per-payment funding lines; refund progress comes from the refund outcome view (OP-PAY-019).

### Staff lookup, store overview and audit — BW-003, BW-012

Families: SCR-038, SCR-039, SCR-040; PERM-046 through PERM-048. Use OP-ORD-026, OP-ORD-027, OP-INV-016, OP-INV-017 and OP-ACC-025. Operations and administrators find an order by exactly one of a reference or an exact customer email; the results mask the email and there is no list of all orders. Operations staff and administrators share one overview; for operations it is the workspace home page. It shows orders accepted in the chosen period with their current states, links to the work queues, and low-stock warnings at five units. Only the period can be changed (DEC-226). The audit view is read-only: staff-access actions, stock adjustments and payment provider changes (DEC-232), newest first, with no secrets. There is no product or price change history in the first release.

## Coverage and review gates

All thirteen journeys have a task path above. This is not full coverage of every administrative, recovery or screen-family variant. Keep GAP-EXP-001 through GAP-EXP-009 visible in the [existing register](role-and-interaction-coverage.md#remaining-specification-gaps). Quote validity, basket clearing and the contract questions were settled by DEC-183 to DEC-195. Remaining items stay linked to their decision records rather than chosen through layout.

Planned review: walk each path as its allowed actor; exercise loading/empty/invalid/denied/pending/success/failure feedback; compare displayed components with owner values; test keyboard/focus and narrow-width order; repeat a persona switch, old message link and retired-visit request. No review outcome, application test or readiness approval is recorded by these descriptions.
