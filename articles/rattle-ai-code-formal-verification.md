---
title: "AI写代码，数学来验收"
date: 2026-12-24
description: "2026年12月17日，Anthropic在GitHub开源Rattle：一门类Rust、带依赖类型和契约证明的系统语言，配套AnTT证明助手与x86/Linux形式模型，目标是把验证贯通到机器码。本文梳理其特点、AI在其中的作用、局限，以及它在支付清算、密码库、报文解析和第三方代码验收等金融场景的潜在用途。"
tags: ["Rattle","形式化验证","Anthropic","AI编程","银行科技风险","支付清算","代码审计"]
schema_type: Article
references:
  - title: "anthropics/rattle：README"
    url: "https://github.com/anthropics/rattle"
    source: "GitHub/Anthropic，2026年12月17日"
  - title: "rattle：Writing and Proving Rattle（Agent Skill）"
    url: "https://github.com/anthropics/rattle/blob/main/skills/rattle/SKILL.md"
    source: "GitHub/Anthropic，2026年12月"
  - title: "Rattle Threat Model"
    url: "https://github.com/anthropics/rattle/blob/main/rattle/docs/THREAT_MODEL.md"
    source: "GitHub/Anthropic，2026年12月"
  - title: "Anthropic发明了一种全新编程语言，专为AI Coding而生，边写代码边自证"
    url: "http://news.qq.com/rain/a/20261219A0DJO500"
    source: "DeepTech深科技/腾讯新闻，2026年12月19日"
  - title: "终结“写给人看的代码”：Anthropic开源新语言Rattle，目标是比Rust快10倍"
    url: "https://36kr.com/p/4118543804600585"
    source: "36氪，2026年12月19日"
  - title: "Anthropic's AI-first language rattles suspicious programmers"
    url: "https://tollbit.theregister.com/devops/2026/12/21/anthropics-ai-first-language-rattles-suspicious-programmers/5318058"
    source: "The Register，2026年12月21日"
  - title: "LLMs are making formal software verification feasible at a much larger scale"
    url: "https://www.anthropic.com/research/formal-verification"
    source: "Anthropic，2026年10月22日"
  - title: "AGENTS.md：Working with this repository"
    url: "https://github.com/anthropics/rattle/blob/main/AGENTS.md"
    source: "GitHub/Anthropic，2026年12月"
---

# AI写代码，数学来验收

**2026年12月17日，Anthropic在GitHub开源Rattle：一门类Rust、带依赖类型和契约证明的系统语言，目标是把正确性验证一直做到x86机器码。**

**Rattle把函数的前置/后置条件写成requires和ensures，由自研证明助手AnTT检查；编译器把契约变成证明义务，证明不过就不让构建。**

**它不只想让人类写代码：仓库自带两个Agent Skills，教AI写代码、写证明、读开放目标，并明确禁止通过削弱契约来“骗过”检查器。**

**金融上最现实的用途不是重写核心系统，而是报文解析、清算算法、密码/压缩库等底层组件的可验证实现，以及AI生成代码和第三方组件的“证明交付”。**

**但Rattle仍是未维护、未安全审计的研究预览：前端可信、AnTT内核未逐行审读、证明止于x86/Linux模型，且不证明时序和侧信道安全。**

2026年12月17日，Anthropic在GitHub开源了一门叫Rattle的新编程语言。它不是面向应用开发的语言，而是面向操作系统内核、驱动、语言运行时、密码与压缩库这类底层软件；它也不是一个成熟产品，README 开头就写着：研究预览，不维护，不接受外部贡献，未经过安全审计，不得用于生产环境或验证不可信代码。[1]

但它在八天内拿到约3.3万星标，讨论热度远超一般编程语言发布。原因不在语法，而在它押注的命题：**当大模型写出大部分代码之后，人类逐行审查跟不上了，测试又只能覆盖想到的输入，剩下的路可能是让程序自己带一份数学证明，再由机器检查。**

## 一、Rattle到底是什么

Rattle是一门“类Rust、带依赖类型”的系统编程语言。它的语法、类型系统、中间表示MIR、标准库和借用检查器都沿袭Rust，但编译器和标准库由Anthropic团队重写；项目由Sujay Jayakar、Rohan Yadav、Ben Driscoll三人主导。[1][4][5]

整个仓库打包了三块东西：

