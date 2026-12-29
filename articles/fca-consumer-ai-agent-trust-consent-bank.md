---
title: "FCA 消费者调查背后：银行面对客户智能体，授权与责任怎么分"
date: 2026-12-29
description: "12月29日英国FCA发布个人AI智能体消费者调查与提示：667名英国成年人中12%愿让智能体免逐笔确认投资100英镑，过半不接受智能体划转账户资金。本文解读意愿随自主权上升而衰减的信任梯度，梳理FCA关于授权边界、可撤销同意、限额与责任归属的预期，并落到银行接入消费者侧智能体的身份识别、同意管理、资金动作确认、欺诈防控与第三方协议控制清单。"
tags: ["FCA","AI智能体","消费者保护","授权管理","银行风控","智能体问责","开放银行","金融科技监管"]
schema_type: Article
references:
  - title: "AI Consumer Research（FCA 消费者研究报告 PDF）"
    url: "https://www.fca.org.uk/publication/external-research/ai-consumer-research.pdf"
    source: "英国金融行为监管局 FCA，2026年12月29日"
  - title: "Personal AI agents: good practice and areas for improvement"
    url: "https://www.fca.org.uk/publications/good-and-poor-practice/personal-ai-agents"
    source: "英国金融行为监管局 FCA，2026年11月30日"
  - title: "Our approach to agentic AI（FCA Agentic AI 监管框架）"
    url: "https://www.fca.org.uk/firms/innovation/ai-approach/agentic-ai"
    source: "英国金融行为监管局 FCA，2026年11月24日更新"
  - title: "UK watchdog tells consumers not to share bank details with AI agents（路透社）"
    url: "https://live.euronext.com/en/financial-news/uk-watchdog-tells-consumers-not-share-bank-details-ai-agents"
    source: "Reuters/Euronext，2026年12月29日"
  - title: "FCA consumers: people using personal AI agents survey"
    url: "https://www.the-independent.com/tech/fca-consumers-people-gen-z-b3109343.html"
    source: "The Independent，2026年12月29日"
  - title: "英国监管机构警示消费者勿向AI代理透露银行信息"
    url: "https://finance.sina.com.cn/stock/usstock/c/2026-12-29/doc-inkfurph9831331.shtml"
    source: "新浪财经/格隆汇，2026年12月29日"
  - title: "Personal AI agents: the FCA sets out what good practice looks like for financial institutions and providers"
    url: "https://www.freshfields.com/en/our-thinking/blogs/risk-and-compliance/personal-ai-agents-the-fca-sets-out-what-good-practice-looks-like-for-financial-102od7z"
    source: "Freshfields 律所解读，2026年12月4日"
  - title: "UK FCA good practice and areas for improvement on using personal AI agents"
    url: "https://finreg.aoshearman.com/uk-fca-good-practice-and-areas-for-improvement-on-using-personal-ai-agents"
    source: "A&O Shearman 律所解读，2026年11月30日"
---

# FCA 消费者调查背后：银行面对客户智能体，授权与责任怎么分

**2026年12月29日，英国 FCA 发布个人 AI 智能体消费者调查与安全提示；调查由 Attest 在12月访问667名英国成年人，场景为假设情形，并非真实交易。**

**数据呈现明显的信任梯度：12% 愿意让智能体免逐笔确认代为投资100英镑，而50% 不接受智能体在本人账户间转账，48% 不接受代付账单或向朋友转账；自主权越高，消费者接受度越低。**

**FCA 的核心提示是：向 AI 咨询与授予 AI 行动权限是两回事；授权前要查清可访问范围、设定明确限额，并理解哪些动作无需再次确认；不得把银行密码、登录信息、账单或个人文档交给智能体。**

**监管责任口径延续11月框架：受监管机构及其高级经理对智能体合规负责，使用第三方提供商不转移问责；同意须明确、可随时撤销，配套交易限额与停止授权的途径。**

