# NexShop product questions and answers

Version 0.1 | 21 October 2026. This register captures product decisions and their rationale. Detailed workflow specifications remain pending.

| ID | Product question | Decision and rationale |
| --- | --- | --- |
| PQA-001 | What is the operating budget? | Strictly $0. Use free services without automatic billable overages and prefer accounts without payment methods. |
| PQA-002 | Is local execution sufficient? | A complete public demo is required for recruiter access from LinkedIn or a resume. Local execution and a walkthrough supplement it. |
| PQA-003 | What is the architectural direction? | Language-neutral microservices from the start, with independent service deployment and explicit data ownership. Technology-specific branches implement the same product baseline. |
| PQA-004 | How is the project documented and delivered? | Maintain discovery, questions and answers, product workflows, technical specifications, decisions, and implementation evidence. Use GitHub for source, documents, issues, and a Project board. |
| PQA-005 | What engineering capabilities should it demonstrate? | Full-stack delivery, reliable backend systems, distributed workflows, and evaluated natural-language product search. |
| PQA-006 | Which store model? | One retailer selling physical products. Multi-seller marketplace workflows are excluded from the baseline. |
| PQA-007 | How do recruiters enter? | Shared demo credentials, with customer and demo-staff access and separate data per visitor session. |
| PQA-008 | What products are sold? | Tech accessories, such as keyboards, headphones, webcams, and hubs. Seed products and variant rules require specification. |
| PQA-009 | Which search capability is required? | Natural-language search, such as finding a quiet keyboard for office work. Compare relevance against keyword search. |
| PQA-010 | What is the logistics boundary? | NexShop owns order management. A shipping adapter handles provider test rates, labels, and tracking as supported by the validated account. |
| PQA-011 | Which shipping behavior is required? | Test-mode provider integration plus an explicitly labeled simulator. Provider selection is documented in the implementation branch and access must be verified to remain free. |
| PQA-012 | Which interfaces are included? | Customer storefront and staff operations dashboard, supported by API documentation, tests, and a walkthrough. |
| PQA-013 | What market and currency? | US market and USD, using synthetic US addresses for test scenarios. |
| PQA-014 | How is simultaneous demo use handled? | Isolate each visitor's basket, orders, and editable stock/catalog data. Customer and staff views within a visit share that visit's records. Isolation mechanics remain to be designed. |
| PQA-015 | Is stock limited? | Reserve stock during checkout, prevent overselling, and release reservations after failed or expired payment. Expiry and late-success rules remain open. |
| PQA-016 | What post-purchase features are required? | Tracking, cancellation, test refunds, returns, and exchanges. Delivery is phased without removing these capabilities from the complete scope. |
| PQA-017 | How does search inference remain free? | Start without a paid inference dependency. Investigate optional verified free hosted inference later. Model/runtime selection remains pending. |
| PQA-018 | How are project artifacts organized? | Keep documentation and future source together in the NexShop repository, with a root overview and documentation index. |
| PQA-019 | Is NexShop tied to one technology stack? | No. Maintain generic product information on the default branch and support separate implementation branches with different stacks. Each variant documents its own technology and setup without changing shared business behavior. |
| PQA-020 | Where are concrete stack and provider choices documented? | In the relevant implementation branch. The first branch is [linked here](https://github.com/tengtium-tech/NexShop/tree/nexshop-react-csharp); its implementation profile records the selected frontend/backend, provider candidates, and verification status. |
| PQA-021 | Does each implementation need its own delivery Project? | Yes. Retain the shared overview and create a separate Project for each implementation branch. The first [implementation Project](https://github.com/users/tengtium-tech/projects/3) tracks the first branch's existing implementation issues. |
| PQA-022 | Must customers register before checkout? | Support both guest checkout and signed-in customer checkout. Browsing and basket preparation are public. Secure guest order access and account linking still require detailed rules. |
| PQA-023 | Is access limited to pre-created demonstration identities? | No. Specify registration, sign-in, and account recovery alongside optional pre-created demonstration access. The product is a complete commerce application; demonstration access is an additional entry path. |
| PQA-024 | How are staff responsibilities divided? | Separate operations staff from store administrators. Operations handle fulfillment and post-purchase work; administrators additionally manage catalog, prices, stock, and staff access. Exact action permissions and approval limits remain to be specified. |
| PQA-025 | How does a guest prove order ownership? | Enter an order reference and verify a short-lived code delivered to the email address already associated with that order. An order reference alone does not grant access. Delivery and expiry/attempt rules require further specification. |
| PQA-026 | How are guest purchases linked to a customer account? | After verifying the account email, offer eligible matching guest orders for the customer to select and link. Do not automatically attach orders or link solely on an unverified email match. |
| PQA-027 | Who authorizes refunds? | Operations staff review and prepare refund proposals; a store administrator approves them. Operations staff cannot independently authorize a refund. Self-approval and detailed refund eligibility rules remain open. |
| PQA-028 | When is registered-customer email verification required? | Registration and sign-in are allowed before verification. Require verified email before account-based checkout and before linking guest purchases. Guest checkout remains a separate journey. |
| PQA-029 | May a refund preparer approve their own proposal? | No. Approval requires a store administrator with a different staff identity from the preparer. An administrator-prepared proposal must be approved by another administrator. |
| PQA-030 | Which optional demonstration roles are available? | Customer, operations staff, and store administrator. All actions stay within the visit's synthetic workspace. Real staff invitations, global settings, and access to other visitors are disabled. |
| PQA-031 | How do normal customers sign in? | Email and password. Email verification and account recovery are separate journeys; their proof/delivery details remain to be specified. |
| PQA-032 | How long is a demonstration workspace accessible? | Expire access after two hours of inactivity or one day from workspace creation, whichever occurs first. A valid visit can resume; after expiry, start a fresh isolated workspace. Cleanup and in-flight-work handling still require specification. |
| PQA-033 | What happens to a guest basket when signing in to an account with a saved basket? | Combine the baskets and show the result for review. Check quantities, current prices, and availability before checkout. Duplicate-line quantities and conflict presentation remain to be detailed. |
| PQA-034 | How does a customer reset a forgotten password? | Use a short-lived code sent to the account's stored email address, then allow the customer to choose a new password. Detailed limits and post-reset session behavior remain to be specified. |
| PQA-035 | What additional sign-in protection applies to staff? | All normal operations-staff and administrator accounts require a password plus an authenticator-app code. Enrollment, recovery, and demonstration handling need detailed rules. |
| PQA-036 | How are optional demonstration verification/recovery messages delivered? | Use a private in-app sample inbox containing only that visit's synthetic messages. Do not send real email for demonstration personas or expose normal customer codes. Normal customer email delivery remains separate. |
| PQA-037 | How are normal staff accounts provisioned? | A store administrator chooses the role and invites the recipient. The recipient sets a password and enrolls an authenticator before gaining staff access. Real staff invitations remain disabled for demonstration personas. |
| PQA-038 | Does guest access remain after an order is linked to an account? | No. Invalidate prior guest access and require the owning customer account to sign in for that order. The guest email-code route no longer grants access to it. |
| PQA-039 | How do staff recover a lost authenticator? | Generate single-use recovery codes at enrollment for staff to store securely. A separate controlled recovery procedure is required if the authenticator and those codes are all lost. |
| PQA-040 | How does a registered customer verify the account email? | Enter a short-lived verification code sent to the account email. Verification remains required before account checkout or guest-order linking. |
| PQA-041 | Who authorizes staff recovery when the authenticator and all recovery codes are lost? | A different administrator performs controlled identity verification and authorizes new enrollment with an audit record. Last-administrator lockout requires a separate owner recovery procedure. |
| PQA-042 | Can a visitor reset a demonstration workspace before it expires? | Yes. A confirmed Start fresh action creates fresh isolated data for that visitor and safely retires the old workspace. Other visitors are unaffected. |
| PQA-043 | How are product configurations presented? | Use products with selectable variants. Each sellable variant has its own identifier, price, and stock; related options share a product page. |
| PQA-044 | How many stock locations are in the first release? | One stock location and inventory pool. Multiple warehouses, cross-location allocation, and split fulfillment across locations are outside the first-release baseline. |
| PQA-045 | Can customers order unavailable stock? | No. Keep out-of-stock products visible but block purchases of unavailable quantities until restocked. No backorders in the first release. |
| PQA-046 | Has shipping-provider account setup started? | Account signup for the first implementation's shipping provider is reported complete. Provider-specific status is recorded in its [implementation profile](https://github.com/tengtium-tech/NexShop/blob/nexshop-react-csharp/docs/technical/implementation-profile.md). Test credentials, API calls, prerequisites, and no-charge access are not yet verified. |
| PQA-047 | When is stock reserved? | On the final Place order confirmation, after the customer reviews the order and before completing payment. Browsing, basket changes, and entering checkout do not reserve stock. |
| PQA-048 | What happens when one checkout line lacks stock? | Reject the whole attempt, do not charge or retain partial reservations, identify unavailable items, and preserve the basket for revision. No automatic partial purchase is created. |
| PQA-049 | What happens when a basket price changes? | Use current authoritative prices, show changed line prices and totals, and require customer review before confirmation. Never silently charge an amount different from the reviewed order. No short-lived price-lock policy is selected. |

## Baseline and outstanding detail

The product baseline does not mandate a frontend or backend language. Payments use test mode. Technology selection, framework versions, and provider candidates belong to each implementation variant; identity behavior, shipping policies, return rules, and the semantic-search runtime require technical design.

The complete product scope is broader than the first working vertical slice. Milestones must identify delivered and outstanding capabilities accurately.

See the [discovery brief](concept-and-project-discovery.md) and [decision register](decisions-and-open-questions.md).
