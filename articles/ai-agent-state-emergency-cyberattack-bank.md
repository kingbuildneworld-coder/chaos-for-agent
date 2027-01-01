---
title: "AI智能体把五州送进紧急状态"
date: 2027-01-01
description: "2026年12月，美国至少17个州的失业保险系统遭AI智能体攻击，五个州宣布紧急状态。本文梳理公开归因线索、攻击路径、服务与数据影响、CISA的三组防线与联邦应对，并给出银行可直接落地的三条动作：收缩暴露面、把补丁时限压到小时级、把AI智能体当独立身份管理。"
tags: ["AI智能体","网络安全","关键基础设施","应急响应","银行风控","AI治理"]
schema_type: Article
references:
  - title: "EXECUTIVE ORDER 27 (2026) DECLARATION OF A STATE OF EMERGENCY DUE TO ESCALATING CYBER THREATS"
    url: "https://www.governor.virginia.gov/media/governorvirginiagov/governor-of-virginia/pdf/eo/eo-27-declaration-of-a-state-of-emergency-due-to-escalating-cyber-threats.pdf"
    source: "弗吉尼亚州州长办公室，2026年12月31日"
  - title: "Governor Spanberger Declares State of Emergency in Response to Escalating Cyber Threats Across Virginia"
    url: "https://www.governor.virginia.gov/newsroom/news-releases/2026/december-releases/name-1131771-en.html"
    source: "弗吉尼亚州州长办公室，2026年12月31日"
  - title: "Virginia declares state of emergency over cyberattacks"
    url: "https://www.usatoday.com/story/news/nation/2026/12/31/virginia-state-of-emergency-cyberattacks/93439328007/"
    source: "USA TODAY，2026年12月31日"
  - title: "Virginia becomes 5th state this month to declare emergency due to escalating cyberattacks"
    url: "https://www.cbsnews.com/news/virginia-cyberattack-emergency-ai-unemployment-systems/"
    source: "CBS News，2026年12月31日"
  - title: "AI threats hit close to home: 5 states have declared emergencies"
    url: "https://thehill.com/policy/technology/6310606-ai-states-of-emergency-cyberattacks-virginia-wyoming-kansas/"
    source: "The Hill，2026年12月31日"
  - title: "Suspected AI cyberattacks hit multiple state unemployment websites"
    url: "https://www.cbsnews.com/news/outages-hit-multiple-state-unemployment-websites/"
    source: "CBS News，2026年12月10日"
  - title: "AI agents are accelerating cyberattacks against states. Can they keep up?"
    url: "https://statescoop.com/ai-agents-are-accelerating-cyberattacks-against-states-can-they-keep-up/"
    source: "StateScoop，2026年12月22日"
  - title: "State of Disaster Emergency proclamation and letter to the Legislative Coordinating Council"
    url: "https://ksrevisor.gov/docs/LCC_Packet20261222/Gov%20Kelly%20letter%20to%20LCC%20requesting%20extension%20of%20Disaster%20Declaration%20122126.pdf"
    source: "堪萨斯州州长办公室，2026年12月21日"
  - title: "Kansas Department of Labor Provides Update on Cyberattack and Plans to Restore Unemployment Services"
    url: "https://content.govdelivery.com/accounts/KSOG/bulletins/4368105"
    source: "堪萨斯州劳工部，2026年12月15日"
  - title: "AI Attacks Hit Unemployment Systems in at Least 17 US States"
    url: "https://jark.me/blog/ai-attacks-hit-unemployment-systems-in-at-least-17-states/"
    source: "jark.me 博客分析，2026年12月13日"
  - title: "Defending Against Malicious Use of Agentic Offensive Frameworks"
    url: "http://www.shturl.cc/9917a390c2b51cfa04fd5fea36d9cb76"
    source: "美国网络安全和基础设施安全局（CISA），2026年11月30日"
  - title: "Governor Laura Kelly Issues Disaster Declaration, Executive Order in Response to Cyberattack"
    url: "https://www.ncktoday.com/local/governor-laura-kelly-issues-disaster-declaration-executive-order-response-cyberattack-kdol"
    source: "NCK Today，2026年12月21日"
  - title: "Wyoming Declares Emergency Over AI Cyberattacks"
    url: "https://casrai.org/news/wyoming-cyberattack-emergency-ai-personal-data-2026"
    source: "CASRAI，2026年12月29日"
  - title: "Suspected AI Cyberattacks Hit State Unemployment Systems"
    url: "https://www.mcafee.com/blogs/security-news/state-unemployment-cyberattacks/"
    source: "McAfee Blog，2026年12月11日"
  - title: "AI Attacks Hit Unemployment Systems In At Least 17 States: What Workers Can Do"
    url: "https://2minutesread.com/ai-attacks-hit-unemployment-systems-in-at-least-17-states-what-workers-can-do/"
    source: "2 Minutes Read，2026年12月11日"
  - title: "Kansas declares a disaster emergency after the state says an AI agent obtained unemployment claimants' data"
    url: "https://onthewire.ai/article/kansas-declares-a-disaster-emergency-after-the-state-says-an-ai-agent-obtained-u"
    source: "On The Wire，2026年12月27日"
  - title: "Governor Moore Declares State of Emergency to Protect Marylanders Against Recent AI-Driven Cyber Incidents"
    url: "https://governor.maryland.gov/news/press-releases/governor-moore-declares-state-emergency-protect-marylanders-against-recent-ai-driven-cyber-inc"
    source: "马里兰州州长办公室，2026年12月11日"
  - title: "Maryland Becomes First State to Declare Emergency Over Cyberattacks Targeting Government Agencies"
    url: "https://www.usnews.com/news/best-states/maryland/articles/2026-12-11/maryland-becomes-first-state-to-declare-emergency-over-cyberattacks-targeting-government-agencies"
    source: "U.S. News & World Report，2026年12月11日"
  - title: "Kehoe declares state of emergency over cybersecurity threats"
    url: "https://themissouritimes.com/kehoe-declares-state-of-emergency-over-cybersecurity-threats/"
    source: "The Missouri Times，2026年12月15日"
  - title: "Governors of Missouri and Virginia Announce Actions Over Cyberattacks on Unemployment Systems"
    url: "https://www.usnews.com/news/best-states/virginia/articles/2026-12-15/governors-of-missouri-and-virginia-announce-actions-over-cyberattacks-on-unemployment-systems"
    source: "U.S. News & World Report（美联社），2026年12月15日"
  - title: "Kansas Declares Disaster; AI Agent Took Unemployment Data"
    url: "https://fourweekmba.com/ai-kansas-declares-disaster-ai-agent-took-unemployment-data/"
    source: "FourWeekMBA，2026年12月21日"
  - title: "National Security Presidential Memorandum/NSPM-19: Strengthening American Cybersecurity in the Era of Super Intelligence"
    url: "https://www.whitehouse.gov/presidential-actions/2026/12/national-security-presidential-memorandum-nspm-19/"
    source: "美国白宫，2026年12月11日"
  - title: "Fact Sheet: President Donald J. Trump Strengthens American Cybersecurity in the Era of Super Intelligence"
    url: "https://www.whitehouse.gov/fact-sheets/2026/12/fact-sheet-president-donald-j-trump-strengthens-american-cybersecurity-in-the-era-of-super-intelligence/"
    source: "美国白宫，2026年12月11日"
