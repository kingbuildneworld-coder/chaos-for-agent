---
title: "小模型凭什么追上大模型"
date: 2026-12-24
description: "2026年末，Muse Glimmer 1.5、Qwen4-35B-A3B、Nemotron 3 Nano让30B级模型在部分任务上逼近甚至超过更大模型。本文把参数拆成总参、激活、训练token与测试时token四本账，分析MoE专家、过度训练、蒸馏、数据质量与混合注意力各自的作用，回答“大模型参数是否冗余、小模型是否靠更好的数据或架构取胜”，并给出银行选型建议。"
tags: ["小模型","MoE","蒸馏","权重空间","模型效率","银行AI","模型选型"]
schema_type: Article
references:
  - title: "Qwen3 Technical Report"
    url: "https://arxiv.org/abs/2505.09388"
    source: "arXiv:2505.09388，2025年"
  - title: "Qwen3: Think Deeper, Act Faster"
    url: "https://qwenlm.github.io/blog/qwen3/"
    source: "Qwen Team，2025年4月29日"
  - title: "Distillation Scaling Laws"
    url: "https://arxiv.org/abs/2502.08606"
    source: "arXiv:2502.08606，ICML 2025"
  - title: "Textbooks Are All You Need"
    url: "https://arxiv.org/abs/2306.11644"
    source: "arXiv:2306.11644，2023年"
  - title: "Scaling Laws Revisited: Modeling the Role of Data Quality in Language Model Pretraining"
    url: "https://arxiv.org/abs/2510.03313"
    source: "arXiv:2510.03313，2025年"
  - title: "Small Language Models (SLMs) Can Still Pack a Punch: A Living Survey"
    url: "https://arxiv.org/abs/2501.05465"
    source: "arXiv:2501.05465，2026年"
  - title: "Small Language Models are the Future of Agentic AI"
    url: "https://arxiv.org/abs/2506.02153"
    source: "arXiv:2506.02153，2025年"
  - title: "Qwen4-35B-A3B on vLLM: Day-0 Support"
    url: "https://vllm-project.github.io/2026/12/04/qwen4-35b-a3b.html"
    source: "vLLM Blog，2026年12月4日"
  - title: "Muse Glimmer 30B: An On-Device Agentic Model"
    url: "https://arxiv.org/abs/2610.24628"
    source: "arXiv:2610.24628，2026年"
  - title: "Nemotron 3 Nano: Open, Efficient Mixture-of-Experts Hybrid Mamba-Transformer Model for Agentic Reasoning"
    url: "https://arxiv.org/abs/2512.20848"
    source: "arXiv:2512.20848，2025年12月"
  - title: "Probing Semantic Routing in Large Mixture-of-Expert Models"
    url: "https://arxiv.org/abs/2502.10928"
    source: "arXiv:2502.10928，EMNLP 2025 Findings"
  - title: "Task Specific Pruning with LLM-Sieve: How Many Parameters Does Your Task Really Need?"
    url: "https://arxiv.org/abs/2505.18350"
    source: "arXiv:2505.18350，2025年"
  - title: "The Unreasonable Ineffectiveness of the Deeper Layers"
    url: "https://arxiv.org/abs/2403.17887"
    source: "arXiv:2403.17887，2024年"
  - title: "Pretraining with Hierarchical Memories: Separating Long-tail and Common Knowledge"
    url: "https://arxiv.org/abs/2510.02375"
    source: "arXiv:2510.02375，2025年"
  - title: "Muse Glimmer 1.5与Claude Fable 5的对比复核"
    url: "https://chaen.ai/zh/journal/2026-12-22-meta-muse-glimmer-1-5-local-30b-287454/"
    source: "Chaen.ai，2026年12月22日"
  - title: "A Survey on Mixture of Experts"
    url: "https://arxiv.org/abs/2407.06204"
    source: "arXiv:2407.06204，2024年"
---

