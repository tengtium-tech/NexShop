# Testing

Version 1.0 | December 2026 | Status: first version.

This folder answers one question: how do we know that the store works?

| Page | What it answers |
| --- | --- |
| [Test strategy](test-strategy.md) | Which tests are there, when do they run, and what do they not cover? |
| [Acceptance scenarios](acceptance-scenarios.md) | What must the store do in each situation, and how is it checked? |
| [Search examples](search-evaluation-set.md) | What does the search find for 36 sentences, and what does it not understand? |

## The main ideas

- **The tests use the real services.** They start the whole store with real databases and a message broker, and then order, pay, send and refund like people do.
- **No version goes online with a failed test.** The release checks this by itself.
- **The bad days are tested too:** the same message twice, a service that stopped, and four people who buy the last unit at the same moment.
- **A gap is shown as a gap.** Each scenario says if an automatic test checks it, or only a person.

## Related pages

- [Workflow verification matrix](../12-traceability/workflow-verification-matrix.md) connects each workflow to its rules and scenarios.
- [Request coverage](../12-traceability/operation-coverage-matrix.md) shows which test cases describe each request.
- [Operations and quality](../06-architecture/operations-observability-and-quality.md#tests-before-a-release) shows the tests as a part of the release.

**Next page:** [Test strategy](test-strategy.md).
