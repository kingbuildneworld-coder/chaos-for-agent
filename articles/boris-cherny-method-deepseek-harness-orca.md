---
title: "Boris的方法，DSH和Orca能抄吗"
date: 2026-12-28
description: "Boris Cherny 的 12 条 Claude Code 工作流建议被广泛转发，但 DeepSeek Harness 是开源 Agent 运行时，Orca 是运行多个 Agent 的 ADE，两者都不是 Claude Code 的复制品。本文逐条对照 12 条方法，拆解哪些能直接搬、哪些要改造、哪些抄不了，并给出两者组合的落地路径和银行场景的安全边界。"
tags: ["Boris Cherny","Claude Code","DeepSeek Harness","Orca","AI编程","智能体编排","开源治理","银行AI"]
schema_type: Article
references:
  - title: "Boris Cherny 关于 Claude Code 工作流的 12 条建议（X 原帖）"
    url: "https://x.com/bcherny/status/2135821781680509089"
    source: "Boris Cherny，X，2026年12月24日"
  - title: "Boris Cherny 的 Claude Code 工作流建议（中文翻译）"
    url: "https://boris-cherny-bcherny-claude-code-iszh.pages.grok.bot/"
    source: "Grok Bot 中文翻译镜像，2026年12月"
  - title: "Claude Code之父公开12条使用心得：让AI做完再交作业"
    url: "https://finance.sina.com.cn/tech/digi/2026-12-24/doc-inkfeqxv6414125.shtml"
    source: "IT之家/新浪财经，2026年12月24日"
  - title: "DeepSeek Harness 官方产品页"
    url: "https://www.deepseek.com/harness/"
    source: "DeepSeek，访问日期 2026年12月28日"
  - title: "deepseek-ai/deepseek-harness（官方 GitHub 仓库）"
    url: "https://github.com/deepseek-ai/deepseek-harness"
    source: "DeepSeek AI，GitHub，访问日期 2026年12月28日"
  - title: "DeepSeek Harness Safety（官方安全声明）"
    url: "https://raw.githubusercontent.com/deepseek-ai/deepseek-harness/HEAD/SAFETY.md"
    source: "DeepSeek AI，GitHub，访问日期 2026年12月28日"
  - title: "DeepSeek Harness Release Notes（版本追踪）"
    url: "https://opennavo.com/apps/deepseek-harness/versions"
    source: "OpenNavo，更新至 2026年12月26日"
  - title: "DeepSeek Harness大升级！任务时间线、代码审阅、Git插件市场齐发"
    url: "https://www.51cto.com/article/861924.html"
    source: "51CTO/量子位，2026年11月24日"
  - title: "DeepSeek Harness 桌面端发布：一手体验"
    url: "http://blog.aitntnews.com/newDetail.html?newId=29857"
    source: "AI TNT，2026年9月29日"
  - title: "DeepSeek Harness 源码分析"
    url: "https://openasf.io/"
    source: "openasf.io，2026年12月25日"
  - title: "Orca 官方主页"
    url: "https://www.onorca.dev/"
    source: "Orca，访问日期 2026年12月28日"
  - title: "What is Orca?（官方文档）"
    url: "https://www.onorca.dev/docs"
    source: "Orca Docs，访问日期 2026年12月28日"
  - title: "Supported agents / Agent permissions（官方文档）"
    url: "https://www.onorca.dev/docs/agents/supported"
    source: "Orca Docs，访问日期 2026年12月28日"
  - title: "Worktrees（官方文档）"
    url: "https://www.onorca.dev/docs/model/worktrees"
    source: "Orca Docs，访问日期 2026年12月28日"
  - title: "Ways to run Orca（官方文档）"
    url: "https://www.onorca.dev/docs/ways-to-run"
    source: "Orca Docs，访问日期 2026年12月28日"
  - title: "Orchestration（官方文档）"
    url: "https://www.onorca.dev/docs/cli/orchestration"
    source: "Orca Docs，访问日期 2026年12月28日"
  - title: "Orca skills registry & MCP（官方文档）"
    url: "https://www.onorca.dev/docs/cli/skills"
    source: "Orca Docs，访问日期 2026年12月28日"
  - title: "Automations（官方文档）"
    url: "https://www.onorca.dev/docs/cli/automations"
    source: "Orca Docs，访问日期 2026年12月28日"
  - title: "Remote Orca Servers（官方文档）"
    url: "https://www.onorca.dev/docs/remote-servers"
    source: "Orca Docs，访问日期 2026年12月28日"
  - title: "Orca 工具指南：Bots、权限与使用方式"
    url: "https://claudekit.io/en/tools/orca/"
    source: "Claude Kit，访问日期 2026年12月28日"
  - title: "Orca 推出 Agents CLI、Bots，并连接 Slack、GitHub 与 Linear"
    url: "https://www.yodev.dev/t/orca-agentes-cli-launches-bots-y-conecta-slack-github-y-linear-2026"
    source: "YoDev，2026年"
