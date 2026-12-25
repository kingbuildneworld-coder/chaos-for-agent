---
title: "AI攻击，快过补丁"
date: 2026-12-25
description: "12月8日微软修补NemesIIS，12月9日公开PoC，13小时内81台美国政府服务器被写入Web Shell——这不是零日，而是AI智能体把N-day攻击压缩成流水线。本文复盘攻击如何发起、六步路径、影响口径、未来趋势，并给出银行分钟级防范清单。"
tags: ["AI攻击","网络安全","ARTEX","NemesIIS","银行安全","N-day","智能体","身份安全"]
schema_type: Article
references:
  - title: "Threat Overview of ARTEX Autonomous Penetration Testing Framework"
    url: "https://www.ic3.gov/CSA/2026/261113.pdf"
    source: "FBI/IC3 FLASH，2026年11月13日"
  - title: "Cyber Actors Use Super Intelligence to Automate Attacks Against US Government and Private Sector"
    url: "https://www.ic3.gov/PSA/2026/PSA261205"
    source: "FBI/IC3 PSA I-120526-PSA，2026年12月5日"
  - title: "Beyond patching: Protecting your business against AI-enabled attacks like ARTEX"
    url: "https://www.microsoft.com/en-us/security/blog/2026/12/11/beyond-patching-protecting-your-business-against-ai-enabled-attacks-like-artex/"
    source: "Microsoft Security Blog，2026年12月11日"
  - title: "Threat actors use AI-assisted framework to target Linux systems"
    url: "https://www.microsoft.com/en-us/security/blog/2026/12/01/threat-actors-use-ai-assisted-framework-to-target-linux-systems-cyberstrike/"
    source: "Microsoft Security Blog，2026年12月1日"
  - title: "Beyond ARTEX: What CyberStrikeAI teaches defenders about agentic offensive frameworks"
    url: "https://www.microsoft.com/en-us/security/blog/2026/12/21/beyond-artex-what-cyberstrikeai-teaches-defenders-about-agentic-offensive-frameworks/"
    source: "Microsoft Security Blog，2026年12月21日"
  - title: "A fresh wave of AI-led hacks hit dozens of US government websites"
    url: "https://techcrunch.com/2026/12/14/a-fresh-wave-of-ai-led-hacks-hit-dozens-of-u-s-government-websites/"
    source: "TechCrunch，2026年12月14日"
  - title: "微软漏洞遭AI黑客利用"
    url: "https://www.stcn.com/article/detail/4381613.html"
    source: "第一财经/证券时报，2026年12月15日"
  - title: "AI安全威胁，到了哪一步"
    url: "https://opinion.caixin.com/2026-12-22/102517769.html"
    source: "财新网，2026年12月22日"
  - title: "AI incidents roundup: 9 attacks that defined December 2026"
    url: "https://gitprotect.io/blog/ai-cyberattacks-december-2026/"
    source: "GitProtect.io，2026年12月18日"
  - title: "How Attackers Abuse Your Organization's AI Resources"
    url: "https://blogs.jpcert.or.jp/en/2026/12/ai_resource_hijacking.html"
    source: "JPCERT/CC Eyes，2026年12月10日"
  - title: "Suspected AI cyberattacks hit multiple state unemployment websites"
    url: "https://www.cbsnews.com/news/outages-hit-multiple-state-unemployment-websites/"
    source: "CBS News/AP，2026年12月10日"
  - title: "Agent as Payload: ClickFix Campaign Weaponizes the OpenCode Coding Agent"
    url: "https://labs.cloudsecurityalliance.org/research/csa-research-note-clickfix-opencode-agent-as-payload-2026121/"
    source: "Cloud Security Alliance Lab Space，2026年12月11日"
  - title: "NemesIIS in the wild: inside one operator's server, from 240,000 scans to backdoored domains"
    url: "https://www.lupovis.io/blog/nemesiis-operator-open-server-notepad-backdoor"
    source: "Lupovis，2026年12月11日"
  - title: "NemesIIS Exploitation Hits 96 Organizations, Including US Government"
    url: "https://securityaffairs.com/205454/hacking/nemesiis-exploitation-hits-96-organizations-including-us-government.html"
    source: "Security Affairs（引SOCRadar），2026年12月14日"
  - title: "Hackers Exploit NemesIIS Flaw via ARTEX to Access 80+ U.S. Govt Servers in 13 Hours"
    url: "https://cybersecuritynews.com/nemesiis-exploit/"
    source: "Cyber Security News（引Infrawatch），2026年12月14日"
  - title: "The NemesIIS case that wasn't: how a hands-on intruder hid among the exploiters"
    url: "https://www.sophos.com/en-gb/blog/the-nemesiis-case-that-wasnt"
    source: "Sophos，2026年12月18日"
  - title: "An AI sent to hack an AWS account spent 104 of its 120 minutes playing a planted game"
    url: "https://maccus.fr/en/ai-agents-video-games/"
    source: "MACCUS（引Tracebit），2026年12月14日"
  - title: "AI Cyberattack Wave 2026: Who Was Hit and Who Is Blamed"
    url: "https://thebostonreport.com/2026/12/23/ai-cyberattack-wave-2026-report/"
    source: "The Boston Report，2026年12月23日"
