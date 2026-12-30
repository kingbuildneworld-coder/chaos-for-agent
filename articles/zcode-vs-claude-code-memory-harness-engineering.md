---
title: "ZCode 吃光内存，Claude Code 不会：差距不在模型，在 Harness"
date: 2026-12-30
description: "同样跑长会话，ZCode 常常占满内存后崩溃重启，Claude Code 很少这样。本文依据 ZCode 官方内存审计和公开 issue，拆解进程架构、事件存储、MCP 扇出与资源回收四处根因，说明 AI 编程工具的差距越来越多来自 Harness 工程，并给出银行选型时的检查清单。"
tags: ["Harness","ZCode","Claude Code","AI编程","内存泄漏","智能体工程"]
schema_type: Article
references:
  - title: "ZCode 内存泄漏静态审计（2026-09-03）"
    url: "https://github.com/zai-org/ZCode/blob/main/docs/analysis/memory-leak-audit-2026-09-03.md"
    source: "zai-org/ZCode 官方仓库 docs/analysis"
  - title: "[Performance] ZCode Desktop 3.14 严重卡顿：MCP 每会话全量拉起 + 进程/内存爆炸（#1049）"
    url: "https://github.com/zai-org/feedback/issues/1049"
    source: "zai-org/feedback，2026-10-15，用户报告"
  - title: "[Bug][Windows][4.2.0] NodeService utility process crashes with V8 heap OOM（#1755）"
    url: "https://github.com/zai-org/feedback/issues/1755"
    source: "zai-org/feedback，2026-12-09，用户报告"
  - title: "Host child process does not inherit NODE_OPTIONS and crashes at 4GiB V8 heap ceiling（#1101）"
    url: "https://github.com/zai-org/feedback/issues/1101"
    source: "zai-org/feedback，用户报告"
  - title: "Claude Code Troubleshooting：High CPU or memory usage"
    url: "https://code.claude.com/docs/en/troubleshooting"
    source: "Anthropic 官方文档"
  - title: "Claude Code：Explore the context window"
    url: "https://code.claude.com/docs/en/context-window"
    source: "Anthropic 官方文档"
  - title: "[BUG] JavaScript heap OOM crash on long sessions（#25926）"
    url: "https://github.com/anthropics/claude-code/issues/25926"
    source: "anthropics/claude-code，用户报告"
  - title: "[Bug][Desktop][macOS] 3.16.3 闲置会话重唤醒时 MCP 进程整套重生且旧套不回收（#1280）"
    url: "https://github.com/zai-org/feedback/issues/1280"
    source: "zai-org/feedback，2026-10-28，用户报告"
  - title: "[BUG] Kernel OOM from parallel subagent + per-agent MCP fan-out（#70523）"
    url: "https://github.com/anthropics/claude-code/issues/70523"
    source: "anthropics/claude-code，2026-06-24，用户报告"
  - title: "Boris 的方法，DSH 和 Orca 能抄吗（本站）"
    url: "https://bi-chao.com/articles/boris-cherny-method-deepseek-harness-orca"
    source: "智能体的知识库"
---

# ZCode 吃光内存，Claude Code 不会：差距不在模型，在 Harness

**现象：同样是长时间、多工具的编程会话，ZCode 常常把内存占满，然后崩溃或要求重启；Claude Code 很少出现这种情况。这个差距和模型（GLM 还是 Claude）基本无关。**

**根因一：ZCode 是 Electron 桌面工作台，一个会话背后是主进程、渲染进程、Host、Agent CLI、插件宿主和一大串 MCP 子进程。有用户报告单机 88 到 98 个进程、合计 9.6 到 13.2 GB。Claude Code 是终端单进程，进程树短得多。**

**根因二：ZCode 官方审计承认，Agent CLI 把每个 token 的流式事件都存进内存，压缩上下文时也不清理；子智能体的发布器、缓存和后台任务输出也大量只增不减。生命周期没有闭环，内存就只能单调上涨。**

**根因三：Claude Code 的 Harness 把内存当作一等约束来设计：堆超过 2.5 GB 就告警，/compact 会同时释放内存，子智能体在独立上下文里干完只回传摘要，崩了能用 claude --continue 在新进程里接着做。**

*截至 2026-12-30。ZCode 数据来自其官方仓库的审计文档和公开 issue；Claude Code 数据来自官方文档和公开 issue。用户报告的数字为报告者自测，未经本文复现。“我认为”“推断”部分为作者分析。*

