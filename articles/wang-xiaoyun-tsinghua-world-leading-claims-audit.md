---
title: "“世界领先”的证据边界：清华大学王小云团队密码学成果逐条核验"
date: 2027-01-01
description: "2026年12月30日清华大学通稿称王小云团队把我国密码学研究推至世界领先新高度。本文把通稿七项主张逐条对照论文、官方榜单与第三方评估：天问与Keccak挑战已获确认，ML-KEM和ML-DSA并未被破，另有若干说法尚无公开论文，并给出银行后量子迁移的三点判断。"
tags: ["后量子密码","密码学","AI密码分析","清华大学","王小云","证据核验","银行风险"]
schema_type: Article
references:
  - title: "清华大学王小云团队破解多项密码学难题 把我国密码学研究推至世界领先新高度"
    url: "https://www.tsinghua.edu.cn/info/1175/130225.htm"
    source: "清华大学新闻网，2026年12月30日"
  - title: "Do Alice and Bob Dream of the Oracle? Wishful Cryptanalysis（arXiv:2611.27729）"
    url: "https://arxiv.org/abs/2611.27729"
    source: "arXiv，2026年11月20日"
  - title: "Do Alice and Bob Dream of the Oracle? Wishful Cryptanalysis（Paper 2026/2965）"
    url: "https://eprint.iacr.org/2026/2965"
    source: "IACR Cryptology ePrint Archive，2026年11月23日批准"
  - title: "WishfulCryptanalysis 开源仓库与 25 组实算见证"
    url: "https://github.com/DayanCryptoLab/WishfulCryptanalysis"
    source: "Dayan Crypto Lab（清华大学）"
  - title: "密码与数字经济安全全国重点实验室等提出智能化密码分析新范式并开源「天问」智能体"
    url: "https://skl-crypto.sdu.edu.cn/info/1019/1157.htm"
    source: "密码与数字经济安全全国重点实验室，2026年11月23日"
  - title: "Crunchy Contest: five new challenges solved!"
    url: "https://keccak.team/2026/crunchy_december2026.html"
    source: "Keccak 团队官网，2026年12月4日"
  - title: "Quantum Algorithms for Orthogonal Lattice Decomposition（Paper 2026/3129）"
    url: "https://eprint.iacr.org/2026/3129"
    source: "IACR Cryptology ePrint Archive，2026年11月30日收稿、12月3日批准"
  - title: "IACR News：Quantum Algorithms for Orthogonal Lattice Decomposition"
    url: "https://www.iacr.org/news/?p=1"
    source: "国际密码研究协会（IACR），2026年12月4日"
  - title: "Four papers on lattices: a Lean 4 formalization"
    url: "https://github.com/anthropics/formal-math/tree/main/lattices"
    source: "Anthropic，formal-math 仓库"
  - title: "Initial Assessment of Anthropic’s Findings on Lattice Cryptography"
    url: "https://cirg.org/statements/1/"
    source: "Cryptography Incident Review Group（CIRG），2026年11月30日"
  - title: "What Anthropic’s new research means for PQC"
    url: "https://research.ibm.com/blog/anthropic-pqc-security"
    source: "IBM Research，2026年12月1日"
  - title: "Post-quantum cryptography: What happened, what the facts are, and what SG17 is doing"
    url: "https://www.itu.int/en/ITU-T/Workshops-and-Seminars/2026/1209/Documents/SG17_PQC-info-session_2026-12-09_v0.4.pdf"
    source: "ITU SG17 PQC 信息会材料，2026年12月9日"
  - title: "Scloud+: a Lightweight LWE-based KEM without Ring/Module Structure（Paper 2024/1306）"
    url: "https://eprint.iacr.org/2024/1306"
    source: "IACR Cryptology ePrint Archive，SSR 2024"
  - title: "HARE: Algorithm Specifications and Supporting Documentation (v1.5)"
    url: "https://pqc-hare.info/downloads/hare-specification-v1.5.pdf"
    source: "HARE 设计团队"
  - title: "Efficient Key Recovery via Correlation Power Analysis on Scloud+（Paper 2025/721）"
    url: "https://eprint.iacr.org/2025/721"
    source: "IACR Cryptology ePrint Archive，2025年"
  - title: "Anthropic 的 Levent Alpöge 宣称与 Claude 合作证明黎曼猜想"
    url: "https://www.stdaily.com/web/gdxw/2026-11/22/content_617299.html"
    source: "科技日报，2026年11月22日"
