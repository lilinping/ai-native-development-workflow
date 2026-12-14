# AI Native 产品开发流程技能

[English](README.en.md) · [技能入口](SKILL.md) · [MIT 许可证](LICENSE)

**从零做一个能用的产品，或改好现有产品的一条功能。** 从找需求、找设计开始，走到前端、后端、联调、测试、发布和回退。不是 SpeakGo 操作指南，也不要求一行文案改动走全套流程。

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
