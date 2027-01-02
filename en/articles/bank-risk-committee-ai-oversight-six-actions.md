---
title: "The Risk Committee's Two AI Jobs: Six Actions to Govern AI and Govern With It"
date: 2026-12-23
lang: en
zh_slug: ai-empowered-bank-risk-committee
description: "Bank risk committees now approve high-risk AI in China and inherit gaps US model-risk guidance left open. Six actions adapt McKinsey's board playbook to the risk committee, plus a dashboard and regime comparison."
tags: ["AI governance", "Model risk", "Bank regulation", "Risk committee", "AI agents"]
schema_type: Article
author: "Chao Pih"
references:
  - title: "Guiding Opinions on the Safe Development and Application of AI in Banking and Insurance (Jin Fa [2026] No. 8)"
    url: "https://www.hunan.gov.cn/zqt/zcsd/202606/t20260622_34008933.html"
    source: "National Financial Regulatory Administration (reproduced by Hunan Provincial Government), 2026-06-18"
  - title: "SR 26-2: Revised Guidance on Model Risk Management"
    url: "https://www.federalreserve.gov/supervisionreg/srletters/sr2602.htm"
    source: "Board of Governors of the Federal Reserve System, 2026-04-17"
  - title: "Agencies Revise the Interagency Model Risk Management Guidance"
    url: "https://www.fdic.gov/news/financial-institution-letters/2026/agencies-revise-interagency-model-risk-management-guidance"
    source: "FDIC, 2026-04-17"
  - title: "OCC Supervisory Framework for Bank Use of Super Intelligence"
    url: "https://www.occ.gov/news-issuances/news-releases/2026/nr-occ-2026-97a.pdf"
    source: "Office of the Comptroller of the Currency, November 2026"
  - title: "The AI reckoning: How boards can evolve"
    url: "https://www.mckinsey.com/capabilities/mckinsey-technology/our-insights/the-ai-reckoning-how-boards-can-evolve"
    source: "McKinsey & Company, 2025-12-04"
  - title: "Governance of AI: A critical imperative for today's boards, 2nd edition"
    url: "https://www.deloitte.com/global/en/issues/trust/progress-on-ai-in-the-boardroom-but-room-to-accelerate.html"
    source: "Deloitte Global Boardroom Program, 2025"
  - title: "AI Omnibus enters into force"
    url: "https://digital-strategy.ec.europa.eu/en/news/ai-omnibus-enters-force"
    source: "European Commission, 2026-07-27"
---

**Bottom line:** A bank's risk committee now has two AI jobs: approving and overseeing AI as a source of risk, and using AI to make its own oversight sharper. China's June 2026 guidance makes the first job explicit by requiring risk-committee approval for high-risk AI, while US model-risk guidance revised in April 2026 leaves generative and agentic AI outside its scope, so committees must fill that gap themselves. The practical answer is six actions adapted from board governance, a consequence-based tiering of use cases, and a dashboard the committee can actually challenge.

*As of December 2026*

**In China, high-risk AI applications in credit, trading, valuation and risk management may only go live after approval by the institution's risk management committee.** **The US agencies' revised model risk guidance (SR 26-2) explicitly excludes generative and agentic AI, leaving committees to set their own controls.** **Two-thirds of directors in Deloitte's 2025 survey said their boards had "limited to no knowledge or experience" with AI.** **The risk committee's scarcest asset is not AI tools but an AI risk view it can interrogate and trace.**

## Which committee are we talking about?

"Risk committee" means different things in different banks. For AI, three levels matter:

- **Board risk committee:** sets AI risk appetite, reviews material AI risks, and satisfies itself that management can manage them.
- **Executive or management risk committee:** approves high-risk use cases, reviews model-risk reports, and decides limits and mitigations.
- **Execution functions:** model risk management, validation and business risk units, which test, monitor and escalate.

This article is about the first two levels, where accountability sits. The third level is the committee's information source. Many banks treat "AI in risk" as a third-level topic, meaning machine learning inside fraud or credit models. The harder question sits higher up: can the people accountable for risk understand and challenge AI well enough to govern it?

## Why the agenda item is no longer optional

### Regulators named the committee

China's National Financial Regulatory Administration (NFRA) issued 32 guiding opinions on AI in banking and insurance on 18 June 2026. Three provisions land directly on committees. Article 1 requires the board to designate a specialised committee responsible for AI development and application. Article 16 classifies as high-risk any AI applications involving fund trading, asset valuation, credit approval, underwriting and claims, and risk management, plus generative AI scenarios directly tied to customer interests or contract formation, and says high-risk AI applications "must be approved by the institution's risk management committee" before implementation. Article 29 requires institutions using generative AI for public-facing or high-risk applications to report to the NFRA.

### US guidance left a hole