**本次属于消费者教育与调查发布，并未出台新规则；样本为英国市场假设场景，不构成国内监管要求；涉及银行禁用智能体接入的报道来自路透转述，官方立场需以机构公告为准。**

## 一、12月29日 FCA 发布了什么

英国金融行为监管局（FCA）12月29日公布面向消费者的个人 AI 智能体研究，并同步发布使用提示。调查由调研机构 Attest 在12月开展，样本为667名英国成年人；题目围绕假设场景设计，受访者并未实际完成投资或转账，因此数据反映的是意愿与态度，不是真实交易行为或实际损失率。[1][4]

FCA 战略事务主管 Charlotte Clark 表示：“AI 智能体或许能让资金管理更轻松，但向 AI 寻求帮助与授予它行动权限之间存在很大区别。”她建议消费者在授权智能体行动前，查清它可以访问什么、设定清晰限制，并了解它在无需再次询问的情况下能够完成哪些动作，不要在资金事务上变成“被动乘客”。[4][6]

提示的操作要点包括：先把 AI 用于信息检索和产品比较；确认智能体能够访问哪些账户和信息；不要与智能体分享银行密码、登录信息、银行对账单或个人文档；优先通过受监管的开放银行等安全渠道共享信息，这类渠道在传递信息时不暴露账户密码。[1][4]

## 二、数据解读：意愿沿“自主权”逐级衰减

### 1. 调查披露的主要数据

根据路透社报道与 FCA 研究材料，本次调查的关键结果如下：[1][4][5]

1. **投资代操作意愿**：12% 的受访者愿意让个人智能体代为投资一笔假设的100英镑，且不必逐笔批准；其中8% 仅允许在自己设定的限额内操作，4% 既不预设限额也不要求批准。
2. **获批后执行意愿**：约19% 愿意在自己批准后，让智能体推荐并执行产品切换；18% 愿意让其完成购买。
3. **节省研究成本**：34% 的受访者把节省调研时间列为使用智能体的好处。
4. **资金划转接受度低**：50% 对智能体在本人不同账户之间划转资金感到不安；48% 不接受智能体代付账单或向朋友转账。
5. **使用人群集中于年轻人**：18—24岁人群中30% 表示已经使用过个人智能体，全体成年人的这一比例为16%。
6. **风险认知存在缺口**：32% 认为若智能体投资造成亏损，自己不会获得任何保护；18% 不清楚自己可以获得何种保护。FCA 说明，保护安排取决于具体情形和涉及的机构。

### 2. 信任梯度的三个层级

把这些数据按智能体介入程度排列，可以看到一条清晰的信任曲线：

| 层级 | 智能体角色 | 典型动作 | 消费者态度 |
|---|---|---|---|
| 信息层 | 检索、总结、比较 | 解释条款、比价、整理资料 | 接受度最高，主要是辅助使用 |
| 建议层 | 生成方案或推荐 | 产品比较建议、理财参考、风险提示 | 需消费者自行对照其他信息源验证 |
| 执行层 | 代为操作 | 切换产品、下单、投资、账户间转账、代付 | 自主权越高，接受度越低，资金类动作门槛最高 |

这条梯度对银行的含义是：**研究比价可以放权较多，决策建议必须保留人工判断，资金移动类动作则需要更高强度的确认、限额和可撤销设计。** 不能因为消费者愿意让智能体查资料，就推定其接受智能体动账户里的钱。[7][8]

### 3. 认知缺口提示保护预期需要前置沟通

近三分之一受访者预期亏损后没有保护，另有近两成不清楚保护安排；FCA 研究材料也指出，多数消费者无法准确识别：使用通用 AI 工具给出的建议并据此操作后，可能不存在正式的投诉或追偿路径。[1] 这意味着银行在接入智能体场景时，必须把“谁负责、出问题找谁、哪些保护适用、哪些不适用”在授权前讲清楚，而不是等损失发生后再解释。

## 三、监管口径：责任留在受监管机构，同意要可撤销