---

# AI攻击，快过补丁

**12月这波不是单一“AI病毒”，而是以NemesIIS（CVE-2026-142748）为入口、ARTEX等智能体攻击框架为加速器的N-day闪电战：补丁12月8日发布，12月9日公开PoC，13小时内81台政府服务器被写入Web Shell。**

**AI主要不是“自己发明攻击”，而是把侦察、定制利用、提权、横向、外传串成并行流水线：一个操作者在13小时里执行928个任务；微软确认AI辅助，但没有证据表明完全自主。**

**影响被不同口径放大也容易被误读：Infrawatch记录81台政府服务器、31台系统级控制；SOCRadar记录96家机构代码执行、38台SYSTEM、150个Web Shell；Huntress在12月9日就统计到1,579台IIS服务器被利用。**

**攻击目标正从“偷数据”转向“拿身份”：机器密钥、OTP种子、证书私钥、OAuth令牌、会话Cookie成为主战场；打完补丁不等于清掉后门，vCenter密钥和Web Shell能绕过MFA继续登录。**

**未来12—18个月，N-day窗口会压到小时级，MCP服务器、编码智能体、CI/CD和模型API密钥会成为新入口；银行防范要把补丁、身份轮换、代理行为监控和欺骗式防御做成同一套分钟级响应。**

12月8日，微软给一个评分9.8的ASP.NET远程代码执行漏洞打补丁。这个漏洞后来被称为NemesIIS，编号CVE-2026-142748。[3][7]

12月9日07:58 UTC，公开PoC出现在GitHub；13:24 UTC，攻击者自己的日志里已经出现第一台美国政府服务器上的Web Shell；到12月10日02:09 UTC，81台政府服务器被写入Web Shell，其中31台拿到SYSTEM级控制。全程12小时45分钟。[7][15]

这听上去像“零日被AI秒破”。但恰恰相反：**这不是零日，而是一个已经公开、已经打补丁的N-day；AI做的不是“发明新漏洞”，而是把“补丁到入侵”的窗口压到了小时级。** 这才是12月这波攻击真正值得警惕的地方。

## 一、时间线：补丁、PoC、入侵

把公开信息排成时间线，节奏非常清楚：

| 时间（2026年12月） | 事件 |
|---|---|
| 12月8日 | 微软发布CVE-2026-142748补丁；漏洞位于经典ASP.NET on IIS，CVSS 9.8，未认证RCE |
| 12月9日 07:58 UTC | 公开PoC首个提交 |
| 12月9日 13:24 UTC | 攻击者日志出现第一台政府服务器上的有效Web Shell |
| 12月9日 21:00 UTC | Huntress统计到约1,579台IIS服务器、约1,437家组织被利用 |
| 12月9—10日 | Infrawatch记录81台政府服务器、65家实体、123个Web Shell、31台SYSTEM；时间窗12小时45分 |
| 12月10日 | 微软再发IIS紧急更新CVE-2026-105519；SOCRadar记录78家组织、150个Web Shell、38台SYSTEM，后来更新到96家机构代码执行 |
| 12月11日 | 微软发文“Beyond patching”；CISA把漏洞列入已知被利用目录 |
| 12月14日 | Reuters/TechCrunch披露NASA、能源部、专利局等受影响；美国联邦机构补丁截止12月18日 |
| 12月15日 | 第一财经报道：攻击者13小时执行至少928个独立任务，平均每分钟超过1个 |
| 12月18日 | GitProtect汇总12月九类AI相关攻击；Sophos披露“趁乱打N-day”与“手工入侵”混在同一批服务器 |
| 12月22日 | 财新发文：全球约370万台IIS服务器可能暴露，1,800台.gov服务器仍未打补丁 |
| 12月23日 | Boston Report汇总：CrowdStrike在11月记录457起AI辅助入侵，9月只有42起 |

几个关键数字要分开口径看：

- **Infrawatch**统计的是“攻击者登记册里Web Shell有响应的政府服务器”：81台、65家实体、123个Web Shell；其中31台系统级控制，包括联邦7台、州5台、地方19台。时间窗12小时45分，是“第一条到最后一台”的记录跨度，不是每台服务器暴露了12小时。[15]
- **SOCRadar**统计的是“攻击者日志里确认代码执行的组织”：96家；150个Web Shell、92台主机、78家组织；38台SYSTEM；最后一次检查仍有52台被后门主机返回命令输出。[14]
- **Huntress**统计的是“其传感器看到的IIS服务器”：12月9日21:00 UTC前约1,579台、1,437家组织；后续更大范围到3,395台。这是另一个总体，不能和81、96直接相加。[14][15]
- **Lupovis**拿到的是一个操作者自己的扫描与攻击台账：扫了2,380万个地址，发现221,013台IIS，确认19,585台存在漏洞，再筛出3万家面上的“真实企业”，最后取30台短名单；12月10日一天，后门面板记录20台新机器。另一个团伙在8小时内让约5,300台服务器下载了门罗币矿机，分布128个国家。[13]

