---
title: "Taiwan Wants Banks to Manage AI Agents Like Staff With Keys: Reading the FSC's Agentic AI Consultation"
date: 2026-12-23
lang: en
zh_slug: taiwan-fsc-agentic-ai-security-consultation
description: "Taiwan's FSC consultation on agentic AI security sets a use-case inventory, a three-axis L1–L4 risk rating and 59 zero-trust controls. What it actually says, where it is stricter than peers, and what banks should build now."
tags: ["AI agents", "AI governance", "Bank regulation", "Zero trust", "Taiwan", "Harness engineering"]
schema_type: Article
author: "Chao Pih"
references:
  - title: "金管會發布「金融業運用代理AI安全諮詢文件」，徵詢各界意見 (FSC press release)"
    url: "https://www.fsc.gov.tw/ch/home.jsp?dataserno=202610130003&dtable=News&id=96&mcustomize=news_view.jsp&parentpath=0"
    source: "Financial Supervisory Commission (Taiwan), 13 October 2026"
  - title: "金融業運用代理AI安全諮詢文件 (Consultation paper on agentic AI security in the financial sector, PDF)"
    url: "https://www.fsc.gov.tw/uploaddowndoc?file=news/202610131438280.pdf&filedisplay=%E9%87%91%E8%9E%8D%E6%A5%AD%E9%81%8B%E7%94%A8%E4%BB%A3%E7%90%86AI%E5%AE%89%E5%85%A8%E8%AB%AE%E8%A9%A2%E6%96%87%E4%BB%B6.pdf&flag=doc"
    source: "Financial Supervisory Commission (Taiwan), October 2026"
  - title: "115年金融業應用人工智慧(AI)調查結果 (2026 survey of AI use in Taiwan's financial sector)"
    url: "https://www.fsc.gov.tw/ch/home.jsp?id=2&parentpath=0&mcustomize=news_view.jsp&dataserno=202610150002&dtable=News"
    source: "Financial Supervisory Commission (Taiwan), 15 October 2026"
  - title: "盯新興風險 金管會發布金融業運用代理AI諮詢文件"
    url: "https://money.udn.com/money/story/5613/9812557"
    source: "Economic Daily News / Central News Agency, 13 October 2026"
  - title: "Careful Adoption of Agentic AI Services"
    url: "https://www.cisa.gov/resources-tools/resources/careful-adoption-agentic-ai-services"
    source: "CISA and Five Eyes partners, 2026"
  - title: "OWASP Top 10 for Agentic Applications for 2026"
    url: "https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/"
    source: "OWASP GenAI Security Project"
---

**Bottom line:** Taiwan's Financial Supervisory Commission (FSC) has written the most operational supervisory text on AI agents that any Asian regulator has published so far. Its October 2026 consultation does not regulate models; it regulates what an agent can touch, do and spread to. Banks anywhere can lift its core design today: rate each agent use case on three axes, take the highest score, and refuse to automate anything you cannot log, stop, revoke, recover or trace.

*As of December 2026*

Four points carry most of the weight. **The unit of control is the use case, not the platform or the model: an agent is rated by its data, its actions and its reach, and the highest of the three wins.** **The paper lists 59 numbered controls, 28 basic and 31 advanced, across seven zero-trust facets, and calls the whole set "harness engineering".** **Its hardest line is negative: anything lacking logs, a stop, revocation, recovery or traceability "should not be formally automated".** **It is a consultation, not a rule, and the FSC has given no timetable for turning it into guidance.**

## What was published, and what it is not

The FSC released the *Consultation Paper on the Security of Agentic AI Use in the Financial Sector* (金融業運用代理AI安全諮詢文件) on 13 October 2026, with a 30-day comment window on the government's public policy participation platform. The press release frames three consultation themes: security governance (chapter 3), risk rating (chapter 4) and security controls (chapter 5).

The paper is explicit about its own status. It "does not replace" existing law, supervisory rules, outsourcing management or banks' internal controls. Lin Yu-tai, head of the FSC's Department of Information Management, told the Central News Agency that most agentic AI in Taiwan's financial sector is still at the lab stage, that the paper is meant to get ahead of deployment, and that it will move "toward guidance" but with no timetable yet.

Scope is narrower than the headline suggests. The paper targets agents that can connect to, operate, change or trigger a financial institution's operational systems. Personal assistants that summarise, draft or suggest code inside a user's existing permissions can follow existing rules, unless they gain the ability to call tools, pull data across systems, send externally, write to systems or trigger formal workflows. That trigger list is the paper's real definition of an agent.

The context matters. Two days later, on 15 October, the FSC published its 2026 AI usage survey: 164 of 383 financial institutions surveyed (43%) use AI, 76% of those users have adopted generative AI, and 33 firms reported using agentic AI, mostly for data collection, research drafting and code review. The regulator is writing controls while agent deployment is still small, which is the cheapest moment to do it.