# 小模型凭什么追上大模型

**小模型逼近大模型，首先不是“参数魔法”，而是比较口径变了：MoE看激活参数，小模型看推理成本，训练看token数，部署看量化后的显存与吞吐。**

**MoE不是“很多小模型拼起来”：专家只是每层的FFN子网络，注意力、嵌入和路由共享；每个token选top-k专家加权求和，没有一个专家单独负责数学或编程。**

**小模型也不都是MoE：Muse Glimmer 1.5是29.6B稠密模型，Qwen4-35B-A3B是35B总参/3B激活，Nemotron 3 Nano是31.6B总参/3.2B激活；三条路线说明架构效率与参数规模是两件事。**

**能力接近主要来自四件事叠加：小模型被“过度训练”、从大模型蒸馏、数据质量提升、混合注意力/MoE降低单位token成本；大模型参数仍有长尾知识、组合推理和鲁棒性的容量价值。**

**“大模型参数冗余”只在任务边界内成立：窄任务可剪掉20%–75%权重，但长尾知识、长上下文、校准和安全能力并不会自动被小模型继承；银行选型要看任务分布，不看单一榜单。**

2026年12月，三款能在本地跑的开源模型几乎同时出现：Meta的Muse Glimmer 1.5、阿里的Qwen4-35B-A3B、NVIDIA的Nemotron 3 Nano。它们用了三种不同的注意力路线：Muse是39层滑动窗口加13层全局注意力，Qwen4是30层Gated DeltaNet加10层稀疏注意力，Nemotron是23层Mamba-2加6层全局注意力。[8][9][10]

更刺激的是，Muse Glimmer 1.5只有约300亿参数，却在部分智能体和编码评测上接近、甚至超过半年前的前沿模型；Qwen4-35B-A3B总参数350亿，但每个token只激活约30亿；Nemotron 3 Nano总参数316亿，激活约32亿。于是那个老问题又回来了：**为什么小模型能追上大模型？**

先把结论放在前面：这不是单一原因，更不是“大模型全是冗余”。它是四本账被同时改写的结果：**总参数与激活参数、训练token与测试token、教师能力与数据质量、架构效率与评测选择。** 把这四本账拆开，才能看清MoE专家、参数冗余、数据质量和架构效率各自站在什么位置。

## 一、先把“大小”拆成四本账

“小模型”是一个被用滥的词。2024年，8B叫小模型；2026年，30B也能叫“本地小模型”。如果不先定义，比较就会变成拿苹果比橘子。

本文把“小”理解为：**能在单卡或消费级设备上部署，且单位token的计算量或显存占用可控的模型**。它可能总参数只有30B，也可能总参数35B但只激活3B。判断大小，至少要看四本账：

| 账本 | 看什么 | 为什么重要 | 典型陷阱 |
|---|---|---|---|
| 计算账 | 激活参数×token数 | 决定训练/推理FLOPs | 拿总参数当计算量 |
| 内存账 | 总参数×精度+KV cache | 决定能不能装进一张卡 | MoE激活小但总权重大 |
| 知识账 | 长尾覆盖、校准、鲁棒性 | 决定能不能进生产 | 只看榜单分数 |
| 任务账 | 每任务输出token数、工具调用数 | 决定总成本 | 只看每token价格 |

一个粗略的推理计算式是：单token前向FLOPs约等于 \(2 \times\) 激活参数。Qwen4-35B-A3B激活30亿，Muse Glimmer 1.5是29.6B稠密模型、每个token都走全部参数；两者总参数相近，但**每token计算量差约10倍**。Muse在部分编码/智能体任务上赢Qwen4，并不等于“30B打赢35B”；它首先是用更多的单token计算，换更少的输出token。[8][9]

反过来，Qwen4虽然只激活3B，但它的权重账本并不小：35B主参数之外，还有约20B的n-gram embedding和2B的MTP模块，完整权重约57B。它在单卡上的优势是“算得少”，不是“装得少”。[8]

