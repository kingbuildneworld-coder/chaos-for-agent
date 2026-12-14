---
title: "JEPA 综述：从 I-JEPA 到 V-JEPA 2.1、LeJEPA、VL-JEPA，「在嵌入空间里预测」到底学到了什么样的表示"
date: 2026-12-14
description: "JEPA（联合嵌入预测架构）不重建像素、不生成 token，而是在嵌入空间里预测被遮挡或未来部分的表示。本文按时间线梳理 I-JEPA、V-JEPA、V-JEPA 2/2.1、LeJEPA、LLM-JEPA、VL-JEPA 与 2026 年的新进展，重点讲清 JEPA 嵌入的性质：为什么不塌缩、为什么偏向抽象特征、理想分布是什么，以及它和检索用嵌入的区别。"
tags: ["JEPA","自监督学习","表示学习","世界模型","Embedding","Yann LeCun"]
schema_type: Article
references:
  - title: "A Path Towards Autonomous Machine Intelligence"
    url: "https://openreview.net/forum?id=BZ5a1r-kVsf"
    source: "OpenReview（Yann LeCun，2022）"
  - title: "Self-Supervised Learning from Images with a Joint-Embedding Predictive Architecture（I-JEPA）"
    url: "https://arxiv.org/abs/2301.08243"
    source: "arXiv（ICCV 2023）"
  - title: "Revisiting Feature Prediction for Learning Visual Representations from Video（V-JEPA）"
    url: "https://arxiv.org/abs/2404.08471"
    source: "arXiv"
  - title: "V-JEPA 2: Self-Supervised Video Models Enable Understanding, Prediction and Planning"
    url: "https://arxiv.org/abs/2506.09985"
    source: "arXiv"
  - title: "V-JEPA 2.1: Unlocking Dense Features in Video Self-Supervised Learning"
    url: "https://arxiv.org/abs/2603.14482"
    source: "arXiv"
  - title: "How JEPA Avoids Noisy Features: The Implicit Bias of Deep Linear Self Distillation Networks"
    url: "https://arxiv.org/abs/2407.03475"
    source: "arXiv"
  - title: "LeJEPA: Provable and Scalable Self-Supervised Learning Without the Heuristics"
    url: "https://arxiv.org/abs/2511.08544"
    source: "arXiv"
  - title: "LLM-JEPA: Large Language Models Meet Joint Embedding Predictive Architectures"
    url: "https://arxiv.org/abs/2509.14252"
    source: "arXiv"
  - title: "VL-JEPA: Joint Embedding Predictive Architecture for Vision-language"
    url: "https://arxiv.org/abs/2512.10942"
    source: "arXiv（ICLR 2026）"
  - title: "LeWorldModel: Stable End-to-End Joint-Embedding Predictive Architecture from Pixels"
    url: "https://arxiv.org/abs/2603.19312"
    source: "arXiv"
  - title: "Proving and Improving the Platonic Representation Hypothesis with JEPAs"
    url: "https://arxiv.org/abs/2610.39302"
    source: "arXiv"
  - title: "Scaling Laws for End-to-End LeVJEPA Pretraining"
    url: "https://arxiv.org/abs/2612.06223"
    source: "arXiv"
---

# JEPA 综述：「在嵌入空间里预测」到底学到了什么样的表示

**JEPA 的核心只有一句话：不重建输入，而是用一部分输入的嵌入，去预测另一部分输入的嵌入。损失算在表示空间里，模型因此可以忽略像素纹理、措辞变化这类不可预测的细节，把容量留给可预测的结构。**

**这条线从 2022 年 LeCun 的路线图出发，经过 I-JEPA（图像）、V-JEPA（视频）、V-JEPA 2（超过 100 万小时视频，加 62 小时以内机器人数据做零样本抓放），到 2026 年的 V-JEPA 2.1、LeWorldModel 和视频 JEPA 的规模定律，已经从表示学习走向世界模型与规划。**

**JEPA 嵌入最大的技术难题是塌缩：所有输入映射到同一个点，预测损失就是零。早期靠 EMA 目标编码器和停止梯度这类经验技巧；LeJEPA 证明理想分布是各向同性高斯，用 SIGReg 一个正则项取代这些技巧，ViT-H/14 在 ImageNet-1k 线性评估达到 79%。**

**JEPA 嵌入不是检索嵌入。它学的是「可预测的世界状态」，适合做下游探测、规划和跨模态对齐；拿来做向量检索，同样受单向量维度上限的约束。2026 年的理论工作还给出了一个更大的判断：好的正样本视角，比单纯堆规模更能让不同模态收敛到同一种表示。**

