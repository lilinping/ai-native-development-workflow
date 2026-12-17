# AI Native Development Workflow

[简体中文](#simplified-chinese) · [Agent instructions](SKILL.md) · [MIT license](LICENSE)

**For a brand-new project or a cross-layer feature.** This skill turns a product idea into a small, verifiable release: discover a real user problem, find and compare design patterns, implement one frontend/backend slice, test the contract and persisted result, and verify the release and rollback. It is not a website walkthrough or a checklist that requires every phase for a one-line fix.

## Why this project exists

AI can build a convincing interface while leaving permissions, retries, persistent state and rollback untested. The useful unit of work here is **one user action that still works after refresh**, not a batch of generated files. The skill is a set of instructions and references for an agent, not an application framework, a deployment service, or a replacement for the team's judgment.

**Which guide should I use?**

- **A new product:** Use the zero-to-one guide to identify a user problem, compare designs and choose the smallest complete workflow.
- **An existing bug or feature:** Give the agent a route and a failing behavior. Ask for a reproduction and a targeted fix; keep unrelated code as it is.
- **A release:** Ask for the exact build, one authoritative post-release readback and a rollback point. Without deploy permission, stop at the preview or rehearsal.
- **A mini app:** Separate ordinary browser layout checks from deployment inside the actual host and real device acceptance.

## One workflow, not a skill stack

The project replaces the need to assemble a fixed bundle of product, UI, frontend, backend, and QA skills. Give it the problem and the existing project. It starts where the evidence runs out, reads local conventions first, and looks up only the missing capability in official docs, compatible tools, or a focused example. Specialists are optional and invoked for a specific gap; they do not own the whole feature or redefine its acceptance criteria.

After each delivery: **observe the result → explain the gap → change the smallest reusable part of the workflow → compare against the old behavior**. Keep lessons that transfer to another project. Leave one-off stack choices in that project. Retire an old rule only when callers no longer need it, the replacement passes a regression, and rollback is available. Research, adoption, acceptance, and deployment are different states.

### How the other capabilities fit

- **AI Native** owns the software outcome, from the user problem through verification and handoff. The existing project remains the source of truth.
- **Background UI Workflow** is an optional adapter for observing and checking real interfaces; a simulated run is not proof of non-interference on a desktop.
- **Codex Latency Doctor** helps diagnose execution stalls; it is not proof of better model performance or faster reconnects.
- **Constructor Lab** can compare acceptance evidence, rework and cost across workflows; it does not decide what a product should ship.
- Video production may contribute a sanitized outcome or acceptance lesson. Its private workflow and materials are not part of this package.

### Adoption log · Dec 14–20, 2026

| Project or example | Status | What this establishes |
| --- | --- | --- |
| SpeakGo | Existing project and source of delivery lessons | Its real product work informs the end-to-end process. This is not a claim that this package automatically runs or deploys SpeakGo. |
| SpeakGo Video Workflow | Owner-confirmed handoff, Dec 17; existing workflow has execution evidence | A cross-domain adoption case spanning brief, production, review, delivery and post-release observation. The project already runs its own workflow; a first change attributable to AI Native is not yet verified. No private implementation is published. |
| Tool-return example | Runnable teaching fixture | Demonstrates API/database readback, retry and rollback in isolation. It is not a project takeover. |

Mark a project **taken on** only when an authorized workflow has actually started work on the original project and produced a concrete first-step receipt. Add the date, scope and acceptance evidence without exposing private inputs or telemetry. If a handoff is confirmed but no work has run, say **handed off**; don't count it as an adoption or release.

## What developers can verify today

The tool-return example compares a read-only version and a write-enabled version against the same isolated database. The included API/DB test checks a real write, refresh readback, a concurrent repeat, and whether a viewer is prevented from writing. An optional browser path checks the actual UI separately. This is not evidence that a production deployment or automatic skill discovery works in every host.

**Next milestone:** document host-specific installation and device results separately, with a reproduction for each supported host. Do not infer those results from a successful API-only run.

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

---

<a id="simplified-chinese"></a>
## 简体中文：AI Native 产品开发流程技能

[English](#ai-native-development-workflow) · [技能入口](SKILL.md) · [MIT 许可证](LICENSE)

**从零做一个能用的产品，或改好现有产品的一条功能。** 从找需求、找设计开始，走到前端、后端、联调、测试、发布和回退。不是 SpeakGo 操作指南，也不要求一行文案改动走全套流程。

### 一套流程，按需补能力

产品、UI、前端、后端、测试不是五套要先装齐的技能。先在原项目里找用户目标、已有做法和验收缺口；缺啥才查官方资料、调用现成工具或找一个小例子验证。专业工具各做擅长的一步，最终交付还由同一条流程负责。

每轮交付后：**观察真实结果 → 找出差距 → 只完善能复用的那一段 → 对照旧做法复验**。只对单项目有用的规则留在原项目；没有证据就不往通用技能里加。后台操作用来验证界面，Doctor 诊断执行卡点，Lab 记录验收、返工和成本。它们不是一串必须安装的依赖。

**本周（12 月 14–20 日）**：SpeakGo 是已有实战与经验来源；SpeakGo Video Workflow 已于 12 月 17 日确认接手范围，原流程有执行记录，首个能归因给 AI Native 的实际改动仍待核验；工具归还是隔离教学示例。新项目只有原项目出现实际执行回执才记「已接管」，发布另记。

## 1. 怎么安装和调用

- **用 Git**：`git clone https://github.com/lilinping/ai-native-development-workflow.git`。
- **用 GitHub ZIP**：解压后把 `ai-native-development-workflow-main` 改名为 `ai-native-development-workflow`。
- 把这个目录放进当前工具配置的技能目录，或者在任务里直接给执行者技能文件路径。检查最终结构是 `<技能目录>/ai-native-development-workflow/SKILL.md`，别多套一层。
- 开始时明确要求「读取并使用 `ai-native-development-workflow/SKILL.md`，按任务只读相关手册」。不要把安装当成自动匹配已验；不支持技能加载的工具，也可以直接读取文件。

## 2. 交给执行者的四项信息

| 信息 | 填什么 |
| --- | --- |
| 产品目标 | 谁在什么场景卡住；实际完成什么才算解决 |
| 项目起点 | 空项目，或已有仓、原页面、当前版本及已有进度 |
| 可用环境 | 哪些服务、账号、数据库、预览或发布目标获准，无权限就不部署 |
| 要的结果 | 可运行片段、测试证据、版本或回退点，以及哪些还未验证 |

**新项目，可直接复制：**

> 先读取 `ai-native-development-workflow/SKILL.md` 和本轮相关手册；找不到先问我路径。然后在新的隔离工作目录做一个社区工具归还功能，不改其他仓。用户是志愿者，难点是找不到借出记录、点完不知道是否成功。先查证据或标假设，对比两种设计，再实现检索→归还→刷新读回；接口接隔离数据库，验证重复请求只记一笔。告诉我怎么启动、测了什么、怎么回退。本轮不发布。

**已有项目**则给原工作树与页路径，例如：「只修原页面刷新后进度丢失。不新开页面；先复现，再验一次写入和新会话读回。保留无关改动。」

## 3. 每一步应该得到什么

| 步骤 | 实际产出 |
| --- | --- |
| 找功能、找设计 | 有证据或标明假设；两个交互方案、一个取舍、失败与恢复状态 |
| 做前端、做后端 | 可操作的原页面、共享接口契约、权限和写入规则；替身和真实服务分开 |
| 做联调与测试 | 一条用户动作到实际数据的证据，含刷新读回、失败与重试；区分模拟、隔离真联调和真机 |
| 发布与复盘 | 可核构建版本、回退点、实际目标读回和观察指标；没授权只做演练 |

按需使用 [从零启动](references/zero-to-one.md)、[阶段操作手册](references/playbook.md)、[功能工作单](references/work-sheet.md)、[踩坑与验证](references/pitfalls.md)。小程序另走 [宿主内开发与真机](references/mini-app.md)，浏览器视口模拟不等于宿主真机验收。

## 4. 先试仓里附的示例

[工具归还方案](examples/tool-return/PLAN.md)和[操作说明](examples/tool-return/RUN.md)对应一套本地前端、API 和 SQLite。装有 Python 3.10+ 和 SQLite 后，在仓库目录执行：

```bash
cd examples/tool-return
python3 test_pilot.py --api-only
```

成功时最后一行是 `PASS: API/DB only, browser not run`。覆盖实际落库、并发去重、切版回退。浏览器测试需要另备本机可运行的工具；样例只面向隔离验证，不代表生产、小程序真机或技能自动匹配已验收。

[Agent Skills 包规范](https://agentskills.io/specification) · [MIT](LICENSE)
