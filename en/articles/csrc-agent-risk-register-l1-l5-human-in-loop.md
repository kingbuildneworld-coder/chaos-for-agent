---
title: "\"A Loop Without a Pause Is a Fake Loop\": China's Securities Regulator Sketches an L1–L5 Agent Risk Register"
date: 2026-12-23
lang: en
zh_slug: csrc-liu-tiebin-agent-risk-ledger-l1-l5
description: "A CSRC official has outlined an agent risk register graded L1–L5 by autonomy, with three hard conditions for high-risk agents: traceable logs, real-time human takeover and rollback. What was said, what was not, and how banks can apply it."
tags: ["AI agents", "AI governance", "Bank regulation", "China", "Human in the loop", "Post-quantum cryptography"]
schema_type: Article
author: "Chao Pih"
references:
  - title: "证监会刘铁斌：强化投资研究等重点场景人工智能安全合规应用"
    url: "https://jnzstatic.cs.com.cn/zzb/htmlInfo/141336.html"
    source: "China Securities Journal, 21 December 2026"
  - title: "证监会科技监管司副司长刘铁斌：人工智能加速迈向自主执行，资本市场监管须守住两条底线"
    url: "https://finance.jrj.com.cn/2026/12/21155859588315.shtml"
    source: "JRJ.com, 21 December 2026"
  - title: "国家金融监督管理总局关于银行业保险业人工智能安全开发应用的指导意见 (金发〔2026〕8号)"
    url: "https://www.nfra.gov.cn/cn/view/pages/ItemDetail.html?docId=1261784&itemId=928"
    source: "National Financial Regulatory Administration, 18 June 2026"
  - title: "Taiwan FSC consultation on agentic AI security in the financial sector"
    url: "https://www.fsc.gov.tw/ch/home.jsp?dataserno=202610130003&dtable=News&id=96&mcustomize=news_view.jsp&parentpath=0"
    source: "Financial Supervisory Commission (Taiwan), 13 October 2026"
  - title: "Large Firm AI Readiness Survey"
    url: "https://www.sfc.hk/-/media/EN/files/COM/Reports-and-surveys/SFC_LargeFirmAIReadinessSurvey_02112026_EN.pdf?rev=e731b66c8d164c51a9626b70e4afe111"
    source: "Securities and Futures Commission (Hong Kong), November 2026"
---

**Bottom line:** On 20 December 2026, Liu Tiebin, deputy director-general of the China Securities Regulatory Commission's technology supervision department, described an agent risk register that grades agents L1 to L5 by autonomy and requires every high-risk agent to have traceable decision logs, real-time human takeover and rollback of model and strategy versions. It is a speech, not a rule, and the five levels were only partly defined. But the three conditions are concrete enough that banks and brokers can adopt them now.

*As of December 2026*

The essentials: **The register has two axes: the agent's degree of autonomous decision-making (L1 to L5) and the spillover of business impact (high, medium, low).** **Business decided entirely by machines, with no human decision step, is treated as high risk, and the industry is said to sit at L1 to L3 today.** **High-risk agents must meet three conditions at once: logs that can be traced back, human intervention that can cut in in real time, and version changes that can be rolled back.** **Liu's sharpest line was that "a human in the loop without a pause is a fake loop."**

## What was said, and the source problem

Liu spoke at an innovation-ecosystem conference of the National Wealth Development Research Cooperation Platform in Beijing. No official transcript has been published on the CSRC website as of this writing. Everything below rests on press reports published on 21 December by the *China Securities Journal* (CS), JRJ.com and others.

The reports differ in one important verb. CS reports that the regulator "currently" builds an agent risk register on two dimensions. JRJ reports that a register "could be" built on them. The difference matters: the first describes an existing supervisory tool, the second a proposal. Without a transcript, the safe reading is that the register is the CSRC's working framework, not a published requirement.

Liu framed the whole speech around two questions: who is responsible for what AI does, and why should anyone trust its conclusions. His answer was two "bottom lines" for supervision: human-in-the-loop must not become hollow, and the cryptographic foundation must not collapse.