这也是为什么“参数冗余”这个词容易被误用：**MoE的激活参数小，不等于总参数冗余；总参数大，也不等于每个token都要花那么多计算。** 四本账混在一起，就会得出“大模型都是水分”或者“小模型已经全面追平”的错误结论。

## 二、三种2026年的“省法”：不是一种架构

先看三款模型放在同一张表里的样子：

| 模型 | 总参数/激活参数 | 注意力/架构 | MoE | 上下文 | 本地部署 |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 | 29.6B稠密（含1.8B视觉编码器） | 52层=39层滑动窗口（2048）+13层全局；GQA 32Q/2KV | 无 | 1M | NVFP4 17.4GB+1.9GB草稿模型，RTX 5090/DGX Spark可跑 |
| Qwen4-35B-A3B | 35B总参/3B激活；加20B n-gram、2B MTP | 40层=30层Gated DeltaNet+10层Qwen Sparse Attention | 256路由专家，top-8+1共享 | 1M | 仅10层QSA保留KV cache；1M上下文NVFP4缓存约8GiB |
| Nemotron 3 Nano | 31.6B总参/3.2B激活（含嵌入3.6B） | 52层=23层Mamba-2+23层MoE+6层GQA | 128路由专家，top-6+共享专家 | 1M | 混合SSM，KV开销低；25T训练token |

这三款模型说明：**“小模型”不是一种架构，而是三种不同的省钱方式。**

**Muse：用“局部+全局”注意力省KV cache。** 每4层里3层只看2048个token的滑动窗口，1层看全历史；重复13次。这样只有13层需要保存全上下文KV，1M上下文在4-bit下能压到约22GB以内。它是稠密模型，没有MoE；它的效率来自注意力结构、4-bit量化和投机解码，而不是专家稀疏。Muse技术报告也明确说，在内存约束下，稠密架构能给出高能力，并且采用了来自前沿教师的定向蒸馏。[9]

**Qwen4：用“线性注意力+稀疏注意力”省长上下文成本。** 30层Gated DeltaNet把历史压进固定大小的递归状态，不保存KV cache；只有10层Qwen Sparse Attention保留KV，并用索引器在4-token块中选top-512块（约2048个token）。MoE再让每token只激活256个专家中的8个加1个共享专家，把专家计算压到3B。它同时用20B n-gram表把高频词组查表，减少部分计算；用MTP一次草稿多个token加速解码。[8]

**Nemotron：用Mamba-2把注意力层压到6层。** 52层里23层Mamba-2、23层MoE、6层GQA；MoE每token从128个专家中选6个，加共享专家。Mamba-2是状态空间模型，生成时每token状态大小固定，不需要随上下文增长的KV cache；这让它在长上下文和高吞吐场景更省。[10]

三种路线都指向同一个目标：**在同样的显存和延迟预算下，让模型“读得更长、算得更少、跑得更快”。** 但它们的代价不同：

- 滑动窗口可能丢失超远距离细节；全局层数量少，要靠它们做跨段检索。
- 固定大小的递归状态可能压缩过头，精确召回不如全注意力；Qwen4用10层稀疏注意力补全局检索。
- Mamba-2的固定状态对长上下文友好，但精确复现长文中的事实仍要靠少量注意力层。
- MoE省的是专家计算，不省总权重内存；路由还可能受分布偏移、负载均衡影响。

所以，**架构效率是真实的，但它不是“小模型的专利”**。2026年的大模型也在用同一套东西：Nemotron 3 Ultra是550B总参/55B激活的混合Mamba-MoE；Qwen4-Max是超稀疏MoE；Muse的滑动窗口+全局注意力同样可以放大到更大模型。架构改变的是“同样能力需要多少计算和显存”的前沿，不是“参数规模不再重要”的结论。

## 三、MoE不是“很多小模型”

这是最容易误解的一点。

