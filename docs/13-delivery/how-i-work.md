# How I work

Version 1.0 | December 2026 | Status: first version.

I build NexShop in three steps: the documents say what the store must do, the plan divides the work, and then I build and check each piece.

| Step | What happens | Where to see it |
| --- | --- | --- |
| 1. Documents | The rules, workflows and pages of the store are described | [All documentation](../README.md) |
| 2. Plan | The documents become epics, stories and tasks | [Project board](https://github.com/users/tengtium-tech/projects/11) |
| 3. Build | Each story is built, tested and released | [Customer store](https://nexshop-store.tengtium-tech.workers.dev) and [staff site](https://nexshop-staff.tengtium-tech.workers.dev) |

## The plan

The [project board](https://github.com/users/tengtium-tech/projects/11) is public, and no account is needed to read it.

![The project board. The stories are listed under their epic, with the status, the stage and the kind of work of each story.](images/project-board.png)

| Part | What it is | Example |
| --- | --- | --- |
| **Stage** | A group of epics, in the order of building. There are 8 | Shop and account |
| **Epic** | One feature of the store. There are 23 | [Basket](https://github.com/tengtium-tech/NexShop/issues/42) |
| **Story** | One thing a person wants to do, and why. There are 130 | [Add a product to the basket](https://github.com/tengtium-tech/NexShop/issues/43) |
| **Task** | One piece of work for a story: website, service, database, events or test | Show the number of items in the header |
| **Idea** | Something the store does not do yet. All ideas sit in one epic that is not scheduled | [Send a broken event again with a button](https://github.com/tengtium-tech/NexShop/issues/33) |

The stages show the order of building, not dates: first the structure of the project, then the shop, then orders and payments, and so on.

## From a document to the store

Every story links to the documents it comes from. This is how one of them travels:

1. **Document:** the [basket workflow](../04-workflows/journeys/bw-005.md) says how a basket works.
2. **Story:** "As a visitor, I want to add an option with a quantity, so that I can buy it later."
3. **Tasks:** add the quantity to what is in the basket, keep the basket in the browser, and show the number in the header.
4. **Check:** I try it on the page. Other stories have automatic tests.
5. **Store:** the basket works in the customer store.

## When a story is done

- The store does what the story and its documents say.
- Its automatic tests pass, or I tried it on the page.
- The documents say what the store really does.

An epic is done when all its stories are done. All 23 epics of the store are done. Epic 24 holds the ideas for later: they are not scheduled and not built.

**Next page:** [What works today](readiness-dashboard.md).
