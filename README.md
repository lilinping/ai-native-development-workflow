# AI Native Development Workflow

**Tell AI Native what your product does and what you want people to be able to do.** With one skill, your coding assistant reads the existing project, works backward from that goal to design the interface, builds the frontend and backend, runs tests and verifies the result in the product.

[简体中文](README.zh-CN.md) · [Use the skill](SKILL.md) · [Detailed guide](README.en.md) · [Release history](https://github.com/lilinping/ai-native-development-workflow/releases) · [MIT license](LICENSE)

<a id="why-this-project-exists"></a>
<a id="one-workflow-not-a-skill-stack"></a>
<a id="how-the-other-capabilities-fit"></a>
<a id="adoption-log--dec-1420-2026"></a>

**[SpeakGo · Only One Cookie](https://eng.speak-go.com/learn/videos/bilibili-bv1h9s36aeg5?trial=adult)** — Can a learner decide whether to join the lesson? The live page offers that choice. At handoff, we used AI Native to check the page that loads the lesson as well as the updated code. In a local replay, pairing the new code with the old page gave HTTP 200 on both mobile and desktop but showed the choice in **0/2** layouts. Restoring the matching page brought it back in **2/2**.

**[AI Video Studio · sample films](https://video.morain.xin/#works)** — Can staff tell which film a client chose and where they found it? Open the gallery and look for the two parts of *The Third Call at the Ferry*. The form needed to carry the selection into the request, the server had to save it, and staff needed the same information in the inquiry and CSV export. In the same desktop and mobile tests, all four agreed on the source in **0/12** cases before the fix and **12/12** afterward. At the next handoff, AI Native matched **23/23** files and rejected an older package that differed by one server file. These checks used local builds and test inquiries. The public gallery lets you see the starting point.

**[Codex Latency Doctor · v0.12.0](https://github.com/lilinping/codex-latency-doctor/releases/tag/v0.12.0)** — Two packages carried the same version number. The first missed the opening line of a Python decorator. An independent reviewer used AI Native to match the package to its tests. The first build passed **2/3** decorator cases, the fix passed **3/3**, and the published package matched the corrected build at `9d2bb83`.

The workflow grew out of building and maintaining SpeakGo. It works for new products too. You can start with one skill and keep your existing release process.

[Choose one user action](references/zero-to-one.en.md) and compare designs. [Trace that action](references/work-sheet.en.md) through the interface, API and database, then reload to check the saved record. If a reply goes missing, check the original record before a retry. [Verify the release](references/playbook.en.md) where people will use it and keep a version you can restore.

## 1. Install or reference the skill

```sh
git clone https://github.com/lilinping/ai-native-development-workflow.git
```

Ask your coding assistant to read [SKILL.md](SKILL.md) directly. If your tool supports installed skills, you can also place the folder in its skills directory. Check that the path ends in `ai-native-development-workflow/SKILL.md` with no extra enclosing folder. Automatic discovery depends on your tool. The example also runs independently.

## 2. Give the agent four inputs

Tell the assistant who needs to do what, which project and version to start from, where it may make changes and what you want to see before accepting the work. Try this request in an isolated checkout.

> Read `ai-native-development-workflow/SKILL.md`. We run a video studio. When a client switches from the first sample film to the second, staff should see the second film in both the inquiry and the exported spreadsheet. Use a local copy of this branch and test inquiries. Preserve existing changes. Check the result after reopening the record and show how to roll back.

## 3. Know what to expect

| Decision | Guide | Evidence to ask for |
| --- | --- | --- |
| What should we build first? | [Zero to one](references/zero-to-one.en.md) | User evidence or a labeled assumption, two designs and the reason for the choice |
| What must match across layers? | [Feature worksheet](references/work-sheet.en.md) | UI states, API contract, permissions, durable writes and recovery |
| Can we ship this change? | [Playbook](references/playbook.en.md) | Fresh readback, exact build and rollback point |
| Why did the last fix miss it? | [Pitfalls](references/pitfalls.en.md) | A repeatable check that fails on the old behavior |
| Does it work inside the target mini app? | [Host and device checks](references/mini-app.en.md) | Results from the actual host and device, separated from browser emulation |

## What counts as a release?

For a production release, identify the approved destination and deployed build, then open that destination in a new session and verify the user’s result. Name the version you can restore if something breaks. If your authorization stops at a preview, report what worked in that preview.

### Reusing a lesson

If a bug could recur in another project, turn it into a check that fails on the old version. Make the smallest useful change to the shared workflow and run the same check again. Keep decisions specific to one product in that product’s repository.

Before retiring a rule, find out where it is used, verify its replacement and keep a way back. When you share a fix, record separately whether another team used it and whether it reached production.

## Can you still tap the same spot?

A student types an answer and reaches for **写好了，对照一下** (check answer). As the instructions disappear, another button moves under their finger. A test that looks up the answer button by name would follow it to its new position and miss the problem.

On this separate exercise page, we used **320 × 480** Chrome touch emulation. We recorded the center of the answer button before typing, entered a sentence and tapped the original point in both versions.

| At the same tap position | Before | After |
| --- | --- | --- |
| Instructions after typing | Disappeared | Stayed visible |
| Button movement | Up 30.25 CSS pixels | 0 CSS pixels |
| Result of the tap | Marked “used a hint” | Opened answer review |

![A fixed tap incorrectly records a hint before the layout fix and opens answer review afterward](docs/same-tap-en.gif)

This comparison covers the illustrated tap in browser emulation. It does not measure how often people mistap on phones.

<a id="when-a-return-is-saved-but-the-screen-says-unknown"></a>
<a id="try-the-tool-counter"></a>
<a id="a-release-you-can-reproduce"></a>
<a id="4-try-the-runnable-example"></a>
<a id="what-developers-can-verify-today"></a>
## Reproduce the failure and rollback

This [local regression test](examples/tool-return/) uses simulated roles. We dropped a successful HTTP 201 reply and blocked the first lookup in **375 × 620** headless Chrome, once per build with a fresh SQLite database. Runs that still allowed a second submission fell from [**1 of 1** before](https://github.com/lilinping/ai-native-development-workflow/blob/bf284a1efaa88dc6531ec7d9487e09b15d3666d0/examples/tool-return/index.html) to [**0 of 1** after](https://github.com/lilinping/ai-native-development-workflow/blob/6aa189d1374fc11810a4767ef01a71ffb1f0d859/examples/tool-return/index.html). Both runs sent one PUT and saved one record. The fixed page recovered with **one GET and no additional PUT**. A reload and a second session agreed. [Pending state](docs/check-return.png) · [Confirmed state](docs/return-saved.png)

Use Python 3.10 or newer with SQLite. Start in the repository root and choose a fresh database filename.

```sh
cd examples/tool-return
python3 app.py demo-returns.sqlite staff
```

Open the printed `127.0.0.1` address and follow the [run guide](examples/tool-return/RUN.en.md). Stop with Ctrl+C. The local file persists. Both automated checks below use temporary databases. Keep assertions enabled.

| Command | Coverage and last line |
| --- | --- |
| `python3 -B test_pilot.py --api-only` | API, SQLite, retries, permissions and rollback with the standard library. `PASS: API/DB only, browser not run` |
| `python3 -B test_pilot.py` | Adds keyboard input, a narrow screen, a new session and recovery with Playwright and Chromium. `PASS: browser + API/DB` |

Two concurrent requests yielded HTTP 201 and 200 with one record. A read-only role received HTTP 403 and wrote zero records. All three test records survived rollback to v1. Retrying on v2 created no duplicate.

[Test plan](examples/tool-return/PLAN.en.md) · [Page](examples/tool-return/index.html) · [Server](examples/tool-return/app.py) · [Checks](examples/tool-return/test_pilot.py)

## Citation

Use [CITATION.cff](CITATION.cff). Include the [release](https://github.com/lilinping/ai-native-development-workflow/releases) or the commit from `git rev-parse HEAD`. For local regression results, link the [acceptance plan](examples/tool-return/PLAN.en.md) at that revision and name the layers you ran.