## The register: two axes, five levels

The CS report describes the autonomy axis as running "from read-only advice, human-in-the-loop confirmation and limited-amount autonomous execution to full automation", divided into five levels, with the industry generally at L1 to L3. The impact axis grades business as high, medium or low risk, and "generally" treats business decided entirely by machine, with no human decision step, as high risk.

Four descriptions for five levels means the mapping is not given. The table below is my reading, clearly labelled as such.

| Level | Description in reports | Our interpretation (not official) | Example (illustrative) |
|---|---|---|---|
| L1 | Read-only advice | Agent reads and suggests; humans act | Research summary, Q&A over filings |
| L2 | Human-in-the-loop confirmation | Agent prepares an action; a human confirms each one | Draft order ticket confirmed by a trader |
| L3 | Limited-amount autonomous execution | Agent acts alone within hard limits | Small rebalancing within a cap |
| L4 | Not defined | Wider autonomous execution with exception-based oversight | Not specified |
| L5 | Full automation | No human decision step | Not specified |

JRJ adds a point that CS omits: agents involved in automatic execution should be brought into existing reporting regimes and abnormal-trading surveillance, and cannot sit outside the supervisory framework "because they are AI".

## Three conditions for high-risk agents

The most precise part of the speech is the test for high-risk agents. All three must be met at the same time:

1. **Decision logs can be traced back.** Every decision must be reconstructable: inputs, reasoning artefacts, tool calls and outputs.
2. **Human intervention can cut in in real time.** Not after the batch completes; during execution.
3. **Model and strategy version changes can be rolled back.** A bank must be able to return to a known-good version of both the model and the rules around it.

These map closely onto what engineers call observability, interruptibility and reversibility. They are also the same capabilities Taiwan's FSC calls "observable, blockable, recoverable and traceable". Two supervisors, working separately, have converged on the same minimum.

## What a real human-in-the-loop looks like

Liu's second line of defence targets a failure that every risk manager recognises. In JRJ's account, he warned against human-in-the-loop decaying into "human signing": the agent finishes the process and produces a conclusion, and a person merely clicks to confirm, without time to look, without the ability to understand, or without the nerve to change it. "That is not human-in-the-loop," he said, "that is human taking the blame."

He set three requirements for a real loop:

- **The human must be able to understand.** Decision basis, key assumptions and confidence intervals must be presented in a form a person can follow; "the model calculated it" does not discharge responsibility.
- **The human must have the power to veto,** with a substantive alternative path, so the business can continue when the person says no.
- **The human must have time to judge.** High-frequency scenarios need a pause mechanism that slows or suspends automatically before a threshold is hit.

Hence the line: "A human in the loop without a pause is a fake loop."

## The cryptography line

The second bottom line is less expected in an AI speech. Liu argued that trade-order signatures, clearing and settlement verification and account authentication all rest on cryptography, and that a "harvest now, decrypt later" threat makes migration urgent. He proposed recording each agent's cryptographic foundation and migration progress in the risk register, making a security assessment a precondition for launching or iterating core-business agents, prioritising trading, clearing, account and market-data links, and planning, implementing and accepting "AI+" and post-quantum migration together.

That is a genuinely new pairing. An agent that signs transactions with a key vulnerable to future quantum attack inherits that weakness at machine speed. For the migration itself, see our analysis of [the post-quantum clock in banking](/en/articles/post-quantum-cryptography-banking-migration).

## How this compares with other agent-grading schemes

| Criterion | CSRC (Liu speech, Dec 2026) | Taiwan FSC consultation (Oct 2026) | Hong Kong SFC survey (Nov 2026) | NFRA guidance (Jun 2026) |
|---|---|---|---|---|
| Grading basis | Autonomy (L1–L5) × impact spillover | Data, action impact, reach (L1–L4, highest wins) | Authority: retrieve vs modify, initiate, approve | Use-case list defines high risk |
| High-risk trigger | No human decision step | Any axis at L4 | Consequential actions | Credit, trading, valuation, claims, risk, customer interest |
| Hard conditions | Traceable logs, real-time takeover, rollback | Logs, stop, revoke, recover, trace before formal automation | Proportionate oversight and intervention | Risk-committee approval, human intervention, emergency stop |
| Human oversight design | Understand, veto, time (pause mechanism) | Human review for irreversible, high-impact actions | No blanket approval | Manual supervision at key steps |
| Status | Speech; no transcript | Consultation | Survey; guidance planned | Binding guidance |