---

# Boris的方法，DSH和Orca能抄吗

**Boris Cherny 的 12 条建议，核心不是某个按钮，而是三件事：让 Agent 端到端交付、用验证闭环替代人工盯屏、把重复工作自动化；这些原则在 DeepSeek Harness 和 Orca 上大多成立。**

**DeepSeek Harness 是“运行时”，强在插件、子智能体、工作流、技能、MCP、会话日志和代码审阅；它没有 Claude Projects、托管云和原生 Artifacts，不能按 Claude Code 的界面照抄。**

**Orca 是“工作台”，强在 worktree 隔离、远程/SSH/云主机、多个 Agent 并行、编排、定时任务和移动端；它不提供模型，也不自带 Claude 那种第二模型自动审批。**

**最不该照抄的是“全自动”：Orca 新 Agent 默认预填权限绕过参数，DeepSeek Harness 的 Auto review 仍是实验性且由模型审查模型；银行和高敏代码应把自动限制在沙箱，生产变更保留人工门禁。**

**可行组合是“Orca 当工作台、DSH 当运行时”：Orca 管隔离、并行、审查和远程，DSH 管技能、子智能体、MCP、会话留痕和模型路由；先抄验证、项目上下文、定时任务，再谈自动审批和代码审阅。**

12月24日，Claude Code 作者 Boris Cherny 在 X 上发了一组工作流建议，三天内被中文科技媒体广泛转载。最抓眼球的几条是：95% 的时间用 Projects，5% 在 Slack；让 Claude 用指标自我优化；直接给它一个很难的目标；每个项目配一个 verify skill。[1][2][3]

这套方法之所以有效，是因为它把“聊天式编程”改成了“项目制交付”：人给目标、给上下文、给验收标准，Agent 自己拆任务、跑工具、验证、汇报。问题也随之而来：这些经验有多少是 Claude Code 的产品能力，有多少是通用的 Agent 工程方法？换成 DeepSeek Harness（下称 DSH）和 Orca，还能不能照搬？

先给结论：能抄的是方法，不能照抄的是产品和权限模型。 DSH 和 Orca 都能承接 Boris 的“验证闭环、项目上下文、子智能体、MCP、定时任务、并行审查”这些骨架，但 Projects、托管云、第二模型自动审批、原生 Artifacts 这些“Claude 按钮”，需要自己组合或干脆换一种实现。

## 一、Boris 的 12 条，到底在讲什么

先把原帖的 12 条压缩成一张表。这样后面讨论 DSH 和 Orca 时，就不会把“产品功能”和“工作方法”混在一起。

| 序号 | Boris 的建议 | 一句话本质 | 是否依赖 Claude 产品 |
|---|---|---|---|
| 1 | 95% 的时间用 Projects，5% 在 Slack | 以项目为单位给上下文，让主 Agent 带着子 Agent 干活；人只在需要时出现 | 高：依赖 Claude Projects 和 Slack 入口 |
| 2 | 云上运行 | 长任务、并行任务交给云端，不占本地机器 | 高：依赖 Claude 的托管云 |
| 3 | 用 auto mode | 第二模型审查工具调用，减少人工确认，只把危险操作留给人 | 中：是一种权限与审查机制，可自建 |
| 4 | 配 verify skill | 让 Agent 端到端验证，不信口头“完成了” | 低：任何有 shell/浏览器的 Agent 都能做 |
| 5 | 用 Routines 做日常维护 | 定时跑代码清理、依赖升级、CI 失败分析等 | 低：需要调度器，DSH/Orca 都有类似能力 |
| 6 | 给目标，不给步骤 | 说清要什么、约束和验收标准，让 Agent 自己规划 | 低：属于提问方式 |
| 7 | 用 MCP 接内部工具 | 让 Agent 通过标准协议访问内部系统，而不是靠复制粘贴 | 低：DSH/Orca 都支持 MCP |
| 8 | 把 PRODUCT/DESIGN/SECURITY 文档给 Agent | 让 Agent 读关键文档，减少“猜系统” | 低：本质是上下文工程 |
| 9 | 用 Code Review 审代码、开 PR | 让 AI 参与审查，自己开 PR、跟进 CI、处理评审意见 | 中：Claude 有现成产品，DSH/Orca 需组合 |
| 10 | 让 Claude 用指标优化自己 | 给基准、profiler、指标，让 Agent 改代码并验证指标 | 低：属于实验闭环 |
| 11 | 用 Artifacts 讲清结果 | 把结果做成可交互的文档、图表、视频，让非技术人员也能看懂 | 高：依赖 Claude 的 Artifacts/视频能力 |
| 12 | 直接给它一个很难的目标 | 模型能力上来后，别只派小修小补，敢给大任务 | 低：属于任务选择，不是产品功能 |

