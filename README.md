# AI Native Development Workflow

**AI Native helps a coding assistant turn a product idea into a feature people can use.** It connects the screen, the API and the database, then checks what a user sees after a refresh or a lost connection.

[简体中文](README.zh-CN.md) · [Try the local app](examples/tool-return/RUN.en.md) · [See a mobile fix](docs/same-tap-en.gif) · [Use the skill](SKILL.md)

| What goes wrong | How the skill helps |
| --- | --- |
| The request is too vague to build. | [Choose one user action](references/zero-to-one.en.md), compare designs and agree on what a successful result looks like. |
| A button says “Saved” but the change disappears. | [Trace the action](references/work-sheet.en.md) from the page to the stored record and check it again after a reload. |
| The connection drops just after submission. | Check the existing record before retrying so a second click cannot create a duplicate. |
| A change works locally but breaks after release. | [Check the deployed version](references/playbook.en.md) and keep a known working version ready to restore. |

[Detailed guide](README.en.md) · [Release history](https://github.com/lilinping/ai-native-development-workflow/releases) · [MIT license](LICENSE)

## When a return is saved but the screen says “unknown”

A volunteer marks drill **T-04** as returned. Can they check whether it went through without submitting the return twice?

We ran the [tool counter](examples/tool-return/) once per revision in a **375 × 620** headless Chrome window, each time with a fresh local SQLite database and fictional inventory. We used Tab and Enter to submit as staff, let the server save the return (HTTP 201), then dropped the reply and blocked the first follow-up GET.

| At the moment the result was unknown | [Before · bf284a1](https://github.com/lilinping/ai-native-development-workflow/blob/bf284a1efaa88dc6531ec7d9487e09b15d3666d0/examples/tool-return/index.html) | [After · 6aa189d](https://github.com/lilinping/ai-native-development-workflow/blob/6aa189d1374fc11810a4767ef01a71ffb1f0d859/examples/tool-return/index.html) |
| --- | --- | --- |
| Runs that allowed another submission | 1 of 1 | 0 of 1 |
| PUT requests sent | 1 | 1 |
| Receipts in SQLite | 1 | 1 |
| Next step on screen | Refresh the page. The return button was still enabled. | **只查归还结果** (check return status). The return button was disabled. |

The test stopped before a second submission on the old page. On the fixed page, the volunteer's check sent **one GET and no additional PUT**. A reload and a separate desktop browser session both showed T-04 available. SQLite still held one receipt. This local check used simulated roles and did not test production authentication.

## Can you still tap the same spot?

A separate exercise screen shows why the test needs to follow the user's finger. In **320 × 480** Chrome touch emulation, we recorded the center of **写好了，对照一下** (check answer), typed a sentence, then tapped that original point. Looking up the button again by its label would have followed it to its new position.

| At the same tap position | Before | After |
| --- | --- | --- |
| Instructions after typing | Disappeared | Stayed visible |
| Button movement | Up 30.25 CSS pixels | 0 CSS pixels |
| Result of the tap | Marked “used a hint” | Opened answer review |

![A fixed tap incorrectly records a hint before the layout fix and opens answer review afterward](docs/same-tap-en.gif)

This comparison covers the illustrated tap in browser emulation. It does not measure how often people mistap on phones.

## Try the tool counter

From the repository root, use Python 3.10 or newer with SQLite. Choose a **new** database filename.

```sh
cd examples/tool-return
python3 app.py demo-returns.sqlite staff
```

Open the printed `127.0.0.1` address. Search for `T-04`, select **标记归还** (mark returned), then refresh. **已归还 · 可借** means the drill is available. Stop the server with Ctrl+C. This is a local, fictional inventory. Roles are process arguments and the file persists between starts. Keep real data out of it.

| After the reply and first lookup are lost | After a successful read-only check |
| --- | --- |
| <img src="docs/check-return.png" alt="T-04 has an unknown result and a button to check it without submitting again" width="270"> | <img src="docs/return-saved.png" alt="T-04 is available after the server confirms the return" width="270"> |

**只查归还结果** reads the loan again. During the outage the page disables further returns. On recovery it matches the loan ID and tool code, shows the saved state and keeps a single receipt. The screenshots use a 375-pixel browser viewport and the included demonstration data.

<a id="a-release-you-can-reproduce"></a>
<a id="4-try-the-runnable-example"></a>
<a id="what-developers-can-verify-today"></a>
## Reproduce the failure and rollback

From `examples/tool-return`, run the check that fits your environment. Both commands use temporary databases. Keep Python assertions enabled.

| Command | What it exercises | Last line |
| --- | --- | --- |
| `python3 -B test_pilot.py --api-only` | Local API, SQLite, retries, permissions and rollback, using the standard library | `PASS: API/DB only, browser not run` |
| `python3 -B test_pilot.py` | The same layers plus keyboard entry, a narrow browser, a new session, lost replies and the read-only recovery button. Requires Python Playwright and Chromium | `PASS: browser + API/DB` |

The [plan](examples/tool-return/PLAN.en.md) compares search with scanning and defines the API. The [run guide](examples/tool-return/RUN.en.md) explains browser setup. You can inspect the [page](examples/tool-return/index.html), [server](examples/tool-return/app.py) and [checks](examples/tool-return/test_pilot.py) together.

| Failure | Evidence to look for |
| --- | --- |
| The server commits, then the response vanishes | A fresh GET shows the return. If that GET also fails, the next check issues only a GET |
| Two requests race for one loan | HTTP 201 and 200 with one receipt for that loan |
| A viewer attempts a return | HTTP 403 and zero receipts in the viewer database |
| The operator switches back to read-only v1 | All three returns remain readable. A retry on v2 adds no new record |

## 1. Install or reference the skill

```sh
git clone https://github.com/lilinping/ai-native-development-workflow.git
```

Point your coding agent at [SKILL.md](SKILL.md) or place the folder under its configured skills directory. Check for exactly one level of `ai-native-development-workflow/SKILL.md`. Skill discovery depends on your host. The example also runs independently.

## 2. Give the agent four inputs

Specify the user outcome, starting project and version, permitted environment, and evidence required for handoff. Try this request in an isolated checkout.

> Read `ai-native-development-workflow/SKILL.md`. A volunteer needs to confirm a return after the connection drops. Start with the tool-return example. Keep it local and preserve existing work. Reproduce a lost write response and failed readback. Show the recovery in a narrow browser, the final SQLite receipt count and how to roll back.

## 3. Know what to expect

| Decision | Guide | Evidence to ask for |
| --- | --- | --- |
| What should we build first? | [Zero to one](references/zero-to-one.en.md) | User evidence or a labeled assumption, two designs and the reason for the choice |
| What must match across layers? | [Feature worksheet](references/work-sheet.en.md) | UI states, API contract, permissions, durable writes and recovery |
| Can we ship this change? | [Playbook](references/playbook.en.md) | Fresh readback, exact build and rollback point |
| Why did the last fix miss it? | [Pitfalls](references/pitfalls.en.md) | A repeatable check that fails on the old behavior |
| Does it work inside the target mini app? | [Host and device checks](references/mini-app.en.md) | Results from the actual host and device, separated from browser emulation |

## What counts as a release?

The tool counter rehearses a local rollout. Production acceptance needs an authorized destination, the deployed build, a fresh read from that destination and a rollback point. Describe a preview as a preview.

<a id="why-this-project-exists"></a>
<a id="one-workflow-not-a-skill-stack"></a>
<a id="how-the-other-capabilities-fit"></a>
<a id="adoption-log--dec-1420-2026"></a>
### Reusing a lesson

Reproduce the failure, change the smallest reusable step, and compare both versions under the same conditions. Keep project-specific choices in the original project. Retire a rule after checking its callers, verifying a replacement and preserving a way back. A handoff alone does not establish adoption or deployment.

## Citation

Use [CITATION.cff](CITATION.cff). Include the [release](https://github.com/lilinping/ai-native-development-workflow/releases) or the commit from `git rev-parse HEAD`, link the [acceptance plan](examples/tool-return/PLAN.en.md) at that revision and name the layers you ran.
