# AI Native Development Workflow

**Tell AI Native what product you want to build and what people should be able to do.** This single skill guides a coding assistant through understanding the project, designing the interface, implementing the frontend and backend, testing the change and checking the result after an authorized release.

[SpeakGo English](https://eng.speak-go.com/learn/videos/bilibili-bv1h9s36aeg5?trial=adult) · [Video Skill Studio](https://video.morain.xin/#works) · [Codex Doctor](https://github.com/lilinping/codex-latency-doctor/releases/tag/v0.12.0) · [What changed in each project](#projects-that-used-the-workflow)

While maintaining SpeakGo, we saw how a page, an API and a test could each work on their own while a user still couldn’t finish a task. AI Native keeps the same definition of success across those steps. The assistant uses the project’s own components, services and tools, so you don’t have to write a separate skill for each job.

[简体中文](README.zh-CN.md) · [Use the skill](SKILL.md) · [Detailed guide](README.en.md) · [Release history](https://github.com/lilinping/ai-native-development-workflow/releases) · [MIT license](LICENSE)

| Your starting point | How the assistant works | What you get |
| --- | --- | --- |
| A new idea | [Choose one user action](references/zero-to-one.en.md), compare designs and plan what the interface shows before, during and after an error. | A design decision and the first feature you can try. |
| An existing product | Find the version in use, open the actual screen and reproduce the problem before changing code. | The first failing step, the scope of the fix and what stays intact. |
| Implementation and testing | [Trace the action](references/work-sheet.en.md) through the frontend, API, permissions and database. Reload saved records and check the original before a retry. | Working code and test results for normal use and failures. |
| Delivery | [Verify the version](references/playbook.en.md) and repeat the user task in the approved environment. | The build, observed results, remaining gaps and a way to roll back. |

<a id="why-this-project-exists"></a>
<a id="one-workflow-not-a-skill-stack"></a>
<a id="how-the-other-capabilities-fit"></a>
<a id="adoption-log--dec-1420-2026"></a>

## Projects that used the workflow

| Project | What went wrong | What changed |
| --- | --- | --- |
| [SpeakGo English lesson](https://eng.speak-go.com/learn/videos/bilibili-bv1h9s36aeg5?trial=adult) | The lesson loaded, but learners couldn’t choose whether to join. | Restoring the page that matched the feature brought the choice back on **2/2** layouts, up from **0/2** in local tests. |
| [Video Skill Studio](https://video.morain.xin/#works) | The team lost track of where a client selected a film. | The request, saved inquiry, staff view and export agreed in **12/12** local tests, up from **0/12**. A later handoff matched **23/23** files and caught an older package. |
| [Codex Latency Doctor](https://github.com/lilinping/codex-latency-doctor/releases/tag/v0.12.0) | Two builds had the same version number, but one dropped a line when reading source code. | The same checks went from **2/3** to **3/3** passing. The published package matched the verified build at `9d2bb83`. |

## 1. Install or reference the skill

```sh
git clone https://github.com/lilinping/ai-native-development-workflow.git
```

Ask your coding assistant to read [SKILL.md](SKILL.md) directly. If your tool supports installed skills, you can also place the folder in its skills directory. Check that the path ends in `ai-native-development-workflow/SKILL.md` with no extra enclosing folder. Automatic discovery depends on your tool.

## 2. Give the agent four inputs

Describe who needs to do what, the project to start from, where the assistant can make changes and what would count as success. Give any constraints you already know. The assistant can find existing conventions in the project.

> Read `ai-native-development-workflow/SKILL.md`. Start from the current project and the outcome I described. Check the existing behavior, implement the change and test it from the user’s screen. Keep unrelated changes intact. Report what passed, what is still unknown and how to roll back. Stop before deployment.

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

When a fix could apply elsewhere, save the test that exposed the problem. Check that it fails on the earlier version and passes on the corrected version. Keep product-specific decisions in the product repository.

<a id="can-you-still-tap-the-same-spot"></a>
<a id="when-a-return-is-saved-but-the-screen-says-unknown"></a>
<a id="try-the-tool-counter"></a>
<a id="a-release-you-can-reproduce"></a>
<a id="4-try-the-runnable-example"></a>
<a id="what-developers-can-verify-today"></a>
<a id="reproduce-the-failure-and-rollback"></a>

<details>
<summary>Technical checks for page loading, touch input and data recovery</summary>

- SpeakGo lesson. In a local test, the old page with the new code returned HTTP 200 on mobile and desktop. The choice appeared in **0/2** layouts, then **2/2** after restoring the matching page.
- [Answer screen recording](docs/same-tap-en.gif). In Chrome touch emulation at **320 × 480**, tapping the original button position after typing opened answer review instead of recording a hint. Button movement fell from **30.25 to 0 CSS pixels**. This check covers one position in a browser.
- Local write recovery test. In headless Chrome at **375 × 620** with a fresh SQLite database per build, the test dropped the HTTP 201 response and blocked the first lookup. The page allowed resubmission before the fix (**1 of 1** runs) and blocked it afterward (**0 of 1** allowed). Each build sent one PUT and stored one record. The fixed build confirmed it with one GET and no additional PUT. A reload and a second session agreed.
- Concurrency, permissions and rollback. Two concurrent requests returned HTTP 201 and 200 with just one record saved. A read-only role received HTTP 403 and added zero records. Rolling back to v1 preserved all three test records. Retrying on v2 created no duplicate.

</details>

## Citation

Use [CITATION.cff](CITATION.cff). Include the [release](https://github.com/lilinping/ai-native-development-workflow/releases) or the commit from `git rev-parse HEAD` and describe the feature and environment you tested.
