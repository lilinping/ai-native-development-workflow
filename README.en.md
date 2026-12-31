# AI Native Development Workflow

[Current guide and runnable example](README.md) · [简体中文](README.zh-CN.md) · [Agent instructions](SKILL.md) · [MIT license](LICENSE)

**For a brand-new project or a cross-layer feature.** This skill turns a product idea into a small, verifiable release: discover a real user problem, find and compare design patterns, implement one frontend/backend slice, test the contract and persisted result, and verify the release and rollback. It is not a website walkthrough or a checklist that requires every phase for a one-line fix.

## 1. Install or reference the skill

- **Clone:** run `git clone https://github.com/lilinping/ai-native-development-workflow.git`, or clone through your Git client.
- **Download ZIP:** unzip it, then rename `ai-native-development-workflow-main` to `ai-native-development-workflow`.
- Place that **one** folder in the skills directory configured for your host, or hand its path to the agent explicitly. The expected layout is `<skills-dir>/ai-native-development-workflow/SKILL.md`. There should be no extra enclosing folder.
- Start your task by referencing `ai-native-development-workflow` and asking the agent to actually read the packaged `SKILL.md` and the relevant guide. Do not assume automatic discovery has been tested. If your host has no skill loader, explicitly give the agent the checked-out file paths.

## 2. Give the agent four inputs

1. **Who and what:** target user, task they struggle with, and how you will know it succeeded.
2. **Starting point:** empty repo or exact existing repo and route; mention any constraints or work already done.
3. **Environment:** which fixtures, disposable account/database, preview and release target are available or permitted. No deploy by default.
4. **Desired handoff:** e.g. working vertical slice, test evidence, version ID, and what still cannot be verified.

Copyable prompt:

> Read `ai-native-development-workflow/SKILL.md` and the relevant guides first. If unavailable, ask for the path. Build a tool-lending station app for volunteer staff in a fresh isolated workspace; leave other repositories untouched. They struggle to find a loan and confirm it was returned. Compare two designs, then build one complete search → return → refresh path with a small frontend, API and an isolated database. Verify duplicate requests do not create duplicate records. Give me the decision, how to run it, evidence and a rollback plan. Do not publish.

An existing-project prompt can instead request one unresolved stage: “Use the existing checkout and route. Reproduce the incorrect progress readback, fix that slice, test it with isolation, and leave unrelated work unchanged.”

## 3. Know what to expect

| Phase | Handoff |
| --- | --- |
| Discovery and design | Evidence or stated assumptions; one user outcome; two design options; chosen slice, empty/error/retry states and non-goals |
| Frontend and backend | One genuine route; a shared request/response contract; authorization and write rules; an explicit fixture vs. real test environment |
| Test and integrate | Evidence from actual UI, API and database readback; negative cases and retry; what was synthetic, integrated or unverified |
| Release and follow-up | Build identifier, known rollback point, public or preview readback **only if authorized**, and one useful measurement after release |

Start with [Zero to one](references/zero-to-one.en.md), use the [playbook](references/playbook.en.md) and [feature worksheet](references/work-sheet.en.md) as needed, and consult [pitfalls](references/pitfalls.en.md) only for risks in the current slice. For mini apps, use [host-aware development](references/mini-app.en.md); mobile browser emulation is not a device test inside the real host.

## 4. Try the runnable example

The [tool-return walkthrough](examples/tool-return/RUN.en.md) includes [discovery and two design options](examples/tool-return/PLAN.en.md), a local frontend, an API and SQLite. Use Python 3.10+ with SQLite:

```bash
cd examples/tool-return
python3 test_pilot.py --api-only
```

Expected final line: `PASS: API/DB only, browser not run`. It verifies persisted readback, retries, concurrent requests and local rollback. It uses synthetic data and binds to loopback. The optional browser layer has separate requirements and the demo UI is in Simplified Chinese. A successful demo does not claim production validation, real mini-app device coverage, or automatic skill activation.

The [two screen states](README.md#try-the-tool-counter) show how the example handles a second failure. If the first read after saving also fails, a volunteer can check again without sending another write.
