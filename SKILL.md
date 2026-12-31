---
name: ai-native-development-workflow
description: 用于从模糊想法或现有产品待办推进软件交付。覆盖功能发现和取舍、设计找参考、前端起步、后端契约与测试、前后端联调、发布和复盘。也适用于 Telegram、微信和支付宝等宿主内小程序，从真实入口和宿主适配到真机与发布。孤立的小改动只加载相关阶段。
license: MIT
---

# AI Native 产品开发流程 / AI Native Development Workflow

目标是把一个还不确定的产品想法，转成团队能设计、能实现、能测试、能上线并继续改进的功能。不要求重做已有设计或重复产出文档。这个技能不是某个网站的使用说明，也不是单独的验收工具。

## 先找缺口，再选能力

- 先确认真实入口、已有实现和验收；从最早一个影响交付、尚未得到可靠证据的缺口接手。下表是能力地图，不是每次都要从第 1 步跑起的固定流水线。
- 优先复用项目自身的组件、接口、测试和工具。遇到缺口才定位该问题所需的官方资料、当前宿主能力、可复现实例或专业工具；不要求安装产品、UI、前后端、测试的一串技能，也不为已有实现重新选型。
- 给专业工具一个明确输入、一项产出和一个验收。原项目仍是源码、变更和发布的唯一事实来源。界面验证、执行诊断和成本观察有用时再接入，不把这些工具视为默认依赖。
- 交付后做一次小复盘：对照目标和真实结果，记录差距及原因；能迁移到别的项目时只改一处通用规则或例子，用旧行为和新行为各验一次；否则留在项目复盘。证据不足则标未知。废弃旧规则前核无活跃引用、替代通过、可回退。
- 项目状态分开写：学习来源、仅观察、已交接未开工、原任务已开工、验收、上线。宣称接管或上线必须给相应的工程回执，不用文档更新或定时任务替代。

## 开工：确认从哪一阶段接手

看现有项目的 README、实际入口、设计和 API 文档、近几次变更及现有测试。分清已有事实、待验证假设和本轮不做。现有项目在原仓、原路由、原组件上推进；新项目先搭最小真实页面和数据边界，不先铺全站。开始前写一句：谁遇到什么问题，本轮要让他做到什么，用什么结果判断。

| 阶段 | 现在要做什么 | 何时可以往下走 |
| --- | --- | --- |
| 1. 找功能 | 查访谈、用户反馈、失败日志或人工绕路，再看同类产品；分开记问题、证据和方案。比较影响、频次、成本，挑一个最小可独立交付的切片。 | 有目标用户、任务、证据、完成定义及明确不做项。 |
| 2. 找设计 | 先看自家设计系统和相邻页面。按场景收集同类与跨行业参考，指出参考解决了哪种交互；对比两个候选方案，不复制品牌和素材。画主链，标空、加载、错误、无权限、移动端。 | 能从真实入口走完线框，并明确组件和各状态。 |
| 3. 前端起步 | 用真实路由、布局与复用组件起步，只做一条完整主链。后端还没就绪时，UI 依赖独立数据适配层，模拟数据和失败必须可开关，不能流入正式运行。 | 真实页面已能操作，主链及关键异常在本地可见。 |
| 4. 后端开发与测试 | 先对齐 API 输入、输出、鉴权、错误、分页和写入含义；实现业务规则、数据迁移和约束。在隔离测试库验证正常写入、重试、失败不写、越权和持久化。 | 契约与测试对得上，有实际数据库断言和迁移处理。 |
| 5. 联调与验收 | 用真实前端连隔离环境的真实服务及数据库。对同一动作核对 UI、请求、响应和落库；检查刷新/新会话重读、错误恢复、移动端及键盘。 | 核心动作全链路通过；模拟、本地真联调、正式环境证据分开记录。 |
| 6. 发布和复盘 | 查版本和迁移、灰度/开关、指标、回退负责人；获准后发布并读回版本和关键路径。把复现过的共性问题写回相应阶段。 | 可说清发布版本、观测范围和回退点；无批准不发布。 |

前端与后端在第 2 阶段后可以并行，但先锁定共享契约，并明确定义谁改接口、谁改测试。测试从定义契约时就开始，不留到最后。缺外部权限时先做可独立验证的下一步，不将模拟结果冒充真实联调。

写入可能已生效时，先查同一对象的原记录。若查询也失败，界面应保留待核状态和只读核对入口，避免让用户重复提交。[归还工具示例](examples/tool-return/RUN.md)演示了这条路径。

## 按需加载

- 小程序走 [宿主内开发、真机与发布](references/mini-app.md)。先确认宿主、入口与环境映射；做 Web 页面不自动进入这一分支。

- 新项目从 [从零启动](references/zero-to-one.md) 开始：技术取舍、环境与首个功能、掌握实际所用工具。
- 按 [踩坑与验证](references/pitfalls.md) 查这次的风险；以相关证据替代重复的文档检查。上传或部署需要凭据时，先检查传参和异常日志是否会暴露凭据。

- 看 [阶段操作手册](references/playbook.md)：如何实际找功能、找设计，以及如何搭前端、写后端与测试。
- 用 [功能工作单](references/work-sheet.md)：记录一个功能的小样板、分工与验收；末尾有跨行业例子。

## English operating summary

Use this skill for a new product slice or a cross-layer feature. Do not apply the entire workflow to an isolated copy edit. Start from the real checkout and route if one already exists.

For an existing project, find the earliest gap that could block delivery and is not backed by evidence. Use local contracts and tools first; if something is missing, look up the specific capability in official documentation or verify it with a small example. Do not require a fixed stack of specialist skills. After the result, record one portable lesson, test the revised workflow against the old behavior, and leave project-specific details in the project. Keep adoption, acceptance and release evidence separate.

1. **Discover:** identify a user, the observed obstacle, one outcome and explicit non-goals. State assumptions instead of inventing evidence.
2. **Design:** compare two interaction patterns, select one, and specify loading, empty, failure, authorization and recovery states.
3. **Implement:** build the real UI and a shared API contract. Keep fixtures isolated and visible. Validate backend rules, permissions, migrations and writes before claiming success.
4. **Integrate:** drive the real route through an authorized isolated service; verify one expected write, failure behavior, retry and a fresh-context readback.
5. **Ship or rehearse:** record artifact, target, migration, rollback and readback. Before authenticated uploads or deployments, check arguments and error logs for credential exposure using the [failure modes](references/pitfalls.en.md). Publish only when authorized; keep synthetic, integrated and live evidence separate. Fold demonstrated lessons back into the existing workflow.

- [Setup and copyable prompts](README.en.md)
- [Zero to one](references/zero-to-one.en.md) and [phase playbook](references/playbook.en.md)
- [Feature worksheet](references/work-sheet.en.md), [failure modes](references/pitfalls.en.md), [mini-app path](references/mini-app.en.md)
