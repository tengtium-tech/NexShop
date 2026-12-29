# Demonstration path wireframe notes

Version 1.0 | December 2026 | Status: first version.

These low-fidelity arrangements illustrate the [demo-path screen details](demo-path-screen-details.md). They are documentation sketches, not application code or an adopted visual design. The linked task detail and existing permission matrix are authoritative. A bracketed control appears only when its existing actor/state permits it.

## Entry and workspace shell

```text
NexShop | Sample mode | Current visit status | About
Sample account / persona choices
[Use sample access] [Browse as guest] [Guided demo]
Normal customer sign-in | Dedicated normal staff entry
Initialization or busy/unavailable feedback | [Retry]
```

On readiness, keep the persona/visit banner above the permitted task navigation. Keep the customer storefront separate from the shared staff workspace. Start fresh opens a confirmation describing retirement of this visit only; it does not run until the visitor confirms.

## Store, variant and basket

```text
Query [                    ] [Search] | Mode and sort
Visible filters | Interpretation / clarification / conflict
Qualifying product cards -> selected matching variant detail
Variant facts | Current price | Sourced availability
Requested quantity [ ] [Add to basket]
Basket: variant | requested quantity | review flags | [Edit/remove]
Saved/merge progress or problem | [Retry same merge] [Checkout]
```

Never replace a no-match state with a provider error or silently reduce a requested shortage. Product explanations use catalog facts. The pending merge state can keep browsing available while blocking checkout under the existing rule.

## Purchase review and outcome

```text
Selected variants and quantities | Current reviewed prices
Synthetic destination | Delivery choice and source
One promotion | Item / discount / tax / delivery components
Final reviewed total | Changes needing renewed review
[Place order] -> Recorded operation and actual progress
Purchase state | Payment state | Next permitted action
```

Use an explicit final action. Hide no charge behind a changed total. The layout shows the remaining validity of the delivery choice (DEC-184) and clears the basket only when it is unchanged (DEC-185). A pending result keeps the same operation context; it is not a new-payment button.

## Staff work and case detail

```text
Staff persona / role | Permitted work sections
Scoped queue -> selected order/case
Original/remaining quantities | Actual phase and evidence
Decision history | Guard / unresolved work
[Permitted next action] [Record reason/findings]
Financial progress separate from physical progress
```

Fulfillment distinguishes packing, label and handover. Inspection distinguishes return authorization, receipt, findings and a separate resale/non-saleable decision. Corrections retain original facts and the existing different-administrator step. There are no deadline overrides, disposal controls or general stock corrections for operations.

## Exchange and delivery resolution

```text
Original claim and eligible units | Customer-selected remedy
Replacement variant | Credit and replacement components
Reviewed settlement | Stock / payment / refund gate state
[Accept eligible quote / remedy] or [Choose available alternative]
Actual progress | Shortage / expired hold / unresolved feedback
```

The exchange case uses its existing same-product and funding rules. Delivery findings and customer remedy choice are separate. A late arrival or an unresolved policy does not gain an action merely because the sketch contains a resolution region.

## Refund proposal and approval

```text
Current proposal revision | Preparer identity
Reason / eligibility | Original components and funding payments
Prior and pending refunds | Proposed eligible amount
[Prepare/revise] or [Approve/reject as different administrator]
Authorization | Handoff | Actual financial outcome
```

Show only the action permitted to the current identity. Use an explicit confirmation naming the reviewed proposal/revision, then owner revalidation. Approval is not completion. There is no manual success toggle or cross-payment value transfer.

## Progress, inbox and review

```text
Current authoritative order/case progress
Historical milestone messages -> ownership-checked current task
Commerce preference scope | enabled/muted | [Save]
Private synthetic inbox for the selected persona
Message history | [Return to permitted task]
```

Muted email does not hide progress. A message cannot grant ownership or reverse a later state. Keep keyboard focus order aligned with the content order, label errors in text and announce pending/results accessibly. These remain Planned design checks; no UI or accessibility execution is claimed.

## Order and case timeline

```text
Order NX-000123 | Timeline | Estimated delivery: {earliest day} to {latest day}
[done] Order accepted  [done] Payment confirmed  [current] Packing
[pending] Handed to the carrier  [pending] Out for delivery
[pending] Delivered, expected by {latest day}  [pending] Received
Closed (declined or expired) or Cancelled replaces the later steps when it applies
[I received my order] appears only after delivery is recorded
Case timeline: Requested > Authorized > Handed over > Received > Inspected > Resolved | Inspection result
```

The layout marks a step done only when the owner has recorded it. Held shows on the current step. The arrival control is a status step and changes no deadline.

## Account settings and receipt

```text
Account: Change password [current] [new] [Save]
Saved addresses (up to five): label | address | [Make default] [Update] [Remove]
Checkout: saved addresses listed, none preselected unless the customer chose a default
Order receipt: accepted terms and amounts | committed cancellations and completed refunds | test purchase notice
Header: [Sign out]
```

## Staff lookup, overview and audit

```text
Order lookup: [Reference] or [Customer email] [Search] -> masked results
Store overview (operations home, administrator overview): period choice | orders accepted with current states | queue links | low stock at 5
Audit history: staff-access actions | stock adjustments | payment provider changes | newest first, read-only
```