## 一、JEPA 是什么：三种自监督范式的对比

自监督学习大致有三条路：

- **生成式 / 重建式**：MAE 重建被遮挡的像素，GPT 预测下一个 token。损失在输入空间，模型必须对每一个细节负责，包括本来就不可预测的噪声；
- **联合嵌入（对比 / 不变性）**：SimCLR、DINO 这类方法让同一图像的两个增强视角嵌入相近。它们依赖人工设计的数据增强，增强的选择决定了模型学到什么不变性；
- **联合嵌入预测（JEPA）**：一个上下文编码器编码可见部分，一个预测器根据位置或动作条件，预测目标编码器对另一部分的嵌入。损失在表示空间，也不需要手工增强。

LeCun 在 2022 年的《A Path Towards Autonomous Machine Intelligence》里把 JEPA 放在自主智能体架构的中心：世界模型应当在抽象表示上预测，而不是逐像素生成未来。他的论证是，世界中大量细节本质上不可预测，在输入空间预测会把模型能力浪费在这些细节上。层级化的 H-JEPA 则用于在不同时间尺度上做预测和规划。

## 二、视觉主线：从图像到视频再到机器人

### I-JEPA（2023）

I-JEPA 由 Meta FAIR 提出，发表于 ICCV 2023。做法是：从一张图里取一个上下文块，预测同一张图中若干目标块的表示。论文强调两个关键设计：目标块要足够大，才能是语义层面的；上下文块要足够有信息量，并在空间上分布开。

效率是它的卖点之一：论文报告用 16 张 A100 在 72 小时内训完 ImageNet 上的 ViT-Huge/14，下游覆盖线性分类、物体计数、深度预测等任务。

### V-JEPA（2024）

V-JEPA 把特征预测作为视频上唯一的训练目标：不用预训练图像编码器、不用文本、不用负样本、不重建像素。在约 200 万段公开视频上训练后，最大的 ViT-H/16 在冻结骨干的设置下，Kinetics-400 达到 81.9%，Something-Something-v2 达到 72.2%，ImageNet-1K 达到 77.9%。它说明只看视频、只做特征预测，也能同时学到运动和外观信息。

### V-JEPA 2（2025）

V-JEPA 2 把数据规模推到超过 100 万小时的互联网视频与图像。论文报告：Something-Something v2 动作理解 top-1 为 77.3，Epic-Kitchens-100 动作预测 Recall@5 为 39.7；与 8B 规模语言模型对齐后，PerceptionTest 为 84.0、TempCompass 为 76.9。

更重要的是第二阶段：在冻结的 V-JEPA 2 上，用不到 62 小时的 Droid 无标注机器人视频，后训练一个动作条件世界模型 V-JEPA 2-AC。它在两个实验室的 Franka 机械臂上零样本部署，靠图像目标规划完成抓取与放置，没有在这些环境里采集任何数据，也没有任务奖励。

### V-JEPA 2.1（2026）

V-JEPA 2.1 的目标是让 JEPA 嵌入既有全局语义，又有高质量的稠密（逐 patch）特征。四个改动是：稠密预测损失（可见 token 和被遮挡 token 都参与损失）、在多个中间层施加自监督的深度监督、统一图像与视频的多模态分词器，以及模型与数据扩展。

论文报告：Ego4D 短期物体交互预测 7.71 mAP，EPIC-KITCHENS 动作预测 Recall@5 为 40.8，真实机器人抓取成功率比 V-JEPA 2-AC 高 20 个百分点，NYUv2 线性探测深度估计 RMSE 0.307，Something-Something-V2 为 77.7。这里的关键信息是：原先 JEPA 嵌入偏全局、稠密特征偏弱，2.1 版专门补上了这一块。

## 三、JEPA 的嵌入：四个关键性质

### 性质一：塌缩是天生的风险

JEPA 的损失只要求「预测的嵌入」接近「目标嵌入」。如果编码器把所有输入都映射到同一个常数向量，损失为零，表示却毫无用处，这就是表示塌缩。对比学习靠负样本推开不同样本，JEPA 没有负样本，所以必须另想办法。

I-JEPA 和 V-JEPA 系列的做法是：目标编码器的参数是上下文编码器的指数滑动平均（EMA），对目标分支停止梯度，并配合预测器的非对称结构。这些办法有效，但理论上说不太清楚，对超参数也敏感。

### 性质二：偏向「高影响力」的抽象特征