## The "digital employee" framing, correctly attributed

Commentary has summarised the paper as "manage agents as digital employees". That phrase is Lin's, from the press briefing, not the document's. Lin's version was memorable: do not just look at model accuracy, look at "what keys it holds and which doors it can open."

The paper itself uses a more precise term. It treats an agent as a **non-human identity (NHI) and workload** with the ability to act, and asks banks to keep it in an "assistive operation, controlled execution" posture inside auditable, interruptible guardrails. The distinction is not pedantic. An employee analogy invites HR-style controls (onboarding, training, appraisal). The NHI framing points to identity and access management: unique identities, no shared credentials, scoped and short-lived tokens, revocation on exit. The second is what the controls actually require.

## The three-axis rating, and why "highest wins" matters

Chapter 4 offers an illustrative four-level scale. Each use case is assessed on three axes:

1. **Data sensitivity**: from public or non-sensitive test data (L1) to highly sensitive, concentrated or high-value data (L4).
2. **Action impact**: from low-impact assistive output that creates no record or system change (L1) to actions affecting core banking, payments, limits or permissions, irreversible dispositions or final compliance decisions (L4).
3. **Capability boundary / spreadability**: from a simple, bounded task (L1) to agents that can escalate privileges, delegate, run in batch, persist, or cross systems (L4).

Three design choices make this stricter than it first looks.

First, the rating is **"take the higher, not the lower"** (就高不就低): if any axis reaches a level, the use case takes it. A low-sensitivity agent that can write to a payment system is still L4.

Second, capability is assessed on **the highest combined capability** of skills, tools, connectors, delegation and workflow. Splitting one process into several "use cases" to keep each one low is explicitly ruled out; if a bank does split, it must record the data flows and delegation between the parts.

Third, **the risk rating does not fall because controls exist**. Controls determine whether a use case at a given level is ready to go live or to gain more automation. They do not change the level. Many internal frameworks net controls against inherent risk and report a lower "residual" score. Taiwan keeps the two apart.

The paper's own customer-service example, as Lin explained it: an agent that gathers complaints and writes summaries is medium-low; once it can draft and send a reply to the customer, it is medium-high.

## 59 controls, seven facets, one control objective set

Chapter 5 maps the controls onto Taiwan's existing zero-trust architecture for the financial sector, then adds two cross-cutting facets. I counted the numbered items in the published text:

| Facet | Basic controls | Advanced requirements | Typical examples |
|---|---|---|---|
| 1. Identity | 7 | 4 | Unique agent identity; no shared or borrowed accounts; delegation records; short-lived task tokens |
| 2. Device / runtime | 4 | 6 | Environment tiering; isolation and resource limits for high-risk agents |
| 3. Network | 3 | 4 | Approved communication paths and egress; micro-segmentation |
| 4. Application & workload | 3 | 4 | Tool and connector inventory; structured interfaces |
| 5. Data | 4 | 5 | Retrieval boundaries; controls on sensitive and bulk access |
| 6. Behaviour control | 4 | 5 | Behaviour boundaries; verifying execution results and state |
| 7. Visibility & analytics | 3 | 3 | Mandatory logs with common identifiers; checking that monitoring works |
| **Total** | **28** | **31** | **59** |

L1 and L2 use cases generally take the basic controls. L3 and L4 should be checked against the advanced requirements. Each facet ends with "system controllability objectives". The recurring five are that an agent's behaviour should be **observable, restrictable, blockable, recoverable and traceable**. Appendix D adds a template governance checklist, an exception-management form, supply-chain fields for AIBOM/SBOM, and 13 example SOC detection rules (MON-01 to MON-13).

Two individual controls are worth quoting for any bank designing an agent platform. Control 1-3 says an agent must not inherit a user's full permissions merely because the user is logged in. Control 1-11 says that where trigger, agent and represented service identities cannot be separated, or actions cannot be tied back to an accountable person and an approval, formal automation should not be opened and existing capability should fall back to read-only, draft or human-assisted mode.

## The go-live gate

Section 4.3 is the part I expect to survive into final guidance almost unchanged. Before any automatic or semi-automatic execution in a formal process, a bank should confirm that data scope, tools, destinations, actions, review method, accountability and records match what was approved. Higher-risk use cases should first run in simulation, shadow mode or a limited pilot, and show they can degrade, block, stop, recover or hand back to humans.

Pre-launch security testing is listed concretely: prompt injection, tool abuse, permission inheritance, memory poisoning, agent-to-agent communication, human-in-the-loop bypass, abnormal exfiltration and batch propagation. Exceptions must be minimal, time-boxed, backed by compensating controls and a remediation path, and may never create logging gaps or remove the ability to stop, revoke, recover or take over manually. L4 high-risk actions may not run automatically without the necessary authorisation, review or blocking mechanisms.

