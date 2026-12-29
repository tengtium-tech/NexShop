# Role-permission matrix

Version 1.0 | December 2026 | Status: first version.

## Scope and interpretation

This is an action-level view of the [access requirements](../03-domains/02-access-and-identity.md), existing domain policies and the [role/interaction coverage](../05-experience/role-and-interaction-coverage.md). Each PERM row corresponds to the same-numbered INT interaction. It distinguishes viewing, requesting, preparing, authorizing and executing; permission for one stage does not imply permission for another.

**Own** means the verified customer account or the specific unlinked guest order proved through its stored email. **Scoped** means authorized store/workspace records for the staff action, with demonstration access restricted to the current visit. **Not granted** means the role has no established authority for that action; a future decision cannot be inferred from a visible screen. **Unresolved** means exact authority/procedure is a recorded gap, not an implicit grant or a new resolved business rule.

The customer and guest columns describe those access contexts only. Staff authority does not let a staff member impersonate the customer. Demonstration participation is a mode applied to every row, not an extra role or a blanket grant to view every customer's messages. Account verification, invitation and recovery are states rather than additional roles.

## Shopping and account authority

| Permission | Action | Guest | Customer | Operations | Administrator | Condition/source |
| --- | --- | --- | --- | --- | --- | --- |
| PERM-001 | Browse catalog | View | View | No additional grant | No additional grant | Public shopping context; INT-001, BW-004. |
| PERM-002 | Search/filter/sort | Request/view | Request/view | No additional grant | No additional grant | Catalog scope and hard filters; INT-002, BW-004. |
| PERM-003 | Select a variant | Select | Select | No additional grant | No additional grant | Selection does not reserve stock; INT-003, BW-004. |
| PERM-004 | Edit a basket | Own guest basket | Own account basket | No additional grant | No additional grant | Exact operation contracts remain GAP-EXP-005; INT-004, BW-005. |
| PERM-005 | Register an account | Request | Account journey only | No staff grant | No staff grant | Registration never grants a staff role; INT-005, BW-002. |
| PERM-006 | Customer sign-in | Request | Authenticate own account | Not staff sign-in | Not staff sign-in | Email/password or external sign-in (DEC-224); normal staff use PERM-021; INT-006. |
| PERM-007 | Verify account email | Account proof only | Prove own email | No factor bypass | No factor bypass | Purpose-specific proof; INT-007, FR-ACC-023. |
| PERM-008 | Recover customer password | Account proof only | Recover own account | No staff-factor removal | No staff-factor removal | Code to stored account email; INT-008, FR-ACC-017. |
| PERM-009 | Link guest orders | Not granted | Select eligible own matches after email verification | Not granted through this journey | Not granted through this journey | Explicit opt-in; linked order becomes account-only; INT-009, FR-ACC-009/021. |
| PERM-010 | Merge/review baskets at sign-in | Supply own guest basket during sign-in | Own account basket | No additional grant | No additional grant | Save/reconcile once; no stock or price commitment; INT-010, BW-005. |
| PERM-042 | Sign out | End own guest session | End own session | End own staff session | End own staff session | Ends the current session only; a persona ends its persona session and keeps the visit; INT-042, FR-ACC-050. |
| PERM-043 | Change own password | Not granted | Change own password with the current password | Not through this journey; staff use recovery | Not through this journey; staff use recovery | Other sessions of the account end; INT-043, FR-ACC-051. |
| PERM-044 | Manage saved delivery addresses | Not granted; enters an address at checkout | Own saved addresses, up to five | No additional grant | No additional grant | Accepted orders keep their own address; INT-044, FR-ACC-052. |
| PERM-058 | Ask the AI chat | Products, offers and delivery | The same, and own orders | No additional grant | No additional grant | Only answers; at most 30 questions a day; INT-058, FR-NTF-014, FR-NTF-017. |
| PERM-067 | Choose what happens if an item runs out | Not granted | Own account | No grant | No grant | Used for paid orders when a count finds too few units; INT-067, BR-099. |

Public shopping is available without staff authority; a staff persona using the staff workspace does not receive a separate customer identity by implication.

## Purchase and post-purchase authority