MoE层通常只替换Transformer里的FFN：把原来一个大的前馈网络，换成很多个小的前馈网络（专家），再加一个路由器。每个token经过路由器，选top-k个专家，输出是这些专家输出的加权和。注意力、token embedding、位置编码、层归一化、残差流、输出头，仍然是所有token共享的。[16]

Qwen4-35B-A3B的每个MoE层有256个路由专家，专家中间维度只有512；每个token选8个路由专家加1个共享专家。Nemotron 3 Nano每个MoE层有128个路由专家，选6个加共享专家。所谓“3B激活”，是40层（或52层）里所有被选中专家和共享部分的参数总和，不是某一个专家有3B参数。[8][10]

所以：

**第一，没有一个“3B专家模型”单独负责数学或编程。** 一个专家只是某层里的一个小FFN；它处理的是当前token的某一部分特征。数学能力、编程能力、工具调用能力，是几十层路由选择、注意力、共享专家、嵌入和输出头共同产生的结果。

**第二，专家确实有 specialization，但不是“一个专家一个学科”。** 2025年的一项研究在DeepSeek-R1、DeepSeek-V2-Lite、Mixtral-8x7B/8x22B、Llama-4-Scout/Maverick上做了词义消歧和词语替换实验：同一个词在相同词义下，专家重叠率显著更高；词义改变时重叠率下降；中层更明显，大模型信号更强。这说明路由对语义敏感。[11] 但另一类研究也发现，很多路由是token级的、低层句法或词表特征，而不是干净的“领域专家”；专家之间大量重叠、协作，还会出现专家坍缩和负载不均。[16]

**第三，“小模型的能力也是由更小专家决定的”这个问法不成立。** 对稠密小模型，它没有专家，每个token走全部参数；对MoE小模型，激活参数是多个专家和多层结构的组合，不是某一个更小的模型。系统层面倒是有“mixture of agents”：用一个路由器在多个小模型之间选一个。但那是**系统编排**，不是模型内部MoE；两者不要混为一谈。

**第四，MoE的总参数不是冗余，而是容量。** 每个token只走一部分专家，但不同token走不同专家；总参数提供的是“可被路由到的知识容量”。共享专家负责通用变换，路由专家负责更细分的模式。把MoE总参数说成“闲置参数”，就像说图书馆里没借的书是冗余——对某个读者是，对借阅系统不是。

## 四、为什么能追上：六个变量叠加

把“小模型追上大模型”归因于某一个原因，都会失真。更准确的说法是：**六个变量同时变化，把同一个能力点推到了更便宜的位置。**

### 1. 过度训练：从“训练最优”转向“推理最优”

Chinchilla scaling law给出的计算最优比例约为每个参数20个token。但2025—2026年的小模型早就不按这个来：Qwen3系列在约36万亿token上训练，8B模型对应约4500 token/参数；Nemotron 3 Nano用25万亿token训练31.6B模型，约790 token/参数。[1][10]

为什么？因为推理成本主导了总成本。一个8B模型多训练几倍token，训练成本增加有限；但如果在几十亿次调用里每次省一半计算，省下的钱远大于训练多花的钱。这就是“over-training”：**牺牲训练最优，换推理最优。** 小模型的能力曲线因此被向右推，接近更大模型在“训练最优”下的水平。

### 2. 蒸馏：把大模型的能力压进小模型

Qwen3的技术报告明确说，小尺寸模型走“强到弱蒸馏”路线：先用教师模型生成数据，再在 student 自己生成的样本上做反馈训练。Qwen的博客甚至给出两个厂商自述：Qwen3-4B可以媲美Qwen2.5-72B-Instruct；Qwen3-30B-A3B以约10倍激活参数的优势超过QwQ-32B。[1][2] 这些是厂商口径，但方向清楚：小模型不是从零独立学出来的，它继承了更大教师的能力。

