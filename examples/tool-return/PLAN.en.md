# Design decision: let volunteers find a loan, return it once, and confirm later

Two synthetic field notes say staff cannot find loans and cannot tell whether a return succeeded; mobile users often switch apps. There are no interviews or competitor experiments behind the example. Search alone does not change availability; a short-lived success toast is insufficient after reopening.

| Option | Benefit | Trade-off |
| --- | --- | --- |
| Scan a label, confirm in a modal | Few keystrokes | Labels and camera permission; context can be lost |
| Search, verify tool on the row, return, show durable status | Easy to recover and use with keyboard | One extra interaction, needs unambiguous label |

Choose the second path. Include no matches, disabled submit while sending, and honest failure/recovery. After a lost response, consult server state before claiming no write. Out of scope: real login, inventory transfer, reservation, fees and repairs.

## Frontend/backend contract before coding

Each tool has one current loan in this fixture. Agree on the request, response and stored result before parallel UI/API work:

| Action | Contract |
| --- | --- |
| Load and search | `GET /api/loans` returns `{"version":"v2","rows":[{"id":14,"code":"T-04","name":"电钻","returned":0}]}` (one row shown). Search by `code` or `name`, select the row, and use that row's numeric loan `id`. Do not use the row position, send `T-04` as the ID, or hard-code example ID 14. |
| Return once | `PUT /api/loans/{id}/return`, no request body needed. The first return is `201 {"id":14,"recorded":1}`; replay is `200 {"id":14,"recorded":0}`. A zero means this request did not insert another receipt, not that the item is still on loan. An invalid or missing loan is `404` for staff; a valid return path as viewer is `403`. |
| Check from a fresh read | Repeat GET and locate the same loan. Integer `returned=1` is the durable state; verify one SQLite receipt keyed by that loan ID. If readback itself fails, report the state as unknown rather than declaring the write failed. |
| Rehearse rollback | v1 disables the return route (404) but reads the same database and retained receipts. It does not undo user data. Back on v2, a retry returns 200 without another receipt. |

The simulated role is a local process argument, not user authentication. Real products need authorization, auditing, and their own inventory rules. [Run the isolated checks](RUN.en.md); API-only verifies this contract, not browser behavior or production release.
