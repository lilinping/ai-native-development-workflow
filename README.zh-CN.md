# AI Native 产品开发流程

**告诉 AI Native 你在做什么产品、希望用户能做成什么事，就可以把开发交给它。** 这一个技能会引导编程助手读懂现有项目，从目标倒推界面怎么设计、前后端怎么写，再跑测试，从用户入口验证结果。

[English](README.md) · [使用技能](SKILL.md) · [英文详解](README.en.md) · [发布记录](https://github.com/lilinping/ai-native-development-workflow/releases) · [MIT 许可证](LICENSE)

**[SpeakGo ·《只有一块饼干》成人试学](https://eng.speak-go.com/learn/videos/bilibili-bv1h9s36aeg5?trial=adult)**　打开课程，先由学员决定要不要参加。接手这项功能时，我们用 AI Native 把调用试学代码的页面也纳入检查。本地复现时，新代码配上旧页面，手机和桌面都返回 HTTP 200，却都看不到参加或暂不参加的选项。换回配套页面，能做出选择的布局从 **0/2** 变为 **2/2**。

**[AI 视频工坊 · 作品区](https://video.morain.xin/#works)**　《渡口的第三声》有上下两篇。商家想知道客户选了哪一篇、从哪里点进来。由此倒推，表单要把选择带进请求，服务端要保存，商家打开详情、导出 CSV 也得看到同一来源。在同一组电脑和手机模拟咨询中，四处都记对来源的从 **0/12** 增至 **12/12**。下一次收件，AI Native 核对通过 **23/23** 个文件，拦下了只差一个服务端文件的旧包。公开站可以看样片，后台结果来自本地测试。

**[Codex Latency Doctor · v0.12.0](https://github.com/lilinping/codex-latency-doctor/releases/tag/v0.12.0)**　两个安装包的版本号一样，第一份读取 Python 代码时却漏了装饰器的开头。独立验收人用 AI Native 将每份安装包和各自的测试记录配对。三个装饰器用例从 **2/3** 通过变为 **3/3**，正式发布的安装包与修正版 `9d2bb83` 一致。

这套方法来自长期开发和维护 SpeakGo 的经验。新项目也能用，设计、前端、后端、测试不用各写一套技能。发布仍按项目原有流程走。

先[选一个用户动作](references/zero-to-one.md)，比较不同做法。再[沿着这次操作](references/work-sheet.md)核对页面、接口和数据库，刷新后看结果还在不在。提交后断网就先查原记录，避免重复提交。[发布时核对正式入口](references/playbook.md)，保留能回退的版本。

## 1. 怎么安装和调用

```sh
git clone https://github.com/lilinping/ai-native-development-workflow.git
```

可以直接让编程助手读取 [SKILL.md](SKILL.md)。如果你用的工具支持安装技能，也可以把仓库放到它配置的技能目录里。确认路径末尾是 `ai-native-development-workflow/SKILL.md`，没有多套一层文件夹。能否自动识别取决于工具，示例本身可以独立运行。

## 2. 交给执行者的四项信息

告诉助手，谁要完成什么事、从哪个项目和版本开始、允许在哪些环境改动、验收时要看到什么结果。可以在隔离目录里这样试。

> 请先读 `ai-native-development-workflow/SKILL.md`。我们在做视频工坊。客户从第一条样片切到第二条后，商家应该在咨询详情和导出的表格里都看到第二条。用当前分支的本地副本和虚构咨询做，保留已有改动。请从选片开始验到重新打开记录，说明改了什么、如何回退。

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

如果别的项目也可能遇到同一个问题，先写一个能在旧版重现它的测试。只改共用流程中相关的一步，再用同样的条件跑一遍。只适用于某个产品的决定，留在那个产品的项目里。

要去掉旧规则，先查哪些地方还在用，验证新做法可行，并保留退路。把方法交给了谁、对方有没有用、最终有没有上线，分开记录。

## 打完字，点原处还对吗？

再看一个答题页。学生准备点「写好了，对照一下」，刚打完字，页面上的说明消失了，另一个按钮挪到了手指下方。按按钮文字重新查找的测试会跟着按钮移动，容易漏掉这种误触。

我们在 **320 × 480** 的 Chrome 触控模拟中，先记下「写好了，对照一下」的中心，输入一句话，再点刚才的位置。修复前后用的都是同一个点。

| 同一个点位 | 修复前 | 修复后 |
| --- | --- | --- |
| 输入后的说明文字 | 消失 | 保留 |
| 按钮位移 | 上移 30.25 个 CSS 像素 | 0 个 CSS 像素 |
| 点击结果 | 误记为「有提示」 | 打开答案对照 |

![原点位在修复前误记为有提示，修复后打开了答案对照](docs/same-tap-zh.gif)

动图只对照浏览器模拟中的这一个点位，无法据此估算真机用户的误触率。

<a id="电钻已归还页面却说结果未知"></a>
<a id="先试仓里附的示例"></a>
## 复现断连与版本回退

这项[本地回归测试](examples/tool-return/)用模拟角色，在 **375 × 620** 的无头 Chrome 中各测一版，每次使用新的 SQLite 数据库。服务器写入成功后，测试拦下 HTTP 201 回应，再让首次查询失败。仍允许二次提交的次数从[修复前 1 / 1](https://github.com/lilinping/ai-native-development-workflow/blob/bf284a1efaa88dc6531ec7d9487e09b15d3666d0/examples/tool-return/index.html)降到[修复后 0 / 1](https://github.com/lilinping/ai-native-development-workflow/blob/6aa189d1374fc11810a4767ef01a71ffb1f0d859/examples/tool-return/index.html)。两版实际都只发了 1 次 PUT，数据库各存 1 条。新版恢复时只发 1 次 GET，新增 PUT 为 0 次。刷新、另开会话看到的结果一致。[待确认](docs/check-return.png) · [查询后](docs/return-saved.png)

从仓库根目录执行。使用带 SQLite 的 Python 3.10 或更高版本，数据库文件名选一个新名字。

```sh
cd examples/tool-return
python3 app.py demo-returns.sqlite staff
```

打开终端打印的 `127.0.0.1` 地址，按[运行指南](examples/tool-return/RUN.md)试用。按 Ctrl+C 停止后，本地文件仍会保留。下面两条自动检查都用临时数据库，请保留 Python 断言。

| 命令 | 覆盖范围与成功时的最后一行 |
| --- | --- |
| `python3 -B test_pilot.py --api-only` | 仅用标准库，核对接口、SQLite、重试、权限和回退。`PASS: API/DB only, browser not run` |
| `python3 -B test_pilot.py` | 加验键盘、小屏、新会话和断连恢复，需要 Playwright 和 Chromium。`PASS: browser + API/DB` |

并发测试中，两次请求分别返回 201 和 200，数据库只存一条。只读角色写入返回 403，新增记录为零。切回只读 v1，三条测试记录全部保留。切回 v2 重试也没有新增记录。

[验收方案](examples/tool-return/PLAN.md) · [页面](examples/tool-return/index.html) · [服务端](examples/tool-return/app.py) · [验收程序](examples/tool-return/test_pilot.py)

## 引用

按 [CITATION.cff](CITATION.cff) 引用，附[发行版本](https://github.com/lilinping/ai-native-development-workflow/releases)或 `git rev-parse HEAD` 对应的提交号，如果引用本地复现，再附对应的[验收方案](examples/tool-return/PLAN.md)，注明实际跑了哪些层。