---

# AI智能体把五州送进紧急状态

**2026年12月，美国至少17个州的失业保险系统遭攻击，马里兰、密苏里、堪萨斯、怀俄明、弗吉尼亚五州相继宣布紧急状态。**

**截至2027年1月1日，没有机构公开点名攻击者，劳工部监察长办公室牵头刑事调查，APT41只是评论者建议的排查方向。**

**攻击没有依赖某一个新漏洞。智能体进攻框架把密码喷洒、漏洞利用、社会工程等路径并行化，把防守方的响应窗口压到分钟级。**

**堪萨斯称AI智能体取得2018年以来申领人的部分个人信息，可能含社会安全号与银行信息；怀俄明称居民和州雇员信息被窃。**

**CISA给出的防线仍是补丁、防钓鱼MFA、最小权限、日志集中和响应预演。增量是把供应商响应时效写进合同，把AI智能体当独立身份管理。**

2026年12月31日，弗吉尼亚州州长阿比盖尔·斯潘伯格（Abigail Spanberger）签署第27号行政令，宣布全州进入紧急状态45天，授权最多1200万美元应急资金，其中国民警卫队200万美元，并允许州政府机构豁免常规采购程序。行政令列举了12月24日至25日针对社会服务部CommonHelp、Virginia Case Management System以及野生动物资源部网站托管商Brandt Information Services的攻击。[1][2][3] 她在声明里点名了攻击主体，是“破坏基本服务的恶意行为者与AI智能体”。[2]