On 17 April 2026 the Federal Reserve, OCC and FDIC replaced SR 11-7 with revised model risk guidance (SR 26-2). It is expected to be most relevant to banks with more than $30 billion in assets and it states that generative and agentic AI models are not within its scope. The OCC followed in November 2026 with a supervisory framework for examiners covering what US agencies now call "Super Intelligence" (SI), applicable mainly to generative and agentic systems. It says banks are not required to define a separate SI risk appetite, but expects board and management reporting on material use cases, incidents and concentrations "in a form that supports timely challenge and action." In plain terms: the examiner will judge whether the committee challenged anything.

### Europe has a hard date

Under the EU AI Act, AI systems used to evaluate the creditworthiness of individuals are high-risk. The 2026 AI Omnibus moved the application date for these Annex III obligations to 2 December 2027. Banks with EU retail lending have one more budgeting cycle.

## How the regimes compare

| Criterion | China (NFRA guidance, June 2026) | United States (SR 26-2 plus OCC SI framework) | European Union (AI Act as amended) |
|---|---|---|---|
| Binding force | Guiding opinions with supervisory follow-up | Guidance; examiner framework is not a rule | Regulation |
| Who must approve high-risk AI | Risk management committee (Art. 16) | Not prescribed; approval authority at lifecycle gates expected | Provider and deployer obligations, not a named committee |
| What counts as high-risk | Trading, valuation, credit approval, underwriting, risk management, customer-facing GenAI | Consequence-based tiers; example Tier 1: autonomous payment agent, real-time credit decisioning | Annex III list, including creditworthiness of natural persons |
| Generative and agentic AI | In scope; agent risks named (Art. 25) | Outside SR 26-2; covered by OCC examiner framework | In scope via use case |
| Human control | Human review nodes; emergency-stop and exit conditions (Arts. 17, 22) | Human-in-the-loop or on-the-loop calibrated to consequence | Human oversight obligations |
| Key date | Effective 18 June 2026 | SR 26-2 effective 17 April 2026 | Annex III obligations from 2 December 2027 |

The regimes disagree on form but agree on substance: classify by consequence, approve the dangerous use cases at a senior level, keep a human able to stop the system, and keep records good enough to reconstruct a decision.

## Six actions, rewritten for the risk committee

McKinsey's December 2025 article on boards and AI proposed six governance actions. The framework fits boards in general; below we restate each for a bank risk committee, which has narrower scope and sharper tools.

### 1. Fix the scope: inventory and tiers

McKinsey's first action is aligning on "AI posture." For a risk committee the equivalent is agreeing what exists and how dangerous each item is. That means a complete inventory of AI use cases, including vendor features switched on inside existing software, and a tier for each. The OCC's illustrative tiers are a usable starting point: Tier 1 for direct, hard-to-reverse, high-impact actions such as an autonomous payment agent; Tier 4 for internal productivity tools with no customer or financial data. The NFRA's Article 15 factors (business importance, scale, customer impact, model dependence and complexity) can be scored on the same sheet.

### 2. Clarify decision rights

McKinsey's second action is defining what the full board sees, what goes to committees, and what does not need discussion. For the risk committee, Tier 1 and Tier 2 approvals, material changes to approved use cases, and suspensions belong on the agenda. Under the NFRA guidance, high-risk approval cannot be delegated below the risk committee. Everything else should be approved under delegated authority with a quarterly list for noting.

### 3. Codify the policy

McKinsey notes that fewer than 25% of companies have board-approved, structured AI policies, citing NACD data. A risk-committee policy should state four things: when a pilot earns the right to scale, where human sign-off is mandatory, what vendors must allow (audit rights, change notices, data-use limits), and which incidents reach the committee and how fast. The OCC framework adds one that most policies miss: a vendor that adds AI features to a product already in use should trigger reassessment.

### 4. Hear from the people running the agents

McKinsey urges boards to engage beyond the CEO and CFO. For a risk committee this means hearing directly from use-case owners and from the staff who review AI outputs. The OCC framework asks how many agents, accounts or alerts one person can credibly monitor and warns that bulk approval "could reduce review quality." The committee should ask that question of the front line directly, not of a summary deck.

### 5. Tie AI to value and to risk metrics

Only about 15% of boards currently receive AI-related metrics, according to NACD data cited by McKinsey. Risk committees should demand a short, stable set (see the dashboard below) and refuse packs that report only adoption and savings.

### 6. Build fluency

Deloitte's 2025 survey of 695 directors and executives in 56 countries found 66% saying their boards had "limited to no knowledge or experience" with AI, down from 79% a year earlier; 31% said AI was not on the board agenda. Fluency for a risk committee is specific: understanding non-determinism, why an explanation tool does not reveal a model's reasoning (a point the OCC framework makes explicitly), and what a vendor model update does to a validated baseline.