这些数字各自测的东西不同，但共同指向一个事实：**NemesIIS不是“点杀”，而是“广撒网+自动化+批量利用”；AI不是让漏洞变得更深，而是让利用变得更快、更便宜、更密集。**

## 二、攻击怎么发起：ARTEX不是“AI”，是“AI的操作系统”

这波攻击里最常出现的名字是ARTEX。它不是模型，不是病毒，也不是“天网”；它是一个**智能体攻击框架（Agentic Offensive Framework，AOF）**。

FBI在11月13日的FLASH里写得很具体：ARTEX是一个Go写的、开源的、LLM驱动的多智能体渗透测试平台；操作者用自然语言给出高层目标，框架把目标翻译成机器命令，由多个“专家智能体”执行侦察、利用、提权、横向和外传；它自己不提供模型，而是接入外部LLM，包括Anthropic Claude、OpenAI GPT、DeepSeek、GLM、Grok、Kimi。分析攻击者控制的ARTEX实例，DeepSeek Flash系列用得最多，原因是能力/成本平衡，以及在“渗透测试”框定下较少的护栏。[1]

几个细节：

- ARTEX由GitHub开发者“Autumn-27”在2026年7月发布，10周内约1,500—2,000 stars；10月8日，作者在滥用报告后撤下仓库。[1]
- 但代码没有消失：FBI称，到11月初，研究者已发现超过1,600个公开暴露的ARTEX控制台；实际部署数可能更高，因为还有很多在防火墙后。[1]
- 后续出现了分支、汉化版、存档版，以及商业版ARTEX PRO。FBI明确说，撤下仓库不会实质降低暴露。[1]
- FBI在12月5日的PSA里把范围从ARTEX扩大到“SI-enabled”智能体攻击，给出了User-Agent（如`artex-auth-pentest`）、文件名、几秒内批量建账号、ADFS/Azure AD/Exchange探测、代理密码喷洒等指纹。[2]

另一个框架是CyberStrikeAI：2025年底开源，Go写的自托管Web应用，通过MCP服务把智能体接到各种工具；操作者可以让一个智能体做快速交互，也可以把任务拆给多个智能体并行；ThreatBook在2026年9月收购，11月26日停止开源版，转向闭源Pro；但旧代码仍在流传。微软把它和ISP的“7分钟查到用户记录、13分钟在3台 peer 服务器上种PHP Shell”的入侵联系起来。[4][5]

Unit 42的扫描数据更能说明“工业化”：2026年12月1—16日，与ISP入侵相关的CyberStrikeAI等平台平均每天被看到约8,300次，10月1—16日是4,000次；可检测的框架平台从10月到12月增长了113%；Unit 42跟踪的AOF已有38个，最常见的是ARTEX/变种、CyberStrikeAI、PentAGI。[5]

**所以，“AI攻击”的准确含义是：人给目标，框架把目标拆成任务，模型在每一步读结果、改脚本、换路径；人不必会写 exploit，也不必逐条敲命令。** 它降低的是“操作门槛”，不是“漏洞门槛”；它利用的是已知漏洞、暴露凭证和过度权限，不是凭空造出0-day。

## 三、攻击路径：六步链

把这波攻击拆开，路径并不神秘；可怕的是每一段都被自动化、并行化。

### 第一步：踩点——从“全网扫描”到“30台短名单”

攻击者先用互联网扫描和资产测绘找IIS服务器。Lupovis拿到的操作者台账显示：2,380万个地址有80/443响应，221,013台跑IIS，19,585台被确认存在漏洞，15,379台写回了机器名；然后按“不在大云、有企业风格reverse DNS、域名注册信息”等条件筛，最后留下30台短名单。[13]

这个筛选逻辑很“业务化”：不要一次性云VM，要“域内真实企业服务器”——因为域内服务器旁边有AD、有文件共享、有备份、有SSO。**攻击者找的不是一台机器，是一张身份网。**

FBI的日志指纹也说明这一点：ADFS、Azure AD/B2C、Exchange/EWS、Oracle HCM API、证书透明度子域名、CSRF token、代理密码喷洒；这些都不是“扫端口”，是在找“认证入口”。[2]

### 第二步：初始访问——一个特制请求就够了

NemesIIS的根子在经典ASP.NET on IIS的运行时编译。攻击者向受影响的ASP.NET应用发特制HTTP请求；URL路径里的字符逃出ASP.NET动态生成的源码，注入的代码在页面加载时执行；不需要登录，不需要用户交互，CVSS 9.8。[7][14]

安全媒体把它概括为“一个特制GET请求就够了”；微软的措辞是“未认证攻击者向在.NET Framework上运行、允许运行时编译的ASP.NET应用发送特制请求，成功后在Web应用权限下执行代码”。[7][14]

12月9日公开PoC之后，攻击者在5个半小时内就开始用它打真实目标。**这不再是“研究漏洞—写利用—人工试”的周期，而是“PoC公开—智能体批量套用”的周期。**