- **Rattle语言本体与自举编译器**：函数可以写 `requires` 和 `ensures` 契约，分别说明调用前必须满足什么、返回后保证什么。
- **AnTT证明助手**：Rattle里的契约和证明都用AnTT书写；它既是依赖类型理论，也是证明检查器。
- **x86/Linux形式模型**：用Lean和AnTT写的一套处理器与Linux进程模型，证明最终落到这个模型上。

它的工作流程大致是：Rattle源码先降到MIR，MIR有完整定义的形式语义；函数的契约被抬升成MIR上的证明义务；证明通过后，编译器再把MIR降到x86 Linux可执行文件，每一段后端都要证明自己保持了原程序的语义。[1]

README给了个很直观的例子：一个 `Vec` 的访问函数 `at`，没有运行时越界检查。为什么可以没有？因为每个调用者在调用前都必须证明 `index < length`，越界检查被移到了证明里，运行时就不用再查。[1]

这带来一个与Rust不同的保证：Rust的借用检查器能挡住内存错误，但“这个函数算出来的结果是否符合业务意图”仍要靠测试；Rattle试图把“结果符合契约”也变成编译器可检查的东西，而且检查一直延伸到机器码。[1][5]

项目给自己定了三个目标：

1. **正确性**：通用程序的端到端验证，默认内存安全，可扩展到大型系统的功能正确性证明。
2. **编译速度**：调试构建比Rust快10倍，增量构建从修改到生成二进制少于100毫秒。
3. **运行性能**：拥有完全验证的自举O3后端，目标是与LLVM O3竞争。

Demo也在支撑这三个目标：Anthropic称，用Rattle写的验证版zlib解压整文件比libdeflate快约1.5倍（初步测试）；还有一个验证过的小表达式语言编译器、一个光线追踪器；AnTT检查了Lean Mathlib中超过23万条定理，并把一个借助Claude完成的广义黎曼猜想证明翻译成1.4GB证明项后检查通过（该数学证明尚未同行评审）；x86模型则能启动Linux、运行GCC、Python、Java JIT、nginx甚至《毁灭战士》。[1][4]

这些数字都要打括号：是Anthropic自己的初步结果，不是独立复现。

## 二、为什么AI时代要造这样一门语言

Anthropic在README里写得很直白：“我们相信，当LLM写出大部分代码时，程序的形式化验证对于实现正确、安全的软件开发是一项关键技术。”[1]

这句话背后的现实是：代码供给量正在放大，人类审查速度没有同步放大。单元测试只能覆盖开发者想到的输入；而AI生成代码的速度足以让审查者放弃逐行读。形式化验证的思路是换一种验收方式：不再问“这个模型靠不靠谱”，而是问“它交出来的代码，能不能被一个不疲倦的检查器证明符合契约”。

所以Rattle的产品形态不是“又一个Rust”，而是一套 **“AI写代码 + AI写证明 + 机器检查证明 + 人读契约”** 的流程。人不再需要读完几千行实现，但必须读清楚几十行契约；因为证明只能保证代码与契约一致，不能保证契约本身写对了。[3]

这也是它和传统形式化工具最大的差别：Verus、TLA+这类工具通常停在源码或模型层，默认相信下游编译器和硬件；Rattle试图把证明链一直拉到x86可执行字节，虽然终点是一个“测试过、但未证明与真实硬件一致”的模型。[1][3]

## 三、大模型在这门语言里做了什么

Rattle不是“AI写出来的语言”，但它的设计、证明生成、测试审计，都深度依赖大模型。

### 1. 语言和工具链按“Agent可用”来设计

仓库根目录有 `AGENTS.md` 和 `CLAUDE.md`，直接告诉编程代理先读哪个技能；`skills/` 下有两个Agent Skills，一个教写Rattle，一个教写AnTT。[1][2][8]

`skills/rattle/SKILL.md` 把代理的工作循环写得很具体：

1. 写规格、代码和契约；
2. 运行增量检查，小crate几秒出结果；
3. 读输出里的开放目标、可用事实和可粘贴文本，不要猜名字；
4. 先给每个循环写不变量；
5. 逐个目标判断：如果目标为真，补引理或回答这个目标；如果不真，加强不变量或调用方的 `ensures`；
6. 直到 `bazel build` 退出码为0；不要满足于只跑 `.dev`，它不给最终判定。

