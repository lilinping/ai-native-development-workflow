# Phase playbook

## 1. Discover the feature
Observe a user in context or inspect a support/usage sample with permission. Record their role, goal, workaround, and cost of failing or waiting. Compare the same task in similar products and non-software alternatives rather than copying a feature list. Rank candidates by reach, frequency, cost and reversibility. Choose one vertical slice, one useful outcome metric, and what is explicitly out of scope.

## 2. Find and decide the design
Search existing components first, then relevant public design patterns. For each reference, capture the specific obstacle it resolves, the interaction worth adapting and what should not be copied. Compare two alternatives on number of steps, recoverability, mobile and keyboard behavior and implementation cost. Design the empty/loading/error/no-permission states. Validate the low-fidelity flow before polishing.

## 3. Build the frontend
Use the actual route, layout and reusable components. Give the data adapter the contract; let UI code handle presentation and interactions. Keep fixtures explicitly switchable and excluded from production. Include slow data, empty state and a failed retry. Avoid letting a stale response overwrite a new selection. Test the real UI, not a mock page.

## 4. Build and test the backend
- Contract: actor, inputs, response shape, status codes, error semantics, ordering and write semantics. Derive identity on the server. Define duplicate and stale-request handling.
- Unit tests: rule boundaries, permission decisions and error states, not just the happy path.
- API tests: response and identity boundary using synthetic accounts; a failure must not write.
- Integration tests: resettable database, migrations, constraints, concurrency, one failed operation followed by recovery. Assert row counts, values and relations, not just HTTP status. A destructive migration cannot be treated as instantly reversible.
- Keep third-party services, production data and credentials out of a test run by default. A passing suite and an actually available isolation environment are separate checks.

## 5. Integrate and accept
Follow one action: UI → request → service → persisted row → fresh-context readback. Separate simulations from real isolated service evidence, and narrow viewport from device evidence. Check input recovery, keyboard/focus and one case of interruption or replay where relevant. Test only what this slice puts at risk, without duplicating older accepted coverage.

## 6. Ship, inspect, learn
Join requirement, design, diff, tests and version. Verify deployment permission, migration safety, health, rollback owner and target readback before calling it live. Keep deployment status and observed usage separate. Define a useful event at actual completion, not a click proxy, and compare equivalent windows. Turn a confirmed repeatable failure into one improvement in the existing workflow.
