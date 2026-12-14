# AI Native 产品开发流程技能

从长期自研产品中提炼的通用开发方法，适用于新软件的第一个可用功能，也适用于现有项目的跨层迭代。本仓只包含通用工作流和合成示例，不包含原项目源码、数据或内部资料。

**快速使用**：把这一目录放进支持 Agent Skills 的宿主所配置的技能目录，显式让执行代理读取本包的 `SKILL.md`。没有代码也可以：先走 [从零启动](references/zero-to-one.md)。给执行者目标用户、当前进展、哪些环境允许使用。若只有一句想法，从找功能开始；若已有接口与设计，从未通过的阶段接手。不要因为包存在就假定宿主已自动发现或正确选择。

如果从 GitHub 下载 ZIP，请先解压，把 `ai-native-development-workflow-main` 目录改名为 `ai-native-development-workflow`，再放入技能目录。确认 `SKILL.md` 直接位于改名后的目录中，不要多套一层。

示例请求：「用这个技能从零做一个社区借用工具。先拿志愿者归还工具的场景找最小功能、比设计，做能运行的前后端，验落库、重复归还和回退；不对外发布。」

包内有 [可运行的工具归还试跑](examples/tool-return/RUN.md)，从 [两种设计取舍](examples/tool-return/PLAN.md) 开始。在示例目录运行 `python3 test_pilot.py --api-only`，其服务只在本机。首轮独立显式加载此前版本完成了功能选择、实现及 API/SQLite/本地版本回退；试跑复盘后的本版将同一案例打包供复验。浏览器层需另测。

小程序项目还要看 [宿主内开发、真机与发布](references/mini-app.md)：先选择单一宿主和入口，再分层验构建、后端、真机和平台发布。v0.4 的小程序示例是流程演练，不是宿主真机或正式发版证明。

[Agent Skills 包格式](https://agentskills.io/specification)。宿主的自动技能发现和匹配没有在这里验收。

## 许可

[MIT](LICENSE)。
