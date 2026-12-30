---
title: "1800 万行 Lean 证明 Langlands？拆解匿名仓库 constantterm/gln"
date: 2026-12-30
description: "匿名账号 2026 年 12 月 29 日发布 1816 万行 Lean 代码，声称证明 GLn 的 Langlands 互反、广义黎曼猜想等。本文拆解它的挑战文件、MIT 的八项检查进度，以及“证明有效”和“命题有意义”之间还差什么，并谈对金融业 AI 验证的启示。"
tags: ["Lean","形式化证明","Langlands纲领","黎曼猜想","AI数学","模型验证"]
schema_type: Article
references:
  - title: "constantterm/gln（GitHub 仓库）"
    url: "https://github.com/constantterm/gln"
    source: "GitHub，创建于 2026-12-29，Apache 2.0；本文依据提交 9924a353b"
  - title: "Verification files for Lean proofs of Langlands reciprocity for GLn and related results"
    url: "https://math.mit.edu/~drew/gln/"
    source: "Andrew V. Sutherland，MIT；页面最后更新 2026-12-29 15:31 UTC"
  - title: "The Langlands program over number fields: the Lean repository constantterm/gln"
    url: "https://www.math.uwaterloo.ca/~mrubinst/langlands_gln"
    source: "Michael Rubinstein，滑铁卢大学"
  - title: "Was math’s ‘grand unified theory’ just solved by AI?"
    url: "https://www.scientificamerican.com/article/was-maths-grand-unified-theory-just-solved-by-ai/"
    source: "Scientific American，2026-12-29"
  - title: "An anonymous Lean proof of Langlands passes its first checks"
    url: "https://radixical.com/anonymous-langlands-lean-proof"
    source: "Radixical，2026-12-29（John Baez 的评论）"
---

# 1800 万行 Lean 证明 Langlands？拆解匿名仓库 constantterm/gln

**事件：2026-12-29，匿名 GitHub 账号 constantterm 发布 129,496 个 Lean 文件、约 1816 万行代码，声称证明 GLn 在所有数域上的 Langlands 互反、Ramanujan 与 Selberg 猜想、广义黎曼猜想等。**

**验证进展：据 MIT 的 Andrew Sutherland 2026-12-29 15:31 UTC 的更新，八项检查中五项通过、comparator 仍在运行、两项因导出过大没有结论，没有任何一项拒绝。**

**关键缺口：检查只能说明代码证明了挑战文件里的命题，不能说明这些命题就是数学家说的 Langlands 猜想。挑战文件在 Mathlib 之上自定义了 37,779 行，需要专家逐条审读。**

**一个例外：标题定理之一的结论直接用了 Mathlib 自带的 _root_.RiemannHypothesis，含义不依赖作者的自定义。只要 comparator 也通过，经典黎曼猜想就在 Lean 中得到了证明。**

*截至 2026-12-30。仓库数据来自本文对仓库的克隆和统计；验证状态来自 Sutherland 的公开页面；“我认为”“推断”部分为作者分析。*

## 一、发生了什么

仓库 constantterm/gln 创建于 2026-12-29，只有两次提交：一次上传 Lean 源码、挑战文件和 Apache 2.0 许可证，一次补上 README。README 只有寥寥几行：开头是“12/25/66–12/25/26”，署名“anonymous”，然后列出主要结果，指向 Challenge.lean。

日期的含义被广泛解读为致敬：Robert Langlands 在 1966 年圣诞假期写下了他纲领的雏形，到 2026 年圣诞正好 60 年。Scientific American 报道称，社交媒体上普遍猜测作者是 Anthropic 的数学家 Levent Alpöge，但这只是猜测，作者身份没有确认。

仓库发布一天就有约 1,500 星、250 个 fork（2026-12-30 通过 GitHub API 读取）。

## 二、仓库里有什么

我克隆了仓库并做了统计：

| 目录 | Lean 文件数 | 代码行数 |
|---|---|---|
| AnabelianGeometry | 42,847 | 4,203,762 |
| GaussianModel | 26,908 | 3,434,429 |
| ArtinConjecture | 24,666 | 2,794,446 |
| Functoriality | 6,318 | 2,548,482 |
| Reciprocity | 5,016 | 1,675,239 |
| AlgebraicGeometry | 2,747 | 1,018,298 |
| 其余 9 个目录 | 约 21,000 | 约 250 万 |

从目录名可以看出覆盖面：Artin 猜想、函子性、p 进 Hodge 理论、动机、反阿贝尔几何、abc 猜想、Zilber–Pink、p-曲率猜想等。工具链是 Lean v4.34.1，依赖固定提交的 Mathlib。

### 1. “挑战—解答”结构

这个仓库没有直接说“请相信我们的证明”，而是用 Lean 社区的 comparator 工具组织成挑战和解答两部分。