| Permission | Action | Guest | Customer | Operations | Administrator | Condition/source |
| --- | --- | --- | --- | --- | --- | --- |
| PERM-011 | Confirm purchase | Own guest checkout | Own account; verified email | Not on behalf of customer by implication | Not on behalf of customer by implication | System admits stock/promotion and verifies test settlement; INT-011, BW-006. |
| PERM-012 | Follow payment/retry | View own; fresh confirmation after definitive decline | Same | Scoped view through permitted work | Scoped view through permitted work | No human may mark a provider payment successful; reconcile uncertainty; INT-012, BW-006. |
| PERM-013 | Prove guest-order access | Request code/prove unlinked order | Use guest route only for an unlinked order with proof | No shortcut through order number | No shortcut through order number | Linked orders require owning account; INT-013, FR-ACC-008/021. |
| PERM-014 | View order/tracking/case | Proved order only | Own history/purchase | Scoped operational view | Scoped operational view | Staff data exposure follows its specific task; INT-014, FR-ACC-007. |
| PERM-015 | Cancel or request cancellation | Eligible proved units | Eligible own units | Exact staff decision authority unresolved | Exact staff decision authority unresolved | Before packing self-service; later pre-dispatch review; INT-015/024, FR-CAN-001 through FR-CAN-005. |
| PERM-016 | Request return/fault remedy | Eligible proved units | Eligible own units | Staff review uses PERM-025 | Staff review uses PERM-025 | Request is not authorization/inspection/refund; INT-016, BW-009. |
| PERM-017 | Select/accept exchange quote | Eligible proved case | Eligible own case | Prepare permitted case work; quote authority detail open | Same | Customer acceptance does not replace stock/payment/refund gates; INT-017, BW-010. |
| PERM-018 | Report non-delivery | Proved order within deadline | Own order within deadline | Investigation uses PERM-027 | Investigation uses PERM-027 | Report is not confirmed loss; INT-018, BW-011. |
| PERM-019 | View updates/mute commerce email | Own proved guest order only (DEC-167) | Own account-wide setting (DEC-167) | No customer preference override established | No customer preference override established | Requested proof/recovery separate; pre-send check and no-backlog future resumption under DEC-168; INT-019, BW-013, OPEN-015. |
| PERM-045 | View order receipt | Own proved order only | Own purchases | Scoped operational view only (PERM-014) | Scoped operational view only (PERM-014) | Test purchase, not a tax invoice; INT-045, FR-CHK-035. |
| PERM-049 | Confirm receipt | Own proved order after delivery is recorded | Own purchases after delivery is recorded | Not granted | Not granted | Status step only; never changes a deadline; INT-049, FR-CHK-038, BR-083. |
| PERM-068 | Follow a parcel | Not granted | Own order | Through the order | Through the order | Steps as the shipper reports them; INT-068, BW-007. |
| PERM-069 | Look behind an order | Not granted | Own order | No grant | No grant | Only on a developer computer. The online store does not have these tools; INT-069. |

## Staff-task authority

| Permission | Action | Guest | Customer | Operations | Administrator | Condition/source |
| --- | --- | --- | --- | --- | --- | --- |
| PERM-020 | Activate invited staff access | Valid invitee proof only | Valid invitee proof only | Invited-role activation | Invited-role activation | Eligibility requires invitation, password and authenticator, or external sign-in proving both (DEC-224); an account alone grants nothing; INT-020, FR-ACC-020. |
| PERM-021 | Normal staff sign-in | Not without staff eligibility | Not without staff eligibility | Authenticate eligible identity | Authenticate eligible identity | Dedicated entry; password plus authenticator, or external sign-in proving both; INT-021, DEC-149, DEC-224. |
| PERM-022 | Recover/replace staff factor | Not granted | Customer reset cannot remove it | Request recovery/use own recovery proof | Same; a different administrator may authorize controlled re-enrollment | Audit and controlled checks required; full procedure open; INT-022, FR-ACC-022/024. |
| PERM-023 | Pack/fulfill/record shipment work | Not granted | View own progress only | Scoped permitted work | Scoped permitted work | Exact action/evidence/correction matrix open; no real delivery. Includes the payment provider name of a parcel, never a payment identifier (DEC-234); INT-023, BW-007. |
| PERM-024 | Decide post-packing cancellation | Request only | Request only | Decide an eligible request before handover; initiate cancellation of an unfulfillable paid purchase; no financial approval | Same as operations | Recheck the authoritative phase at commitment; DEC-175, BR-066; no role-name override; refund approval stays with a different administrator; INT-024. |
| PERM-025 | Authorize return/exchange and inspect | Request/view own case | Request/view own case | Authorize/record scoped inspection | Same | Policy eligibility and audit; no automatic refund/restock; for a fault, a replacement or, only when out of stock, a refund (DEC-231); INT-025, FR-ACC-027. |
| PERM-026 | Resale check/restock received returns | Not granted | Not granted | Assess eligible goods; restock once | Same | Condition/saleability/quantity/identity audit; DEC-169 records failed units as non-saleable, with no disposal/repair; not general stock authority; INT-026, FR-INV-012/016. |
| PERM-027 | Confirm loss/non-receipt/missing units | Report/view own case | Report/view own case | Evidence review and audited scoped finding | Same | DEC-170 permits scoped missing-unit findings/remedy handoff; finding does not authorize a refund; INT-027, FR-ACC-029, FR-SHP-019. |
| PERM-028 | Prepare an ordinary refund proposal | Request eligible remedy only | Request eligible remedy only | Prepare scoped proposal | Prepare scoped proposal | Original eligible amounts and prior/pending adjustments; INT-028, FR-RFD-001. |
| PERM-029 | Approve/reject and execute refund terms | View own outcome only | View own outcome only | Cannot authorize | Authorize only another identity's proposal | Verified system/provider execution follows approved terms; material change needs fresh approval; INT-029, FR-ACC-012. |
| PERM-046 | Look up an order | Not granted | Not granted; own history is PERM-014 | Find by reference or exact email within scope | Find by reference or exact email within scope | Results mask the email; INT-046, FR-CHK-036. |
| PERM-057 | View customers | Not granted | Not granted; own history is PERM-014 | List and one customer, email masked | List and one customer, whole email (DEC-236) | Read-only. A search takes part of a name or a complete email; couriers are refused; INT-057, FR-CHK-043, DEC-235. |
| PERM-059 | Ask the AI chat about open work | Not granted | Not granted | Own work | Own work | A courier asks about the own parcels. Only answers and is not saved; INT-059, FR-NTF-019. |
| PERM-060 | Read AI chats of customers | Not granted | Own chat | All | All | A courier reads only chats about parcels of the own shipper; INT-060, FR-NTF-018. |