技能文档甚至提醒：**“预期要跑二十次以上”**，并下了一条很关键的禁令：不得为了通过检查而削弱契约、加强 `requires`，或添加 `proved = False`、`unproved`、`axioms`，除非用户明确要求；证明不了就说哪个目标开放、为什么。[2]

这句话针对的正是编码代理的常见毛病：测试失败就改测试，类型报错就加强制转换。Rattle把“作弊路径”提前写进了代理规则。

AnTT的设计也明确偏向AI：它不追求减少人类输入量，而是让隐式求解更可预测，支持声明级并行检查和缓存；对机器生成的、比人类写得更啰嗦的证明项更友好。[5]

### 2. 大模型承担“写证明”的苦力活

形式化验证过去最大的瓶颈不是检查证明，而是写证明。证明常常比代码长很多，需要稀缺的形式化方法专家；seL4内核的代码实现用了两人年，形式化验证却用了约二十人年。[7]

大模型正在改变这个成本结构。Anthropic在2026年10月的一篇研究中说，Claude已经能在123个开源库上证明安全属性，检查范围覆盖RISC-V汇编层；这些工作由模型在数周内完成，还发现了测试多年未发现的bug。该研究是Anthropic自己的成果，尚未经过独立审计，但方向很明确：**证明的供给成本在下降。**[7]

Rattle仓库里的广义黎曼猜想证明也是一个例子：它基于Levent Alpöge借助Claude完成的证明，被翻译成1.4GB的AnTT证明项并通过检查；Anthropic自己也注明，这个数学证明尚未同行评审。[1]

### 3. AI代理也是“攻击者”和“审计员”

Rattle的威胁模型写了一句很坦白的话：设计目标是“即使证明的作者粗心或想走捷径，你也可以不读证明而信任程序”。[3]

为此，项目用AI代理对仓库做了接近全覆盖的攻击和审计：结果是没有在已验证后端的无外部代码程序里发现错误编译，但在前端、外部代码支持和契约层找到了数十个bug，有些仍未修复。威胁模型还直接承认：前端“会静默错误编译一些程序”，因为证明描述的是前端生成的MIR，而不是你读到的源码。[3]

这说明Rattle的完善方式不是“一次设计对”，而是“语言 + 证明检查器 + AI红队”一起迭代。AI在这里既是作者，也是测试者，还是破坏者。

## 四、金融场景能干什么

先说结论：**Rattle目前不能用于银行生产系统，也不适合直接写业务逻辑。** 它是底层系统语言，支持范围仅x86-64 Linux单进程、无glibc，标准库不完整，未安全审计，且明确不证明时序和侧信道安全。[1][3]

但它的思路对金融基础设施有现实价值，可以分四类看：

| 场景 | 可验证什么 | 不能解决什么 |
|---|---|---|
| 支付清算报文解析（ISO 20022、FIX等） | 对任意输入不越界、不panic、终止；解析结果符合规格 | 报文业务语义、合规规则、网络与FFI边界 |
| 核心账务/计息/限额/对账算法 | 溢出下溢、不变量、终止、输出与契约一致 | 契约本身是否符合监管与业务意图 |
| 密码、压缩、数据完整性库 | 内存安全、功能正确性、算法实现与规格一致 | 时序/侧信道攻击、HSM集成、真实硬件与编译链 |
| AI生成代码与第三方组件验收 | 代码附带可独立检查的证明；人只审契约 | 需求正确性、供应商治理、构建链与缓存可信 |

具体说，银行可以考虑三件事。

**第一，拿它做“可验证组件”的实验，而不是重写核心系统。** 选一个边界清楚、规格容易写、出了事又很痛的底层库：报文解析器、压缩库、定点计息函数、限额校验器。用Rattle写一版参考实现，把“不越界、不溢出、终止、输出等于规格”变成证明义务，测量写契约和证明的真实成本。这比拿它写一个信贷系统更靠谱。

**第二，把“证明交付”纳入第三方和AI代码验收。** 未来采购关键组件时，可以要求供应商不仅交代码和测试报告，还交契约、证明和独立检查记录；银行内部审的不是几万行代码，而是几十条关键契约。对AI生成的代码更是如此：模型可以生成代码，也可以生成证明，但最终由确定性检查器验收，而不是由另一个模型“觉得对”。