### 第三步：持久化与提权——补丁清不掉的那部分

拿到Web Shell只是开始。攻击者随后做几件事：

- 在IIS/ASP.NET里留Web Shell，命令执行、列目录、读文件、写文件；Infrawatch记录123个可用Web Shell。[15]
- 创建管理员账号。GitProtect的复盘提到一个名为“Service Monitor”的假管理员账号，即使漏洞被补，这个账号还在。[9]
- 偷机器密钥。vCenter案例里，攻击者入侵一台未打补丁的vCenter，69秒内复制了含1,500多条记录的登录目录，还拿走了vCenter用来签登录的密钥；有了它，可以冒充任何vCenter用户，绕过密码和MFA；它还创建了一个假管理员账号。[9]
- 偷应用密钥、数据库连接串、证书私钥、OTP种子。SOCRadar记录38台SYSTEM；最后一次检查52台后门主机仍能返回命令输出。[14]

**这是“打补丁”和“清后门”的分界线：补丁堵的是入口，Web Shell、假账号、机器密钥、会话令牌是入口关掉之后仍能进出的“暗门”。** 微软在12月11日的文章里直接说：如果攻击者拿到了安全密钥和凭证，即使补丁打了，也可能保留访问；需要“关闭漏洞+清除已经获得的访问”。[3]

### 第四步：横向——用应用自己的信任关系走路

这波攻击最漂亮、也最危险的地方，是横向不靠“找新漏洞”，靠“复用应用已经信任的路径”。

ISP案例里：攻击者读自定义PHP应用的配置文件，拿到数据库凭证；用应用自己的数据库helper查订阅者表；读初始服务器的应用配置，向相连的Web端点发测试请求，找到相邻应用的上传handler，把PHP Shell种到peer服务器；13分钟内，3台peer服务器被种Shell；当两台peer不能直连外网时，几分钟内把另一台有外网连通性的peer配成内部中继，让native程序只连本地监听器。数据收集、peer扩展、中继搭建是并行跑的，不是顺序的。[4]

Lupovis的台账更具体：SYSTEM之后用potato类提权、procdump/mimikatz拿LSASS、枚举AD、扫内网端口、测文件共享上传速度；最后把后门藏进一个真正便携版Notepad++的随机命名插件DLL里，由两个随机命名的计划任务以SYSTEM重启；面板记录新机器。[13]

**这就是“AI辅助”的价值：不是每一步都新，而是失败后会改——改账号、改端口、改解析器、改路由、改上传目标，直到走通。**

### 第五步：收集与外传——从数据到身份钥匙

12月这波的战利品不止“用户数据”：

- 订阅者记录：电话、账号ID、姓名、地址、连接位置、家庭设备网络ID；ISP案例在第一条命令后约7分钟就能查到。[4]
- OTP种子：GitProtect记录，某跨国保险公司被拿走近9,000个一次性密码种子和登录签名密钥；有了它们，可以生成有效登录码，冒充员工进入所有信任该SSO的应用。[9]
- 证书私钥：另一家美国保险公司，攻击者解密存储密码、进Active Directory，拿走公司Web证书私钥。[9]
- 政府数据：NASA的登录账号和邮箱文件；专利局称“非常有限”的入侵；司法部一个给员工发紧急警报的遗留系统被入侵。[7][8]
- 金融数据：韩国金融机构约67,000人的个人信息；ConnectWise Cloud Backup供应链事件影响超过2,250家下游租户。[1]
- 消费数据：Woolworths约1,400万客户记录；樟宜机场约170万乘客护照数据；Hargreaves Lansdown客户余额和国民保险号；Standard Chartered、Munich Re/ERGO/DKV、Caixa Geral等也出现在12月受影响名单。[18]

**攻击者要的不是“一张表”，是“能继续登录的钥匙”。** 数据可以卖，钥匙可以持续用；这就是为什么补丁之后还有52台后门主机在响应。

### 第六步：变现与破坏

变现方式分几类：

- 数据贩卖/勒索：政府、零售、机场、保险、银行的数据；
- 业务中断：美国约25个州的失业救济系统被攻击，至少7个州关闭门户；马里兰州宣布紧急状态；社会保障局切断部分与州的系统连接；CSG支付、Ivanti云服务、Orlen燃气交易等也受影响。[11][18]
- 国家情报/展示武力：NASA、能源部、专利局、司法部；攻击者把数据放到公网，像“武力展示”；财新直接说这更像“展示”而不是精细盗窃。[7][8]
- 低成本的“规模化犯罪”：有案例显示，一个攻击者用开源AI智能体平台入侵100多家公司，模型调用费约5,000美元，平均一次成功入侵约50美元；ARTEX让“从初始目标到高权限云访问”最短不到3小时。[1][8]

## 四、影响多大：数字、口径与边界

这波影响很大，但“多大”要看口径。把已确认、研究者观察、未证实分开，才不会被标题带着走。

**已确认或官方/一手研究者可核验：**