---

# “世界领先”的证据边界：清华大学王小云团队密码学成果逐条核验

**一句话：清华大学 12 月 30 日通稿里的技术内容有真东西，但“世界领先”和“证明 ML-KEM、ML-DSA 挡不住量子计算机”这两句话超出了公开证据。**

**能独立核对的硬成果有两项：天问智能体的 6 轮 Keccak 碰撞挑战获 Keccak 团队官网确认；结构化格正交分解的量子算法论文已上 IACR ePrint。**

**CIRG、IBM 和 NIST 的评估一致：该量子攻击在标准参数下代价是“银河级”，即使 2^1000 次量子操作也远远不够，ML-KEM 和 ML-DSA 没有被攻破。**

**“国际上第一个公开”“Anthropic 引用其 4 篇论文并包含其部分证明”目前只有通稿一方说法；QCSD 证明、智谱模型成果和大模型参数恢复找不到公开论文。**

**对银行的含义没有变：PQC 迁移方向不变，值得加码的是混合部署、密码敏捷和供应商路线图，而不是因为一条通稿改变标准选择。**

*截至 2027-01-01。本文逐条对照论文、官方榜单与第三方评估，事实与推断分开标注。*

## 一、通稿说了什么

2026 年 12 月 30 日 21 时 29 分，清华大学新闻网发布《清华大学王小云团队破解多项密码学难题 把我国密码学研究推至世界领先新高度》。[1] 通稿列出七项主张：

1. 团队 2026 年 9 月研制出密码科研智能体“天问”，11 月下旬用“天问”、国际公开大模型和智谱内部大模型，三周内取得多项成果。[1]
2. 证明有代数结构的后量子密码所依赖的数学难题无法抵抗量子计算机攻击，包括美国 2024 年公布的第一批标准 ML-KEM、ML-DSA。[1]
3. 严格证明有代数结构的后量子编码密码所依赖的 QCSD 数学难题在最坏情况下能抵抗量子攻击，HQC 和 HARE 因此有可靠数学依据；HARE 参数尺寸比 HQC 小 15%。[1]
4. 公开了代数结构格问题的准多项式量子攻击论文，是国际上第一个公开的团队；5 小时后 Anthropic 也公布论文，引用了王小云团队此前 4 篇代表性论文，证明过程包含其部分证明。[1]
5. Scloud+ 与 FrodoKEM 相比，实现效率提升约 40%，参数尺寸减小约 37%。[1]
6. 智谱内部大模型独立解决了系列科学问题，包括一天内证明张量积拓展格的 CVP 问题仍是 NP-hard，此前 27 年未解决。[1]
7. 陈怡负责的大模型参数恢复研究，在强于真实商业 API 的实验室设定下，从“一层也难以破解”推进到可突破数十层。[1]

第 2 条和第 3 条合起来，是通稿的核心结论：既“动摇一类主流后量子密码的数学理论根基”，又“证明无结构格和有结构编码密码有可靠保障”。[1] 问题不在方向，而在措辞强度和证据链的长度。

## 二、逐条核验

### 1. 天问与 Keccak 挑战：独立确认成立

论文《Do Alice and Bob Dream of the Oracle? Wishful Cryptanalysis》2026 年 11 月 20 日上传 arXiv（2611.27729），同日投到 IACR ePrint（2026/2965，11 月 23 日批准），代码与 25 组校验实例在 GitHub 开源。[2][3][4] 山东大学密码与数字经济安全全国重点实验室 11 月 23 日的发布页给出细节：13 项可独立验证结果、25 组 0.1 秒内可核验实例、大模型推理成本低于 1000 美元（不含集群算力硬件）。[5]