Technical compensation is a separate system policy with narrowly defined eligibility, audit and duplicate protection under DEC-049/068/087. It is not a staff permission to bypass approval by choosing a technical-failure reason. No customer or staff screen may manufacture a successful payment/refund outcome.

## Administrator management authority

| Permission | Action | Guest | Customer | Operations | Administrator | Condition/source |
| --- | --- | --- | --- | --- | --- | --- |
| PERM-030 | Manage products/variants | Read public facts only | Read public facts only | No editing grant | Create/edit draft, activate, archive/restore scoped catalog | DEC-156 selects lifecycle; no permanent deletion. Forms/assets/data details remain GAP-EXP-001/006; INT-030, WF-CAT-002. |
| PERM-031 | Manage prices/availability | Read public facts only | Read public facts only | No editing grant | Manage current catalog/prices and confirmed lifecycle | Accepted terms preserved; DEC-156 lifecycle applies; no permanent deletion; INT-031, FR-CAT-004. |
| PERM-032 | General stock management | View public availability only | View public availability only | No general adjustment grant; PERM-026 is narrow | Ordinary stock receipts/corrections with reason/audit (DEC-157) | No bypass of reservations or double restocking; INT-032, OPEN-001/003; separate resale scope retained. |
| PERM-033 | Manage promotion codes/rules | Apply one eligible code at checkout | Same | View applied discounts on scoped orders only | Create/change/activate/disable with audit | Supported rules/history only; DEC-164 preserves admitted eligibility and consumed-plus-held capacity; exact edit/admission contracts remain open; INT-033, FR-ACC-028. |
| PERM-034 | Manage staff access | Invitee journey only | Invitee journey only | No management grant | Invite and manage other staff roles/suspension/restoration (DEC-158) | Real demo invitations disabled; no self role/suspension change or last-active-admin removal; owner recovery remains separate; INT-034, FR-ACC-020. |
| PERM-035 | Last-administrator lockout recovery | No application grant | No application grant | No application grant | No self-authorized bypass | Owner procedure outside the application under DEC-172 (offline material, recorded reason, ended sessions, fresh enrollment); no new dashboard role/screen and no refund, stock or customer-data override; INT-035, FR-ACC-024. |
| PERM-047 | View store overview | Not granted | Not granted | Same overview as administrators, as the workspace home page (DEC-226) | Order activity, parcels by delivery company and low-stock warnings | Composed from owner reads; couriers are refused; INT-047, FR-ACC-054, FR-INV-017. |
| PERM-048 | View audit history | Not granted | Not granted | No grant | Read-only staff-access and stock adjustment history | No secrets, codes or proof; INT-048, FR-ACC-053, FR-INV-018. |
| PERM-054 | Manage return warehouses | Sees only the address on their own case | Sees only the address on their own case | Read the list and choose one under PERM-025; no editing grant | Add, change and remove | At least one stays; grants no stock authority and changes no existing case; INT-054, FR-RET-021, DEC-230. |
| PERM-055 | Choose the payment provider | Not granted | Not granted | Not granted | Read, and change with a reason | Only a provider that is set up; new payments only; never marks a payment successful; INT-055, FR-CHK-040, DEC-232. |
| PERM-056 | View provider messages | Own order | Own order | Not granted | All, read-only | Listed safe fields only; couriers are refused; INT-056, FR-CHK-041, DEC-233. |
| PERM-061 | Make or end a sale | Sees the price | Sees the price | View | Make and end | A sale is not edited; every change is kept; INT-061, FR-ACC-028, FR-CHK-044. |
| PERM-062 | Set or switch off free delivery | Sees the offer | Sees the offer | View | Set and switch off | Standard delivery only; every change is kept; INT-062, FR-CHK-047. |
| PERM-063 | Watch disputes | Not granted | Not granted | Not granted | View | The answer is given at the payment gateway; INT-063. |
| PERM-064 | Read the money ledger | Not granted | Not granted | Not granted | View | Nobody can change or delete a line; INT-064, FR-CHK-050. |
| PERM-065 | Choose the email or text service and send a failed message again | Not granted | Not granted | Not granted | Read, and change with a reason | Only a service that is set up; INT-065, FR-NTF-012, FR-NTF-013. |
| PERM-066 | Choose the AI service | Not granted | Not granted | Not granted | Read, and change with a reason | Only a service that is set up; INT-066, FR-NTF-013. |