Muse Glimmer 30B的技术报告也直接写：采用来自前沿级教师的定向蒸馏，把能力压进30B稠密模型。[9] 这解释了为什么“同样30B”在2025年和2026年能差出一个代际：参数没变，教师、数据、后训练变了。

蒸馏不是免费的。Apple的《Distillation Scaling Laws》给出一个可预测的规律：在特定预算下，蒸馏可以比监督预训练有更高的数据/算力效率，最多约3倍；但当学生预算足够大时，监督学习会追平；教师太强还会出现“容量鸿沟”，学生反而学不动。[3] 所以，蒸馏是“借能力”，不是“凭空造能力”；它能把大模型的决策边界和推理轨迹压缩进小模型，但压缩有上限。

### 3. 数据质量：更少的token，更高的有效信号

Phi-1是经典例子：1.3B参数，只用约7B唯一token的“教科书质量”代码数据（其中约1B是GPT-3.5生成的合成教科书），HumanEval pass@1达到50.6%；350M版本也能到45%。[4] 这说明数据质量可以改变 scaling 曲线的形状，而不仅仅是沿曲线滑动。

2025年的“质量感知 scaling law”进一步把数据质量写成参数 \(Q\)：在模型大小和数据量之外，质量可以部分替代数据量；但质量指数的回报是次线性的，不能无限替代规模。[5] 这解释了为什么“小模型用更好的数据”在某些任务上有效，但不能简单得出“小模型数据比大模型好”。

更准确的说法是：**小模型往往用了更“有效”的数据——过滤、去重、合成、教师生成、课程排序——而不是原始语料本身比大模型更丰富。** 大模型通常也能用同样的数据管线；差别在于小模型没有容量去吸收海量噪声，所以必须把每一token的信号密度做高。Phi-1的合成数据来自更大的GPT-3.5，本质上也包含了教师的知识。

### 4. 架构效率：MoE、混合注意力、GQA、量化

这一层是本文开头三款模型展示的：MoE降低专家计算；滑动窗口/全局混合、Gated DeltaNet、Mamba-2降低KV cache和长上下文成本；GQA减少KV头；n-gram表把部分记忆变成查表；MTP加速解码；4-bit量化和投机解码降低显存与延迟。[8][9][10]

这些优化的共同点是：**它们改变“每token要花多少计算/显存”，而不是“模型能装多少知识”。** 一个30B稠密模型用滑动窗口把1M上下文的KV压到22GB，不等于它拥有1M上下文的全量记忆；一个35B MoE只激活3B，不等于它只存了3B的知识。架构效率是“运费”的优化，不是“货物”的减少。

### 5. 后训练与测试时计算：让同一模型“想更久”

Qwen3把“thinking mode”和“non-thinking mode”统一在一个模型里，并允许设置thinking budget；Muse Glimmer 1.5允许从low到xhigh调节推理强度。[1][9] 这意味着同一个模型可以用更多输出token换更高准确率。小模型如果在一次任务里多想几步、多调用工具、多试几次，就可能超过一个“直接回答”的大模型。

但这也是账本的变化：**测试时计算增加了输出token，可能抵消单token便宜的优势。** 所以“小模型更便宜”要看“每任务成本”，不是“每token价格”。一个3B激活的MoE如果输出token是大模型的3倍，总计算未必更省；一个30B稠密模型如果输出token只有大模型的1/3，总计算也未必更贵。

### 6. 评测选择：榜单上的“追平”与真实世界的“追平”不是一回事

2026年的一个典型例子是Muse Glimmer 1.5与Fable 5的对比。Meta公布的数字显示，Muse 30B在AutomationBench-AA（65.0 vs 48.6）、AA-Briefcase（1547 vs 1532 Elo）等部分业务评测上接近或超过Fable 5；但独立复核指出：Fable 5是2026年6月发布的上一代模型，Fable 5.2在Artificial Analysis Intelligence Index上是62，而Muse是31；Terminal-Bench 4.1上Fable 5仍高约7个百分点；知识准确度是Muse的明显短板。[15]