- **挑战文件 Challenge.lean**：37,779 行，只导入 Mathlib，把所有需要的定义写出来，把要证明的命题写成 sorry（占位符）。comparator.json 列出 3,858 个必须证明的定理名，其中 29 个是 Results 命名空间下的标题定理，其余 3,829 个是定义内部需要的辅助命题（3,337 个是 Lean 自动生成的 ._proof_N）。
- **解答 Results.All**：在 1800 万行库中逐一证明这些命题。
- **允许的公理**：只有 propext、Quot.sound、Classical.choice，即 Lean 和 Mathlib 的标准公理。

我在全部 129,497 个 Lean 文件中搜索 sorry，只有 Challenge.lean 一个文件含有（这是挑战文件的设计）；没有找到任何自定义 axiom 声明。

这个结构的意义在于：验证者不需要读 1800 万行证明，只需要确认两件事，一是挑战文件的命题是对的，二是机器确认解答证明了完全相同的命题且只用了标准公理。

### 2. 一个值得注意的细节

挑战文件第 14 到 18 行定义了一个自定义命令 new_file，它会重置当前模块名和 Lean 内部的生成引理、匹配器缓存。Sutherland 的页面解释，这是为了让挑战文件里自动生成的名字与库中一致。由于最终比较是在导出的内核层面进行，并由多个独立内核重新检查，这一技巧不太可能让错误证明蒙混过关，但审读挑战文件的人应当知道它的存在。

## 三、MIT 的验证做到了哪一步

Sutherland 采用“两台隔离机器”流程：在断网的构建机上编译整个库并导出，再在另一台从未接触源码的检查机上，用多个独立内核重新检查导出文件。导出文件有 99.7 GB、2,314,919 个声明。

| 检查 | 作用 | 状态（2026-12-29 15:31 UTC） |
|---|---|---|
| 挑战导出 | 独立构建作者的挑战文件 | 通过 |
| con-leche 比较模式 | 每个挑战定理都有语句相同的解答定理 | 通过 |
| con-leche | 重新检查每个声明 | 通过 |
| nanoda | 独立内核重新检查 | 通过 |
| Lean paranoid 内核 | 重新检查每个声明 | 通过 |
| comparator | 语句一致、只用允许的公理、Lean 内核接受 | 仍在运行，内存约 105 GB |
| con-ron 与 con-ron 比较模式 | 再一个独立内核 | 无结论：导出太大，超出容量 |

Sutherland 还说明了两处构建调整：删去了 5 行因缺文档注释而报错的命令（都不新增或修改声明）；构建时关闭了 LEAN_ABORT_ON_PANIC，因为 GaussianModel 下四个模块触发了 Lean 自身 simp 机制的 942 条 panic 消息，但最终导出是在开启该设置的情况下生成的。con-ron 在导出的前 69% 声明上通过，剩余部分需要拆分后再查。

结论很清楚：**目前没有发现错误，但验证还没有完成。** comparator 是唯一一项同时检查语句一致、公理限制和内核接受的工具，它的结果最关键。

## 四、“证明有效”不等于“命题有意义”

这是整件事最重要的一点，Sutherland 和 Rubinstein 都明确写了出来：机器检查只回答“代码是否证明了挑战文件里的命题”，不回答“这些命题是否就是数学家说的 Langlands 猜想”。

原因在于 Mathlib 远未覆盖自守表示、Galois 表示、局部 Langlands 对应等对象。挑战文件只好自己定义它们，共 37,613 行定义，排在 29 个标题定理之前。如果其中某个定义写错了，例如把“尖点自守表示”定义成了一个太窄的集合，或者把某个条件写成了永远不满足的空条件，那么“证明”可能是真的，但证明的是一个平凡或者不同的命题。

### 1. 我做的一项空真性检查

很多标题定理的形式是“对所有满足 IsLocalLanglandsData 的数据，有某某结论”。如果 IsLocalLanglandsData 永远无法满足，这类命题就是空真的，毫无内容。

我在挑战文件中查到，同一组定理里的 LocalCorrespondence.LLC（第 8,289 行）明确包含“存在满足 IsLocalLanglandsData 的数据”这一条，并要求相关的 Artin 映射唯一。也就是说，作者至少在形式上堵住了这条最明显的空真漏洞。但这只是一项抽查，不能代替对全部定义的审读。

### 2. 黎曼猜想是一个例外

标题定理 Results.riemann_hypothesis_standard_and_pairs 的结论最后一项是 _root_.RiemannHypothesis，它是 Mathlib 自带的定义，不是作者写的。Mathlib 的版本就是经典表述：黎曼 zeta 函数除了平凡零点和 s=1 以外的零点，实部都是 1/2。

这意味着：**只要 comparator 也通过，至少有一条结论的含义不存在争议。** Scientific American 报道，Alpöge 已在 2026 年 11 月声称证明了黎曼猜想；这里的形式化结果可以看作对那一主张的独立机器背书，前提仍是验证全部完成。

