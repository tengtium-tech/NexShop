# Security and access

Version 1.0 | December 2026 | Status: first version.

This folder answers three questions: who may do what, what could go wrong, and what happens to personal data.

| Page | What it answers |
| --- | --- |
| [Role-permission matrix](role-permission-matrix.md) | What may a visitor, a customer, a courier, operations staff and an administrator do? |
| [Threat model](threat-model.md) | What could somebody try, what stops them, and what is still possible? |
| [Privacy and data lifecycle](privacy-and-data-lifecycle.md) | Which personal data is kept, who can see it, and when does it go away? |

## The main ideas

- **The service decides, not the page.** A hidden button protects nothing. The service checks the person and the role for every request.
- **Customers see only what is theirs.** The order of another customer is "not found", as if it did not exist.
- **Money needs two people.** The person who prepares a refund can never approve it.
- **What we do not have cannot be stolen.** Card numbers and customer passwords never reach NexShop.
- **This is a public demo.** Everybody can try the staff roles. So the checkout page asks for a made-up address, and all payments are test payments.

## Related pages

- [Security](../06-architecture/security-and-trust-boundaries.md) is the chapter of the architecture story that shows how the parts protect each other.
- [Access and identity](../03-domains/02-access-and-identity.md) has the detailed rules for accounts, sign-in and sessions.
- [Requests](../07-data-and-contracts/requests.md) names who may use each request.

**Next page:** [Role-permission matrix](role-permission-matrix.md).
