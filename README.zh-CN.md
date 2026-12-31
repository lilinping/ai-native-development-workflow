# AI Native 产品开发流程

**AI Native 帮编程助手把产品想法做成用户能真正用上的功能。** 从一个具体操作出发，打通页面、接口和数据库，再检查刷新、断网和上线后结果是否仍然正确。

[English](README.md) · [运行本地示例](examples/tool-return/RUN.md) · [看手机误触修复前后](docs/same-tap-zh.gif) · [使用技能](SKILL.md)

| 遇到的问题 | AI Native 怎么帮你 |
| --- | --- |
| 只有一个想法，第一版不知做什么 | [选一个用户动作](references/zero-to-one.md)，比较可行的做法，先说清用户做到哪步算成功。 |
| 页面说保存成功，刷新后内容却没了 | [沿着一次操作](references/work-sheet.md)查页面、接口和数据库，保存后重新打开确认。 |
| 点完提交就断网，再点怕重复记账 | 先查原来的结果，已经写入就直接显示，避免重复提交。 |
| 本机跑通，上线后却不能用 | [核对实际发布的版本](references/playbook.md)，在正式入口复验，并保留可恢复的版本。 |

[英文详解](README.en.md) · [发布记录](https://github.com/lilinping/ai-native-development-workflow/releases) · [MIT 许可证](LICENSE)

## 电钻已归还，页面却说「结果未知」

志愿者把 **T-04 电钻**标记为已归还。怎样确认服务器记上了，又不重复提交？

我们在 **375 × 620** 的无头 Chrome 中对[工具借还站](examples/tool-return/)的两个版本各测一次。每次都用全新的本地 SQLite 数据库和虚构库存，以工作人员身份按 Tab、回车提交。服务器写入成功并返回 201 后，测试拦下这次回执，再让第一次查询也失败。

| 页面显示「结果未知」时 | [修复前 · bf284a1](https://github.com/lilinping/ai-native-development-workflow/blob/bf284a1efaa88dc6531ec7d9487e09b15d3666d0/examples/tool-return/index.html) | [修复后 · 6aa189d](https://github.com/lilinping/ai-native-development-workflow/blob/6aa189d1374fc11810a4767ef01a71ffb1f0d859/examples/tool-return/index.html) |
| --- | --- | --- |
| 仍允许再次提交的测试数 | 1 / 1 | 0 / 1 |
| 已发出的 PUT 请求 | 1 次 | 1 次 |
| SQLite 中的归还记录 | 1 条 | 1 条 |
| 页面给出的下一步 | 提示刷新，「标记归还」仍能点 | 显示「只查归还结果」，禁用「标记归还」 |

旧版测到按钮仍可点就停止了，没有再次提交。新版点「只查归还结果」时**只发出 1 次 GET，新增 PUT 为 0 次**。刷新页面、另开桌面浏览器会话，都能看到 T-04 已归还并可借，数据库仍只有一条记录。角色由本地程序模拟，未验生产环境的身份认证。

## 打完字，点原处还对吗？

另一个案例来自答题页。在 **320 × 480** 的 Chrome 触控模拟中，先记下「写好了，对照一下」的中心，输入一句话，再点刚才的位置。若按按钮文字重新定位，测试会跟着按钮移动，漏掉这次误触。

| 同一个点位 | 修复前 | 修复后 |
| --- | --- | --- |
| 输入后的说明文字 | 消失 | 保留 |
| 按钮位移 | 上移 30.25 个 CSS 像素 | 0 个 CSS 像素 |
| 点击结果 | 误记为「有提示」 | 打开答案对照 |

![原点位在修复前误记为有提示，修复后打开了答案对照](docs/same-tap-zh.gif)

动图只对照浏览器模拟中的这一个点位，无法据此估算真机用户的误触率。

## 先试仓里附的示例

从仓库根目录执行下面的命令。使用带 SQLite 的 Python 3.10 或更高版本，数据库文件名请选一个**全新的名字**。

```sh
cd examples/tool-return
python3 app.py demo-returns.sqlite staff
```

打开终端打印的 `127.0.0.1` 地址，搜索 `T-04`，核对电钻并点「标记归还」。刷新后应仍显示「已归还 · 可借」。按 Ctrl+C 停止服务。示例使用本地虚构库存，启动参数模拟角色，重启后数据库仍在。请勿接入真实业务数据。

| 提交回执和第一次查询都丢失 | 只读查询确认了原记录 |
| --- | --- |
| <img src="docs/check-return.png" alt="T-04 结果未知，页面提供只查归还结果按钮" width="270"> | <img src="docs/return-saved.png" alt="查到原记录后，T-04 已归还并可借" width="270"> |

结果未知时，页面会暂时禁用再次归还。「只查归还结果」重新读取借用记录，核对借用 ID 和工具编号后才更新页面。两张图来自 375 像素宽的浏览器和仓库自带的演示数据。

## 复现断连与版本回退

在 `examples/tool-return` 目录按需要运行一种检查。两条命令都用临时数据库，请保留 Python 断言。

| 命令 | 覆盖范围 | 成功时最后一行 |
| --- | --- | --- |
| `python3 -B test_pilot.py --api-only` | 本地接口、SQLite、重试、权限和版本回退，只用标准库 | `PASS: API/DB only, browser not run` |
| `python3 -B test_pilot.py` | 加验键盘操作、小屏、新会话、回执丢失与只读恢复，需要 Python Playwright 和 Chromium | `PASS: browser + API/DB` |

[验收方案](examples/tool-return/PLAN.md)比较检索与扫码两种设计，列出接口约定。[操作说明](examples/tool-return/RUN.md)介绍如何准备浏览器。可以一起看[页面](examples/tool-return/index.html)、[服务端](examples/tool-return/app.py)和[验收程序](examples/tool-return/test_pilot.py)。

| 问题 | 怎样确认 |
| --- | --- |
| 服务器已记账，响应丢失 | 重新查询看到已归还。若查询也失败，手动核对只发 GET |
| 两次请求同时归还同一工具 | 分别返回 201 和 200，同一借用记录只有一张回执 |
| 只读角色尝试归还 | 返回 403，独立数据库的归还记录为零 |
| 切回只读 v1 | 三条记录全部保留。切回 v2 后重试也不会新增记录 |

## 1. 怎么安装和调用

```sh
git clone https://github.com/lilinping/ai-native-development-workflow.git
```

让编程助手直接读取 [SKILL.md](SKILL.md)，或把仓库放到当前工具配置的技能目录。检查最终只有一层 `ai-native-development-workflow/SKILL.md`。自动发现能力取决于宿主。示例也能独立运行。

## 2. 交给执行者的四项信息

交代谁要得到什么结果、从哪个项目和版本开始、可以使用哪些环境，以及交付时要看哪些证据。在隔离目录可以这样试。

> 请先读 `ai-native-development-workflow/SKILL.md`。志愿者需要在断连后确认工具已经归还。沿用仓里的工具归还示例，只在本地操作，保留现有修改。复现提交回执丢失、随后查询失败的情形。给出小屏恢复过程、SQLite 最终记录数和版本回退方法。

## 3. 每一步应该得到什么

| 要做的判断 | 手册 | 应有的证据 |
| --- | --- | --- |
| 第一步做什么 | [从零启动](references/zero-to-one.md) | 用户证据或明确标注的假设、两种设计和选择理由 |
| 前后端怎样对齐 | [功能工作单](references/work-sheet.md) | 页面状态、接口、权限、写入及恢复约定 |
| 能否发布 | [阶段操作手册](references/playbook.md) | 刷新后的读回结果、准确构建版本和回退点 |
| 上次为什么没修好 | [踩坑与验证](references/pitfalls.md) | 能在旧行为上重现失败的检查 |
| 小程序在目标设备上能不能用 | [宿主与真机](references/mini-app.md) | 目标宿主和设备的实测结果，另列浏览器模拟结果 |

## 什么时候能算已发布？

工具归还演练只覆盖本地版本切换。真实上线要核获准的目标环境、部署版本、从该环境重新读出的结果和回退点。只有预览权限时就交付预览。

### 一套流程，按需补能力

先复现失败，选取一个可以复用的步骤做最小修正，在相同条件下比较前后结果。项目专有选择留在原项目。要淘汰旧规则，先检查调用方、验证替代方案并保留回退办法。交接、实际采用与上线分别记录。

## 引用

按 [CITATION.cff](CITATION.cff) 引用，附[发行版本](https://github.com/lilinping/ai-native-development-workflow/releases)或 `git rev-parse HEAD` 对应的提交号，链接该版本的[验收方案](examples/tool-return/PLAN.md)，注明实际跑了哪些层。