**第三，建立“契约治理”能力。** 金融业最难的往往不是证明，而是把业务规则写对：余额不能为负，要不要考虑透支和信用额度？交易不能重复，幂等键怎么定义？利息计算正确，采用哪种计息基准和舍入规则？这些契约一旦写错，证明越漂亮，错得越自信。Rattle的真正门槛在契约，不在语法。

对密码场景要特别谨慎：Rattle明确不证明时间、内存用量和侧信道，所以不能用它来宣称“常数时间密码实现”或“侧信道安全”；它只能证明功能正确性和内存安全，硬件、操作系统、FFI和构建链仍在信任基座里。[3]

## 五、局限与争议

Rattle的README和威胁模型把局限写得很清楚，值得逐条看：

- **研究预览**：不维护、不接受贡献、未安全审计，不得用于生产或验证不可信代码。[1]
- **信任基座很宽**：AnTT内核和elaborator是新的，没人逐行读过；前端把源码降到MIR的过程是信任的，而且会静默错误编译；x86/Linux模型是测试过、不是证明与真实硬件一致；Rattle可执行文件自身还静态链接了AnTT和musl。[1][3]
- **证明的边界**：只支持x86-64 Linux单用户进程，不支持glibc；不证明时序、内存用量、侧信道；FFI调用的契约被当作公理，一条假公理可以让所有保证失效；没有包管理器，完整自举要数小时。[1][3]
- **证明检查器也有已知漏洞**：AnTT缓存过期曾导致接受假命题；自定义公理、构建时编辑文件、误导性契约都可能导致“证明通过但结论不成立”。[3]
- **社区反应并不全是掌声**：The Register报道，有形式化验证专家提交了一个名为“No Thanks”的讽刺性PR，要求删除全部1300万行代码，抗议Anthropic没有充分咨询形式化方法社区；也有人认为Rattle把“可验证”包装得过满。开源次日，外部开发者在号称已验证的解析器里找出3个语法漏洞，原因是文法规范本身写偏了。[4][6]

这些批评不否定Rattle的方向，但提醒我们：**形式化验证能消除“代码不符合规格”的错误，不能消除“规格不符合意图”的错误；能证明数学性质，不能证明工程可用性。** Rattle现在更像一篇公开的实验论文，而不是可交付的生产工具。

## 六、结论

Rattle最值得关注的，不是它会不会取代Rust，而是它展示了一种新的软件验收方式：**AI写代码，AI写证明，机器检查证明，人类只读契约。**

这对金融业有两点启示：

第一，AI让写代码越来越便宜，但“证明代码可信”不会自动变便宜。银行真正需要补的，是把业务规则写成清晰、可检查契约的能力，以及读懂契约、质疑契约的治理能力。

第二，短期内不要拿Rattle上生产，但可以用它做非生产实验、做供应商路线跟踪、做“证明交付”的合同准备。等语言、证明器和监管接受度成熟时，先动的不会是核心系统，而是那些边界清楚、失效代价极高的底层组件。

一句话：**AI让代码产量上去了，能让代码可信的，不是更强的模型，而是可检查的证明和写得对的契约。**

## 参考资料

1. Anthropic，anthropics/rattle：README，GitHub，2026年12月17日，https://github.com/anthropics/rattle
2. Anthropic，rattle：Writing and Proving Rattle（Agent Skill），GitHub，2026年12月，https://github.com/anthropics/rattle/blob/main/skills/rattle/SKILL.md
3. Anthropic，Rattle Threat Model，GitHub，2026年12月，https://github.com/anthropics/rattle/blob/main/rattle/docs/THREAT_MODEL.md
4. DeepTech深科技，《Anthropic发明了一种全新编程语言，专为AI Coding而生，边写代码边自证》，腾讯新闻，2026年12月19日，http://news.qq.com/rain/a/20261219A0DJO500
5. 36氪，《终结“写给人看的代码”：Anthropic开源新语言Rattle，目标是比Rust快10倍》，2026年12月19日，https://36kr.com/p/4118543804600585
6. The Register，Anthropic's AI-first language rattles suspicious programmers，2026年12月21日，https://tollbit.theregister.com/devops/2026/12/21/anthropics-ai-first-language-rattles-suspicious-programmers/5318058
7. Anthropic，LLMs are making formal software verification feasible at a much larger scale，2026年10月22日，https://www.anthropic.com/research/formal-verification
8. Anthropic，AGENTS.md：Working with this repository，GitHub，2026年12月，https://github.com/anthropics/rattle/blob/main/AGENTS.md