这 12 条可以归成四条主线：**项目化**（1、2、7、8）、**自动化**（3、5、9）、**验证**（4、10）、**任务与表达**（6、11、12）。真正值得抄的是这四条主线；具体按钮要按工具本身的能力重做。

Boris 的经验里，很多效果来自 Claude Code 的产品闭环：Projects 提供长期上下文，Cloud 提供托管执行环境，Auto mode 提供第二模型审查，Code Review 提供 PR 级自动化，Artifacts 提供结果展示。把这些拆掉，只留“给目标、让它自己干”，效果会明显下降。DSH 和 Orca 要做的是用另一种方式补上这五个缺口，而不是假装自己有同样的按钮。

## 二、先分清 DSH 和 Orca 是什么

### DSH：开源 Agent 运行时，不是模型

DeepSeek Harness 是 2026 年 8 月 13 日以 MIT 协议开源的智能体运行时，不是模型；它把模型接到文件、终端、浏览器、MCP、技能、子智能体和业务系统上。官方把它描述为“一切皆插件”：模型、工具、技能、会话、沙箱、存储、循环、调度和 UI 都可以替换或重组。[4][5]

截至 2026 年 12 月，DSH 已经不只是“能改代码的 CLI”：标准模式包含文件编辑、Shell、文件与网页搜索、技能、计划、目标、子智能体和 workflow；MCP 客户端支持 OAuth 和按需加载；会话有追加式日志和 Trajectory 视图；还增加了独立 Code Review 页面、Agent Teams、宿主级自动化任务和实验性的 Auto review 权限模式。[4][7][8][9][10]

### Orca：Agent 开发环境，不是模型

Orca 是一个开源的 Agent Development Environment（ADE），用 MIT 协议发布。它自己不是模型，也不生产 Agent，而是把 Claude Code、Codex、OpenCode、Cursor CLI、Gemini、GitHub Copilot 等 CLI Agent 放进同一个工作台：每个任务一个 git worktree，每个 worktree 有自己的终端、浏览器和 diff；可以并行跑多个 Agent，比较结果，合并获胜分支。[11][12]

Orca 的强项是“环境”和“编排”：worktree 隔离、SSH/远程 Orca Server/云 VM、多 Agent 并行、Run/Task/Dispatch/Decision gate 编排、定时 Automation、移动端 companion、GitHub/GitLab/Linear/Jira 任务链接。[11][14][15][16][18][19]

一句话：**DSH 是“Agent 的发动机和仪表盘”，Orca 是“车库和调度中心”。** 两者不是替代关系，组合起来反而更接近 Boris 描述的工作方式。

## 三、逐条对照：DSH 能抄多少

先看一张总表。这里的“能抄”指 DSH 本身有对应能力，不代表开箱即用；很多能力需要配置、写 skill 或装插件。

| 序号 | DSH 对应能力 | 适配判断 | 怎么用 |
|---|---|---|---|
| 1 Projects | workspace + session + preset + `AGENTS.md` + Agent Teams | 需组合 | 没有 Projects 对象；用项目工作区、预设、项目说明和团队模式模拟 |
| 2 Cloud | 本地优先；可自部署、带 SSH helper；无官方托管云 | 需改造 | 放自有服务器或私有云，通过 Web/Headless 运行；云资源自己管 |
| 3 Auto mode | Auto review（实验性）：模型先审工具调用，拒绝再交用户 | 部分适用 | 只在沙箱/低风险仓库试；不要当作独立安全边界 |
| 4 Verify skill | shell + 浏览器/Computer Use + `.agents/skills/` | 直接适用 | 把构建、测试、E2E、截图验证写进 verify skill |
| 5 Routines | 宿主级自动化任务：可复用或新建会话执行 | 直接适用 | 定时跑依赖升级、测试、文档巡检、CI 失败分析 |
| 6 给目标 | 标准模式支持 plan、goal、subagent、workflow | 直接适用 | 写清目标、约束、验收标准，不给逐步指令 |
| 7 MCP | MCP 客户端，支持 OAuth、按需加载 | 直接适用 | 接内部只读工具、Git、工单、知识库；按最小权限授权 |
| 8 产品/设计/安全文档 | `AGENTS.md` 自动加载；仓库 docs 可检索 | 直接适用 | 把规则、架构、安全边界写入 `AGENTS.md`，细节放 docs |
| 9 Code Review/PR | 独立 Code Review 页面，支持 GitHub PR/GitLab MR 和 Agent 协作审阅 | 直接适用 | 把 PR 拉进审阅页；自动批准仍要接 CI 和人工门禁 |
| 10 指标优化 | shell + 测试/基准 + 子智能体 | 直接适用 | 定义基准命令和指标，让 Agent 跑完再改 |
| 11 Artifacts/视频 | 文件交付、PDF/Office 预览；无原生视频/交互式 Artifacts | 部分适用 | 交付 Markdown/HTML/图片/PDF；视频用外部工具 |
| 12 难任务 | 子智能体、workflow、Agent Teams | 直接适用 | 拆成可验证的子任务；给足预算和上下文 |