这不是说Muse不强。它说明的是：**“小模型追上大模型”通常是在某些任务、某些版本、某些推理预算下的局部追平，不是全面等价。** 同一张Meta表里，Muse在DeepSWE v1.1上74.1，Qwen4-35B-A3B是63.0；但在AA-Omniscience上，Muse是−5.9，Qwen4是+2.0。编码/智能体强，事实知识弱，这就是“参差不齐的能力边界”。[9][15]

SLM综述也提醒：很多小模型在AIME/MATH-500上的提升，需要排除题目污染，用发布后的新竞赛题复核；一些“有效模型尺寸”的比较是最佳基准选择，不能当成普遍能力等价。[6]

## 五、参数冗余吗？——任务边界内的冗余，不是全局冗余

说“大模型参数冗余”，既有证据，也容易被过度引申。

支持“冗余”的证据很硬：

- LLM-Sieve在3.8B到70B模型上，针对窄任务可以去掉20%–75%的权重，只损失1%–5%的准确率；模型越大、任务越窄，可剪得越多。[12]
- 层剪枝研究发现，某些开放模型在常见问答基准上可以去掉接近一半的深层，性能才明显崩塌；但涉及链式推理、长生成时，深层仍然重要。[13]
- MoE每个token只激活总参数的一小部分；4-bit量化、2:4稀疏、投机解码都在进一步压低“实际用到的参数”。[8][16]

但这些证据的边界非常清楚：**它们是“对某个任务分布”的冗余，不是“对全部能力”的冗余。**

- 长尾知识是最典型的反例。2025年的“分层记忆”研究做了一个很说明问题的实验：一个160M参数的anchor模型，配上18M参数的“取回记忆”，从一个4.6B的记忆库中按上下文取一小块，就能达到参数量两倍以上的常规模型的效果；在最稀有元素的桶里，1.4B基线准确率只有17%，加约10%的记忆参数后升到83%。[14] 这说明大模型的一部分参数本质上是在存长尾知识，而不是在“浪费计算”。
- 组合推理、长上下文、跨语言、校准、鲁棒性、安全对齐，也依赖容量。把这些都剪掉，模型可能在MMLU/代码题上还在，但在真实业务的长尾输入上会先崩。
- MoE的总参数不是“每个token都用不到所以冗余”；不同token走不同专家，总参数是路由可选的容量池。把未激活专家删掉，等于把图书馆没被借的书扔掉，短期省空间，长期丢覆盖。

所以更准确的表述是：**大模型对“窄任务”有冗余，对“开放任务分布”不一定有；小模型对“窄任务”够用，对“长尾分布”不一定够。** 这不是参数决定论，而是任务分布决定论。

## 六、数据质量还是架构效率？——一张归因表

把用户的几个假设逐条对照，可以更清楚：

| 假设 | 判断 | 证据 | 边界 |
|---|---|---|---|
| 大模型参数冗余 | 部分成立，任务相关 | 窄任务剪20%–75%权重；MoE稀疏；量化 | 长尾知识、组合推理、鲁棒性仍吃容量 |
| 小模型预训练数据质量更好 | 部分成立，但常是“更有效”而非“更多” | Phi-1教科书数据；质量scaling law；合成/过滤 | 合成数据来自教师；窄域；污染风险 |
| 小模型架构效率更高 | 成立，但和“大小”正交 | 滑动窗口/全局、Gated DeltaNet、Mamba-2、MoE、GQA | 大模型也用同样架构；总内存未必小 |
| 小模型被过度训练 | 成立，是关键变量 | Qwen3 36T token；Nemotron 25T token | 训练成本高；收益递减；数据墙 |
| 小模型从大模型蒸馏 | 成立，是关键变量 | Qwen3强到弱；Muse定向蒸馏；蒸馏scaling law | 容量鸿沟；教师依赖；许可与来源 |
| 评测造成“追平”错觉 | 部分成立 | 版本差异、污染、任务选择；知识/编码分化 | 不是否定进步，而是要分任务看 |

