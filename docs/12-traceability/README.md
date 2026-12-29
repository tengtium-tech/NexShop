# Traceability

Version 1.0 | December 2026 | Status: first version.

This folder answers one question: which rule, workflow and test belong together?

When one thing changes, others must be read again. These pages show which ones.

| Page | What it connects |
| --- | --- |
| [Workflow verification matrix](workflow-verification-matrix.md) | Each workflow with its rules, scenarios, test cases and pictures |
| [Request coverage](operation-coverage-matrix.md) | Each request of the services with its workflows and test cases |

## How to use it

An example: the time to pay for an order changes from 15 to 20 minutes.

1. Find the number of the rule in the [business rules](../02-business/04-business-rules.md). It is BR-018.
2. Look for BR-018 in the [workflow matrix](workflow-verification-matrix.md#workflows). It shows the workflows and scenarios to read again.
3. Look for these workflows in the [request coverage](operation-coverage-matrix.md). It shows the requests to check in the code.
4. Change the rule, the pages and the code together. Then run the tests.

The [documentation standard](../01-project/07-documentation-standard.md) explains what the letters in the numbers mean.

## Other pages that connect things

- [Role and interaction coverage](../05-experience/role-and-interaction-coverage.md): what each person can do, with the screen, the rule and the workflow.
- [Role-permission matrix](../09-security/role-permission-matrix.md): who may do it. The numbers are the same.
- [Screens and navigation](../05-experience/screen-and-navigation-catalog.md): every screen, and who opens it.

**Next page:** [Workflow verification matrix](workflow-verification-matrix.md).