### 1. Projects：DSH 没有同名按钮，但可以“拼”出来

DSH 没有 Claude Projects 那样的“长期项目 + 自动带子 Agent + Slack 入口”对象。它有的是 workspace、session、preset、`AGENTS.md`、skills 和 Agent Teams。要把 95% 的时间放在项目里，需要自己搭三层：

- **项目规则层**：仓库根目录的 `AGENTS.md`，写项目目标、目录结构、构建/测试命令、禁止触碰的目录、提交规范。DSH 会自动加载 `AGENTS.md`/`CLAUDE.md`，还能发现子目录里的嵌套说明。[10]
- **项目操作层**：把“怎么验证、怎么 review、怎么发 PR”写成 `.agents/skills/` 下的 skill。DSH 的技能由仓库承载，可以随代码版本走，比把提示词复制到聊天框更稳。[10]
- **项目协作层**：需要并行时，用 Agent Teams 或 workflow 把任务分给子智能体；需要长期知识时，用文档和 Agent Note 保存决策，而不是指望模型记住上一轮对话。[8][10]

这能实现 Boris 说的“项目制交付”的效果，但体验不同：Claude Projects 是产品替你做了一层封装；DSH 是你自己搭项目资产。对银行来说，这反而是好事——项目规则、技能和决策记录都在自己的仓库里，可审计、可版本化。

### 2. Cloud：DSH 是本地优先，不是托管云

DSH 的默认形态是本地运行：Agent 循环、文件访问、Shell、会话历史都在本机，只有模型端点可能是远程的。官方也支持 Web 界面和 Headless 运行；0.3 版本的发布说明提到自部署 bootstrap 与 SSH helper，说明它可以放到自有服务器上，通过 SSH 或远程方式使用。[4][7]

但 DSH 没有 Claude 那种“官方托管云”。想要“云上跑”，路径是自己准备一台服务器或私有云主机，把 DSH 装上去，用 Web/Headless 或 SSH 连接；模型可以走官方 API，也可以走自建或第三方推理端点。对个人开发者，这是一条运维成本；对金融机构，这反而是数据不出域、可审计的选项。

### 3. Auto mode：DSH 有 Auto review，但不是 Claude 的第二模型审批

DSH 的 Auto review 是实验性权限模式：每次受支持的工具调用前，先交给模型审查；被拒绝的调用再交给用户决定。据 AI TNT 对桌面版的体验，它由和当前 Agent 相同的模型审查，且不使用沙箱，开启前需要确认风险提示。[8][9]

这解决了“每一步都问人”的疲劳，但它不是 Claude Auto mode 的等价物：没有独立的第二模型，没有强隔离沙箱，也没有 Claude 产品层面的策略积累。正确的用法是：**在一次性 worktree、低风险仓库、无生产凭据的环境里试用；生产仓库仍用“人工审批 + CI + 独立审查”。** 把 Auto review 当“减少确认噪音”的工具，而不是“安全控制”。

### 4. Verify skill：DSH 最适合抄的一条

Boris 说每个项目配一个 verify skill，让 Claude 自己跑测试、看页面、验证结果。DSH 非常适合抄：它有 shell、浏览器/Computer Use、技能目录和子智能体，可以把“构建—单测—E2E—截图—日志”写进一个 `verify` skill，要求 Agent 在报告“完成”之前必须执行。[4][10]

对银行场景，这条价值最大：Agent 说“改好了”不算数，要能看到测试报告、接口返回、页面截图、审计日志。把验证做成 skill，而不是靠人每次提醒，才能规模化。