For the Taiwan and Hong Kong regimes, see our readings of [the FSC consultation](/en/articles/taiwan-fsc-agentic-ai-consultation-digital-employee) and [the SFC survey](/en/articles/hong-kong-sfc-ai-survey-workflow-governance).

## Our view

The autonomy axis is the right idea, but it is the weaker half of the framework. Autonomy levels are easy to game: a bank can insert a nominal confirmation click and call an L4 process L2. Liu clearly anticipates this, which is why the "human signing" warning matters more than the level labels. A level should be assigned by what the human can actually do in the time available, not by whether a button exists.

The three conditions are the stronger half. They are testable. A supervisor can ask a firm to replay a decision from logs, to demonstrate a live takeover and to roll back a version, and watch whether it works. I expect them to appear, in some form, in any future CSRC rule and to influence NFRA practice for banks.

The pause mechanism is the most demanding requirement for trading and payments. It implies circuit breakers inside the agent workflow, tuned to thresholds, so that the system slows before a human is needed rather than after. Most bank agent designs we see have a stop button but no automatic throttle. Our [kill-switch analysis](/en/articles/can-banks-stop-their-ai-agents) explains why a stop that nobody presses in time is not control.

Finally, a word of caution about the source. Commentary has filled in definitions for L4 and L5 and attached statistics to the speech that do not appear in the main reports. Until the CSRC publishes text, treat the framework's outline as reliable and its details as open.

## What banks should do

1. **Build the register now, on both axes.** For each agent, record its autonomy level using your own written definitions, its impact tier, and the reasoning. Use the CSRC's four descriptions as anchors.
2. **Test the three conditions, not just document them.** Quarterly, replay one decision from logs, run a live takeover drill and roll back a model or strategy version in production-like conditions.
3. **Audit your human-in-the-loop for "human signing".** Measure review time per decision and override rates. A reviewer who approves hundreds of items an hour with zero overrides is not a control.
4. **Add throttles, not only stops.** For high-frequency workflows, define thresholds at which the agent slows or suspends itself before a human decision is needed.
5. **Put cryptography in the register.** Record which signing and authentication algorithms each agent depends on and its post-quantum migration status.
6. **Route automatic execution into existing surveillance.** Agent-initiated orders and payments should feed the same abnormal-activity monitoring and reporting as human ones.

## FAQ

### What is the CSRC's agent risk register?
It is a framework described by CSRC official Liu Tiebin on 20 December 2026 for grading AI agents on two axes: degree of autonomous decision-making, from L1 to L5, and spillover of business impact, graded high, medium or low. The industry is said to operate at L1 to L3. It was described in a speech, not issued as a rule.

### What are the three conditions for high-risk agents?
Decision logs must be traceable, human intervention must be able to cut in in real time, and model and strategy version changes must be reversible by rollback. Press reports say high-risk agents must meet all three at the same time.

### Are the five autonomy levels officially defined?
Not fully. Reports list four descriptions (read-only advice, human-in-the-loop confirmation, limited-amount autonomous execution, full automation) for five levels. Any one-to-one mapping, including the one in this article, is an interpretation.

### What does "a loop without a pause is a fake loop" mean?
It means human oversight is meaningless if the human has no time to judge. Liu argued that high-frequency scenarios need a pause mechanism that slows down or suspends automatically before a threshold is reached, and that humans must also be able to understand and veto decisions.

### Does this apply to banks?
The speech addressed capital markets, which the CSRC supervises. Banks are supervised by the NFRA, whose June 2026 guidance already requires human intervention and emergency stops for high-risk AI. The CSRC's three conditions are a practical test banks can adopt to show those requirements are met.
