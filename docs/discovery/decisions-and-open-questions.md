# NexShop decisions and open questions

Version 0.1 | October 2026. Confirmed requirements, proposals, and verification tasks are explicitly separate.

## Confirmed decisions

| ID | Decision | Source |
| --- | --- | --- |
| DEC-001 | Strict $0 budget; no paid resources or automatic billable overages; hosting must work without adding a payment card under DEC-119, strengthening the original preference | PQA-001, PQA-122 |
| DEC-002 | Complete public recruiter demo linked from LinkedIn/resume | PQA-002 |
| DEC-003 | Language-neutral microservices from the start; technology selection belongs to each implementation branch | PQA-003, PQA-019 |
| DEC-004 | Demonstrate full-stack, backend, and search relevance engineering | PQA-005 |
| DEC-005 | Single physical-product retailer selling tech accessories | PQA-006, PQA-008 |
| DEC-006 | Shared demo credentials with data separated per visitor session | PQA-007, PQA-014 |
| DEC-007 | Natural-language product search is the initial search capability | PQA-009 |
| DEC-008 | Customer storefront and staff operations dashboard | PQA-012 |
| DEC-009 | US market, USD, synthetic addresses and test operations | PQA-013 |
| DEC-010 | Limited stock with reservations, concurrency protection, and release on failed/expired payment | PQA-015 |
| DEC-011 | Test-mode payments; provider selection belongs to the implementation branch | Product baseline, PQA-020 |
| DEC-012 | A test shipping adapter plus explicitly labeled simulator, subject to free access; provider selection belongs to the implementation branch | PQA-010, PQA-011, PQA-020 |
| DEC-013 | Tracking, cancellation, refunds, returns, and exchanges all remain in product scope | PQA-016 |
| DEC-014 | No paid inference dependency first; optionally add verified free hosted inference later | PQA-017 |
| DEC-015 | Maintain discovery, Q&A, workflows, specifications, decisions, and a design journal; deliver documentation/source/tasks on GitHub | PQA-004 |
| DEC-016 | Maintain documentation and future source in the NexShop repository | PQA-018 |
| DEC-017 | Keep the shared product baseline and root overview technology-neutral; implementation branches specify their stack, setup, and verified capabilities | PQA-019 |
| DEC-018 | Concrete languages, frameworks, tools, providers, and hosting candidates are documented only in the relevant implementation branch; shared documents link to it | PQA-020 |
| DEC-019 | Maintain a shared overview Project and a separate delivery Project for each implementation branch; reuse the same repository issue across its overview and implementation board | PQA-021 |
| DEC-020 | Support public browsing/basket preparation, guest checkout, and signed-in customer checkout | PQA-022 |
| DEC-021 | Include registration, sign-in, and account recovery; optional pre-created demonstration identities supplement the normal account journeys | PQA-023 |
| DEC-022 | Separate operations staff and store administrator roles; exact action permissions and approval limits require further specification | PQA-024 |
| DEC-023 | Guest order access requires a short-lived code sent to the order's stored email address; an order reference alone is insufficient | PQA-025 |
| DEC-024 | Offer eligible guest orders for explicit customer-selected linking after account-email verification; do not link automatically | PQA-026 |
| DEC-025 | Operations staff prepare ordinary customer/staff refund proposals; store administrators authorize them. The narrow technical-compensation exception is DEC-049 | PQA-027, PQA-052 |
| DEC-026 | Allow registration and sign-in before email verification, but require verification before account-based checkout and guest-order linking | PQA-028 |
| DEC-027 | Ordinary refund approval requires an administrator with a different staff identity from the preparer; self-approval is prohibited. Qualified system compensation follows DEC-049 | PQA-029, PQA-052 |
| DEC-028 | Optional demonstration access supports customer, operations, and administrator roles within isolated synthetic data; real staff invitations, global settings, and cross-visitor access are disabled | PQA-030 |
| DEC-029 | Normal customer sign-in uses email and password; verification and recovery remain separate journeys | PQA-031 |
| DEC-030 | Demonstration workspace access expires at the earlier of two hours idle or one day from creation; expired visits restart in fresh isolated data | PQA-032 |
| DEC-031 | Combine guest and saved account baskets at sign-in and present the result for review; validate quantities, prices, and availability before checkout | PQA-033 |
| DEC-032 | Customer password recovery uses a short-lived code delivered to the account's stored email before choosing a new password | PQA-034 |
| DEC-033 | All normal operations-staff and administrator accounts require password and authenticator-app verification at sign-in | PQA-035 |
| DEC-034 | Demonstration personas receive only workspace-scoped synthetic messages in a private in-app sample inbox; normal customer codes and delivery remain separate | PQA-036 |
| DEC-035 | Normal staff access begins with an administrator invitation, password setup, and authenticator enrollment; no staff access before setup is complete | PQA-037 |
| DEC-036 | Linking a guest order to an account invalidates previous guest access and disables the guest-verification route for that order; access requires the owning account | PQA-038 |
| DEC-037 | Issue single-use authenticator recovery codes at staff enrollment; recovery without those codes requires a separate controlled process | PQA-039 |
| DEC-038 | Registered-customer email verification uses a short-lived code sent to the account email | PQA-040 |
| DEC-039 | Emergency staff factor recovery requires controlled identity verification and authorization by a different administrator, plus an audit record; last-administrator lockout uses a separate owner procedure | PQA-041 |
| DEC-040 | Provide a confirmed Start fresh action scoped to the current demonstration visit; create fresh isolated data and safely retire its previous workspace | PQA-042 |
| DEC-041 | Group selectable product configurations on one product page; each sellable variant owns an identifier, price, and stock | PQA-043 |
| DEC-042 | Use one stock location/inventory pool in the first release; no cross-warehouse allocation or multi-location fulfillment | PQA-044 |
| DEC-043 | Out-of-stock products stay visible but unavailable quantities cannot be purchased; no first-release backorders | PQA-045 |
| DEC-044 | Reserve stock on final Place order confirmation, not on basket changes or checkout entry, and before completing payment | PQA-047 |
| DEC-045 | Reject the entire checkout attempt if any line lacks stock; do not charge or retain partial reservations, and preserve the basket for revision | PQA-048 |
| DEC-046 | Use current authoritative prices and require review of changed prices/totals before confirmation; never silently charge a revised amount | PQA-049 |
| DEC-047 | Pending-payment stock reservations expire fifteen minutes from creation; refresh does not extend the window | PQA-050 |
| DEC-048 | Recover verified late payment by reacquiring all original variants/quantities for the same order at confirmed prices; otherwise cancel and refund without another charge | PQA-051 |
| DEC-049 | Permit narrowly defined automatic technical-compensation refunds with duplicate protection and audit evidence; ambiguous cases require review and ordinary requested refunds keep distinct-administrator approval | PQA-052 |
| DEC-050 | After definitive payment decline, preserve the basket and require a new checkout review/order with current prices, stock admission, and a fresh fifteen-minute reservation; do not reopen the declined order for payment | PQA-053 |
| DEC-051 | Demonstration checkout offers test delivery quotes and clearly labeled simulated service/rate fallback when the test provider is unavailable; no live label purchases or real delivery | PQA-054 |
| DEC-052 | Allow customer self-service cancellation before packing starts; require staff review after packing begins and before dispatch; use returns after dispatch. Cancellation does not establish refund completion or bypass ordinary refund approval | PQA-055 |
| DEC-053 | Support whole-order cancellation, selected items, and partial item quantities while preserving the remaining purchase; existing cancellation cutoffs and refund authority still apply | PQA-056 |
| DEC-054 | Accept standard return requests within thirty days after recorded delivery; defect, damage, and delivery-problem policies remain separate | PQA-057 |
| DEC-055 | Standard change-of-mind returns may include opened items after reasonable tryout if inspection finds them undamaged with required accessories; refund approval follows inspection under the existing authority rule | PQA-058 |
| DEC-056 | Approved refunds return through the original test payment to its original payment method; no store-credit balance | PQA-059 |
| DEC-057 | Approved cancellation of the entire order before dispatch refunds the full amount paid, including original delivery and associated test tax, without a cancellation fee | PQA-060 |
| DEC-058 | Customers bear change-of-mind return postage; the store covers confirmed defective, damaged-on-arrival, or incorrect-item cases. Demonstration shipping/costs remain test/simulated, without live label purchases | PQA-061 |
| DEC-059 | Partial pre-dispatch cancellation refunds cancelled units at original net paid prices plus associated test tax, without repricing retained items; keep original delivery while items remain and apply the full-refund rule if the whole order is cancelled | PQA-062 |
| DEC-060 | Accepted change-of-mind returns refund returned items at original net paid amounts plus associated test tax, without refunding original outbound delivery; customer-paid return postage remains separate | PQA-063 |
| DEC-061 | Exchanges may select the same variant or another variant of the same product; cross-product exchanges are outside the selected replacement scope | PQA-064 |
| DEC-062 | Reserve exchange stock after passed return inspection and customer acceptance of the replacement quote, before collecting any extra payment; earlier selection does not hold stock | PQA-065 |
| DEC-063 | Identical-variant exchange has no item-price difference; another same-product variant uses the original item's net paid credit against its accepted current replacement price, with a test top-up or difference refund | PQA-066 |
| DEC-064 | Dispatch replacement only after passed inspection, committed stock, verified extra payment when required, and required approval of any cheaper-variant refund; approved refund completion may proceed separately | PQA-067 |
| DEC-065 | Exchange replacement holds awaiting extra payment expire fifteen minutes from creation without refresh extension; release unpaid stock and keep the case open. Verified payment commits stock under the final payment/expiry coordination rules | PQA-068 |
| DEC-066 | If the selected replacement is unavailable at confirmation, let the customer choose another available same-product variant or an eligible refund under existing return/approval rules; no backorders or silent substitution | PQA-069 |
| DEC-067 | Operations staff or administrators may restock returned goods after a separate resale check, recording condition, saleability, quantity, and staff identity in an audit record; accepting a return does not automatically restock it | PQA-070 |
| DEC-068 | For verified exchange extra payment after stock release, recover the exact confirmed replacement at the accepted quote if the case remains eligible; otherwise automatically refund only that late extra payment with duplicate protection/audit, preserving separate original-item accounting and case resolution | PQA-071 |
| DEC-069 | With no extra payment due, replacement stock awaiting required difference-refund approval has a fixed twenty-four-hour limit from reservation without refresh extension; expiry releases stock and keeps the case open without approving/completing a refund | PQA-072 |
| DEC-070 | Operations staff or administrators may authorize return/exchange requests and record inspection results with an audit record; ordinary refund execution still requires a different administrator's approval of the prepared proposal | PQA-073 |
| DEC-071 | Returns/exchanges support whole eligible purchases, selected items, and partial line quantities, limited to eligible units not already claimed or resolved and protected against overlapping claims | PQA-074 |
| DEC-072 | Customer pays replacement outbound delivery for change-of-mind exchanges through the accepted quote; store covers confirmed faulty, arrival-damaged, or incorrect-item cases. Return postage remains separate and costs stay test/simulated | PQA-075 |
| DEC-073 | Fault reports for defective, damaged-on-arrival, or incorrect items have a thirty-day window after recorded delivery with fault-specific evidence/review; missing or undelivered parcels follow a separate delivery-problem process | PQA-076 |
| DEC-074 | Approved confirmed-fault refunds use affected items' original net paid amounts plus associated test tax; original outbound delivery is refunded in full only if all purchased items qualify, and retained for partial fault refunds | PQA-077 |
| DEC-075 | Require recorded return-carrier handover within fourteen days of staff authorization; later transit does not invalidate timely handover. This is separate from request/report and receipt/inspection timing | PQA-078 |
| DEC-076 | Standard-return requests and delivered-item fault reports share a fixed deadline of recorded delivery plus thirty times twenty-four hours; submissions at or before the deadline qualify regardless of visitor timezone | PQA-079 |
| DEC-077 | Demonstration tax is a clearly labeled illustrative eight percent of net item amounts and customer-paid outbound delivery; preserve accepted component amounts for refunds and make no actual US sales-tax calculation claim | PQA-080 |
| DEC-078 | Include one percentage or fixed-amount item-discount code per order, without code stacking or delivery discounts; preserve accepted discount allocations | PQA-081 |
| DEC-079 | First-release synthetic shipping destinations are limited to the contiguous US and Washington, DC; this does not verify provider/service coverage | PQA-082 |
| DEC-080 | Cap a fixed-amount item discount at the eligible item subtotal; eligible items may reach zero while delivery remains undiscounted and its illustrative tax still applies | PQA-083 |
| DEC-081 | Support optional promotion start/end times, minimum eligible item spend, eligible products, and a global redemption limit; individual codes may leave optional restrictions unset | PQA-084 |
| DEC-082 | Store administrators alone create/change/activate/disable promotion codes and rules with an audit record; operations may view discounts recorded on their authorized orders | PQA-085 |
| DEC-083 | Reserve limited promotion capacity at final Place order admission before payment, not browsing/checkout entry; successful payment consumes the use, unpaid failure/expiry releases it, and unknown outcomes require reconciliation | PQA-086 |
| DEC-084 | A successfully paid order's promotion use remains consumed after cancellation/refund; preserve usage history and do not restore global capacity | PQA-087 |
| DEC-085 | A configured promotion minimum uses the current eligible item subtotal before that code's discount, excluding delivery and illustrative tax | PQA-088 |
| DEC-086 | Unpaid promotion and stock reservations share the checkout's original fixed fifteen-minute deadline without refresh extension; expiry releases the unused promotion hold | PQA-089 |
| DEC-087 | Verified late checkout payment requires exact stock and original promotion-use recovery; unrecoverable promotion capacity cancels fulfillment and permits audited, duplicate-protected automatic captured-payment compensation without increasing price or bypassing the limit | PQA-090 |
| DEC-088 | Accept zero-total orders after normal admission, consume applicable promotion use once on acceptance, and commit stock without a provider charge or fabricated provider transaction | PQA-091 |
| DEC-089 | Extract supported natural-language category, price, and catalog-attribute filters visibly for review/editing; confirmed filters are hard constraints | PQA-092 |
| DEC-090 | When semantic search is temporarily unavailable, automatically use clearly labeled keyword fallback with the same hard filters and no paid dependency | PQA-093 |
| DEC-091 | Empty filtered search explains no matches and offers editable constraints; relaxation requires the shopper's explicit change, without outside-filter alternatives presented as matches | PQA-094 |
| DEC-092 | Search budget filters use the matching variant's current catalog unit price before illustrative tax, delivery, and promotion codes | PQA-095 |
| DEC-093 | Search presents one product card with a qualifying variant's matching price/options; opening the product selects that variant and preserves confirmed-match evidence | PQA-096 |
| DEC-094 | Explicit shopper-selected filters take precedence over conflicting inferred values; show the conflict and never silently overwrite the explicit selection | PQA-097 |
| DEC-095 | If a possible query constraint is ambiguous and no explicit filter resolves it, preserve the query/confirmed filters and ask for clarification instead of guessing | PQA-098 |
| DEC-096 | Show catalog-backed match details from stored attributes and satisfied filters without inventing product qualities | PQA-099 |
| DEC-097 | Offer relevance, ascending price, and descending price sorting while preserving hard filters and product grouping; price sorting uses each card's qualifying variant price | PQA-100 |
| DEC-098 | Use clearly labeled fictional sample brands/products with consistent specifications, prices, and images | PQA-101 |
| DEC-099 | The initial catalog covers keyboards, mice, headsets, webcams, USB hubs, and chargers | PQA-102 |
| DEC-100 | Seed twenty-four products; sellable variants are additional configurations and do not substitute for the product count | PQA-103 |
| DEC-101 | Ship each original order as one parcel containing all remaining purchased items; no initial split shipments, with returns and replacements handled separately | PQA-104 |
| DEC-102 | Record dispatch at carrier handover using test/simulated evidence in the demonstration; label creation alone is insufficient | PQA-105 |
| DEC-103 | After staff confirms loss or non-receipt, offer same-item replacement when stock permits or an eligible refund under the established approval rules | PQA-106 |
| DEC-104 | An approved whole-original-parcel loss/non-receipt refund covers the remaining affected item, original delivery, and associated illustrative-tax amounts actually paid; reconcile previous/pending refunds | PQA-107 |
| DEC-105 | The store covers same-item replacement after confirmed loss/non-receipt, with no additional item or replacement delivery charge to the customer | PQA-108 |
| DEC-106 | Accept delivered-but-not-received reports at or before recorded delivery plus thirty elapsed days; investigation remains required and timing without a delivery record is defined separately in DEC-107 | PQA-109 |
| DEC-107 | With no delivery recorded, accept non-delivery reports at or before recorded carrier handover plus sixty elapsed days; timely reporting starts investigation without inventing delivery evidence | PQA-110 |
| DEC-108 | Operations staff or an administrator may confirm loss/non-receipt after evidence review, recording the finding, evidence, and actor in an audit record; ordinary refund approval remains separate | PQA-111 |
| DEC-109 | Late arrival after a refund/replacement has started requires a recorded staff review before further action, preventing further duplicate remedies where possible without automatically charging the customer | PQA-112 |
| DEC-110 | Keep an accepted order's delivery address fixed; use cancellation under existing cutoffs/refund rules and a separately admitted new order for a different address | PQA-113 |
| DEC-111 | Provide authoritative order/case progress plus in-app and email milestone updates; route demonstration messages only to the visit's private synthetic inbox, with normal email delivery unverified at $0 | PQA-114 |
| DEC-112 | Notify key milestones: order acceptance, verified payment outcome, dispatch/delivery, confirmed cancellation, return/exchange decisions, and refund completion/failure; distinguish refund approval from completion | PQA-115 |
| DEC-113 | Enable commerce email updates initially and permit customer muting, retaining authoritative pages/in-app updates and separate requested verification/recovery messages | PQA-116 |
| DEC-114 | Each isolated demonstration visit has one operations persona and two distinct administrator identities, supporting operations-prepared and administrator-prepared refund proposals without self-approval | PQA-117 |
| DEC-115 | Provide optional guided shopping, fulfillment, and post-purchase exploration alongside independent browsing and role switching within the same authorized demonstration visit | PQA-118 |
| DEC-116 | Initialize each demonstration visit with clearly labeled sample orders/cases for fulfillment, delivery, returns, exchanges, and refunds while retaining new purchases | PQA-119 |
| DEC-117 | Provide two customer personas alongside guest checkout and the staff personas; enforce each customer's purchase ownership even within the same visit | PQA-120 |
| DEC-118 | Target a usable demonstration visit within sixty seconds of the visitor starting it, with visible startup progress and retry after exceeding the target; actual $0 deployment performance remains unverified | PQA-121 |
| DEC-119 | Hosting must work without adding a payment card. Accept suspension when free limits are reached, without paid fallback or automatic billable overages; actual provider eligibility and deployment suitability still require verification | PQA-122 |
| DEC-120 | Backend services may sleep after inactivity, with visible startup progress on return. Keep the sixty-second startup target and require actual deployment measurements; allowing sleep does not verify candidate suitability | PQA-123 |
| DEC-121 | Hosting/data services may span multiple providers; verify each dependency against $0/no-card requirements and test the complete deployment against the sixty-second target. A separate provider per microservice is not required | PQA-124 |
| DEC-122 | Use a host-provided address for the first public demonstration, without purchasing a domain; assign and verify the actual public hostname during deployment | PQA-125 |
| DEC-123 | Test the initial deployment with three simultaneous independent visitors using isolated shopping/staff workflows, checking responsiveness and the existing startup target; this is unverified capacity and does not set an automatic visitor cap | PQA-126 |
| DEC-124 | During detected temporary overload, show a busy message and retry for new demonstration startup without a waiting queue; retain the sixty-second target and do not turn the three-visitor test target into an automatic cap | PQA-127 |
| DEC-125 | Services may share database hosting with separate service-owned databases/schemas, credentials, and enforced access permissions; no direct access to another service's private data. Provider fit and exact isolation design remain unverified | PQA-128 |
| DEC-126 | No owned domain is available for normal email; evaluate a no-domain sending route without a domain purchase and retain the host-provided public demo address | PQA-129 |
| DEC-127 | Investigate the requested normal-email provider documented on the implementation branch as a candidate. A single provider-editor test reached the owner's normal inbox with a user-reported provider-managed From domain; application sending, activation, sustained sender eligibility, no-card access, and quota/recovery still require verification | PQA-130 through PQA-135 |
| DEC-128 | When the frontend remains reachable during backend unavailability, retain the project overview and valid documentation/source links, show the live demo as unavailable, and offer retry. Verify this fallback without counting it as a ready visit or changing the full-demo scope | PQA-136 |
| DEC-129 | Use explicit manual releases of a chosen revision after required checks pass for the first implementation's public demo; ordinary commits must not publish changes. Release tooling, host configuration, and verification remain pending; future variants require their own release policy | PQA-137 |
| DEC-130 | Initially plan one hosted public-demo environment for the first implementation, with development/checks locally or in CI and manual release followed by deployed verification; no separate hosted staging copy. This does not reduce microservice independence, full scope, or acceptance targets; no environment is provisioned | PQA-143 |
| DEC-131 | Plan publication of the reviewed repository source/documentation and both Project boards alongside the first recruiter-ready working demo. Keep current visibility unchanged during preparation; this is publication timing, not a visibility change or release-readiness claim | PQA-144 |
| DEC-132 | Continue documentation and specification-completeness work now; defer planning/executing the small deployment proof to later work. Preserve all hosting verification requirements and unverified status | PQA-145 |
| DEC-133 | Add quantities of the same sellable variant when merging guest and saved account baskets at sign-in, then present the combined basket for review; checkout still validates stock and merging does not reserve stock or place an order | PQA-146 |
| DEC-134 | When a merged basket's requested quantity exceeds available stock, retain and flag that quantity for customer review/edit/removal; do not silently reduce or remove it, and block checkout while the requested quantity is unavailable | PQA-147 |
| DEC-135 | Retain a no-longer-sold variant as an explained unavailable line after basket merge; require its removal before checkout and never substitute another variant or silently remove the selection | PQA-148 |
| DEC-136 | Persist the combined account basket once when merge succeeds, then present it for review. Retire the guest basket only after successful saving; preserve recoverable originals on failure and reconcile uncertain/repeated attempts without adding guest quantities twice | PQA-149 |
| DEC-137 | If the account basket changes before merge saving, recalculate against its latest state and retry, preserving newer edits; save the successful result once for review. Reconcile uncertain earlier results before reapplying any guest contribution | PQA-150 |
| DEC-138 | If a basket merge cannot finish after successful sign-in, retain signed-in browsing, show the merge problem and retry, and block checkout until resolution; preserve recoverable data and reconcile uncertain results without duplicate addition | PQA-151 |
| DEC-139 | Open the public demo on a login screen with visible default or suggested sample credentials. This replaces the preceding storefront-first preference. Preserve guest browsing, Guided demo and About this project access, and visitor-isolated sample accounts; exact screen layout and credential presentation remain design work | PQA-152 |
| DEC-140 | Require EDI conformance for applicable commerce data exchange. Select the standard, version/release, message scope and implementation guide during data-contract design; preserve the $0 budget and do not claim conformance before validation | PQA-153 |
| DEC-141 | No preselected EDI standard or trading-partner guide was required; evaluate standards, documentation access and licensing against the $0 budget before recommending a profile. The later selection is recorded in DEC-144 | PQA-154 |
| DEC-142 | Complete shared business rules, workflows/diagrams and linked acceptance scenarios on main before detailed architecture and data contracts; reuse the established policies and group material review choices rather than restarting granular discovery | PQA-155 |
| DEC-143 | Use JSON for service data exchange while preserving the requirement for EDI-aligned business properties/meanings in the shared domain model. This clarifies DEC-140 without selecting an EDI profile or requesting an external EDI file-transfer integration; detailed models/contracts follow the shared business phase | PQA-156 |
| DEC-144 | Select UBL 2.4 as the semantic reference for the shared commerce profile: applicable order, party, item, quantity, amount and shipment definitions. JSON remains the service exchange format. Detailed field mappings/constraints follow the shared business review; no UBL-document conformance or external partner/file-transfer scope is established. Resolves the standard-selection portion of OPEN-016 and advances DEC-141 | PQA-157 |