Keccak 团队 12 月 4 日官网《Crunchy Contest: five new challenges solved!》确认：来自清华大学的 Guoxiao Liu（刘国霄）、Xiaoen Lin、Zhengrong Lu、Zhenzhen Bao、Tianshuo Cong、Keting Jia、Lingyue Qin、Hongbo Yu、Zhongyi Zhang 解决了 Keccak[r=640,c=160] 的 6 轮碰撞挑战。[6] 该队还提交了 Keccak[r=40,c=160] 的 3 轮原像解答，但用的是 Keccak-p[200] 的第 93 至 95 轮，轮编号超出真实置换范围，不完全符合比赛规则；Keccak 团队决定照发奖金并把该挑战继续开放。[6]

所以“悬置 15 年的 6 轮挑战被攻克”成立，依据是 Keccak 团队官方榜单。[6] 需要补充的是同一页面上的另一个细节：原像挑战的解答不合规则，只获奖、不关闭挑战；通稿没有提到这一点。[1][6]

天问这批工作的边界，实验室自己的文字写得清楚：所有结果都是减轮分析，“绝不意味着完整的 24 轮 SHA-3 或 10 轮 AES-128 存在安全漏洞”。[5]

### 2. 7 轮 AES：可以复算，尚未第三方独立复现

7 轮 AES-128-MMO 半自由起始碰撞 9.17 秒、6 轮固定 IV 碰撞、AES-128 全部五条标准赛道突破等说法，来自论文与 GitHub 仓库；仓库提供可在 0.1 秒内完成的 Python 标准库校验脚本。[2][4][5] 截至 2027 年 1 月 1 日，我没有检索到第三方团队独立复现这些实例的公开报告。可复算与已被复现，是两件事。

### 3. 结构化格量子攻击论文：论文在，“第一”与“被引用”未坐实

王小云团队论文《Quantum Algorithms for Orthogonal Lattice Decomposition》（江锴杰、王安宇、王小云）在 ePrint 的页面显示：2026 年 11 月 30 日收稿，12 月 3 日批准，编号 2026/3129；IACR News 12 月 4 日收录摘要。[7][8] 论文给出对正定有理 Gram 矩阵给出的格做唯一正交分解的量子算法，时间上界为 exp(O(log²(n+2)))·poly(ℓ)，并顺带求解 Z^n 格同构搜索问题（ZLIP）。[7]

同期 Anthropic 在 GitHub 发布四篇格密码论文及 Lean 4 形式化，主要论文题为《Galactic quasi-polynomial quantum algorithms for integral and module lattices》；CIRG 声明显示，Anthropic 早在 11 月 16 日就把草稿分享给了多位密码学家，11 月 30 日公开。[9][10] 于是有三个判断：

- 两篇论文解决的是相关但不同的问题。Anthropic 处理整数格与模格上的问题；王小云团队处理格的正交分解与 ZLIP。两者都给出准多项式量子上界，都没有对标准参数给出实用攻击。[7][9][10]
- “国际上第一个公开”只能按时区与小时数争论。ePrint 收稿日期是 11 月 30 日，Anthropic 是美东 11 月 30 日（北京时间 12 月 1 日）公开，并提前两周向 CIRG 提供了草稿。[7][9][10]
- “Anthropic 引用王团队 4 篇论文、包含其部分证明”在通稿和上述论文、仓库页面里都找不到对应证据。这是通稿的单方陈述，不能写成事实。[1][9]

### 4. ML-KEM 和 ML-DSA 到底破没破：没有

通稿说这些工作“证明了……ML-KEM、ML-DSA 等……无法抵抗量子计算机攻击”。[1] 这句话如果读成“两个标准已被攻破”，与第三方评估相反。

CIRG（Cryptography Incident Review Group，密码学事件审查小组）在 11 月 30 日的初步评估里写得很具体：Anthropic 的攻击用于现在的 ML-KEM、ML-DSA 参数时，所需计算“vastly more”于已知最佳攻击；即使 2^1000 次量子操作，也远低于攻击最小参数 ML-KEM-512、ML-DSA-44 的成本；这个算法是渐近结果，加速来自环的次数 n 增大，但 ML-KEM 和 ML-DSA 固定 n=256、靠增加模块秩 k 提升安全级别，攻击成本仍随 k 指数增长。[10] IBM 研究院的解读同样认为，即使 2^1000 次量子操作也远远不够；Anthropic 自己的仓库说明也承认结果只是渐近的，对 ML-KEM 和 ML-DSA 的参数不可实用。[9][11]

