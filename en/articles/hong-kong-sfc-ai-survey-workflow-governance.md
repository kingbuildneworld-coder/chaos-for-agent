---
title: "Hong Kong's SFC Has Stopped Asking About Models: What Its Large-Firm AI Survey Means for Agent Governance"
date: 2026-12-23
lang: en
zh_slug: sfc-large-firm-ai-readiness-survey-agentic-ai
description: "The SFC's first Large Firm AI Readiness Survey found 6 of 20 large firms running agentic AI in production. Its real signal is a shift from model governance to end-to-end workflow governance. What the data say and what banks should do."
tags: ["AI agents", "AI governance", "Bank regulation", "Hong Kong", "Model risk"]
schema_type: Article
author: "Chao Pih"
references:
  - title: "Large Firm AI Readiness Survey: The adoption of artificial intelligence in Hong Kong's financial markets"
    url: "https://www.sfc.hk/-/media/EN/files/COM/Reports-and-surveys/SFC_LargeFirmAIReadinessSurvey_02112026_EN.pdf?rev=e731b66c8d164c51a9626b70e4afe111"
    source: "Securities and Futures Commission, November 2026"
  - title: "SFC to offer additional guidance on agentic AI adoption"
    url: "https://www.thestandard.com.hk/finance/article/347221/SFC-to-offer-additional-guidance-on-agentic-AI-adoption"
    source: "The Standard (Hong Kong), November 2026"
  - title: "Synopsis of panel remarks at Hong Kong FinTech Week 2026"
    url: "https://www.sfc.hk/-/media/EN/files/COM/Speech/Synopsis_Panel-remarks-at-Hong-Kong-FinTech-Week-2026_FINAL.pdf?rev=55d68a0257194feeb8b66cd289bcb5e0"
    source: "Securities and Futures Commission, November 2026"
  - title: "金管會發布「金融業運用代理AI安全諮詢文件」 (Taiwan FSC agentic AI consultation)"
    url: "https://www.fsc.gov.tw/ch/home.jsp?dataserno=202610130003&dtable=News&id=96&mcustomize=news_view.jsp&parentpath=0"
    source: "Financial Supervisory Commission (Taiwan), 13 October 2026"
  - title: "OWASP Top 10 for Agentic Applications for 2026"
    url: "https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/"
    source: "OWASP GenAI Security Project"
---

**Bottom line:** Hong Kong's Securities and Futures Commission surveyed 20 large firms and found that 6 already run agentic AI in production and 5 more in controlled pilots. The headline number matters less than the supervisory turn it justifies: the SFC says governance "must extend beyond models" to end-to-end workflows, and it plans principles-based guidance for AI with greater autonomy. Banks should read it as a preview of how supervisors will examine agents everywhere: by what they are authorised to access, decide and do.

*As of December 2026*

The survey's key findings in brief: **30% of the surveyed firms (6 of 20) permit agentic AI in live production; with pilots, the share is 55%.** **Few agents yet hold real authority: two firms reported agents that can modify records, one that can initiate trades and one that can approve decisions.** **Governance, not models, is the main bottleneck: 17 of 20 firms (85%) struggle to scale governance, lifecycle controls and inventories.** **The SFC's stated direction is "human-anchored, end-to-end workflow governance", explicitly without blanket human-approval requirements.**

## The survey in numbers

The SFC surveyed 20 large financial firms in July and August 2026, covering 78 affiliated licensed corporations that together account for over 75% of reported securities transactions in Hong Kong. The report was published in November 2026 under three labels that double as its policy stance: safety-first, human-anchored, collaboration-led.

The sample is small and skewed to the largest groups, so the percentages are not a market-wide adoption rate. They are better read as the leading edge.

| Indicator | Result (of 20 firms) |
|---|---|
| Agentic AI permitted in live production | 6 (30%) |
| Agentic AI in controlled pilots or tests | 5 (25%) |
| Developing or considering agentic AI | 9 (45%) |
| Expect agentic adoption to increase in 12 months | 16 (80%): 5 substantial, 11 modest |
| AI connected to messaging or document repositories | 17 each (85%) |
| AI connected to CRM / customer-data systems | 11 (55%) |
| AI connected to trading, order or portfolio systems | 8 (40%) |
| Using or evaluating frontier AI for cyber defence | 18 (90%) |
| Top adoption barrier: integration and controlled scaling | 14 (70%) |
| Top governance challenge: scaling governance, lifecycle controls, inventories | 17 (85%) |