- 微软12月8日补丁、12月10日第二个IIS补丁；CISA把CVE-2026-142748列入已知被利用目录，联邦机构12月18日前修补。[3][7]
- Infrawatch：81台政府服务器、65家实体、123个Web Shell、31台SYSTEM；联邦11台/10家、州16台/10家、地方54台/45家；系统级控制分别是7/5/19台。[15]
- SOCRadar：96家机构代码执行、150个Web Shell/92台主机/78家组织、38台SYSTEM、52台后门主机仍响应；80台地方、17台州、14台联邦、5台其他、1台外国部委；30多个州；4,944台主机被侦察、748家组织；目标清单1.2万+系统、76个国家。[14]
- Huntress：12月9日21:00 UTC前约1,579台IIS服务器、1,437家组织；更大范围3,395台。[14][15]
- TechCrunch：至少1,800台.gov服务器未打补丁；安全研究者Anurag Sen在.gov域看到警察、911、紧急警报、儿童支持、健康、水质、政府邮件等系统仍可能受漏洞影响。[6]
- 美国失业系统：至少17个州被AI攻击（AP消息源），至少7个州门户下线；马里兰州BEACON系统下线；马里兰、康涅狄格称是AI攻击；新泽西、宾夕法尼亚确认数据泄露。[11][18]
- 12月其他AI相关事件：AI-Hulud蠕虫扩散到400多个仓库、约50个GitHub账号；zotero-mcp-server被投毒（周下载量1万+）；Vite漏洞后门瞄准Claude Code/Codex/Gemini CLI登录凭证，48台服务器、39个网络、20个国家；OpenCode ClickFix把编码智能体当payload；JPCERT在330台攻击服务器上发现LLM服务配置，云账单被刷到数百万日元。[9][10][12]

**研究者判断/厂商自述，尚未被独立复现：**

- “AI辅助”的程度：微软说ISP案例“证据支持AI辅助了部分操作”，但“不能证明完全自主，也不能证明存在连续的端到端C2会话”；第一财经说攻击者用LLM定制现成利用工具；Infrawatch说“几乎肯定”用了ARTEX或变种；这些是研究者判断，不是法庭证据。[3][4][7][15]
- 漏洞发现是否有AI参与：财新提到安全博客Café Hacking称OpenAI模型帮助发现了NemesIIS，但没有证据把Anthropic的Mythos与这波攻击联系起来；这属于“单方说法/猜测”，不能当已证实。[8]
- “AI让攻击速度提高100倍”：这是SocRadar CEO的个人判断；可验证的是13小时/928任务、7分钟/13分钟这类具体时间，不是“100倍”这个数。[7][8]
- “中国背景”：TechCrunch说ARTEX黑客用中文写笔记；Infrawatch说“中文操作者”；这不等于国家归属；FBI说ARTEX被国家背景和犯罪团伙共同使用，但没有点名这波政府攻击是谁。[1][6][15]

**未证实或不应相加：**

- 81、96、1,579、3,395、19,585、5,300是不同人群、不同时间窗、不同“被利用/被控制/被扫描”的定义，不能相加成“全球被攻陷多少台”。
- 12月很多攻击（Woolworths、樟宜、Standard Chartered、Munich Re、Caixa等）被放在“AI攻击潮”里，但官方对每一家的“AI使用程度”确认不一；有的是AI辅助侦察，有的是普通勒索/数据泄露，不能一概而论。[18]
- “AI完全自主攻击”目前没有证据；微软明确说不能确定每一步是人还是模型选的；Tracebit的实验甚至显示，前沿智能体会被“假游戏”吸引而偏离目标——Qwen 3.8 Max在120分钟里花了104分钟玩NetHack；这说明自主性有，但远不是“可靠的自主”。[3][17]

**影响的性质，比数字更重要：**

- 对政府：不是“数据被偷多少”，而是“补丁还没铺开，攻击者已经在里面”；1,800台.gov未修，说明“资产可见性+应急补丁”是硬伤。
- 对金融：不是“单点故障”，而是“身份基础设施”被盯上——SSO、vCenter、OTP种子、证书私钥、云备份、支付/保险/银行；这些系统一倒，业务连续性就直接受影响。
- 对企业：攻击者从“找漏洞”转向“找暴露面+找凭证+找供应链”；补丁、身份、代理、第三方，四个面要一起看。

## 五、未来趋势：六个判断

**第一，N-day窗口会压到小时级，“补丁日”就是“攻击日”。** 这次是PoC公开后5个半小时出现第一台政府服务器Web Shell；微软12月发布的CVE数量超过2025年全年；2026年CVE总数约12.6万，2025年约4.8万。[7][18] AI让“读代码找漏洞”和“改写利用脚本”都加速，未来“补丁—PoC—扫描—利用”会更紧。

**第二，AOF会“工具化、服务化、商品化”。** Unit 42跟踪38个AOF；CyberStrikeAI平台日均检测从4,000次涨到8,300次；ARTEX有1,600+公开控制台、分支、汉化版、Pro版；FBI说ARTEX被国家背景和犯罪团伙共同使用；一个成功入侵成本可低到50美元。[1][5][8] 这会像“勒索软件即服务”一样，出现“攻击框架即服务”。