如果硬要排一个主次：**2025—2026年小模型能力跃升的第一驱动，是“推理最优的过度训练 + 从大教师蒸馏 + 数据/后训练质量”，架构效率是放大器，评测选择是滤镜。** 架构决定了“同样的能力能不能便宜地跑起来”，但不单独决定“能不能学会”。

MoE在这里的角色也要说清楚：它是**条件计算**，不是“把一个大模型拆成很多小模型”。Qwen4的3B激活、Nemotron的3.2B激活，让每token计算接近小模型；但总参数仍然很大，记忆容量仍然在。它优化的是“算力账”，不是“知识账”。

## 七、对银行选型的含义

对银行来说，这场“小模型追大模型”的讨论，不能停在“哪个榜单高”。真正要算的是五本账。

**第一，按任务分布选模型，不按参数选。** 客服摘要、表单抽取、合规问答、代码辅助、复杂授信分析，这五类任务的容错率、长尾比例、上下文长度、工具调用复杂度完全不同。一个小模型在代码题上追平，不代表它在涉农贷款长尾政策问答上够用；一个大模型在知识问答上强，也不代表它适合每天百万次的简单分类。

**第二，建立“异构智能体”而不是“一个大模型包打天下”。** NVIDIA的立场论文主张：大多数智能体调用是重复、窄域、非对话的，小模型足够且更经济；复杂推理再调用大模型，形成“SLM默认、LLM按需”的异构系统。[7] 对银行，这意味着：小模型做路由、抽取、格式化、初筛；大模型做例外、长尾、跨文档推理；关键决策保留人工复核。

**第三，把MoE/长上下文的风险纳入模型验证。** MoE的路由在分布偏移时可能不稳定，专家负载可能不均；滑动窗口/固定状态可能丢远距离细节；稀疏注意力可能漏掉关键证据；量化可能让校准变差。这些都不是“参数少”的问题，而是“架构换了”的新失效模式，需要用银行自己的长尾样本做压力测试。

**第四，看教师与数据来源。** 小模型很多能力来自大模型蒸馏，教师的数据、许可、合成数据政策会沿供应链传下来。Muse、Qwen4是Apache 2.0；Nemotron有自己的开放模型许可；不同许可证对商用、再分发、衍生模型的要求不同。[8][9][10] 银行需要“模型护照”：教师是谁、蒸馏数据怎么来、是否含客户数据、是否有污染/后门/记忆化风险。

**第五，算总拥有成本，不只算推理单价。** 小模型的训练/蒸馏/评估/微调/硬件/运维都要钱。过度训练36T token不便宜；蒸馏需要教师；MoE总权重可能比30B稠密还大；4-bit量化可能带来精度损失；长上下文需要更多内存。**小模型不是“更便宜的大模型”，而是“在特定调用量下更便宜的一个工作点”。**

## 八、结论

回到最开始的问题，可以给出四句直接回答：

**第一，小模型逼近大模型，靠的不是单一原因。** 比较口径（激活参数 vs 总参数）、过度训练、从大模型蒸馏、数据质量、混合注意力/MoE、后训练与测试时计算、评测选择，七个变量一起作用。把它们拆开，才不会把“工程选择”误读成“物理定律”。

**第二，架构确实不同，但不是“小模型=MoE”。** Muse Glimmer 1.5是29.6B稠密模型；Qwen4-35B-A3B和Nemotron 3 Nano是MoE；三者分别用滑动窗口+全局、Gated DeltaNet+稀疏注意力、Mamba-2+注意力三种路线。架构效率真实存在，但它和参数规模是两个维度；大模型也在用同样的架构。