## Proposed technical direction, not finalized

Candidate business services: Catalog, Basket, Orders, and Payments, with a gateway and supporting workers. Shipping, inventory, search, and staff UI boundaries require technical design. Do not infer a fixed service count from the proposed repository layout.

Shared engineering requirements cover service-owned persistent data, temporary basket/cache state, reliable messaging, transactional event publication, idempotent consumers, observability, and reproducible local startup. Concrete tools and providers are specified in the first [implementation profile](https://github.com/tengtium-tech/NexShop/blob/nexshop-react-csharp/docs/technical/implementation-profile.md).

GitHub organization: one monorepo, written specifications and diagrams, Issues, and a Project board. Owner: `tengtium-tech`; repository: `NexShop`; initial visibility: private. Delivery is tracked in the private [NexShop Project](https://github.com/users/tengtium-tech/projects/2), with Board and Backlog views.

The first branch has a separate private [implementation Project](https://github.com/users/tengtium-tech/projects/3). The overview retains shared discovery and aggregate delivery visibility; the implementation Project contains only its scoped work. Project membership is explicitly managed and does not automatically follow commits to a branch.

## Hosting and external-provider verification

| ID | Capability | Required verification before commitment |
| --- | --- | --- |
| VERIFY-001 | Frontend hosting | Partial account evidence in PQA-138: authenticated access, a current free compute plan, and static-site setup entry. Still verify no-card deployment eligibility, site-specific build limits, manual-release controls, deployment, assigned host-provided hostname, public secure access, a usable entry point without domain purchase, and the overview/status/documentation fallback while the backend is unavailable |
| VERIFY-002 | Independent backend hosting | Partial account evidence in PQA-139: authenticated Hobby workspace, no card on file, and source-setup entry. Still verify free-instance deployment eligibility, allowed services, shared running-hour budget, memory, cold starts, manual-release controls, service calls, suspension behavior without payment method, worker wake/recovery, and measured contribution to the end-to-end sixty-second startup target |
| VERIFY-003 | Durable service-owned data | Partial account evidence in PQA-140: authenticated Free-plan access, displayed allowances, and project-creation form. Still verify no-card provisioning, storage/compute/transfer limits, separate service-owned databases/schemas and credentials, enforced cross-service access denial, shared-host capacity/failure behavior, sleep, connection budget, and export/restore preserving ownership |
| VERIFY-004 | Basket/cache storage | Partial account evidence in PQA-141: authenticated access, no credit card added, empty listing, and initial setup form. Still verify Free-plan provisioning, operation/bandwidth/storage quotas, compatibility, isolation, expiry, and quota-exhaustion/recovery behaviour |
| VERIFY-005 | Reliable message delivery | Partial account evidence in PQA-142: authenticated access, no card found, empty listing, and free broker option in setup. Still verify free provisioning, region availability, connections, capacity limits, inactive-resource deletion, queue behaviour, reconnection, and recovery |
| VERIFY-006 | Test shipping integration | Account prerequisites, test credentials at $0, available test carriers, labels, tracking callbacks, and simulator parity |
| VERIFY-007 | semantic search runtime | Compact model licensing, resource use, query latency, deployment fit, relevance evaluation, and truthful keyword fallback |
| VERIFY-008 | Optional free hosted inference | Current free quota, account prerequisites, no paid overage, privacy, and fallback behavior |
| VERIFY-009 | Test payment integration | Account eligibility, usable test credentials, signed callback delivery after cold start, and test refund behavior |
| VERIFY-010 | Normal customer email delivery | Partial evidence: one provider-editor test with user-confirmed normal-inbox receipt and a user-reported provider-managed From domain (PQA-133 through PQA-135). Still verify free/no-card access, transactional activation and application sending, sustained no-owned-domain sender eligibility, exact displayed sender/reply behavior, quotas/queued-mail expiry, delivery/retry outcomes, verification/recovery and commerce updates, and separation from synthetic sample inboxes |

These checks apply to every implementation. Provider names, research links, and candidate-specific findings belong in the [implementation profile](https://github.com/tengtium-tech/NexShop/blob/nexshop-react-csharp/docs/technical/implementation-profile.md). Published quotas alone do not establish deployment feasibility or guarantee future free access. Record dated official sources and actual deployment results on the implementation branch when verification occurs. Do not copy unverified limits into service acceptance promises.

DEC-119 requires checking no-card eligibility for account activation, deployment, and continued use of every selected hosting dependency. Exclude a candidate if any required step needs a payment card, including a nominally free plan or trial. Verify that free-limit exhaustion suspends or blocks service rather than creating a bill. Acceptance of suspension does not prove the sixty-second startup target is met or authorize changing the public-demo scope.

DEC-121 permits combining providers for hosting and data services. Permission to use several accounts does not select or approve any candidate. Verify dependencies individually and together, including connectivity, inter-provider latency, transfer/operation limits, and recovery after sleep or suspension. Preserve independent service deployment and explicit data ownership; placing several services with one provider does not itself merge their ownership. Payment and shipping test providers remain separate integrations rather than a restriction on hosting-provider count.

DEC-125 permits shared database hosting with enforced service-owned storage and separate credentials. Sharing a host does not authorize one service to read/write another service's private data or combine ownership through shared application credentials. Cross-service access uses the owner's contracts rather than direct private-data access. Exact database-versus-schema arrangement, permission/migration design, aggregate capacity, shared failure recovery, and export/restore need verification under VERIFY-003 and the $0/no-card gate. No database resource or isolation test has been implemented by this decision.

## Open product decisions

| ID | Question | Why it matters |
| --- | --- | --- |
| OPEN-001 | What remaining action permissions apply to customers, operations staff, and administrators? | Roles, distinct refund approvers, invited staff setup, demonstration restrictions, operations/admin return/exchange inspection, separate resale restocking and audited loss/non-receipt confirmation, and administrator-only promotion management are confirmed; other fulfillment/stock-adjustment, exception override, suspension, and staff-management permissions remain open |
| OPEN-002 | How are isolated sessions linked across views and safely retired/cleaned after reset or expiry? | Access limits, own-visit reset, two customers with separate purchase ownership, one operations/two administrators, guided/free exploration, and initial sample orders/cases are confirmed. Exact scenario data/timestamps, guide steps/progress, session/persona linkage, active-work handling, activity definition, and cleanup details remain open |
| OPEN-003 | Which exact sample products, category distribution, variant attributes, identifiers, assets, and starting quantities are used? | Twenty-four clearly labeled fictional products across keyboards, mice, headsets, webcams, USB hubs, and chargers are confirmed. Selectable variants have their own price/stock in one location, with no backorders; exact content, distribution, images, quantities, and display rules remain open |
| OPEN-004 | What reconciliation, state, and compensation-race rules remain? | Fixed shared stock/promotion expiry, exact late recovery, compensation for failed stock/promotion recovery, zero-total acceptance, and new checkout after definitive decline are confirmed; detailed transitions, conflicting/partial outcomes, and any further compensation reasons remain open |
| OPEN-005 | What staff review, detailed allocation, and payment/inventory adjustments apply to cancellation? | Whole/partial scope, original-method refunds, original net item amounts/test tax, retained delivery while items remain, and full-paid-amount whole-order pre-dispatch refunds are confirmed. Rounding/discount allocation, prior adjustments, allocation release, pending-payment changes, and concurrency details remain open |
| OPEN-006 | What return handling, exception, and exchange recovery details remain? | Thirty-elapsed-day inclusive request/report deadlines, fourteen-day authorized-return handover, standard/fault refund components, whole/partial quantities, shipping responsibility, exchange rules, and operations/admin authority are confirmed. Delivery correction and handover proof/exception handling, fault evidence/overrides, instructions/receipt handling, resale criteria/disposition, detailed tax/quote/quantity allocation, and recovery transitions remain open |
| OPEN-007 | What shipping origin, services, quote validity, parcel validation, tracking, and delivery-problem details remain? | Test quotes/labeled fallback, destination/parcel/dispatch scope, and confirmed non-delivery remedies/costs are selected. Inclusive report limits are thirty elapsed days from recorded delivery for non-receipt or sixty from handover with no delivery recorded. Operations/admin evidence-based audited confirmation and staff review of late arrival without automatic charges are confirmed. Exact parcel/address limits, rates, evidence/corrections, investigation timing, partial-content/replacement-parcel cases, stock admission and detailed late-arrival resolution remain open |
| OPEN-008 | What search interpretation and evaluation rules remain? | Visible filters, strict constraints, labeled fallback, no-match editing, variant unit prices/product cards, precedence/clarification, catalog-backed explanations, and relevance/price sorting are confirmed. Supported vocabulary/negation, clarification presentation, qualifying-variant choice, ranking/tie/pagination details, query judgments, thresholds, and latency targets remain open |
| OPEN-009 | What exact readiness checks, measurement conditions, and unavailable-provider recovery apply? | Idle sleep, the sixty-second target, progress/retry, three-visitor testing, temporary-overload busy/retry without a new-visit waiting queue, and overview/documentation/status fallback while the frontend remains reachable are confirmed. Exact readiness probes, workload/response criteria, repeat/cold-start protocol, overload detection/admission thresholds, status detection/content, and retry/session reconciliation need design. Actual free deployment capacity remains unverified; three is not an automatic cap |
| OPEN-010 | Which completed capabilities define each public release? | Keeps phased delivery honest while preserving the full requested scope |
| OPEN-011 | What expiry/attempt limits and linking eligibility rules apply to guest orders? | Email-code proof, opt-in linking, and account-only access after linking are confirmed; changed-email and already-linked-order cases remain open |
| OPEN-012 | What proof/session limits, enrollment details, identity checks, and last-administrator recovery procedure apply? | Customer email-code verification/recovery, staff factor/recovery codes, and different-administrator emergency authorization are confirmed; detailed timing, owner procedure, and session invalidation remain open |
| OPEN-013 | What basket-merge engineering details remain? | Core business rules are specified: quantity addition, shortage/discontinued-line handling, saving once, guest retirement after saving, latest-account-edit recalculation, and signed-in browsing/retry with checkout blocked until resolution. Detailed retry bounds, operation/version contracts, guest-source consistency, and cleanup belong to technical design; they are not separate unresolved product choices unless they change accepted behaviour |
| OPEN-014 | What detailed promotion recovery and monetary allocation rules apply? | Rule types/capping, administrator management, pre-code minimum, shared fifteen-minute hold, normal/zero-total consumption, unpaid release, no paid-use restoration, and failed late-quota compensation are confirmed. Exact code time/product mapping, rule-edit/partial recovery races, cent/unit allocations, and exchange adjustments remain open |
| OPEN-015 | What notification event mappings, recipients, templates, timing, and recovery rules apply? | Authoritative pages, in-app/email channels, key milestone groups, isolated synthetic demo messages, and initially enabled commerce emails with mute controls are confirmed. Exact event/state mapping, guest/account preference scope, contact changes, content, deduplication, retry/in-flight mute behavior, retention, and unmute backlog policy need design; real delivery at $0 remains unverified |
| OPEN-016 | Which applicable UBL 2.4 concepts, field mappings and validation constraints define NexShop's shared commerce profile? | DEC-144 selects UBL 2.4 as the semantic reference; standard selection is resolved. Detailed mappings, required/optional fields and validation evidence remain later shared model/contract design. DEC-143 keeps JSON as service exchange. Do not infer conformant UBL documents or an external partner/file-transfer workflow from this semantic alignment choice |

## Open implementation and publication decisions

Select identity behavior, service/data boundaries, observability requirements, and notification behavior during shared design. Concrete implementation choices belong to implementation branches and must remain consistent with the shared baseline. The first [implementation branch](https://github.com/tengtium-tech/NexShop/tree/nexshop-react-csharp) has been created for documentation and future code. Repository and Project visibility remain private. DEC-131 sets their publication target alongside the first recruiter-ready working demo after content review; exact readiness, review, and publication execution remain pending. Additional variants and detailed versions/configuration remain open. Record actual resources and URLs only after creation.

## History

October 2026: Documented visible natural-language filters, hard constraint enforcement, labeled keyword fallback, and no-match editing without silent relaxation (DEC-089 through DEC-091).

October 2026: Documented shared checkout stock/promotion expiry, compensation for failed late promotion recovery, and zero-total acceptance without provider charges (DEC-086 through DEC-088).

October 2026: Saved discovery v0.1 with stock reservations, the operations dashboard, natural-language search, test shipping plus a simulator, session isolation, and the complete post-purchase scope.

October 2026: Revised the shared baseline to be technology-neutral and support multiple implementation branches (DEC-017). Stack choices are now variant-specific.

October 2026: Moved concrete provider, tooling, and deployment candidates to the first implementation branch (DEC-018). Shared documents retain capability requirements and link to branch-specific details.

October 2026: Created the first dedicated implementation Project while retaining the shared overview (DEC-019).

Related: [Q&A](questions-and-answers.md), [discovery brief](concept-and-project-discovery.md), [delivery plan](../delivery/documentation-and-github-plan.md).