### 5. Routines：DSH 有宿主级自动化任务

DSH 0.3 的“自动化任务”已经改为宿主级管理：可以手动创建、直接编辑、在会话里预填提示创建，支持复用原会话或新开会话执行。[7] 这已经很接近 Boris 的 Routines：定时跑依赖升级、测试、文档检查、CI 失败分析、安全公告巡检。

要提醒的是：自动化任务和“自动合并”是两回事。Routines 应该产出报告、分支或 PR，不应该直接把变更推到 main；对银行，定时任务还应有运行记录、失败告警和人工复核人。

### 6—8. 目标、MCP、文档：三条都能直接抄

DSH 的标准模式支持 plan、goal、subagent、workflow；MCP 客户端支持 OAuth、按需加载和热插拔；`AGENTS.md` 会自动注入，仓库文档可以由 Agent 主动读。这三条是 DSH 的强项，基本可以按 Boris 的方法用。[4][10]

唯一要改的是“粒度”：Boris 的 PRODUCT/DESIGN/SECURITY 文档是给 Claude 读的；在 DSH 里，最好把它们变成“带索引的 docs + 明确的安全红线 + 可执行的验证命令”，否则模型会读很多、做很少。文档不是背景材料，是约束和验收标准。

### 9. Code Review/PR：DSH 已经有独立代码审阅页

这是最容易被旧印象误判的一条。DSH 在 0.2.3 版本已经增加了独立 Code Review 页面：可以查看与当前用户相关的 GitHub PR、GitLab MR，浏览修改说明、文件和 diff，在页面里和 Agent 协作审阅；多 Agent 同时改代码时也优化了 git worktree。[8]

所以“DSH 没有代码审阅”是不准确的；它没有的是 Claude Code Review 那种产品化的自动审查、自动批准和 CI 集成。用 DSH 的正确姿势是：Code Review 页面做人工 + Agent 协作审阅，CI 做门禁，自动批准留给自己的策略引擎，而不是指望一个按钮。

### 10—12. 指标、Artifacts、难任务：能抄一半

指标优化：DSH 有 shell 和子智能体，可以跑 benchmark、profiler、测试，完全可以抄；关键是先把“指标命令”和“基线”定义清楚，否则 Agent 会优化错东西。

Artifacts/视频：DSH 支持文件交付、PDF/Office 预览，但没有 Claude 那种交互式 Artifacts 和原生视频生成；需要交付 HTML、图片、PDF，或调用外部工具。对工程团队够用，对“给非技术高管讲清楚”还不够，需要额外做展示层。

难任务：DSH 有子智能体、workflow、Agent Teams，可以把大任务拆开；但“敢给大任务”最终还是取决于模型能力、上下文预算和验证闭环。工具能帮你拆，不能替你判断。

## 四、逐条对照：Orca 能抄多少

Orca 的强项不在“模型多聪明”，而在“环境怎么摆”。Boris 的 12 条里，凡是涉及并行、隔离、远程、任务分发的，Orca 都很强；涉及“模型审查模型”“产品内置 Artifacts”的，Orca 不做。

| 序号 | Orca 对应能力 | 适配判断 | 怎么用 |
|---|---|---|---|
| 1 Projects | Projects/workspaces + 每个任务独立 worktree + 多仓库项目组 | 强 | 一个任务一个 worktree；项目组管理多仓库；但长期记忆仍需仓库文档 |
| 2 Cloud | SSH 目标、Remote Orca Server、按 workspace 的云 VM | 强 | 用自己云账号的机器；Orca 不卖托管 VPS |
| 3 Auto mode | Agent 权限 Yolo/Manual；默认预填绕过权限参数 | 弱/需改 | 不要把 Yolo 带进敏感仓库；切 Manual，或给 Bot 改成 Ask for approval |
| 4 Verify skill | 终端、浏览器、Computer Use、iOS/Android 模拟器 | 强 | 让 Agent 自己跑 E2E、点页面、看截图；验证仍要 agent 执行 |
| 5 Routines | Automations + Bots + 移动端 | 强 | 定时 prompt、定期巡检、Slack 触发；注意 Bot 权限 |
| 6 给目标 | Orchestration：Run/Task/Dispatch/Decision gate | 强 | 一个目标拆成任务 DAG；reviewer 只读，writer 给 worktree |
| 7 MCP | MCP 注册 + GitHub/GitLab/Linear/Jira 原生连接 | 强 | 内部工具走 MCP；工单/PR 用原生连接 |
| 8 文档 | 仓库 docs + `orca.yaml` + `.worktreeinclude`；Bot 的 SOUL/MEMORY | 中 | 文档进仓库；Bot 的角色/记忆是提示层，不是权限层 |
| 9 Code Review/PR | diff 审阅、行内评论、PR 审批、等待 checks | 强/中 | 人工 review 很顺；自动代码审查需另挂 reviewer agent/CI |
| 10 指标优化 | 并行跑多个 Agent，比较结果 | 强 | 同一任务分给不同 Agent，保留指标和历史 |
| 11 Artifacts/视频 | 浏览器、富预览、截图、移动端 | 部分 | 适合演示和验收；无原生视频生成 |
| 12 难任务 | 多 Agent、worktree、协调者、决策门 | 强 | 长任务拆给 worker；但模型能力仍是上限 |