本次消费者提示并非孤立文件，其规则基础来自 FCA 11月发布的 Agentic AI 框架与个人智能体良好/不良实践示例。结合 FCA 页面及两家律所的公开解读，机构侧要求可以归纳为以下几点：[2][3][7][8]

1. **合规责任不随外包转移**：受监管机构无论自研还是依赖第三方提供商，对监管义务的合规责任仍留在机构及其高级经理；高级经理需采取合理步骤理解 AI 风险、保持有效监督，并确保治理、控制与升级安排与风险相匹配。
2. **先判断活动是否受监管**：提供商应评估智能体与客户银行账户的互动是否构成支付发起服务或账户信息服务，与消费者的互动是否构成受监管的投资建议；需要授权的活动应取得相应许可。产品能力演进后被纳入监管范围的，需持续复核。
3. **同意必须明确且可撤销**：智能体设计上应让消费者清楚了解允许其执行的事项，包括可访问的金融信息或账户、何时可无需额外批准而行动、何时需要再次同意，以及适用的时限；同意应明确、易于撤销，并设置适当交易限额和停止智能体、撤销授权的清晰途径；已在进行中的任务或交易如何处理，也应告知消费者。
4. **角色与责任写清楚**：智能体服务提供商与合作金融机构之间，各自提供什么、承担什么角色和责任需要明确；接入的合作机构也应具备相应授权和许可。
5. **防范操纵、网络与金融犯罪风险**：机构需评估智能体受系统信息误导或被恶意利用的网络风险，建立控制并持续测试；识别和缓解智能体被用于欺诈或其他金融犯罪的情形，监控异常或未授权的智能体行为。
6. **金融宣传合规**：机构需评估经智能体生成、选择、改编或转述的信息是否构成金融宣传，以及由谁发出或促成发出。

## 四、三点需要守住的口径边界

**第一，本次不是新规则。** FCA 发布的是消费者研究、使用提示和既有框架下的良好实践示例，适用的仍是现行原则导向、结果导向的监管框架，没有因本次调查新增专门法规。[3][7]

**第二，样本是英国市场的假设调查。** 667人的样本规模有限，比例数值应谨慎解读；场景为假设情形，不反映真实成交率、欺诈率或损失分布；本文参照其治理逻辑，不把英国市场态度直接等同于国内消费者行为。

**第三，银行禁用智能体接入的表述属媒体转述。** 报道称汇丰等英国银行禁止客户使用智能体登录账户或办理线上交易；二手资料提及汇丰12月16日声明不允许第三方 AI 智能体访问客户账户或在数字银行平台内交易，但该立场未在汇丰官网独立核验，引用时应以机构官方公告为准，不宜作为普遍行业规则陈述。[4][7]

## 五、银行落地：接入消费者侧智能体的七项控制

对照 FCA 预期与调查反映的信任梯度，银行在允许客户通过智能体接触账户或产品时，可以从以下七项着手。具体强度应与本地监管要求、业务规模和风险等级匹配。

1. **动作分级授权**：把智能体可执行的动作分为信息检索、建议生成、产品切换、投资下单、账户间划转、对外付款等层级；不同层级对应不同确认要求，资金移动类动作默认需要逐笔或限额内二次确认。
2. **同意全生命周期管理**：记录授权范围、可访问账户与数据、可自主执行的动作、限额、有效期和撤销时间；支持客户随时撤销授权，并明确撤销后进行中任务、待完成交易的处理方式；同意与撤销记录进入审计留痕。
3. **身份识别与安全通道**：识别当前对接的是客户本人还是其控制的智能体及其权限范围；不通过索取银行密码、登录凭证的方式接入；优先采用受监管的开放银行或令牌化授权通道，避免密码共享型集成。
4. **责任与保护预期前置告知**：在授权界面说明银行、智能体提供商各自角色，投诉、补偿、欺诈处置路径，以及通用 AI 建议可能不适用的保护范围；避免消费者误以为接入第三方智能体后银行承担全部兜底责任。
5. **限额与熔断控制**：为智能体设置单笔、单日累计交易限额和数据访问范围；保留人工接管、一键停用和异常会话冻结能力；高风险操作触发复核或拒绝。
6. **欺诈与异常行为监控**：监控智能体调用频率、工具组合、访问数据与交易行为的异常模式；针对提示注入、页面信息操纵、越权访问和代理绕过客户确认等情形设置控制并定期测试。
7. **第三方协议与准入**：评估提供商的授权资质、角色边界、数据使用、安全审计、事件通知、配合调查与退出安排；协议中明确责任划分、故障与损失处理，以及银行保留拒绝接入的权利。