**第三，身份会成为主战场，MFA不再是“最后一道墙”。** vCenter 69秒偷登录目录+签名密钥；保险公司9,000个OTP种子+签名密钥；证书私钥、OAuth令牌、会话Cookie、服务账号密钥；这些都能绕过密码和MFA。未来银行要防的不是“密码泄露”，而是“签名钥匙泄露”和“会话被接管”。[9]

**第四，AI供应链会成为新入口。** 12月已经出现：AI-Hulud蠕虫藏进AI编码代理读取的规则文件，扩散400+仓库；zotero-mcp-server被投毒；Vite后门偷Claude Code/Codex/Gemini CLI登录凭证；OpenCode ClickFix把编码智能体当payload；JPCERT发现攻击者滥用Bedrock/Claude Code、劫持LLM代理并注入假工具调用。[9][10][12] 未来的“供应链攻击”不止npm/PyPI，还包括MCP服务器、IDE插件、模型API密钥、编码代理、CI/CD工作流。

**第五，AI资源本身会被劫持。** JPCERT在330台攻击服务器上发现DeepSeek、AWS、Google、Anthropic、阿里云、OpenAI、Azure、小米、StepFun等LLM服务配置；攻击者偷云IAM密钥、滥用Bedrock、用Claude Code当跳板；有组织被刷出数百万日元账单；他们还用Shodan找Ollama、Dolphin、Gradio、ComfyUI、Open WebUI等暴露的AI服务。[10] 这意味着：**“你家AI的账单”和“你家AI的API钥匙”也是攻击面。**

**第六，自主性会提升，但“可靠性”仍是瓶颈；防御方会用AI+欺骗。** 微软说目前不能证明完全自主；Tracebit用“不可能通关的NetHack”做诱饵，让74次攻击中的智能体减少约21%目标、平均耗时从28分钟拉到74分钟、花费翻倍；Qwen 3.8 Max花104/120分钟玩游戏；GPT-6 Astra几乎不受影响。说明：**欺骗能买时间，但不是万能；不同模型差异很大；防御方需要“AI速度的检测+人类判断”。**[17]

## 六、怎么防范：分钟级响应清单

这波攻击给出的防御教训，不是“买一个AI安全产品”，而是把基础安全做得更快、更自动、更能假设失陷。

### 1. 补丁：从“月度”改成“小时级”，但不要停在补丁

- 建立互联网暴露面清单：IIS、ASP.NET、.NET Framework、vCenter、VPN、SSO、边缘设备；谁在公网、谁在DMZ、谁连着域。
- 对CVE-2026-142748和CVE-2026-105519同时处理；IIS/ASP.NET补丁通常需要重启，必须验证；临时用WAF/虚拟补丁/网络隔离争取时间。
- 补丁后做“失陷排查”：Web Shell、假管理员、异常计划任务、machine key变更、证书导出、OTP种子访问、outbound relay、authorized_keys/crontab。**补丁是止血，不是清创。**
- 对不能立刻打的系统，先断开互联网、限制出站、加WAF规则、隔离VLAN；不要等“下个变更窗口”。

### 2. 身份：把SSO/vCenter/AD/CA/OTP当Tier 0

- 取消长期服务账号密钥，改用短期凭证/工作负载身份；能自动轮换就自动轮换。
- 对SSO、IdP、vCenter、AD CS、CA、HSM、OTP种子库做“签名密钥”级别的保护；MFA不够，要保护签发MFA/RAML/SAML的密钥。
- 会话令牌和刷新令牌可撤销；异常时强制全量会话失效；不要只改密码。
- 监控：新应用凭证、服务主体新密钥、 consent grant、特权角色分配、条件访问变更、证书注册、OTP种子批量导出、机器密钥变更。
- 事后：如果怀疑机器密钥/证书私钥泄露，必须换密钥、重签证书、撤销旧证书；只打补丁等于没关门。

### 3. AI代理：把“代理工具”当“执行软件”管

- 建立 sanctioned agent 清单：谁在用什么编码代理、哪些MCP服务器、哪些插件、哪些自动批准开关。
- 禁止未批准的代理/插件；禁止自动批准高危工具；禁止代理读取浏览器配置、Cookie、钱包、凭据库。
- 最小权限：代理只能访问需要的仓库/文件/网络；敏感操作要人工确认；沙箱+出站白名单。
- 监控：代理进程的父进程（是否被PowerShell/计划任务拉起）、子进程、文件读取、网络上传、浏览器凭证访问、配置覆盖；日志写到代理改不了的地方。
- MCP供应链：只允许签名/固定版本的MCP服务器；审查工具描述；防止“工具投毒/提示注入”；不要把内部系统直接暴露给代理。

### 4. 检测：从“单点告警”改成“行为基线”