### 1. Orca 最像 Boris 的“Projects + 并行 Agent”

Orca 的 worktree 模型很彻底：每个任务一个 git worktree，每个 worktree 有自己的分支、文件、终端和浏览器；可以同一提示分给 5 个 Agent，比较结果，合并赢家；也可以让一个协调者带多个 worker。[11][14][16]

这就是 Boris 说的“95% 的时间用 Projects，让主 Agent 带子 Agent”的另一种实现：不是 Claude 的项目对象，而是“工作树 + 编排 + 多 Agent 并行”。如果你要做的是“多个 Agent 同时修不同 bug、做不同实验、互相 review”，Orca 比 DSH 自带的单机多子智能体更顺手。

### 2. Orca 的 Cloud 比 DSH 更成熟，但仍是“自带云”

Orca 支持四类运行方式：本地、SSH 目标、Remote Orca Server（远程桌面或 `orca serve`）、按 workspace 的云 VM。官方明确说：Orca 不卖托管 VPS，远程模式用的都是你自己控制的机器和云账号。[15]

这比 DSH 的“自部署”更产品化：你可以把一台 Mac mini 或 Linux VPS 当常驻 Orca Server，用笔记本或手机连过去；也可以接云 VM 做一次性沙箱。对需要“云上并行”的团队，这是更接近 Boris Cloud 的体验。但注意：云主机、密钥、镜像、补丁还是你自己管，不会因为用了 Orca 就变成托管服务。

### 3. Orca 最不该抄的是默认权限文化

Orca 官方文档写得很清楚：新启动 Agent 时会预填各 CLI 的权限绕过参数，Claude 是 `--dangerously-skip-permissions`，Codex 是 `--dangerously-bypass-approvals-and-sandbox`，Gemini/Cursor 等是 `--yolo`。理由是：worktree 是一次性的，Agent 可以在自己的 checkout 里试错，合并前再 cherry-pick 或丢弃。Orca 也提供 Settings → Agents → Agent Permissions，在 Yolo 和 Manual 之间切换。[13]

这套逻辑对“一次性实验”成立，对“生产仓库、共享密钥、真实数据库”不成立。Boris 的 Auto mode 是“第二模型帮你审”，Orca 的默认 Yolo 是“先不审，靠 worktree 隔离”；两者不是同一个东西。Orca 的 Bot 也有类似问题：据使用指南，Bot 默认 Full access，需要手动改成 Ask for approval；Bot 的 SOUL.md 只是提示文件，不是权限边界。[20][21]

### 4. Orca 的 Code Review 是“人工 review 工作流”，不是“自动审查器”

Orca 的 review 体验很好：diff、行内评论、PR 审批、等待 checks 都在一个界面里。[11][14] 但它没有 Claude Code Review 那种“产品化自动审代码、自动批准/开 PR”的承诺。你可以在 Orca 里开一个只读 reviewer agent，让它先审一遍，再让人看；这是“编排出来的审查”，不是“内置的审查质量保证”。

### 5. Orca 的 MCP 和技能：能用，但要看 Agent

Orca 有 MCP 注册表：在 Settings → Integrations → MCP 注册的端点，会出现在支持 MCP 的 Agent CLI 里；Orca 自己也带 `orca-cli`、`orchestration`、`computer-use`、`orca-linear` 等技能，用 `npx skills add` 安装。[17]

这意味着：如果你在 Orca 里跑 DSH，DSH 的 MCP 和 skill 仍然生效；如果你跑 Claude Code/Codex，就用它们各自的 MCP。Orca 不替你决定工具权限，权限还是各个 Agent 的配置。对多 Agent 团队，这是好事，也是治理难点：同一套 MCP 凭证可能被多个 Agent 看到，需要按 Agent 做隔离。

## 五、哪些抄不了，为什么

### 1. “Projects 自动带子 Agent”抄不了