## 六、对国内银行的参照与适配

FCA 框架与本次调查反映的问题，与国内银行正在推进的智能体治理方向一致：咨询建议与执行操作分离、人工终审与一票否决、智能体权限最小化、操作留痕和可追溯、第三方责任不外包。国内银行对照时，应以金融监管总局人工智能安全开发应用指导意见及本地消保、数据安全、个人信息保护、支付与开放银行相关规则为准，英国 FCA 的做法作为风险识别和控制设计的参照，而不是直接移植其合规义务。[2][3]

从培训和内部制度角度，可以重点强调两个判断：一是消费者对智能体的信任集中在“帮忙查”，对“替我动钱”保留明显戒备，银行产品设计不应跨越这条心理边界；二是智能体接入越深入，银行越需要把授权、限额、撤销、留痕、责任和监控做成可审计的内部控制，而不是把信任建立在客户对 AI 的主观接受度上。

## 七、结语

12月29日的 FCA 调查给出的信号很明确：个人智能体正在从信息工具走向代操作工具，消费者接受度随自主权上升而下降，资金类动作的信任门槛最高。监管框架已经把责任留在受监管机构一侧，要求同意清晰、限额明确、授权可撤销、异常可监控、责任可追溯。对银行而言，真正需要提前准备的不是是否允许智能体存在，而是在什么层级、什么限额、什么确认和留痕条件下允许它行动，以及出问题时责任与保护如何落到客户和机构身上。

## 参考资料

1. 英国金融行为监管局 FCA，AI Consumer Research（消费者研究报告），2026年12月29日，https://www.fca.org.uk/publication/external-research/ai-consumer-research.pdf
2. 英国金融行为监管局 FCA，Personal AI agents: good practice and areas for improvement，2026年11月30日，https://www.fca.org.uk/publications/good-and-poor-practice/personal-ai-agents
3. 英国金融行为监管局 FCA，Our approach to agentic AI，2026年11月24日更新，https://www.fca.org.uk/firms/innovation/ai-approach/agentic-ai
4. Reuters/Euronext，UK watchdog tells consumers not to share bank details with AI agents，2026年12月29日，https://live.euronext.com/en/financial-news/uk-watchdog-tells-consumers-not-share-bank-details-ai-agents
5. The Independent，FCA consumers: people using personal AI agents survey，2026年12月29日，https://www.the-independent.com/tech/fca-consumers-people-gen-z-b3109343.html
6. 新浪财经/格隆汇，英国监管机构警示消费者勿向AI代理透露银行信息，2026年12月29日，https://finance.sina.com.cn/stock/usstock/c/2026-12-29/doc-inkfurph9831331.shtml
7. Freshfields，Personal AI agents: the FCA sets out what good practice looks like for financial institutions and providers，2026年12月4日，https://www.freshfields.com/en/our-thinking/blogs/risk-and-compliance/personal-ai-agents-the-fca-sets-out-what-good-practice-looks-like-for-financial-102od7z
8. A&O Shearman，UK FCA good practice and areas for improvement on using personal AI agents，2026年11月30日，https://finreg.aoshearman.com/uk-fca-good-practice-and-areas-for-improvement-on-using-personal-ai-agents