为什么在嵌入空间预测会得到更抽象的表示？2024 年的一项理论工作在深度线性模型中分析了训练动态。结论是：在两种方法学到相似表示的简化设置下，JEPA 偏向优先学习「高影响力特征」，即回归系数大的特征；而 MAE 式重建更容易被高方差但信息量低的细节牵引。这为「JEPA 忽略不可预测噪声」提供了一个机制层面的解释，但结论来自线性简化设置。

### 性质三：理想分布是各向同性高斯

2025 年 11 月，Balestriero 与 LeCun 的 LeJEPA 给出了 JEPA 的系统理论。第一步，他们证明为了让下游预测风险最小，JEPA 嵌入应当服从各向同性高斯分布。第二步，他们提出 SIGReg（Sketched Isotropic Gaussian Regularization），通过随机投影把嵌入分布逐维拉向这个目标。

JEPA 预测损失加上 SIGReg 就是 LeJEPA。论文列出的好处包括：只有一个权衡超参数；时间和内存线性复杂度；跨 ResNet、ViT、ConvNet 等架构稳定；不需要停止梯度、师生结构和超参数调度；分布式实现约 50 行代码。实验覆盖 10 多个数据集、60 多种架构，ViT-H/14 在 ImageNet-1k 预训练、冻结骨干线性评估达到 79%。

此后 SIGReg 很快成为这一路线的通用组件：LeWorldModel 用它做端到端世界模型，自动驾驶方向的 AD-E2E-JEPA 也用 SIGReg 正则化的投影器压缩规划用的 patch 嵌入。2026 年的 Rectified LpJEPA 进一步指出，各向同性高斯偏向稠密表示，于是改为对齐到「整流广义高斯」分布，以获得稀疏且最大熵的嵌入。

### 性质四：嵌入可以有不确定性

标准 JEPA 是确定性的：给一个上下文，只预测一个嵌入。但未来本身是多解的。2026 年 ICML 的 Var-JEPA 认为，JEPA 与概率生成模型的区分更多是修辞上的：JEPA 的结构正对应某类耦合隐变量模型的变分后验与条件先验，标准 JEPA 只是它的确定性特例。用 ELBO 统一优化后，不需要专门的防塌缩正则，还能在嵌入空间量化不确定性。同年的 VJEPA 与 MDN-VJEPA 也走概率化路线，目标是让世界模型做规划时知道自己不确定在哪里。

## 四、走出视觉：语言与视觉-语言

### LLM-JEPA（2025）

语言模型几乎全部靠输入空间的 token 预测训练。LLM-JEPA 做了第一步尝试：把同一知识的不同视角（例如自然语言描述与对应的正则表达式或 SQL）作为一对，在保留标准 token 损失的同时，加入嵌入空间的 JEPA 对齐项。作者报告，在 NL-RX、GSM8K、Spider、RottenTomatoes 等数据集，以及 Llama3、OpenELM、Gemma2、Olmo 等模型上，它显著优于标准训练目标，并且更不容易过拟合。2026 年的 ER-JEPA 在它之上加入经验回放，在 NL-RX、GSM8K、Spider、NQ-Open 上进一步超过 LLM-JEPA。

### VL-JEPA（ICLR 2026）

VL-JEPA 不再自回归生成文本 token，而是直接预测目标文本的连续嵌入；推理时只有需要输出文字，才调用一个轻量文本解码器。在相同视觉编码器和训练数据的严格对照下，论文报告它比标准 token 空间的视觉语言模型表现更强，可训练参数少 50%。

在对照实验中，见过 1,500 万样本后，VL-JEPA 视频字幕 CIDEr 为 14.8、分类 top-5 为 41.0%，对应的 token 空间基线是 7.1 和 27.2%。这类结果支持 JEPA 的基本主张：在嵌入空间学习，可以绕开表面措辞的变化，样本效率更高。

## 五、2026 年的新方向

- **世界模型与规划**：LeWorldModel 只用两项损失（下一嵌入预测加高斯正则），从原始像素端到端稳定训练，可调损失超参数从 6 个减到 1 个；约 1,500 万参数，单卡几小时训完，规划速度比基于基础模型的世界模型快最多 48 倍，还能通过「惊讶度」识别物理上不合理的事件；
- **规模定律**：2026 年 12 月的 LeVJEPA 研究，用 550 万到 10.1 亿参数的编码器、约 17 万小时视频，首次系统给出视频 JEPA 的规模定律。结论是测试损失与图像识别、视频理解、机器人操作等下游表现强相关；算力最优时，新增算力更多应分给模型规模而不是数据；在新鲜数据上，最优数据量大约随模型规模的平方根增长；
- **跨模态收敛的理论**：Balestriero 与 LeCun 2026 年 10 月的论文，把「柏拉图表示假说」变成定理：只要正样本对是同一场景的两次观察（好视角），分别在不同模态上训练的 JEPA，会学到只差一个旋转的同一种表示。他们把下一 token 预测解释为「坏视角」的 JEPA（正样本只是同一文档的不同部分），因此语言模型只能靠规模与视觉对齐。论文报告：好视角达到同等对齐所需的训练样本比下一 token 预测少 42 倍；一个 1.09 亿参数的文本 JEPA，与 DINOv2、CLIP 图像编码器的对齐程度超过他们评测的所有语言模型（最大 720 亿参数）；
- **更多模态与场景**：飞行器动力学（Fly-JEPA）、端到端自动驾驶（AD-E2E-JEPA）、测试时训练（JEPA-TTT）、借助多模态大模型判断预测结果的 JudgeJEPA 等，说明 JEPA 正在成为「潜空间世界模型」的通用骨架。

