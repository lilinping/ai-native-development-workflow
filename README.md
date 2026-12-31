# AI Native Development Workflow

[简体中文](README.zh-CN.md) · [Detailed guide](README.en.md) · [Skill instructions](SKILL.md) · [Tool-return example](examples/tool-return/RUN.en.md) · [MIT license](LICENSE)

A volunteer returns a tool, the request times out, and they try again. **Can the next volunteer see that the tool is available, with exactly one return on record?**

Give `ai-native-development-workflow` a user action, the starting project and a test environment. The skill guides a coding agent through the interface, API and stored result. Ask for a working change, evidence from the same version, and a way back if the release fails.

## A release you can reproduce

From the repository root, use Python 3.10+ with SQLite. The pilot runs a local API on loopback with disposable data.

```sh
cd examples/tool-return
python3 -B test_pilot.py --api-only
```

The last line should read `PASS: API/DB only, browser not run`.

| What the pilot tries | What to check |
| --- | --- |
| A volunteer returns a borrowed tool | A fresh read shows the saved change |
| Two requests race to return the same tool | One request gets `201`, the other `200`. One return is recorded |
| A viewer tries to write | The API returns `403` and stores zero returns in the viewer database |
| The operator rolls back to the read-only version | All three recorded returns survive |

The [plan](examples/tool-return/PLAN.en.md) compares two designs. The [run guide](examples/tool-return/RUN.en.md) covers the optional browser check and its dependencies. The demo interface is in Simplified Chinese. Leave Python assertions enabled. Use only a fresh database for manual tests. The command above checks the API and database only.

## Can you still tap the same spot?

A passing API test cannot catch a button moving under someone's finger. In a separate local Chrome touch simulation at 320 × 480, the tester recorded the center of **Check answer**, typed, then tapped those original coordinates. Looking up the button by its label again would have hidden the problem.

| After typing | Button movement | Result at the original point |
| --- | ---: | --- |
| Instructions disappear | 30.25 CSS px up | A hint is recorded |
| Instructions stay visible | 0 CSS px | Answer review opens |

![The original tap records a hint before the fix and opens answer review afterward.](docs/same-tap-en.gif)

## 1. Install or reference the skill

```sh
git clone https://github.com/lilinping/ai-native-development-workflow.git
```

Place the folder in your host's configured skills directory. A ZIP download may need renaming. Check for a single `<skills-dir>/ai-native-development-workflow/SKILL.md`. You can also give the agent the path to [SKILL.md](SKILL.md) directly. Ask it to read the file and the relevant guide. Automatic discovery depends on the host.

## 2. Give the agent four inputs

| Input | Example |
| --- | --- |
| User and success condition | A volunteer can confirm a return after refresh |
| Starting point | The existing loans route, its version and any work to keep |
| Permitted environment | An isolated database and preview, with no production deployment |
| Handoff | A tested change, failure and retry checks, version, rollback and open questions |

> Read `ai-native-development-workflow/SKILL.md`. Build a local tool-return flow for volunteers in an isolated workspace. Compare two ways to find the loan. Implement one path from search through return and refresh. Show that repeated requests create one record. Give me the run commands, the evidence and the rollback procedure. Keep this local.

For an existing bug, name the failing route and ask for the smallest fix that passes a reproduction. Keep unrelated work intact.

## 3. Know what to expect

This repository ships one skill. Choose a guide for the next decision.

| Situation | Guide | Evidence to ask for |
| --- | --- | --- |
| A new product | [Zero to one](references/zero-to-one.en.md) | User evidence or a stated assumption, two designs and a reason to choose one |
| A feature spans multiple layers | [Feature worksheet](references/work-sheet.en.md) | Route, API contract, permissions, write rules and recovery states |
| A change is ready to test or release | [Playbook](references/playbook.en.md) | Readback after refresh, retry, exact build and rollback point |
| A previous fix failed | [Pitfalls](references/pitfalls.en.md) | A regression check that fails on the old behavior |
| A mini app needs device acceptance | [Host and device checks](references/mini-app.en.md) | Results inside the target host on a device, reported separately from browser emulation |

<a id="4-try-the-runnable-example"></a>
<a id="what-developers-can-verify-today"></a>

## What counts as a release?

Use the [local pilot](#a-release-you-can-reproduce) to rehearse a release. For a real deployment, record the authorized target, deployed build, a fresh read from that destination and the rollback point. With preview access alone, report a preview. Keep anything still untested visible.

<a id="why-this-project-exists"></a>
<a id="one-workflow-not-a-skill-stack"></a>
<a id="how-the-other-capabilities-fit"></a>

### Reusing a lesson

Start with the project's existing conventions. After a failure, reproduce the problem, change one reusable step and compare both versions under the same conditions. Keep project-specific choices in that project. Retire a rule only after checking its callers, testing the replacement and preserving a rollback.

Optional tools can help with one step. Background UI Workflow checks interface behavior, Codex Latency Doctor investigates delays, and Constructor Lab tracks review decisions and rework. The project's acceptance criteria still govern the release.

<a id="adoption-log--dec-1420-2026"></a>

<details>
<summary>Scope of the December 14–20, 2026 examples</summary>

SpeakGo contributed development lessons. The SpeakGo Video Workflow handoff was confirmed on December 17. Its existing work predates that handoff, and a first change attributable to this skill was still unverified. No private workflow or materials are included. Count an adoption only after authorized work produces evidence in the original project. Track deployment separately. The tool-return pilot uses a fictional project.

</details>

## Citation

Use [CITATION.cff](CITATION.cff) and include the release tag or `git rev-parse HEAD`. For pilot results, link the [acceptance plan](examples/tool-return/PLAN.en.md) at that revision and name the layers you tested.