其余大部分结论（Langlands 互反、Ramanujan、Selberg、Sato–Tate、weight–monodromy 等）依赖自定义的对象，含义要由专家确认。

## 五、各方怎么看

- **Sutherland（MIT）**：用 Claude Code 运行检查，在页面上逐项公开日志和哈希，明确表示命题含义是“另一个问题”。
- **Michael Rubinstein（滑铁卢大学）**：建立专题页面，发布了一份由 Claude、Codex、Gemini 在他指导下撰写的阅读指南，说明命题内容和证明路线。
- **Hector Pasten（智利天主教大学）**：对 Scientific American 表示，这能让人把数论中的许多对象放到自守世界里解读，“以前我们只能梦想”。
- **John Baez**：据 Radixical 报道，他认为这“只是开始了我所要求的过程”，并说“没有人能理解的 Lean 证明不算解决”。

我认为 Baez 的态度代表了相当一部分数学家的立场：形式化证明可以保证逻辑无误，但数学共同体需要理解为什么成立，需要可读的论文和同行评审。

## 六、我的评价

**为什么值得认真对待**

1. **验证流程是迄今最严格的之一。** 隔离构建、独立检查机、多个独立内核、公开全部哈希和日志，任何人都可以下载 12.2 GB 的压缩导出自己复查。
2. **作者主动接受最严格的检验方式。** 挑战—解答结构把可信任基础压缩到挑战文件和三条标准公理。
3. **至少一条结论不依赖自定义。** 黎曼猜想用的是 Mathlib 的定义。

**为什么还不能下结论**

1. **comparator 尚未出结果，con-ron 只查了 69%。** “五项通过”不等于“全部通过”。
2. **37,613 行定义没有人审完。** 这是数学意义上最大的不确定性，可能需要数周到数月。
3. **作者匿名。** 无法追问设计意图，也无法确认构造过程。
4. **人类可理解性。** 1800 万行证明不可能人工阅读，数学界能否从中提炼出可读的论证，决定了它能否成为“数学知识”而不只是“机器事实”。

## 七、对金融业的启示

这件事和银行业看似无关，但它提出了一个银行 AI 治理同样要面对的问题：**当 AI 产出的东西多到人看不过来，怎么建立信任？**

gln 的答案可以分成三层，我认为每一层都能迁移：

- **把信任压缩到规格说明上。** 不审 1800 万行证明，只审 37,779 行挑战文件。对应到银行：不逐行审 AI 生成的代码或报告，而是严格审“它必须满足什么”，并用自动化工具强制检查。
- **多个独立检查者。** 五个独立内核交叉验证，任何一个拒绝都会暴露问题。对应到模型验证：不同团队、不同工具、不同方法互相校验，避免单点依赖。
- **区分“做对了”与“做的是对的事”。** 机器能保证证明有效，却不能保证命题有意义。银行模型验证同样要分开两件事：模型是否按规格运行，规格本身是否反映业务和监管要求。后者永远需要懂业务的人来判断。

需要强调，这是作者推断的迁移方向，gln 本身和金融无关。

## 八、结论

constantterm/gln 可能是数学史上规模最大的一次形式化证明发布。目前机器检查没有发现错误，但 comparator 还在运行，最关键的人类审读——挑战文件的定义是否忠实于经典猜想——还没有开始系统进行。合理的态度是：认真对待，持续跟踪，不急于宣布 Langlands 纲领已被解决。

## 常见问题

**这是否意味着 Langlands 纲领已经被证明？**
还不能这么说。机器验证尚未全部完成；即使完成，也只能证明挑战文件中的命题，这些命题是否等同于经典的 Langlands 猜想需要专家审读。而且它针对的是 GLn 和数域，不是整个 Langlands 纲领。

**黎曼猜想被证明了吗？**
标题定理的结论包含 Mathlib 的标准 RiemannHypothesis 定义，含义没有争议。只要 comparator 和其余检查全部通过，就可以说黎曼猜想在 Lean 中得到了机器证明。截至 2026-12-29 15:31 UTC，comparator 仍在运行。

**作者是谁？**
仓库署名“anonymous”。媒体报道社交媒体上猜测是 Levent Alpöge，但没有确认。

**普通人能自己验证吗？**
可以，但门槛很高。Sutherland 提供了 12.2 GB 的压缩导出和全部哈希，解压后 99.7 GB，独立内核需要 70 到 135 GB 内存。

**为什么用了 AI？**
报道普遍认为，如此规模的证明只能借助内部前沿模型生成。Sutherland 的验证也使用了 Claude Code 来运行检查。

## 方法与来源说明

仓库统计（文件数、行数、sorry 和 axiom 搜索、LLC 与 RiemannHypothesis 的位置）来自本文作者在 2026-12-30 对仓库的克隆和检索，没有构建或运行内核检查。验证状态来自 Sutherland 页面在 2026-12-29 15:31 UTC 的更新，之后可能有新进展。专家观点来自所列报道。“我的评价”和金融启示为作者分析。