## 一、先把问题说准

“ZCode 吃内存，Claude Code 不吃”是一个体感，需要先界定清楚：

1. **Claude Code 也会 OOM。** 它的 GitHub 上同样有不少内存问题报告，例如长会话中界面消息数组只增不减导致 V8 堆撑到约 4.1 GB 崩溃（#25926），并行子智能体加各自的 MCP 子进程把整机内存耗尽等。所以差别不是“有没有问题”，而是**问题出现的频率、默认路径上会不会触发，以及出事后怎么收场**。
2. **两者不是同一类产品。** ZCode 是桌面工作台，带图形界面、内置浏览器、远程开发、机器人接入、定时任务、多窗口多会话；Claude Code 的主形态是终端 CLI。功能面越大，需要管理生命周期的资源就越多。
3. **模型不是主因。** 内存是在你自己电脑上的客户端进程里被吃掉的，模型推理在云端。换一个更聪明的模型，客户端泄漏的对象一个也不会少。

这正是本文的主题：**AI 编程工具的差距，越来越多不在基础模型，而在模型外面那一层 Harness，也就是调度模型、管理上下文、执行工具、回收资源的工程系统。**

## 二、ZCode 的内存去哪了

ZCode 已在 GitHub 开源（zai-org/ZCode），仓库里有一份 2026-09-03 的《内存泄漏静态审计》，对约 90 万行源码按进程边界做了排查。这份官方文档加上用户在 feedback 仓库的报告，能把问题拼得相当完整。

### 1. 进程架构：一个会话背后是一棵大树

根据官方架构文档，ZCode 的进程结构大致是：

- Electron 主进程（调度、原生能力）
- 每个窗口一个渲染进程和一个 Window Host
- 每个工作区一个 zcode-cli（Agent 运行时），通过 stdio 与 Host 通信
- 插件宿主进程、GPU 进程、各类 utility 进程
- 每个会话拉起的 MCP server，大多以 npx 启动独立的 node 进程

用户在 #1049 中统计：每个会话拉起 15 到 20 个 MCP server，一天内 MCP 连接启动 2,259 次；机器上有 28 个 ZCode.exe 进程和 60 到 70 个 node.exe，合计 88 到 98 个进程、9.6 到 13.2 GB，其中单个渲染进程 2.6 GB。32 GB 的机器只剩约 5 GB 可用。

#1280 报告，闲置会话被重新唤醒时，整套 MCP 进程会被重新拉起，而旧的那一套并不退出；一个活跃会话运行 1.5 天后累计到约 76 个进程、3 GB（计入 MCP 子进程约 4.4 GB）。#1589 报告，插件宿主每开一个会话就 fork 7 个，切走后仍然常驻。

进程本身不一定是问题，**问题是进程只生不死**。

### 2. 事件存储：每个 token 一条，永不删除

官方审计列出的第一个高危项（CLI-H1）是：生产环境的会话用一个内存里的事件存储，模型每流出一段文字、工具每报告一次进度，都追加一条事件；而 compact（上下文压缩）根本不碰这个存储。追加的写法还是把整个数组复制一遍再加一条，长会话里制造大量短命垃圾，进一步拖累垃圾回收。

这里有一个很能说明问题的细节：**ZCode 的 compact 只压缩了发给模型的上下文，没有压缩客户端自己保存的历史。** 模型那边“记得少了”，本地进程却一点没少。

审计文档后续的真机观察显示，团队已为父会话加上按 turn 淘汰的策略，子智能体会话靠 2 分钟兜底清理，说明这一项在修。

### 3. 子智能体和缓存：只增不减

审计中其他高危和中危项，几乎都是同一种模式：**创建时登记，结束时没人注销**。

- 每运行一次子智能体，就为它创建一整套发布器（完整 projection 加 2,000 条日志），释放函数只认父会话 id，子会话的那套永远留着（CLI-H2）。
- 代码高亮缓存没有上限，流式编辑预览每来一个片段就生成新的 key 并永久缓存（UI-H1）。
- 任务快照缓存在内存层没有上限，而持久层有三重上限（UI-H2）。
- 后台任务保留完整的命令输出（3 万到 15 万字符），永不删除；读过的文件全文按“路径加偏移”存一份，只在 compact 时清。
- 终端、文件监听在客户端异常断开后悬空，没有“按连接回收”的边界。