## Courier authority in the demonstration

The courier is a demonstration role with sample accounts only (DEC-227, FR-ACC-057). A guest, customer, operations staff member or administrator has none of the authority below, and a courier has no other staff or customer authority.

| Permission | Action | Courier | Condition/source |
| --- | --- | --- | --- |
| PERM-050 | View courier parcels | Own delivery company's handed-over parcels, with deliveries of the last day | Another company's parcel answers as not found; INT-050, FR-SHP-020. |
| PERM-051 | Accept a parcel and record its progress | Own delivery company's undelivered parcels | Accept first; then out for delivery or a failed attempt with a reason; INT-051, FR-SHP-020. |
| PERM-052 | Record the delivery | Own delivery company's accepted parcels | The courier's record is the delivery evidence; it authorizes no refund or remedy; INT-052, FR-SHP-020. |
| PERM-053 | View and collect return pickups | Pickups assigned to their own delivery company | Only the company that delivered the order gets the pickup; collecting records the return handover and authorizes no receipt, inspection or refund; INT-053, FR-RET-020. |

## Demonstration restrictions across all roles

| Permission | Interaction | Permitted behavior and boundary |
| --- | --- | --- |
| PERM-036 | Enter a sample visit | Start/resume only the current isolated visit; sample credentials never open real staff access. INT-036, BW-001. |
| PERM-037 | Switch personas | Select permitted identities in the same visit; retain customer ownership and distinct refund preparer/approver identity. No cross-visitor data or global powers. INT-037. |
| PERM-038 | Follow guide/explore freely | Navigation/instructions never execute commerce actions or waive domain guards automatically. INT-038. |
| PERM-039 | Read sample messages | Only the authorized persona/recipient and visit scope. No real customer codes; exact recipient visibility still GAP-EXP-007/009. INT-039. |
| PERM-040 | Reset/expire own visit | Confirm own-visit reset; deny expired grants and retire safely. No other visitor reset. INT-040. |
| PERM-041 | Inspect startup/status and retry | Project/status links and reconciled own-visit initialization only; no replay of purchase/refund actions or false readiness. INT-041. |

Every demo role is barred from real staff invitations, global settings and other visits. Any later simulation of staff activation must be specified as synthetic; this matrix does not approve an invitation bypass or normal-staff authenticator bypass for demonstration access.

DEC-165/166 require structured return/fault details without file uploads and deny discretionary return-policy deadline/condition exceptions to both staff roles. Staff authorization/inspection and different-administrator refund approval remain separate. See [returns and exchanges](../03-domains/08-returns-and-exchanges.md).

## Authorization review checks

1. Verify the eligible identity, action, ownership/workspace and current business state at the consequential operation; menu visibility alone is insufficient.
2. Keep viewing, requesting, preparing, authorizing and executing separate. Inspecting a return cannot approve a refund; preparing a shipment cannot prove carrier handover.
3. Block self-approval and cross-customer/cross-visit access even after navigation, role switching or repeated actions.
4. Show unresolved authority as a gap in the design; do not add an executable prototype action that silently supplies it.
5. Review the [limits of the screens](../05-experience/role-and-interaction-coverage.md#limits-of-the-screens) before treating permissions as complete. Implementation enforcement, threat/trust design and service authorization remain later specifications; no security or runtime test has been executed by this matrix.
