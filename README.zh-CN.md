# AI Native 产品开发流程

**告诉 AI Native 你在做什么产品、希望用户能做成什么事。** 它是一项给编程助手用的开发技能。助手先读懂项目，再围绕同一个目标设计界面、写前后端、跑测试，并在获准发布后从正式入口验收。

[SpeakGo 成人试学](https://eng.speak-go.com/learn/videos/bilibili-bv1h9s36aeg5?trial=adult) · [视频工坊](https://video.morain.xin/#works) · [Codex Doctor](https://github.com/lilinping/codex-latency-doctor/releases/tag/v0.12.0) · [各项目解决了什么问题](#实际参与过的项目)

维护 SpeakGo 时，我们发现一个功能拆给不同的人做，页面、接口和测试可能各自通过，用户却仍然办不成事。AI Native 让同一个助手把用户要做的事写成验收条件，沿用项目里已有的组件、接口和工具，直到最后都用这套条件核对。你不用给每个环节单写一项技能。

[English](README.md) · [使用技能](SKILL.md) · [英文详解](README.en.md) · [发布记录](https://github.com/lilinping/ai-native-development-workflow/releases) · [MIT 许可证](LICENSE)

| 从哪里开始 | 助手怎么做 | 你会拿到什么 |
| --- | --- | --- |
| 只有一个想法 | [选一个用户动作](references/zero-to-one.md)，比较可行方案，设计正常、空白和出错时的界面。 | 有选择理由的方案和能跑通的第一项功能。 |
| 接手已有产品 | 查当前版本和实际操作入口，先复现问题，找出第一个出错的环节。 | 出错条件、需要改的范围和保留的已有功能。 |
| 开发和联调 | [沿用户操作](references/work-sheet.md)接通前端、接口、权限和数据库。刷新后重开记录，断网先查原记录再决定是否重试。 | 可以试用的功能、代码改动和成功及失败路径的测试结果。 |
| 准备交付 | [核对目标版本](references/playbook.md)，在获准的环境里从头走一遍。 | 可复查的构建版本、实际结果、未验部分与回退方法。 |

## 实际参与过的项目

| 项目 | 遇到的问题 | 核实的变化 |
| --- | --- | --- |
| [SpeakGo 成人试学](https://eng.speak-go.com/learn/videos/bilibili-bv1h9s36aeg5?trial=adult) | 课程能打开，学员却看不到是否参加的选项。 | 换回与功能配套的入口页面，本地手机和桌面布局中能做选择的从 **0/2** 增至 **2/2**。 |
| [视频工坊](https://video.morain.xin/#works) | 商家收到咨询，无法追溯客户从哪里选了样片。 | 请求、入库、详情、导出四处来源一致的本地用例从 **0/12** 增至 **12/12**。另一次收件核对通过 **23/23** 个文件，并拦下旧包。 |
| [Codex Latency Doctor](https://github.com/lilinping/codex-latency-doctor/releases/tag/v0.12.0) | 两个安装包版本号一样，其中一份读代码会漏掉一行。 | 同组检查从 **2/3** 通过变为 **3/3**，正式发布的包与验收通过的 `9d2bb83` 一致。 |

## 1. 怎么安装和调用

```sh
git clone https://github.com/lilinping/ai-native-development-workflow.git
```

可以直接让编程助手读取 [SKILL.md](SKILL.md)。如果你用的工具支持安装技能，也可以把仓库放到它配置的技能目录里。确认路径末尾是 `ai-native-development-workflow/SKILL.md`，没有多套一层文件夹。能否自动识别取决于工具。

## 2. 交给执行者的四项信息

说明谁想做什么、从哪个项目开始、允许改动的范围和想看到的结果。已有约定由助手先从项目里查找。

> 请先读 `ai-native-development-workflow/SKILL.md`，按我描述的目标接手这个项目。核对当前行为，完成改动后从用户入口测试，保留其他已有修改。告诉我哪些结果已核实、哪些仍待确认、怎样回退。先停在发布前。

## 3. 每一步应该得到什么

| 要做的判断 | 手册 | 应有的证据 |
| --- | --- | --- |
| 第一步做什么 | [从零启动](references/zero-to-one.md) | 用户证据或明确标注的假设、两种设计和选择理由 |
| 前后端怎样对齐 | [功能工作单](references/work-sheet.md) | 页面状态、接口、权限、写入及恢复约定 |
| 能否发布 | [阶段操作手册](references/playbook.md) | 刷新后的读回结果、准确构建版本和回退点 |
| 上次为什么没修好 | [踩坑与验证](references/pitfalls.md) | 能在旧行为上重现失败的检查 |
| 小程序在目标设备上能不能用 | [宿主与真机](references/mini-app.md) | 目标宿主和设备的实测结果，另列浏览器模拟结果 |

## 什么时候能算已发布？

正式上线要核对部署目标和实际运行的版本，再从正式入口另开一次会话，确认用户能看到预期结果。还要说明出问题时能退回哪个版本。如果只获准做预览，就把结论限定在预览环境。

### 一套流程，按需补能力

如果同一问题可能在其他项目里复发，保留能重现它的检查。先确认旧版能复现，再确认修正版通过。只适用于某个产品的决定留在原项目里。

<a id="打完字点原处还对吗"></a>
<a id="电钻已归还页面却说结果未知"></a>
<a id="先试仓里附的示例"></a>
<a id="复现断连与版本回退"></a>

<details>
<summary>技术复核记录，页面加载、触控定位和数据恢复</summary>

- SpeakGo 试学。在本地给旧页面配上新代码，手机和桌面都返回 HTTP 200，能看到选项的布局却是 **0/2**，换回配套页面后为 **2/2**。
- [答题页录屏](docs/same-tap-zh.gif)。用 **320 × 480** 的 Chrome 触控模拟输入答案，再点原位置，修正后能打开答案对照，修正前会误记为用了提示。按钮位移从 **30.25 个 CSS 像素降到 0 个**，结果只覆盖浏览器里的这个点。
- 本地写入恢复测试。在 **375 × 620** 的无头 Chrome 中给每版各建一个 SQLite 数据库，丢弃 HTTP 201 回应并阻断首次查询。仍能二次提交的情况从 **1 / 1** 降至 **0 / 1**。两版都只发了一次 PUT，各保存一条记录。新版用一次 GET 确认结果，新增 PUT 为 0 次，刷新、另开会话看到的结果一致。
- 并发、权限与回退。两次并发请求分别返回 HTTP 201 和 200，数据库只存一条。只读角色写入返回 HTTP 403，新增 0 条。回退到只读 v1 后，3 条测试记录全部保留。切回 v2 重试也没有新增记录。

</details>

## 引用

引用 [CITATION.cff](CITATION.cff)，注明[发行版本](https://github.com/lilinping/ai-native-development-workflow/releases)或 `git rev-parse HEAD` 对应的提交号，以及实际核对的功能和环境。