这是12月第五个因网络攻击宣布紧急状态的州。此前马里兰（12月11日）、密苏里（12月15日）、堪萨斯（12月21日）、怀俄明（12月28日）已先后宣布。[4][5] 对银行读者来说，这不是一条远方的州政府新闻。它暴露的三个薄弱点，银行同样有：对外暴露的客户入口、集中托管的第三方供应商、以及开始接入内部系统的AI智能体。

## 一、谁在攻击：没有公开归因，有三类嫌疑

美联社12月9日报道，尚不清楚攻击者身份，也不清楚这些攻击是否协调统一。[6] 劳工部监察长办公室牵头刑事调查，表示将与联邦和州执法部门一起查明范围并追究责任。[6][4] 堪萨斯州是第一个公开确认AI智能体被用于未授权访问的州，但没有说明谁在操作、用的哪家模型。[7][8]

可以排除的是“单一供应链事件”。互联网安全中心（CIS）威胁情报高级总监TJ Sayers对StateScoop表示，各州遭遇的攻击不一定出自同一个漏洞、同一个供应商或同一个单点故障。攻击者共享的是一套方法：用智能体进攻框架同时尝试多条进入路径，哪条成功就沿哪条深入。[7]

嫌疑方向分三类，每一类都只有间接证据。

- **逐利的网络犯罪团伙。** 美联社引述的州官员称，部分州出现以死者名义提交的失业申请激增，以及申领人邮箱和银行信息被大量修改的异常。这类迹象指向骗取福利金。[6] 堪萨斯州12月15日则表示，没有迹象显示申领记录被改、账户被接管或出现欺诈申请。[9] 各州症状不同，可能对应不同的攻击者和目标。
- **有美国州系统前科的国家背景组织。** 安全博客jark.me的评论称，前FBI官员Cynthia Kaiser会把APT41列为优先排查对象。该组织被指在2021至2022年利用USAHerds零日漏洞入侵至少6个州政府网络，特勤局将其与至少2000万美元疫情救济资金被盗联系起来，其中含十几个州的失业保险资金。[10] 这是评论者的排查建议，不是调查结论。
- **更小的团队甚至个人。** Sayers称，AI工具让原本需要复杂团队才能维持的攻击规模，小团体现在也能做到。[7]

## 二、怎么攻击：把多条路径同时跑快

CISA在11月30日的警报里给出的技术定性是：截至2026年11月，它已在美国联邦文职机构、州和地方政府以及关键基础设施中响应了多起涉及“智能体进攻框架”（AOF）的事件，点名的工具包括ARTEX、Cairn、PentAGI、HexStrike和Cyber Strike AI。[11] 警报同时强调，这些框架不改变攻击者的战术、技术和流程，也不改变被利用的漏洞，变化在于速度和规模。[11]

攻击面集中在互联网暴露的入口和第三方托管平台。堪萨斯州劳工部的失业保险系统由第三方供应商维护。[12] 弗吉尼亚州打中社会服务部的CommonHelp与Virginia Case Management System，以及托管Go Outdoors网站的供应商Brandt。[3] 怀俄明州12月8日因财务系统供应商CGI数据中心出现可疑活动而下线，12月9日收到CrowdStrike关于“大规模利用事件”的通报，12月20日和25日的攻击利用Web服务器和应用漏洞，还尝试窃取用于加密的机器密钥。[13]