## 六、JEPA 嵌入与检索嵌入：别混为一谈

以下为笔者分析。

本站前一篇写过 Google DeepMind 的 LIMIT 论文：单向量嵌入的维度，决定了它能表示多少种 top-k 文档组合。JEPA 嵌入同样是向量，这个几何约束不会因为训练目标换成 JEPA 而消失。两类嵌入的设计目标也不同：

- **检索嵌入**：目标是让查询和相关文档在打分上靠近，评价指标是召回率，需要处理「任意查询、任意相关性定义」；
- **JEPA 嵌入**：目标是让一部分观察能预测另一部分观察，评价方式是线性探测、规划成功率、跨模态对齐。它天然丢弃不可预测的细节，而检索恰恰常常依赖精确细节，比如条款编号、证件号码、专有名词。

所以把 JEPA 嵌入直接当作 RAG 的检索向量，未必是好主意。它更适合的角色是：给 Agent 提供对环境状态的压缩表示，用于预测「做了某个动作之后会怎样」，或作为跨模态对齐的公共空间。对需要精确命中的检索任务，混合检索加重排序仍然更稳。

## 七、尚未解决的问题

- **评测分散**：JEPA 的价值常用线性探测或机器人任务来衡量，不同论文的协议差别很大，横向对比困难；
- **生成能力**：JEPA 刻意不重建输入，需要输出图像或文字时还得另接解码器，VL-JEPA 的轻量解码器就是一种折中；
- **语言上的证据还少**：LLM-JEPA、ER-JEPA 主要在微调和中小规模数据集上验证，能否在大规模预训练中替代或补充下一 token 预测，还没有定论；
- **作者集中**：本文梳理的核心工作大多来自 Meta FAIR、纽约大学和 Balestriero 团队，独立复现和对照研究仍然偏少。

## 常见问题

Q: JEPA 和 MAE 的根本区别是什么？

A: MAE 在像素空间重建被遮挡的部分，必须对所有细节负责；JEPA 在嵌入空间预测被遮挡部分的表示，可以忽略不可预测的细节。理论分析显示 JEPA 偏向优先学习高影响力的抽象特征。

Q: JEPA 为什么会塌缩，现在怎么解决？

A: 损失只要求预测嵌入接近目标嵌入，把所有输入映射到同一点就能让损失为零。早期用 EMA 目标编码器和停止梯度；LeJEPA 证明理想分布是各向同性高斯，用 SIGReg 正则项替代这些技巧，只需一个超参数。

Q: V-JEPA 2 真的能控制机器人吗？

A: 论文报告，用不到 62 小时无标注机器人视频后训练出的 V-JEPA 2-AC，在两个实验室的 Franka 机械臂上零样本完成抓取与放置，依靠图像目标规划，没有在这些环境采集数据或使用任务奖励。V-JEPA 2.1 又把真实机器人抓取成功率提高了 20 个百分点。

Q: JEPA 嵌入能直接用来做 RAG 检索吗？

A: 笔者认为不宜直接替代。JEPA 嵌入刻意丢弃不可预测的细节，而检索常依赖精确细节；同时单向量嵌入的维度上限依然存在。它更适合做世界状态表示和跨模态对齐。

## 方法与来源

本文依据 2026 年 12 月 14 日读取的各论文 arXiv 摘要页与检索结果整理，数字均为各论文作者自报，未独立复现。I-JEPA、V-JEPA 系列、LeJEPA、LLM-JEPA、VL-JEPA 等核心工作多出自 Meta FAIR、纽约大学与相关合作者。Var-JEPA、VJEPA、Rectified LpJEPA、ER-JEPA、Fly-JEPA、AD-E2E-JEPA、JEPA-TTT、JudgeJEPA 仅依据摘要概述。第六部分为笔者分析。