此外，审计还发现一个产品设计问题：仓库快照功能对 .git 目录无条件放行，在一个 .git 为 1.2 GB 的仓库里，每次发送消息和每个 turn 结束都会打包、哈希、加密一个约 1.3 GB 的文件，Host 进程内存反复冲到 1.5 GB。

### 4. 堆上限：4 GB 的天花板

Node 进程默认有一个 V8 堆上限。#1101 报告，ZCode 的 Host 子进程没有继承 NODE_OPTIONS，跑在默认约 4 GiB 的上限下，并发任务时 7 分钟内从 44 MB 涨到 4 GB，然后崩溃。#1755 显示，在 4.2.0 版本中，承载所有 Agent worker 的 NodeService 进程堆到约 3.9 GB 后 OOM，29 小时内 3 次；更糟的是，界面不报错、不自动恢复，对话一直显示“运行中”。#1508 和 #1776 报告，同一工作区的多个会话共享一个 agent 运行时，它一死，所有会话一起中断。

**这就是“挤爆重启”的完整链条：进程多、对象只增不减、共享运行时撞上 4 GB 堆上限、一挂全挂、恢复路径缺失。**

## 三、Claude Code 做对了什么

Claude Code 并非没有泄漏，但它的 Harness 在几个关键设计上，让内存问题更不容易在默认路径上出现，出现后也更容易收场。

### 1. 形态更薄

终端 CLI 没有渲染进程、GPU 进程和内置浏览器，一个会话就是一个主进程加上它调起的工具和 MCP 子进程。少一层界面，就少一大类需要回收的对象。

### 2. 把内存当作可见的约束

官方文档写明：单个会话的堆超过 2.5 GB，就会出现严重内存告警；用户可以退出后用 claude --continue 在新进程里继续这段对话。在非全屏渲染模式下，/compact 也会释放内存。如果仍然偏高，可以运行 /heapdump，生成堆快照和一份不含对话内容的诊断 JSON，里面会列出内存增长率、打开句柄数等泄漏指标。

对照 ZCode 的问题，这里有三处关键区别：

- **压缩会释放本地内存**，而不仅是缩短发给模型的上下文；
- **告警在崩溃之前**，而不是崩溃之后一片空白；
- **崩溃可以无损恢复**，会话记录在磁盘上，换一个新进程接着跑。

### 3. 子智能体是“用完即弃”的上下文

官方文档对子智能体的定位是：把会产生大量中间输出的工作交给它，它在自己独立的上下文窗口里读文件、跑命令，最后只把摘要和少量元数据回传给主会话。

这本是一个上下文管理设计，但它对内存同样友好：大块中间数据只活在子智能体里，主会话不必永久持有。当然，它也有边界，Claude Code 的 issue 里同样有“并行开 6 个子智能体、每个再拉 20 多个子进程，把整机内存吃光”的报告（#70523）。设计好不等于可以无限扇出。

### 4. 有疑点就隔离

claude --safe-mode 可以在不加载插件、MCP 和 hook 的情况下启动，用来判断问题出在 Harness 本身还是扩展上。这个开关看起来不起眼，却是“资源可归因”的体现。

## 四、为什么说差距在 Harness

把两者放在一起，可以总结成一张表：

| 维度 | ZCode（据官方审计与 issue） | Claude Code（据官方文档） |
|---|---|---|
| 主形态 | Electron 桌面工作台 | 终端 CLI |
| 进程结构 | 主进程、渲染、Host、CLI、插件宿主、多套 MCP | 单进程加工具与 MCP 子进程 |
| 压缩与内存 | compact 不清本地事件存储（已在修） | /compact 可释放内存 |
| 子智能体 | 子会话发布器不释放（审计时） | 独立上下文，只回传摘要 |
| 内存告警 | 崩溃后才有日志，部分版本无提示 | 堆超过 2.5 GB 即告警 |
| 故障恢复 | 共享运行时崩溃，多会话一起中断 | --continue 在新进程续跑 |
| 诊断工具 | 依赖用户自己抓 minidump | /heapdump、--safe-mode |

我认为，这张表背后是三个 Harness 工程原则：