## The second job: governing with AI

The committee can also use AI on its own work. Sensible uses include reconciling the AI inventory against procurement and access logs to find unregistered use, summarising incident and override records across business lines, and drafting challenge questions on validation reports. Each of these is decision support, and the committee should hold its own tools to the standard it applies to the business: known source data, versioned prompts, and a human who signs the conclusion. A committee that cannot trace how its own briefing was produced has no standing to demand traceability elsewhere.

## A dashboard the committee can challenge

| Metric | Why it matters | Trigger for escalation (illustrative) |
|---|---|---|
| Count of Tier 1–2 use cases, new and changed this quarter | Shows whether approvals keep pace with deployment | Any Tier 1 change not approved by committee |
| Human override rate by use case | Too low may mean rubber-stamping; too high means the model is not fit | Sharp change against prior quarter |
| Incidents and near-misses, by severity | Hallucination, misfire, scope drift, data exposure | Any customer-harm incident |
| Time from alert to human decision | Tests whether escalation is real | Above the policy limit |
| Fallback drill results | Proves manual or backup process works (NFRA Art. 17) | Any failed drill |
| Vendor model or feature changes | Silent changes invalidate validation | Unannounced change on Tier 1–2 |
| Concentration: share of Tier 1–2 use cases on one provider | Common-mode failure | Above appetite limit |

The escalation triggers are examples to calibrate, not benchmarks.

## Our view

Most bank risk committees are being asked to approve AI with information built for IT steering committees: project status, cost and benefit. That is the wrong pack. The committee's real product is challenge, and challenge needs comparable numbers over time, a tiering that business lines cannot game, and incident data that arrives before the quarterly meeting.

We also think the US gap is underrated. Because SR 26-2 carves out generative and agentic AI, a US bank could have an immaculate model risk programme and no formal control over its riskiest new systems. The OCC framework narrows the gap for examiners, but it is explicitly a non-binding, living document. Committees should not wait for a rule; they should apply the tiering now and record why.

For the broader governance picture, see our [three-direction framework for banking AI governance](/en/articles/banking-ai-governance-three-directions-framework). This article deliberately stays at committee level.

## What banks should do

1. **Name the committee and its remit in writing:** which AI decisions it approves, which it notes, and which are delegated.
2. **Adopt one consequence-based tiering** that combines the OCC factors (consequence, reversibility, autonomy, data sensitivity, explainability, provenance) with any local regulatory criteria, and apply it to every use case, including vendor-embedded features.
3. **Approve Tier 1 and Tier 2 use cases at committee**, with a named accountable executive, a stop condition and a tested fallback for each.
4. **Install the dashboard** and keep its definitions stable for at least four quarters so trends mean something.
5. **Require between-meeting escalation** for customer-harm incidents and unannounced vendor model changes on high-tier systems.
6. **Run a fluency programme with test questions**, not slides: members should be able to explain why a passing validation can be invalidated by a vendor update.
7. **Apply the committee's own standard to its AI-assisted packs**: sources, versions and a human sign-off on every AI-drafted analysis.

## FAQ

### Does a bank risk committee have to approve AI use cases?
In China, yes for high-risk applications: the NFRA's June 2026 guidance says high-risk AI applications must be approved by the institution's risk management committee before implementation. US and EU rules do not name a committee, but US examiners expect approval authority at lifecycle gates and the EU AI Act imposes obligations on high-risk systems such as credit scoring.

### Does SR 26-2 cover generative AI?
No. The revised interagency model risk guidance issued on 17 April 2026 states that generative and agentic AI models are not within its scope; its principles apply to traditional statistical models and non-generative, non-agentic AI. The OCC's separate November 2026 examiner framework addresses generative and agentic systems but is not a binding rule.

### What are McKinsey's six board actions on AI?
McKinsey's December 2025 article lists: align on AI posture and review it annually; clarify ownership of AI oversight; codify an AI governance policy framework; engage more broadly with those doing the work; tie AI investment to business value; and build AI fluency. This article adapts each to a bank risk committee.

### What metrics should a risk committee see on AI?
A short, stable set: the number of high-tier use cases and changes, human override rates, incidents by severity, time from alert to human decision, fallback drill results, vendor model changes and provider concentration. The aim is to support challenge, not to report adoption.

### When do EU AI Act rules on credit scoring apply?
After the AI Omnibus entered into force on 27 July 2026, the obligations for high-risk systems listed in Annex III, which include AI used to evaluate the creditworthiness of individuals, apply from 2 December 2027.

### Should the risk committee use AI itself?
It can, for decision support such as reconciling inventories or summarising incidents, provided the committee applies its own standards: known data sources, versioned prompts and a human who signs off. Using AI without traceability would undermine the committee's authority to demand it from the business.