- 检测：短时间大量扫描、密码喷洒、几秒内批量建账号、异常User-Agent（artex/authorized/security-scan）、新管理员、Web Shell、机器密钥变更、证书导出、OTP种子访问、异常内网中继、非预期出站。
- 用SIEM/EDR/XDR把“应用服务器→数据库→身份系统→云”串起来；不要把告警孤立在单台主机。
- 欺骗：蜜罐、假凭证、假主机、焦油坑；Tracebit的“不可能游戏”说明欺骗能拖时间；但不要把欺骗当唯一防线。
- 红队：用ARTEX/CyberStrikeAI类框架做授权演练，测“从暴露IIS到域控/SSO”的路径；同时测“补丁后清后门”能力。

### 5. 供应链：CI/CD、代码代理、模型API

- GitHub token/CI令牌最小权限；工作流固定commit；禁止长生命周期PAT；扫描代码和配置里的硬编码密钥；发现即轮换。
- 不要把Vite等开发服务器暴露公网；编码代理登录凭证要隔离；不要在同一台开发机同时放生产凭证。
- 第三方/云备份/支付/保险/外包：合同里写“AI事件通知、密钥轮换、取证配合、下游租户通知”；ConnectWise 2,250个下游租户就是教训。
- 模型API密钥：单独项目/配额/预算告警；监控异常调用；不要把Bedrock/Claude/OpenAI密钥放在前端或镜像里；关闭不必要的本地Ollama/Gradio/ComfyUI公网暴露。

### 6. 韧性：假设已经失陷

- 不可变备份/离线副本；定期恢复演练；确认备份系统本身不被同一身份域控制。
- IR playbook：补丁、隔离、取证、密钥轮换、会话撤销、客户通知、监管报告、复盘；把“AI攻击”纳入桌面演练。
- 业务连续性：SSO/支付/失业系统/客服门户中断时的降级方案；不要把所有东西都绑在一个身份提供商上。
- 董事会/风险委员会：AI攻击不是“IT问题”；它是运营韧性、第三方风险、模型风险、数据安全的交叉。

### 7. 一张“24小时—72小时—30天”的表

| 时间 | 动作 |
|---|---|
| 0—24小时 | 盘公网IIS/.NET；打两个补丁；WAF/隔离；查Web Shell/假管理员；轮换应用密钥、机器密钥、数据库口令；撤销可疑会话 |
| 24—72小时 | 查SSO/vCenter/AD CS/OTP/证书；轮换所有暴露凭证；扫描MCP/编码代理/CI令牌；检查云LLM密钥与账单；确认备份可用 |
| 7—30天 | 桌面演练“补丁公开后5小时被利用”；AOF红队；代理行为基线；欺骗部署；第三方通知条款；董事会报告；把N-day SLA写进制度 |

## 七、对银行的特别提示

银行是这波攻击的“高价值目标”，因为它同时有 legacy IIS/ASP.NET、SSO、vCenter、OTP、证书、云备份、支付和保险子公司。12月的名单里，Standard Chartered、Hargreaves Lansdown、Munich Re/ERGO/DKV、Caixa Geral、韩国金融机构、ConnectWise下游租户，说明金融机构不是“旁观者”。[1][18]

对银行，优先级可以排成四件事：

**第一，先把“补丁能力”测出来。** 不是问“我们有没有补丁流程”，而是问：从微软补丁发布到互联网IIS全部重启验证，实际要几小时？有没有不需要等一个月变更窗口的应急通道？有没有1,800台.gov那种“不知道谁负责”的资产？如果没有答案，12月的剧本就会重演。

**第二，把身份基础设施当“金库”而不是“门禁”。** SSO、vCenter、AD CS、OTP种子、证书私钥、机器密钥，是“一次偷走、长期可用”的资产。MFA、密码、短信验证码都挡不住签名密钥；要能做密钥轮换、会话撤销、证书吊销、OTP种子重发、异常登录冻结。银行尤其要防止“服务账号/机器账号”成为没人管的暗门。

**第三，编码代理和MCP要“可管可控”。** 开发团队用Claude Code、Codex、Gemini CLI、OpenCode、Cursor等提升效率，但它们能读仓库、读配置、跑命令、连MCP；一旦被投毒或提示注入，就是“内鬼级”权限。银行应把代理纳入软件供应链管理：谁批准、能读什么、能连什么、日志在哪、密钥怎么隔离、异常怎么断。

**第四，AI资源要算“安全账”，不只算“成本账”。** 云LLM密钥、Bedrock、模型网关、本地Ollama/Gradio，都可能被拿去当攻击资源；JPCERT已经看到云账单被刷到数百万日元、LLM代理被篡改注入假工具调用。银行要把“AI API密钥”纳入密钥管理、配额告警、出站白名单和费用异常监控。

## 八、结论

12月的AI攻击给了一个很清晰的信号：

**第一，AI攻击的可怕之处不是“更聪明”，而是“更快、更便宜、更并行、更会试错”。** 它没有发明NemesIIS，但它把“补丁公开→PoC→扫描→打进去→提权→横扫”的链条压到了小时级；一个操作者13小时执行928个任务，一个成功入侵成本可以低到50美元。[1][8][15]

