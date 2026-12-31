# AI Native Development Workflow

**AI Native is a skill that helps a coding assistant design, build and test product features.**

When building SpeakGo, we didn’t want to write separate skills for UI design, frontend and backend development, UI testing and deployment, or explain the same requirement at every handoff. One assistant studies the project and works backward from the user’s goal to decide what actions to offer and what data to save. It then builds the feature and tries it from the same screen a user would open.

- **Starting from scratch?** Describe the user and the problem. The assistant [chooses a first feature](references/zero-to-one.en.md), compares designs and connects the frontend to the backend so you can try it.
- **Taking over a project?** Point to the code and the screen users open. Specify what can change. The assistant reproduces the problem, reuses existing components and APIs, and tests the same action on both builds. After an approved release, it repeats the task in production.

[简体中文](README.zh-CN.md) · [Use the skill](SKILL.md) · [Detailed guide](README.en.md) · [Project results](#projects-that-used-the-workflow) · [Release history](https://github.com/lilinping/ai-native-development-workflow/releases) · [MIT license](LICENSE)

<a id="why-this-project-exists"></a>
<a id="one-workflow-not-a-skill-stack"></a>
<a id="how-the-other-capabilities-fit"></a>
<a id="adoption-log--dec-1420-2026"></a>

## Projects that used the workflow

| Project | What users needed | What we verified with AI Native |
| --- | --- | --- |
| [Video Skill Studio](https://video.morain.xin/#works) | Staff needed to see where a client selected a film, both in the inquiry and in the CSV export. | We compared the request, stored record, inquiry details and CSV against the original selection. All four agreed in **12/12** local test cases, up from **0/12**. In a separate handoff, **23/23** files matched. Only the version of `server.js` differed in the older package. |
| [SpeakGo English lesson](https://eng.speak-go.com/learn/videos/bilibili-bv1h9s36aeg5?trial=adult) | Learners needed to choose whether to join a lesson. | In a local test we deliberately paired an old page with new lesson code. Both mobile and desktop returned HTTP 200. The choice appeared on **0/2** layouts with the old page and **2/2** with the matching page. |
| [Codex Latency Doctor](https://github.com/lilinping/codex-latency-doctor/releases/tag/v0.12.0) | Developers needed to read a Python definition including the first line of its decorator. | We independently checked two packages with the same version number. The first omitted a line. The fix raised the number of passing checks from **2/3** to **3/3**. The published package matched the verified build at `9d2bb83`. |

## 1. Install or reference the skill

```sh
git clone https://github.com/lilinping/ai-native-development-workflow.git
```

Ask your coding assistant to read [SKILL.md](SKILL.md) directly. If your tool supports installed skills, place the repository in its skills directory. Check that the path ends in `ai-native-development-workflow/SKILL.md` with no extra enclosing folder. Automatic discovery depends on your tool.

## 2. Give the agent four inputs

Describe the user's task, the starting project, the permitted scope and the result you expect. Here's a request for Video Skill Studio.

> Read `ai-native-development-workflow/SKILL.md` and start with the current studio project. Staff need to know where a client selected a film. Use local test inquiries only. Start on the film selection screen, find where the source gets lost and fix it. Reopen the inquiry and export the CSV. Check that both show the original selection source. Preserve existing changes, report the test results and explain how to roll back. Stop before deployment.

## 3. Know what to expect

| Starting point | What the assistant does | What you can verify |
| --- | --- | --- |
| New product | Design the steps a first-time user will take. | Why the design fits and what users see on first use, while loading and after an error. |
| Existing product | Identify the active version and reproduce the first failure on the user's screen. | What triggers the problem and which features must keep working. |
| Frontend and backend | [Trace the action](references/work-sheet.en.md) through the UI, API, permissions and database. | What was saved and whether the record survives a reload and a new session. |
| UI tests and recovery | [Reproduce the failure](references/pitfalls.en.md) on both builds. Check the original record before a retry. | Results for normal use and failures, including missing or duplicate writes. |
| Mini app | Test in the [target host on a device](references/mini-app.en.md). | Which results came from the device and which came from browser emulation. |

## What counts as a release?

After approval, [check the deployment target and build](references/playbook.en.md). Start a fresh session and repeat the user task in production. Report the observed result, anything still untested and the version you can restore. A preview check covers the preview environment only.

### Reusing a lesson

If a bug could recur elsewhere, keep a test that fails on the old version and passes on the fix. Leave product-specific decisions in the product repository.

<a id="can-you-still-tap-the-same-spot"></a>
<a id="when-a-return-is-saved-but-the-screen-says-unknown"></a>
<a id="try-the-tool-counter"></a>
<a id="a-release-you-can-reproduce"></a>
<a id="4-try-the-runnable-example"></a>
<a id="what-developers-can-verify-today"></a>
<a id="reproduce-the-failure-and-rollback"></a>

<details>
<summary>Technical checks for page loading, touch input and data recovery</summary>

- **Lesson entry.** The old page with the new code returned HTTP 200 on mobile and desktop. The acceptance check also required the learner to be able to join or decline.
- **[Answer screen recording](docs/same-tap-en.gif).** In **320 × 480** Chrome touch emulation, typing moved the button by **30.25 CSS pixels**. Tapping its original position recorded a hint. After the fix the button moved **0 CSS pixels** and the same tap opened answer review. This check covers one position in a browser.
- **Lost response.** In **375 × 620** headless Chrome with a fresh SQLite database per build, we dropped the HTTP 201 response and blocked the first lookup. The page allowed resubmission in **1 of 1** runs before the fix and **0 of 1** afterward. Each build sent one PUT and saved one record. The fix used one GET and no additional PUT. Reloading and reopening in a second session showed the same result.
- **Concurrency, permissions and rollback.** Two concurrent requests returned HTTP 201 and 200 with one record saved. A read-only role received HTTP 403 and added zero records. Rolling back to read-only v1 preserved all three test records. Retrying on v2 created no duplicate.

</details>

## Citation

Use [CITATION.cff](CITATION.cff). Include the [release](https://github.com/lilinping/ai-native-development-workflow/releases) or the commit from `git rev-parse HEAD` and describe the feature and environment you tested.
