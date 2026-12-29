# Delivery

Version 1.0 | December 2026 | Status: first version.

This folder answers three questions: how is the work planned, how does a change get online, and what works today?

| Page | What it answers |
| --- | --- |
| [How we work](how-we-work.md) | How the documents become a plan, and the plan becomes the store |
| [What works today](readiness-dashboard.md) | Which parts of the store are built, how they were checked, and what is missing |

## How a change gets online

| Step | Who | What happens |
| --- | --- | --- |
| 1. Describe | Person | Finds the rule and the pages that belong to the change. The [traceability pages](../12-traceability/README.md) help |
| 2. Build | Person | Changes the code and its tests, and tries it on a computer |
| 3. Test | Automatic | Every change to the main code starts [all the tests](../10-testing/test-strategy.md), with new and empty databases |
| 4. Release | Person | Starts the release by hand. It stops if the tests of exactly this version did not pass |
| 5. Update | Automatic | The services are updated first, and then the websites |
| 6. Check | Person | Opens the store that is online and tries the change there |
| 7. Write down | Person | Corrects these documents, so that they say what the store does |

## Why it works like this

- **A test decides, not a feeling.** Nobody can release a version with a failed test by mistake.
- **A person chooses the moment.** A change to the code never changes the online store by itself, for example during a demonstration.
- **Small steps.** A small change is easy to test, and easy to correct.
- **No way back with a button.** If a version has a mistake, a corrected version is released. The [operations page](../11-operations/README.md#when-something-goes-wrong) says more.

**Next page:** [How we work](how-we-work.md).