ITU SG17 2026 年 12 月 9 日的信息会材料把各方口径汇总成三句：ML-KEM 和 ML-DSA 没有被攻破，CIRG 和 NIST 都这么说；攻击不涉及 RSA、椭圆曲线或哈希；NIST 表示审阅后仍对后量子标准有信心，同时计划加快旧算法弃用。[12]

所以正确的说法是：**有代数结构的格问题在渐近意义下出现了准多项式量子攻击；现行 ML-KEM、ML-DSA 在标准参数下不受现实威胁。** “动摇数学理论根基”放在渐近层面成立；把它写成“标准无法抵抗”就是误读。[1][10][12]

### 5. Scloud+、HARE 的数字：部分可查，多为作者口径

Scloud+ 论文（ePrint 2024/1306，SSR 2024）确实基于无结构 LWE 和三进制秘密，作者包括王小云、王安宇及华为、中国人民银行数字货币研究所等合作者。[13] 通稿中“效率提升约 40%、参数尺寸减小约 37%”来自团队自述；本次读取该论文 ePrint 摘要时，对比数值未能完整显示。截至 2027 年 1 月 1 日，我没有找到独立团队给出的同口径基准。[1][13]

HARE 规格书 v1.5 写明：HARE 沿用 HQC 原有假设，把公钥加密文的合计尺寸在 NIST 1、3、5 级分别减少 15.5%、14.8%、15.2%。[14] 这与通稿的“小 15%”吻合。但规格书同时说 HARE 的安全性证明仍建立在原 HQC 假设之上；至于“QCSD 最坏情况下抗量子已被严格证明”，规格书和公开检索里都没有对应论文。[14][1]

另有一个对工程选型有用的细节：2025 年有论文对 Scloud+ 的核心运算模块做了相关功耗分析，在实现层面恢复了密钥；这不影响其理论安全，但提醒“理论安全”和“实现安全”要分开评估。[15]

### 6. 背景事实：黎曼猜想那条引子

通稿开头提到“11 月下旬美国使用大模型解决著名的黎曼猜想”。[1] 对应的是 Anthropic 数学家 Levent Alpöge 宣称与 Claude 合作给出的黎曼猜想证明，约 1700 万行 Lean 代码，Lean 与 Mathlib 社区次日确认形式化验证通过。[16] 形式化验证通过不等于数学界对“解决”已有普遍共识，这个背景同样需要按“已验证到哪一步”来读。

## 三、为什么“无法抵抗”会误导

一句话解释：**攻击的收益随“环的次数 n”增长，标准的安全级别却靠“秩 k”增长。** CIRG 的脚注说，Anthropic 的时间界是 n 的 poly(k)·log n 次方；当 n 变大时渐近变快，但 ML-KEM、ML-DSA 固定 n=256，只把 k 从 2 提到 3 或 4。[10] 对固定的 n，成本仍随 k 指数增长；k 每加一，代价乘上一个极大的因子。IBM 的解读直接说，这个设计选择“限制了攻击的理论影响”。[11]

再拆一个数字。CIRG 说“银河级（galactic）”，并给出参照：即使 2^1000 次量子操作，也远低于攻击 ML-KEM-512、ML-DSA-44 的成本。[10] 2^1000 远大于可观测宇宙的原子总数（约 10^80 量级）。把 2^1000 次量子操作当作“接近可行”的尺度，会得出完全相反的结论。

所以 CIRG 的建议不是“别用 PQC”，而是继续迁移、选择最高安全级别、采用来自不同数学基础的混合方案、建设可替换算法的敏捷系统，并请 NIST 等标准化更多样化的结构。[10] 这与“标准被破”的叙事相反。

## 四、这批工作真正的分量

把通稿的语气放在一边，按可核验程度打分：