Claude Projects 是一个产品对象：它同时承载项目上下文、长期记忆、子 Agent 和 Slack 入口。DSH 和 Orca 都没有完全等价的按钮。DSH 要自己用 `AGENTS.md` + skills + Agent Teams 拼；Orca 要自己用 worktree + orchestration + 项目文档拼。

这不是缺点，而是不同的产品哲学：Claude 把项目做成“一个长期队友”；DSH 把项目做成“可替换的运行时和资产”；Orca 把项目做成“一组隔离的工作树和任务”。想抄 95% Projects，先接受“项目记忆要自己维护”。

### 2. 托管云抄不了

DSH 本地优先，没有官方托管云；Orca 只提供远程/自带云，不卖 VPS。Boris 的 Cloud 是 Claude 产品的一部分：点点按钮就能在云端跑长任务、开 PR。DSH/Orca 的云需要自己准备机器、镜像、密钥、网络、补丁和监控。

对个人，这意味着运维成本；对银行，这反而可能是合规优势：数据在自有环境，模型端点可选，网络边界可控。但要接受“云原生体验”会打折扣。

### 3. 第二模型自动审批抄不了

DSH 的 Auto review 是实验性、由模型审查模型，不是 Claude 那种独立第二模型；Orca 默认是 Yolo/Manual，不提供“第二模型审所有工具调用”的产品能力。想抄 Boris 的 auto mode，需要自己搭：独立 reviewer agent + 策略引擎 + 风险分级 + 人工兜底。

### 4. 单按钮 Code Review/自动批准抄不了

DSH 有 Code Review 页面，Orca 有 diff/PR 审阅，但都没有 Claude Code Review 那种产品化的“自动审 + 自动批准 + CI 闭环”。需要自己接：CI、lint、测试、SAST、reviewer agent、人工门禁。自动批准尤其不能照抄——Claude 的 auto mode 背后有产品策略，DSH/Orca 的权限模型更“原始”。

### 5. Artifacts/视频抄不了

DSH 可以交付文件、预览 PDF/Office；Orca 可以预览图片、PDF、Markdown、浏览器；但都没有 Claude 那种交互式 Artifacts 和原生视频生成。要做“给非技术高管看”的交付物，得外接 HTML/图表/视频工具，或人工做展示层。

### 6. “95% Slack”不能直接抄

Orca 有 Bots、Slack 连接和移动端，可以把 Agent 的输出送回聊天；DSH 有飞书、企业微信、钉钉等连接器，但没有 Claude 那种“Slack 就是项目入口”的完整体验。[8][19][21] 而且 Bot 接入意味着消息通道、附件、令牌和权限边界都要重新审查，不能只看到“方便”。

## 六、组合打法：Orca 当工作台，DSH 当运行时

如果你同时用 DSH 和 Orca，最顺的架构不是二选一，而是分层：

- **Orca 层**：worktree 隔离、任务分发、并行 Agent、远程/SSH/云主机、移动端、PR/Linear/Jira 连接、人工 review。
- **DSH 层**：项目 `AGENTS.md`、skills（verify/review）、MCP 工具、子智能体、workflow、会话日志、模型路由、插件扩展。
- **CI/安全层**：测试、lint、SAST、镜像扫描、人工审批、审计留痕；这一层不能省。

一个可落地的流程：

1. 在仓库写 `AGENTS.md`：项目目标、构建/测试命令、目录边界、禁止事项、提交规范。
2. 写 `.agents/skills/verify/SKILL.md`：规定完成前必须跑哪些命令、看哪些页面、附哪些证据。
3. 在 Orca 新建 worktree，Agent 选 DSH（或 Claude Code/Codex），把任务目标、约束、允许修改的文件、验收标准一次说清。
4. DSH 负责规划、子智能体、MCP 调用、验证；需要并行时用 Agent Teams/workflow，不要在主会话里堆几十轮工具调用。
5. Orca 看 diff；另开一个只读 reviewer agent 做交叉审查；高风险变更由人看。
6. Orca 开 PR，等 CI；通过后合并；每周用 Orca Automation 或 DSH 自动化任务跑一次维护巡检。

这套组合的关键是：**DSH 负责“怎么把活干对”，Orca 负责“同时干很多活、把结果摆出来给人看”。** 不要指望 Orca 让模型变聪明，也不要指望 DSH 自带多机编排和移动端；两者互补，而不是互相替代。

## 七、银行/金融机构怎么用：抄方法，改权限

Boris 的方法对银行有参考价值，但不能直接照搬“全自动”。至少要做五处改造：