At Hong Kong FinTech Week, SFC chief executive Julia Leung described the same results as 30% of firms using agentic AI in operations and 25% piloting it, according to *The Standard*. Both framings are consistent with the 6-and-5 split in the report.

## What the agents are actually allowed to do

The survey asked which actions firms' agents could take without human intervention. The picture is of wide connectivity and narrow authority. In production or pilot, two firms reported agents that can modify records, one that can initiate trades and one that can approve decisions. Most reported autonomy sits lower down the ladder: retrieving information, generating content, querying internal systems, sending communications and triggering workflows.

The report's eight illustrative use cases show the pattern. A research question-answering tool reported as "fully agentic" runs without client contact and with continuous quality testing. A software-development agent researches issues, writes and debugs code and tests software, but human-in-the-loop controls apply specifically to operations that write or execute code. An enhanced due-diligence assistant drafts investigation reports as decision support. A reinforcement-learning system makes intraday execution and hedging decisions inside electronic-trading limits and monitoring.

The SFC draws the analytical line itself: risk assessment "should distinguish [an application's] ability to retrieve information from its authority to modify records, initiate an action or approve a decision." That sentence is, in effect, the outline of future guidance.

## From model governance to workflow governance

Traditional model risk management asks whether a model is conceptually sound, well validated and monitored. The SFC argues that this is "necessary" but "insufficient" once an application can draw on internal communications, client information or operational systems. The risk now sits in the chain: the model, the data sources, the interfaces and the downstream process, including what happens when connected data goes stale, access rights change or a connected service fails.

The supervisory language that follows is specific. Firms should take "an end-to-end view of workflows, encompassing objectives, operating boundaries, data flows, permissions and dependencies", with clear ownership and with monitoring and intervention proportionate to the sensitivity of the information and the consequences of permitted actions. The glossary extends the AI inventory to agents: for agentic systems, the inventory "also supports visibility over material agents and their authorised activities."

Three implications follow for any bank:

- **The inventory changes shape.** A model inventory lists models. A workflow inventory lists agents, the systems they connect to and the actions they are authorised to take.
- **Validation changes scope.** Testing must cover tool calls, permissions and failure of connected services, not just output quality.
- **Ownership becomes end-to-end.** Someone must own the workflow outcome, not only the model.

## What the SFC says it will do

Section 4 of the report sets out four supervisory implications. On governance, the SFC "should develop practical, principles-based guidance for applications involving greater autonomy or consequential actions", focused on preserving human accountability across the workflow and keeping controls proportionate to what AI is authorised to access, decide and do, "rather than prescribing particular technologies or imposing blanket human-approval requirements."

That last clause deserves attention. "Human-anchored" governance, in the SFC's words, "should not require manual approval of every output or action." The regulator is warning against a lazy reading of human-in-the-loop that turns every agent into a queue of rubber stamps. Human oversight is meant to sit where authority and impact are high.

On cyber resilience, the report pairs the survey with an enhanced cybersecurity circular to licensed corporations on AI-enabled attacks, and says the SFC will assess how firms manage dependencies on AI systems and third-party providers and how they maintain critical operations during disruption.

The third label, "collaboration-led", is more than a slogan. The report commits the SFC to continuous knowledge building with industry, technology providers, academia and other authorities, and cites initiatives such as CrypTech and a planned revamp of the Business Risk Management Questionnaire (BRMQ) as chances to redesign how regulatory information is produced and analysed. It also adds a firm boundary: collaboration "should not dilute individual firms' responsibility" for the risks and outcomes of their own AI deployments. Shared tooling and industry forums can close capability gaps; they cannot be cited as a defence when an agent goes wrong.

## How Hong Kong's approach compares