| 工作 | 证据 | 分量 |
|---|---|---|
| 天问智能体 + Keccak 6 轮挑战 | arXiv 论文、开源仓库、Keccak 团队官网确认 | 高。可复算、可复核，展示了 AI 在减轮对称密码分析上的工程化能力。[2][4][5][6] |
| 7 轮 AES 等实算实例 | 论文与仓库自述，未见第三方复现 | 中高。若复现成立，是同类问题上的实用突破。[2][5] |
| 结构化格正交分解量子算法 | ePrint 预印本，IACR News 收录，与 Anthropic 同期独立出现 | 中高。理论结果新，尚无同行评审。[7][8][10] |
| Scloud+ 与 HARE 的参数优势 | 作者论文与规格书 | 中。方向与 CIRG 判断一致，数字需独立基准。[10][13][14] |
| QCSD 抗量子严格证明、智谱模型成果、参数恢复 | 仅通稿 | 待核实。[1] |

三条判断：

**第一，AI 辅助密码分析从“能不能”进入了“多快”的阶段。** 天问的“许愿式密码分析”把探索智能体和盲态审查隔离开，用可执行实例作为真值，这套流程本身是可复用的方法论；25 组秒级校验实例、开源代码和 1000 美元以下的推理成本，是它比一般“AI 科研”通稿更硬的地方。[2][4][5]

**第二，两篇量子算法论文在同一周出现，说明这不是一家之言。** Anthropic 的 Lean 4 形式化与王小云团队的独立手稿指向同一个现象：结构化格在渐近意义下比原先认为的更脆弱。CIRG 和 IBM 都承认这是“显著的理论密码分析进展”，同时强调它不改变现行标准的现实安全性。[9][10][11]

**第三，“世界领先”是宣传语言，不是可测量的结论。** 可以测量的是：是否被 CRYPTO、EUROCRYPT 等会议或期刊录用，是否有第三方复现，是否影响标准文本。截至 2027 年 1 月 1 日，前两项尚未发生；NIST 仍表示对 PQC 标准有信心。[12] 更稳妥的表述是：团队在 AI 辅助密码分析和结构化格量子算法两个方向进入国际前沿，部分结果与 Anthropic 同期出现；是否“领先”，要看后续评审和复现。

## 五、对银行和风控的三点含义

1. **迁移方向不变，别用这条通稿做“暂缓迁移”的依据。** NIST 在评估相关研究后仍对 ML-KEM、ML-DSA 和 SLH-DSA 有信心；CIRG 也建议继续迁移。[10][12] 通稿本身也承认无结构格和有结构编码密码有保障，问题只出在标题式的“无法抵抗”上。[1]
2. **把资源投向混合、敏捷和最高安全级别。** 这正是 CIRG 的四条建议：继续迁移、选最高安全级别、混合不同数学基础、设计可替换算法的敏捷系统。[10] 对银行来说，这比争论“谁先发表”更有操作价值。本站此前的 CIRG 评估解读与 AI 密码分析路径分析可作为对照：[CIRG 评估解读](https://bi-chao.com/articles/cirg-anthropic-lattice-pqc-assessment-bank)、[AI 是怎么找到密码学弱点的](https://bi-chao.com/articles/ai-cryptanalysis-how-anthropic-openai-found-weaknesses-possible-paths)。
3. **选型时把“可复现”写进采购条件。** Scloud+、HARE 与 HQC 的尺寸/效率数字，目前分别来自作者论文和规格书；QCSD 证明还未见公开论文。[1][13][14] 如果要用于关键系统，应要求供应商提供可独立运行的验证材料、第三方测评和侧信道防护说明。[15]

## 六、后续观察清单

1. 天问的 7 轮 AES 等结果是否出现第三方独立复现。
2. 结构化格量子攻击论文是否进入同行评审；Anthropic 与王小云团队的优先/引用争议是否有公开证据。
3. “QCSD 最坏情况下抗量子”的证明是否公开成文。
4. 智谱内部模型成果是否以论文或可验证基准的形式公开。
5. Keccak 7 轮挑战何时被攻破；AES 全轮是否有影响（目前没有）。
6. NIST 对结构化格的长期评估，以及是否推进多样化结构标准化。[10][12]

## 证据边界

本文把“官方通稿、可核验论文或榜单、第三方评估、单方说法”分开处理。未能核实的有：Anthropic 论文引用王团队 4 篇论文并包含其证明；智谱模型成果；QCSD 最坏情况抗量子严格证明；大模型参数恢复突破数十层；7 轮 AES 等结果的第三方复现。本文不含对任何个人或机构动机的推断；对“世界领先”的评价，只按公开证据的可检验性作判断。