1. **自动只留在沙箱**：DSH 的 Auto review、Orca 的 Yolo 都只适合一次性 worktree、无生产凭据、无客户数据的仓库；生产变更用 Manual + CI + 人工审批。
2. **项目资产进仓库**：`AGENTS.md`、skills、review checklist、安全红线都版本化；不要让“项目记忆”散落在个人聊天记录里。DSH 的会话日志可追溯，但也可能包含敏感信息，要做好脱敏和保留期限。[4][6]
3. **模型和端点要可控**：DSH 支持多模型/多提供商；银行应把模型路由到 approved endpoint，禁用未审批的第三方 MCP，按数据分级选择模型；不要让 Agent 把客户数据发到外部工具。[4][10]
4. **Agent 身份和权限最小化**：Orca 的多个 Agent 共享仓库时，MCP 令牌、云账号、Bot 权限要按 Agent/任务隔离；Bot 默认 Full access 必须改，外部消息通道要审查。[20][21]
5. **独立审查不可省**：AI review 是辅助，不是审批替代；DSH 的 Code Review 页面、Orca 的 diff review 都要接人工门禁，尤其是支付、授信、客户数据、模型参数、生产配置相关变更。

还有一条常被忽略：DSH 官方 SAFETY.md 明确说它是 developer preview，不应被视为安全或生产就绪；开源给了底座，不等于给了保证。[6] 银行要用，必须自己做威胁建模、插件审计、沙箱加固和红队测试。

## 八、30 天落地清单

**第 1—3 天：先把“验证”抄走。**
- 选一个非生产仓库，写 `AGENTS.md` 和 `.agents/skills/verify/SKILL.md`。
- 把构建、单测、E2E、截图、日志检查写成命令；没有通过验证，不许说“完成”。
- DSH 先用 workspace-write + 人工审批，不开 Auto review。

**第 4—7 天：试项目制。**
- 用 DSH standard mode 给一个完整目标，不给步骤；看它是否能用 plan/goal/subagent 拆解。
- 建立 `docs/`：产品、设计、安全、运行手册；让 Agent 自己检索，而不是你把上下文贴进聊天框。
- 接 1—2 个只读 MCP：Git、工单、知识库；不要接写权限。

**第 8—14 天：把 Orca 加进来。**
- 安装 Orca，导入仓库；每个任务一个 worktree；Agent 选 DSH。
- 把 Agent Permissions 改为 Manual；不要用默认 Yolo 跑生产仓库。
- 用 Orca 的 diff/review 做人工审查；再开一个只读 reviewer agent 做交叉检查。

**第 15—21 天：试并行和编排。**
- 用 Orca Orchestration 把一个小需求拆成 2—3 个任务，设 Decision gate；比较并行和单 Agent 的耗时、返工率。
- 用 DSH 子智能体做调研/实现/验证分工；记录哪些任务适合并行，哪些会互相干扰。
- 给 CI 加门禁：测试、lint、SAST、review 通过才合并。

**第 22—30 天：试定时任务和指标。**
- 用 DSH 自动化任务或 Orca Automation 跑每周维护：依赖、flaky test、文档、死代码。
- 定义四个指标：验证通过率、人工干预次数、合并后缺陷数、从任务到合并的时间。
- 对比“单 DSH”“Orca + DSH”“Orca + Claude Code”三种组合，再决定团队默认栈。

**验收标准：** 每个合并的 PR 都有验证证据；没有 Agent 直接推 main；没有生产密钥进入 prompt；所有自动审批都有日志和人工兜底；银行场景通过安全评审。

## 结语

Boris 的 12 条建议，真正的价值不是“Claude Code 的 12 个按钮”，而是一套 Agent 时代的工程习惯：**给目标、给上下文、给验收标准；让 Agent 自己规划、执行、验证；把重复工作交给定时任务；人只处理高风险决策。**

DSH 和 Orca 都能承接这套习惯。DSH 更像“可编程的运行时”：插件、技能、子智能体、MCP、会话日志、代码审阅，适合把方法论固化成团队资产。Orca 更像“多 Agent 的工作台”：worktree、远程主机、并行、编排、移动端，适合把多个 Agent 管起来。

不能抄的是产品封装：Projects、托管云、第二模型自动审批、原生 Artifacts、单按钮 Code Review。这些要么自己组合，要么用别的工具补。最危险的是把“自动”当成“安全”：Orca 默认 Yolo、DSH Auto review 仍是实验性，都不该直接进生产。

一句话：**抄 Boris 的闭环，别抄 Claude 的按钮；用 DSH 固化方法，用 Orca 放大产能，用人工门禁守住底线。**