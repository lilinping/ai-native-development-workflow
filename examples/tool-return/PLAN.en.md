# Design decision: let volunteers find a loan, return it once, and confirm later

Two synthetic field notes say staff cannot find loans and cannot tell whether a return succeeded; mobile users often switch apps. There are no interviews or competitor experiments behind the example. Search alone does not change availability; a short-lived success toast is insufficient after reopening.

| Option | Benefit | Trade-off |
| --- | --- | --- |
| Scan a label, confirm in a modal | Few keystrokes | Labels and camera permission; context can be lost |
| Search, verify tool on the row, return, show durable status | Easy to recover and use with keyboard | One extra interaction, needs unambiguous label |

Choose the second path. Include no matches, disabled submit while sending, and honest failure/recovery. After a lost response, consult server state before claiming no write. Out of scope: real login, inventory transfer, reservation, fees and repairs.

In the isolated fixture each tool has one current loan. GET returns loans; PUT marks one loan returned. First write returns 201, replay returns 200, wrong object 404, denied role 403. Uniqueness is per loan, not tool; confirmed return makes the corresponding tool available. Independent refresh should show one record with the correct loan, and a code rollback must not reverse the data. A real product needs actual authorization, auditing and inventory semantics.
