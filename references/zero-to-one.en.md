# Zero to one: ship one useful slice

**If the project exists**, locate its actual owner, checkout, route, build and release target. Do not create a parallel page or replace the stack just because a tutorial is easier. **If it is new**, build the smallest real route, API and data boundary that can complete one task.

1. **Write the four-line product brief.** Identify the user, what they do today, the friction, and one result you can observe. Collect minimal first-hand evidence or label assumptions. Keep one “must”, a later list and explicit non-goals.
2. **Pick a development path.** Compare deployments, identity/data boundaries, operating cost and maintainability. One UI, one API and one datastore are enough when they solve the first slice. Record the reason for the choice and conditions for reconsidering it. In a new repo, pin dependencies and provide local start, reset test data, test and build commands. Start each required tool once; being on PATH does not prove it works.
3. **Find useful design patterns.** Start with the existing design system or analogous flow. Compare two designs on discoverability, steps, error recovery, devices and engineering cost. Draw the real route and mark loading, empty, permission and recovery states.
4. **Parallelize at a contract boundary.** Agree on one example payload and expected response. Use a fixture in a data adapter to build the real UI while the backend builds its migration and contract tests. Assign one writer per working tree; coordinate shared Git refs and test resources. Independent acceptance gets the task and rules, not a rehearsed answer.
5. **Connect the real chain.** From a clean checkout, drive the real page through a local or isolated API and verify the new record from a fresh context. Exercise at least one failed and retried operation. Define the key that identifies one business action; a version rollback must not silently roll back user data.
6. **Prepare a recoverable release.** Pin the artifact, target, metrics, migration and rollback. No release without authorization; instead, rehearse in isolation. After release read the actual target version and critical user path. Feed one demonstrated lesson back into the existing workflow.

## Choose a capability by the problem, not by the list of installed tools

| Problem | First sources or tools | Evidence |
| --- | --- | --- |
| Which feature? | User feedback or support reports, workarounds, analogous public flows | observed friction, non-goals, reason for choosing a slice |
| Which design? | Existing design system, two relevant interaction patterns | cited patterns, state table, choice and trade-off |
| How to build the first route? | Framework documentation, component library, developer tools | reproducible start, working route and failure state |
| How to validate the backend? | Framework/database docs, contract tests, isolated database and logs | validated response and actual expected writes/no-writes |
| How to release? | Version control, approved release channel and rollback | verified version, path and rollback evidence |

Record which capability was actually read or executed and what it produced; installed is not the same as used.