| Criterion | SFC (Hong Kong), Nov 2026 | FSC (Taiwan) consultation, Oct 2026 | Typical bank model-risk framework |
|---|---|---|---|
| Unit of governance | End-to-end workflow | Agent use case | Model |
| Key risk variable | Authority to access, decide and act | Data sensitivity, action impact, reach | Model error and misuse |
| Human oversight | Proportionate; no blanket approval | Mandatory for irreversible, high-impact actions | Model owner and validator sign-off |
| Inventory | Includes material agents and their authorised activities | Use-case register with tools, data, destinations | Model inventory |
| Instrument | Survey report; guidance planned | Draft with 59 numbered controls | Internal policy |

Taiwan's paper (see our [reading of the FSC consultation](/en/articles/taiwan-fsc-agentic-ai-consultation-digital-employee)) is far more prescriptive. Hong Kong has chosen principles plus supervision. They converge on the same object: what the agent is allowed to do.

## Our view

The most useful number in the report is not the 30%. It is the 85% of firms that say scaling governance, lifecycle controls and inventories is a challenge. Agentic AI is arriving into control frameworks built for static models, and firms know it.

I would draw three conclusions. First, the gap between connectivity and authority will close. Today 40% of the surveyed firms connect AI to trading or portfolio systems, but very few let it act there. Once these connections exist, the business pressure to let agents act on them will be constant. Controls need to be in place before that pressure wins.

Second, the SFC's refusal to impose blanket human approval is right, but it moves the burden to the firm. A firm that chooses not to put a human on every action must be able to show why that action's authority and impact are low, and that it can stop and reverse the agent if it is wrong. That is an evidence problem, which is why logging and identity matter as much as model quality. We set out the minimum audit trail in our piece on [agent identity and audit trails](/en/articles/bank-ai-agent-identity-audit-trail).

Third, the survey quietly confirms concentration risk. The governance challenges include "third-party or concentration risk", and frontier models for cyber defence come from a handful of providers. We argued in [one model, many banks](/en/articles/bank-ai-provider-concentration-common-mode-risk) that this creates common-mode failure across institutions.

A caveat on the evidence: these are self-reported answers from 20 firms. The report itself notes that frequencies "do not indicate severity or establish control failures". Treat them as a map of intentions, not of outcomes.

## What banks should do

1. **Rebuild the AI inventory around workflows.** For each agent, record its objective, the systems it reads, the systems it can write to, the actions it can take autonomously, and the human owner of the outcome.
2. **Grade authority separately from accuracy.** Use a simple ladder (retrieve, generate, query, send, trigger, modify, transact, approve) and attach control intensity to the rung, not to the model.
3. **Put humans where authority is, not everywhere.** Reserve pre-approval for modifying records, initiating transactions and approving decisions; use monitoring, sampling and fast reversal for the rest.
4. **Test dependencies, not just outputs.** Include stale data, revoked access and outage of a connected service in pre-production testing.
5. **Prepare for guidance now.** The SFC has said principles-based guidance is coming. Firms that can already show an authority-graded agent register will find it cheap to comply.

## FAQ

### How many Hong Kong firms use agentic AI according to the SFC survey?
Of 20 large firms surveyed in July–August 2026, six permit agentic AI in live production and five in controlled pilots, together 55%. The remaining nine are developing or considering use cases. The sample covers firms accounting for over 75% of securities transactions, so it reflects the largest players, not the whole market.

### What actions are AI agents allowed to take at these firms?
Mostly retrieving information, generating content, querying systems, sending communications and triggering workflows. In production or pilot, only two firms reported agents that can modify records, one that can initiate trades and one that can approve decisions.

### What does "end-to-end workflow governance" mean?
It means governing the whole chain an AI application operates in: its objectives, boundaries, data flows, permissions, dependencies, monitoring and intervention, with clear ownership. The SFC says model-level governance is necessary but insufficient once AI connects to client data or operational systems.

### Will the SFC require human approval for every AI action?
No. The report says human-anchored governance should not require manual approval of every output or action, and that future guidance will avoid blanket human-approval requirements. Controls should be proportionate to what the AI is authorised to access, decide and do.

### Is the SFC issuing new rules on agentic AI?
The report says the SFC should develop practical, principles-based guidance for applications with greater autonomy or consequential actions. As of December 2026, that guidance had been announced as planned, not published.