**第三，MoE不是“很多小模型”，也不是“一个专家负责一个能力”。** 专家是每层的FFN子网络，注意力、嵌入、路由共享；每个token选top-k专家加权求和；专家有部分语义 specialization，但能力分布在多层、多专家、共享组件之间。小模型的激活参数不是“某个更小专家模型”的参数。

**第四，大模型有冗余，但不是全局冗余。** 对窄任务，剪掉20%–75%权重仍可；对长尾知识、组合推理、长上下文、校准和安全，容量仍然值钱。小模型的数据质量往往更高“有效”，但常常来自教师蒸馏和合成数据；小模型的架构更省“运费”，但省不了“货物”。

一句话总结：**小模型追上大模型，不是因为大模型全是水分，也不是因为小模型掌握了魔法；而是因为我们在用更便宜的每token计算、更多的训练token、更强的教师和更聪明的架构，去逼近同一段能力曲线。小模型省的是计算，不是知识；大模型贵的是容量，不只是冗余。** 对银行，真正的选型标准不是“30B还是300B”，而是“在这类任务、这个调用量、这套风险约束下，哪本账最划算”。

## 参考资料

1. Qwen Team，Qwen3 Technical Report，arXiv:2505.09388，2025年，https://arxiv.org/abs/2505.09388
2. Qwen Team，Qwen3: Think Deeper, Act Faster，2025年4月29日，https://qwenlm.github.io/blog/qwen3/
3. Dan Busbridge 等，Distillation Scaling Laws，arXiv:2502.08606，ICML 2025，https://arxiv.org/abs/2502.08606
4. Suriya Gunasekar 等，Textbooks Are All You Need，arXiv:2306.11644，2023年，https://arxiv.org/abs/2306.11644
5. Scaling Laws Revisited: Modeling the Role of Data Quality in Language Model Pretraining，arXiv:2510.03313，2025年，https://arxiv.org/abs/2510.03313
6. Small Language Models (SLMs) Can Still Pack a Punch: A Living Survey，arXiv:2501.05465，2026年，https://arxiv.org/abs/2501.05465
7. Peter Belcak 等，Small Language Models are the Future of Agentic AI，arXiv:2506.02153，2025年，https://arxiv.org/abs/2506.02153
8. vLLM Blog，Qwen4-35B-A3B on vLLM: Day-0 Support，2026年12月4日，https://vllm-project.github.io/2026/12/04/qwen4-35b-a3b.html
9. Meta，Muse Glimmer 30B: An On-Device Agentic Model，arXiv:2610.24628，2026年，https://arxiv.org/abs/2610.24628
10. NVIDIA，Nemotron 3 Nano: Open, Efficient Mixture-of-Experts Hybrid Mamba-Transformer Model for Agentic Reasoning，arXiv:2512.20848，2025年12月，https://arxiv.org/abs/2512.20848
11. Matthew Lyle Olson 等，Probing Semantic Routing in Large Mixture-of-Expert Models，arXiv:2502.10928，EMNLP 2025 Findings，https://arxiv.org/abs/2502.10928
12. LLM-Sieve: Task Specific Pruning with LLM-Sieve: How Many Parameters Does Your Task Really Need?，arXiv:2505.18350，2025年，https://arxiv.org/abs/2505.18350
13. The Unreasonable Ineffectiveness of the Deeper Layers，arXiv:2403.17887，2024年，https://arxiv.org/abs/2403.17887
14. Pretraining with Hierarchical Memories: Separating Long-tail and Common Knowledge，arXiv:2510.02375，2025年，https://arxiv.org/abs/2510.02375
15. Chaen.ai，Muse Glimmer 1.5是什么?性能与Fable 5对比，2026年12月22日，https://chaen.ai/zh/journal/2026-12-22-meta-muse-glimmer-1-5-local-30b-287454/
16. A Survey on Mixture of Experts，arXiv:2407.06204，2024年，https://arxiv.org/abs/2407.06204