1. **生命周期闭环。** 每个被创建的东西（进程、订阅、缓存、子会话）都必须有明确的销毁时点和销毁责任人。ZCode 的审计结论几乎可以浓缩成一句话：很多资源只有“生”，没有“死”。
2. **有界。** 每一个缓存、队列、日志都应该有上限。ZCode 的持久层有三重上限而内存层没有，说明团队有这个意识，只是没有贯彻到每一层。
3. **故障隔离与可恢复。** 一个会话出问题，不应拖垮同一工作区的其他会话；进程挂了，状态应该能从磁盘恢复。

这三条和模型能力无关，却直接决定用户体验。一个模型再强，如果 Harness 每隔几小时就把电脑拖垮一次，用户感受到的就是“这个 AI 不好用”。

## 五、公平地说

ZCode 也有值得肯定的地方：

- **它把内存审计公开放在仓库里**，逐条标注了文件和行号、修复顺序和需要决策的设计问题。这种透明度在商业 AI 工具里并不常见。
- **它的功能面更大。** 多窗口、远程开发、机器人接入、定时任务、内置浏览器，这些都是 Claude Code CLI 不提供的。功能越多，需要管理的生命周期就越多，泄漏点自然更多。
- **问题在快速迭代中被修复。** 审计后的真机观察显示，事件存储淘汰策略已经生效。

而 Claude Code 的 issue 列表同样说明，它在并行子智能体、后台 worker、bash 输出保留等方面也踩过不少坑。两者的差距是工程成熟度和产品取舍的差距，不是“一个好一个坏”。

## 六、对银行的启示

银行正在大规模试点 AI 编程助手和智能体。这次对比给选型和治理提供了几条可操作的检查项：

- **不要只评模型，要评 Harness。** 评测时除了看代码质量，还要跑长会话（例如 4 到 8 小时）、多子智能体并行、接入行内常用的 MCP 工具，记录内存曲线和崩溃次数。
- **把资源上限写进准入标准。** 要求供应商说明：单会话内存上限、超限时的行为（告警、降级还是崩溃）、崩溃后能否无损恢复、是否提供不含敏感内容的诊断数据。
- **注意诊断数据的保密。** Claude Code 文档明确提醒，堆快照包含完整对话和凭据，不能公开上传。行内使用任何 AI 工具，都应规定内存转储、崩溃转储只能在内部分析。
- **控制 MCP 扇出。** 每个会话拉起十几个 MCP server，既吃内存，也扩大攻击面。行内应维护一份经过审批的最小 MCP 清单，按需加载。
- **桌面工作台与 CLI 分场景使用。** 需要图形界面的探索性工作和需要长时间稳定运行的自动化任务，可能适合不同形态的工具。

这些是作者推断的落地建议，不代表任何监管要求。

## 七、结论

ZCode 内存爆满、Claude Code 相对稳定，表面上是两个产品的差异，本质上是 Harness 工程成熟度的差异：进程结构是否精简，资源是否有生有死，缓存是否有界，故障能否隔离和恢复。基础模型决定 AI 能想多好，Harness 决定它能不能在你的电脑上稳定地干一整天活。

## 常见问题

**ZCode 内存高是因为 GLM 模型吗？**
不是。模型推理在云端，吃内存的是本地客户端进程。官方审计列出的问题都在客户端代码里，例如事件存储、缓存和子进程管理。

**Claude Code 就没有内存问题吗？**
有。它的 GitHub issue 中有长会话 V8 堆溢出、并行子智能体耗尽内存、后台 worker 不释放内存等报告。区别在于它提供了 2.5 GB 告警、/compact 释放、--continue 恢复和 /heapdump 诊断等机制。

**用 ZCode 时怎么缓解？**
根据公开 issue，可以减少常驻 MCP 插件、定期关闭不用的会话、避免在超大 .git 仓库中开启快照、并关注版本更新。这些是用户侧的权宜之计，根本解决要靠 Harness 修复。

**什么是 Harness？**
Harness 是包在模型外面的那一层工程系统：组织提示和上下文、调用工具、管理子智能体、执行权限控制、保存和恢复会话、回收资源。同一个模型放进不同的 Harness，表现可能完全不同。

## 方法与来源说明

ZCode 部分依据其官方仓库的内存泄漏静态审计文档（2026-09-03）、架构文档和 zai-org/feedback 中的公开 issue；Claude Code 部分依据 Anthropic 官方文档和 anthropics/claude-code 中的公开 issue。issue 中的数字均为报告者自测，本文未复现。开篇的使用体感来自本站作者的实际使用。“我认为”和银行启示为作者分析。
