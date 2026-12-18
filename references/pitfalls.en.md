# Failure modes and evidence

| Symptom | Avoid | Verify instead |
| --- | --- | --- |
| More features, no completed user task | Building a screen because a competitor has one | Name one friction, one outcome and one smallest slice |
| An agent edits the wrong checkout | Trusting a stale label or duplicate skill name | Check the real route, build, checkout and skill revision |
| UI works only with fixtures | Letting frontend and backend independently interpret fields | Use one contract and a real isolated readback |
| A success indicator disappears after refresh | Treating toast, HTTP success or cached UI as persistence | Read the result from a fresh context; duplicated actions should not add unintended records |
| Smoke test is green on an error or touches live data | Using implicit service targets or accepting arbitrary status codes | Explicit isolation, expected status/body and no unintended writes |
| Build green, target still old, or rollback unclear | Testing only the build | Check actual target revision, active route, headroom and a compatible rollback |
| An authenticated upload or deployment fails and the exception echoes the command | Redacting normal output while passing a password or token in command arguments | Use an in-process client or a protected input supported by the tool. Log only safe fields such as operation and status code, and preserve failure status. Force a failure with a random dummy secret and check arguments, exceptions and logs for leaks. If a real secret was exposed, notify the owner and rotate within authorization. |
| Analytics rise after release | Treating impressions, clicks or internal tests as user outcomes | Verify the event at actual start/finish, exclude QA, separate versions and attribution windows |

Use explicit labels: **synthetic**, **real isolated integration**, **release rehearsal**, or **live verified**. Passing a lower layer is not evidence for a higher one.