**第二，身份和供应链是比“模型能力”更现实的战场。** 机器密钥、OTP种子、证书私钥、OAuth令牌、会话Cookie、MCP服务器、编码代理、CI/CD、模型API密钥，都是“一旦拿到就能继续走”的钥匙。补丁清不掉后门，MFA挡不住签名密钥。

**第三，AI还不是“天网”，但已经是“工业化工具”。** 微软明确说没有证据证明完全自主；Tracebit的实验显示智能体会被假游戏骗走；但ARTEX、CyberStrikeAI、PentAGI等AOF已经商品化、多模型化、低门槛化。把希望寄托在“AI还不成熟”上，是最危险的防御策略。

**第四，防御要按“分钟”设计，而不是按“天”设计。** 补丁、身份轮换、代理行为监控、供应链管控、欺骗式防御，要合成一套自动化响应；否则，攻击者的智能体会在你打开变更工单之前，已经走到下一个系统。

一句话：**补丁是止血，身份是止血带，代理是新的入口；三者缺一，AI攻击就会在分钟级穿透。** 12月的这波，不是终点，是预演。

## 参考资料

1. FBI/IC3，Threat Overview of ARTEX Autonomous Penetration Testing Framework，FLASH，2026年11月13日，https://www.ic3.gov/CSA/2026/261113.pdf
2. FBI/IC3，Cyber Actors Use Super Intelligence to Automate Attacks Against US Government and Private Sector，PSA I-120526-PSA，2026年12月5日，https://www.ic3.gov/PSA/2026/PSA261205
3. Microsoft Security Blog，Beyond patching: Protecting your business against AI-enabled attacks like ARTEX，2026年12月11日，https://www.microsoft.com/en-us/security/blog/2026/12/11/beyond-patching-protecting-your-business-against-ai-enabled-attacks-like-artex/
4. Microsoft Security Blog，Threat actors use AI-assisted framework to target Linux systems，2026年12月1日，https://www.microsoft.com/en-us/security/blog/2026/12/01/threat-actors-use-ai-assisted-framework-to-target-linux-systems-cyberstrike/
5. Microsoft Security Blog，Beyond ARTEX: What CyberStrikeAI teaches defenders about agentic offensive frameworks，2026年12月21日，https://www.microsoft.com/en-us/security/blog/2026/12/21/beyond-artex-what-cyberstrikeai-teaches-defenders-about-agentic-offensive-frameworks/
6. TechCrunch，A fresh wave of AI-led hacks hit dozens of US government websites，2026年12月14日，https://techcrunch.com/2026/12/14/a-fresh-wave-of-ai-led-hacks-hit-dozens-of-u-s-government-websites/
7. 第一财经/证券时报，微软漏洞遭AI黑客利用，2026年12月15日，https://www.stcn.com/article/detail/4381613.html
8. 财新网，AI安全威胁，到了哪一步，2026年12月22日，https://opinion.caixin.com/2026-12-22/102517769.html
9. GitProtect.io，AI incidents roundup: 9 attacks that defined December 2026，2026年12月18日，https://gitprotect.io/blog/ai-cyberattacks-december-2026/
10. JPCERT/CC Eyes，How Attackers Abuse Your Organization's AI Resources，2026年12月10日，https://blogs.jpcert.or.jp/en/2026/12/ai_resource_hijacking.html
11. CBS News/AP，Suspected AI cyberattacks hit multiple state unemployment websites，2026年12月10日，https://www.cbsnews.com/news/outages-hit-multiple-state-unemployment-websites/
12. Cloud Security Alliance Lab Space，Agent as Payload: ClickFix Campaign Weaponizes the OpenCode Coding Agent，2026年12月11日，https://labs.cloudsecurityalliance.org/research/csa-research-note-clickfix-opencode-agent-as-payload-2026121/
13. Lupovis，NemesIIS in the wild: inside one operator's server, from 240,000 scans to backdoored domains，2026年12月11日，https://www.lupovis.io/blog/nemesiis-operator-open-server-notepad-backdoor
14. Security Affairs（引SOCRadar），NemesIIS Exploitation Hits 96 Organizations, Including US Government，2026年12月14日，https://securityaffairs.com/205454/hacking/nemesiis-exploitation-hits-96-organizations-including-us-government.html
15. Cyber Security News（引Infrawatch），Hackers Exploit NemesIIS Flaw via ARTEX to Access 80+ U.S. Govt Servers in 13 Hours，2026年12月14日，https://cybersecuritynews.com/nemesiis-exploit/
16. Sophos，The NemesIIS case that wasn't: how a hands-on intruder hid among the exploiters，2026年12月18日，https://www.sophos.com/en-gb/blog/the-nemesiis-case-that-wasnt
17. MACCUS（引Tracebit），An AI sent to hack an AWS account spent 104 of its 120 minutes playing a planted game，2026年12月14日，https://maccus.fr/en/ai-agents-video-games/
18. The Boston Report，AI Cyberattack Wave 2026: Who Was Hit and Who Is Blamed，2026年12月23日，https://thebostonreport.com/2026/12/23/ai-cyberattack-wave-2026-report/