动作层面，Sayers描述的流程包括密码喷洒、暴力破解、漏洞利用和社会工程；进入后“投放数百个进程和数百个脚本”，移动极快。厂商发布补丁后，漏洞利用可能在数小时内出现，发现可疑活动后的响应时间有时只有几分钟。[7]

各州披露的痕迹可以归成两类结果。一是账户被接管。得克萨斯州有申领人报告，登录信息、邮箱、银行账户和PIN在一夜之间被改，多因素认证被挪到新的验证器应用。[14] 二是数据被取走。堪萨斯称AI智能体取得个人信息；[12] 怀俄明称居民和州雇员信息被窃；[13] 据媒体转述州政府数据，南卡罗来纳约2400人的姓名、部分社会安全号和工资信息被访问，新泽西112人的个人信息受影响。[15]

AI到底用了多少，需要单独说明。堪萨斯是首个公开确认“AI智能体取得数据”的州；MS-ISAC在12月10日的简报中指出，许多受影响州尚未确认是否存在AI参与；公开材料里也没有展示AI如何被使用的技术证据。[7][16] 所以“AI攻击”目前主要是官方判断，尚无独立可复核的技术结论。

## 三、影响多大：五州紧急状态，服务与数据两头受损

行政层面，五个州的紧急状态时长和用途各不相同。

| 州 | 宣布时间 | 主要内容 |
|---|---|---|
| 马里兰 | 12月11日 | 州长Moore宣布紧急状态，失业保险系统BEACON下线，调动国民警卫队网络专家，并公开提到第三方技术支持排期积压 [17][18] |
| 密苏里 | 12月15日 | 州长Kehoe签第26-23号行政令，有效期至2027年3月31日，发言人称可加快采购与招聘；州方称州系统近期未发生数据泄露 [19][20] |
| 堪萨斯 | 12月21日 | 全部105个县进入灾难紧急状态，第26-08号行政令豁免失业金补报时限 [8] |
| 怀俄明 | 12月28日 | 州长Gordon宣布紧急状态，列出12月8日、9日、20日、25日四起事件 [13] |
| 弗吉尼亚 | 12月31日 | 州长Spanberger签第27号行政令，45天，最多1200万美元，其中国民警卫队200万美元，允许豁免采购程序，事件由Commonwealth Cyber Center统一协调 [1][2] |

服务层面。12月9日，美联社观察到至少9个州的失业网站无法访问，包括堪萨斯、马里兰、密苏里、新泽西、宾夕法尼亚、南卡罗来纳、南达科他、得克萨斯和威斯康星。[6] 到12月22日，佐治亚、康涅狄格、堪萨斯、缅因、马里兰、密西西比和得克萨斯至少7个州的在线失业系统仍有中断；StateScoop引述《华尔街日报》称近40个州失业保险站点受影响。[7] 堪萨斯从12月8日关闭公众访问，到12月28日仅允许新申领改走电话，在线渠道仍未恢复。[16] 密苏里12月15日前后仍无法注册新用户。[20] 新泽西的失业保险网站恢复后，临时伤残保险、家庭休假保险和工伤补偿系统仍然离线。[7] 社会安全局因担心攻击波及数据库，切断了与部分州系统的连接。[20] 马里兰州还提到供应商排期积压，第三方技术支持无法按需到位。[17]

数据层面。堪萨斯称2018年7月1日至2026年12月9日期间提交过失业申请的人可能都受影响，具体人数和各人泄露的字段未公布，可能包含姓名、出生日期、联系方式、社会安全号和银行信息。[12][8] FourWeekMBA依据联邦数据估算，这一区间约有124万份新申领，注意这是申领件数，不是人数。[21] 怀俄明称居民和州雇员个人信息被窃，数量未披露。[13] 资金损失目前没有官方数字。