## How it compares with other regimes

| Criterion | Taiwan FSC consultation (Oct 2026) | MAS AI Risk Management Guidelines (final, 2026) | HKMA / SFC approach (2026) |
|---|---|---|---|
| Status | Consultation; no timetable for guidance | Final supervisory guidelines; agentic guidance to be consulted separately | Discussion paper and survey findings; no agent-specific rulebook |
| Unit of control | Agent use case | AI use case, rated by materiality | Firm-level governance and workflows |
| Rating method | Three axes, highest wins, L1–L4 | Materiality assessment driving control intensity | Principles-based |
| Control detail | 59 numbered controls in 7 zero-trust facets | Lifecycle controls (sections 5.3–5.26) | High-level expectations |
| Hard automation line | No formal automation without logs, stop, revocation, recovery, traceability | Human oversight proportionate to risk | Human accountability retained |

For the MAS text, see our [clause-by-clause reading](/en/articles/mas-ai-risk-guidelines-final-text-clause-by-clause). The comparison is not a ranking. Singapore's guidelines are final and cover all AI; Taiwan's paper is a draft and covers only agents. But on agent-specific engineering detail, Taiwan is ahead.

## Our view

The paper's real contribution is to make **reach** a first-class risk axis. Most bank AI frameworks were built for models that score or classify: the risk lives in the output. An agent's risk lives in its permissions and in how far a mistake can travel before a human sees it. By rating "capability boundary / spreadability" alongside data and impact, and by refusing to let controls lower the rating, the FSC has written down what model risk frameworks have been missing.

I see three weaknesses. The L1–L4 table is "illustrative", which invites every bank to recalibrate it until most use cases land at L2. The paper says little about cost: 31 advanced requirements for every L3 use case is a platform programme, and small institutions will struggle without shared tooling. And the paper does not yet address the bank-to-customer edge, where a customer's own agent is the counterparty. We discuss that liability gap in [who pays when AI agents move money](/en/articles/who-pays-when-ai-agents-move-money).

The "not formally automated" rule is the line I would adopt immediately, regardless of jurisdiction. It is the same test we proposed for kill switches in [can banks stop their AI agents](/en/articles/can-banks-stop-their-ai-agents): if you cannot stop it, roll it back and reconstruct what it did, it is not ready.

## What banks should do

1. **Build a use-case register before a platform.** List every agent and record purpose, users, data sources, tools, write destinations, delegation and batch capability. That register is the FSC's management unit and will be the first thing any supervisor asks for.
2. **Rate on three axes and keep inherent and residual apart.** Score data, action and reach separately; take the highest; report control maturity as a separate readiness measure.
3. **Give every agent its own identity.** No shared service accounts, no borrowed personal credentials, short-lived task-scoped tokens, and automatic revocation when the use case retires or the owner leaves.
4. **Gate go-live on the five capabilities.** Before any write or send, demonstrate logging, stop, revocation, recovery and traceability in a shadow run.
5. **Test the agent-specific attack list.** Prompt injection, tool abuse, permission inheritance, memory poisoning and HITL bypass belong in pre-launch testing, mapped to the OWASP Top 10 for Agentic Applications.
6. **Feed your SOC.** Adapt the MON-01 to MON-13 examples into detection rules for agent behaviour, and route them into existing SIEM and incident response.

## FAQ

### Is Taiwan's agentic AI paper binding on banks?
No. It is a consultation paper published by the FSC on 13 October 2026 with a 30-day comment period. It states that it does not replace existing law or internal control requirements, and the FSC has said it will move toward guidance without giving a timetable.

### How does the FSC rate the risk of an AI agent?
By use case, on three axes: data sensitivity, action impact, and capability boundary or spreadability. The use case takes the highest level reached on any axis, from L1 (low) to L4 (high), and existing controls do not lower that level.

### How many controls does the consultation contain?
Fifty-nine numbered controls: 28 basic controls and 31 advanced requirements across seven facets (identity, device/runtime, network, application and workload, data, behaviour control, visibility and analytics). L3 and L4 use cases are expected to be checked against the advanced requirements.

### Did the FSC call AI agents "digital employees"?
The phrase came from Lin Yu-tai, head of the FSC's information management department, at the press briefing. The document itself treats an agent as a non-human identity and workload that can act, and builds its controls on zero-trust identity and access principles.

### What is the single most important requirement?
That agents lacking necessary logs, or that cannot be stopped, revoked, recovered or traced, should not be formally automated. Any bank can adopt this gate now, whatever its regulator.