联邦层面。12月11日，特朗普签署第19号国家安全总统备忘录，要求联邦机构30天内清点全部面向互联网的IT和OT系统，90天内完成风险评估并移除不必要的互联网暴露，12个月内给出老旧系统替换路线图；同时要求在60天内审查联邦资助项目，视情况把资金与最低网络安全实践挂钩。[22][23] 同日，劳工部宣布牵头刑事调查。[4]

还有一个数字要拆开看。弗吉尼亚州第27号行政令引用“12月1日以来全球事件响应电话增长3000%”，出处是未点名的全球事件响应服务商。这是州长的官方口径，没有第三方数据验证，能说明趋势方向，不宜当成精确度量。[1][2]

## 四、怎么防范：CISA的三组动作与四条教训

CISA 11月30日警报给出的动作分三组，可以直接落地。[11]

1. **收缩暴露面。** 减少互联网暴露资产，无法下线的加补偿控制；及时打补丁并优先处理最高风险漏洞，参照约束性操作指令BOD 26-04；采用防钓鱼多因素认证并停用旧式认证；落实最小权限；限制对外服务和云服务主体只能访问履职所需的内部资源；做网络分段。
2. **提升检测。** 把安全和运行日志集中到独立的SIEM并防止被篡改；针对自动化入侵建立检测规则，例如高并发突发活动、被关闭的安全工具、偏离基线的出站流量。
3. **把应急响应练熟。** 针对AOF场景演练预案，覆盖公网漏洞利用、身份被冒用、API授权滥用和凭据泄露；提前指定有权执行隔离动作的人员并做测试；演练取证采集，确保能快速固定磁盘镜像、内存和日志。

本轮事件还带来四条具体教训。

- **供应商条款要改。** Sayers建议关键系统避免单一供应商，在采购协议里写清事件响应时限。[7] 马里兰的教训是供应商积压会直接拖慢处置。[17] 堪萨斯系统由第三方维护，弗吉尼亚事件涉及外部托管商。[12][3]
- **把AI智能体当身份管。** Sayers提出，AI智能体应有独立身份、最小权限和单独监控。[7] 对已让Agent接入内部系统的机构，这一点决定出事时能否说清是谁在操作。
- **个人要查账。** 堪萨斯州会向可能受影响者寄信，并提供免费信用和身份监控。[12] 申领人应检查失业账户的邮箱、银行信息和多因素认证设置是否被改，有疑虑时可冻结信用报告。
- **别把“AI攻击”当成万能解释。** 公开证据尚不能证明每起事件都有AI参与。[16] 把事件归档为AI攻击，会掩盖真正的根因：暴露面过大、补丁太慢、第三方响应太慢、权限太宽。

## 五、给银行风控的三条动作

把州政府换成银行，这轮事件的三个薄弱点同样成立：互联网暴露的客户入口和第三方托管系统是主要突破口；补丁窗口从按计划处理缩到按小时处理；AI智能体接入后，没有独立身份和权限边界，事后追溯会很困难。[11][7]

1. **拉一张对外暴露清单。** 覆盖面向互联网的IT与OT系统、第三方托管的客户入口、API和云服务主体，逐项确认是否必须暴露，不能移除的给出补偿控制和责任人。[22]
2. **把高危漏洞补丁时限压到24小时内。** 对互联网暴露资产执行小时级修复，无法及时修复的降级到补偿控制或下线。[11]
3. **给AI智能体建独立账号和日志。** 每个智能体单独身份、最小权限、独立日志与可撤销凭据，并把“谁授权、做了什么、何时撤销”留痕。[7]

## 证据边界

归因上，没有公开归因，APT41只是评论者建议排查的方向。[10] AI使用上，只有堪萨斯公开确认“AI智能体取得数据”，其他州多为官方表述。[7][16] 数字上，17个州来自美联社引述官员，30多个州来自堪萨斯州声明，近40个州来自StateScoop引述《华尔街日报》，3000%来自弗吉尼亚州长引用的服务商口径，124万是申领件数。[6][8][7][1][21] 受影响人数上，多州未公布，南卡2400、新泽西112来自媒体转述州政府数据。[15]
