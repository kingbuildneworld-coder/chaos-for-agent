---
title: "Shanghai's 16 AI Measures for Banks, Read as a Compliance Checklist"
date: 2026-12-23
lang: en
zh_slug: shanghai-ai-finance-measures-implementation
description: "Shanghai's September 2026 measures on AI in banking and insurance are mostly encouragement. About ten items are real obligations, and most restate NFRA's June 2026 guidance. Here is what is new, what is not, and a three-phase plan."
tags: ["AI governance", "Bank regulation", "China", "Model risk", "Generative AI"]
schema_type: Article
author: "Chao Pih"
references:
  - title: "上海金融监管局关于印发《推动上海银行业保险业人工智能应用的若干措施》的通知 (沪金发〔2026〕19号)"
    url: "https://www.nfra.gov.cn/branch/shanghai/view/pages/common/ItemDetail.html?docId=1273268&itemId=998"
    source: "NFRA Shanghai Office, signed 18 September 2026, published 24 September 2026"
  - title: "国家金融监督管理总局关于银行业保险业人工智能安全开发应用的指导意见 (金发〔2026〕8号)"
    url: "https://www.nfra.gov.cn/cn/view/pages/ItemDetail.html?docId=1261784&itemId=928"
    source: "National Financial Regulatory Administration, 18 June 2026"
  - title: "Taiwan FSC consultation on agentic AI security in the financial sector"
    url: "https://www.fsc.gov.tw/ch/home.jsp?dataserno=202610130003&dtable=News&id=96&mcustomize=news_view.jsp&parentpath=0"
    source: "Financial Supervisory Commission (Taiwan), 13 October 2026"
  - title: "Large Firm AI Readiness Survey"
    url: "https://www.sfc.hk/-/media/EN/files/COM/Reports-and-surveys/SFC_LargeFirmAIReadinessSurvey_02112026_EN.pdf?rev=e731b66c8d164c51a9626b70e4afe111"
    source: "Securities and Futures Commission (Hong Kong), November 2026"
  - title: "SR 26-2: Revised Guidance on Model Risk Management"
    url: "https://www.federalreserve.gov/supervisionreg/srletters/SR2602.htm"
    source: "Board of Governors of the Federal Reserve System, 17 April 2026"
---

**Bottom line:** The NFRA Shanghai Office's 16 measures on AI in banking and insurance (Hu Jin Fa [2026] No. 19) read like a promotion document, but roughly ten items carry mandatory language. Most of those restate obligations already in NFRA's national guidance of June 2026; Shanghai's real additions are sharper on timing and scope. A bank in Shanghai should treat the national guidance as the rulebook and the local measures as a statement of how the local office will check it.

*As of December 2026*

The short version: **Only items 10 to 13 contain hard "shall" obligations; items 1 to 9 and 14 to 16 mainly encourage or support.** **The core obligations (risk-committee approval of high-risk AI, human intervention, outsourcing firewalls, reporting) already exist in NFRA's 金发〔2026〕8号.** **Shanghai adds specificity: generative AI must be reported "before launch", and filing covers self-built, fine-tuned, privately deployed and API-called models alike.** **"Decoupling" the base model from applications is supported, not required, though it is the measure most worth doing anyway.**

## What was issued

The NFRA Shanghai Office signed the *Several Measures to Promote AI Application in Shanghai's Banking and Insurance Sectors* on 18 September 2026 and published them on 24 September. The document has 16 numbered measures in three parts:

- **Part 1, Strengthening digital-intelligence empowerment (items 1–7):** scenario use, compute, vertical models, data, a "data + model" double loop, enterprise AI platforms and the ecosystem.
- **Part 2, Consolidating foundations (items 8–13):** governance structure, talent, compliance, outsourcing, model risk and security.
- **Part 3, Support mechanisms (items 14–16):** supervisory support and pilots, industry exchange, and access to government resources.

The text itself says it implements the NFRA's *Guiding Opinions on the Safe Development and Application of AI in Banking and Insurance* (金发〔2026〕8号), issued on 18 June 2026. That relationship is the key to reading it.

## Separating obligations from encouragement

Chinese regulatory drafting signals force through verbs. "应当" (shall) and "须" (must) create obligations. "鼓励" (encourage), "支持" (support) and "推动" (promote) describe policy direction. Read with that lens, the 16 measures split cleanly.

Items 1 to 9 are almost entirely encouragement: use AI in marketing, credit and claims; rent or buy compute; adopt a "general model as fallback, industry model for deployment" procurement strategy; build knowledge bases and quality data sets; build an enterprise AI platform with microservices; train staff. Item 14 is the supervisor's side: Shanghai will seek to join NFRA's regional pilot for customer-facing large models and study a "tolerant and prudent" tiered framework with differentiated tolerance for incidents.

The obligations sit in items 10 to 13. Counting each distinct "shall" duty gives roughly ten:

| # | Obligation (Shanghai measure) | Already in NFRA 金发〔2026〕8号? | What Shanghai adds |
|---|---|---|---|
| 1 | Data compliance system for lawful collection, storage and use (item 10) | Yes, data governance chapter | Nothing material |
| 2 | File or register public-facing generative AI models with the cyberspace authority (item 10) | Partly: item (5) requires externally sourced GenAI models to be filed | Explicitly covers self-developed, fine-tuned, privately deployed and API-called models |
| 3 | Access control for high-risk AI scenarios, approved by the risk management committee (item 10) | Yes, item (16) | Adds "risk-controllable, cost-intensive, value-adding" admission principles |
| 4 | Periodic security assessment and audit of AI systems (item 10) | Broadly yes | Nothing material |
| 5 | Human monitoring and intervention at key steps of high-risk applications, plus emergency procedures (item 10) | Yes, item (17) | Nothing material |
| 6 | Report public-facing or high-risk generative AI to the Shanghai office **before launch** (item 10) | Yes, item (29) requires reporting | Sets the timing: before the scenario goes live |
| 7 | Bring external AI services into IT outsourcing risk management, with a "firewall" and list-based management of providers (item 11) | Yes, item (18) | Nothing material |
| 8 | Report material outsourcing (concentrated sensitive data or major operational impact) in advance (item 11) | Covered by existing outsourcing rules | Applies it explicitly to AI services |
| 9 | Model risk management system covering architecture, training, data quality and outputs; improve explainability (item 12) | Yes | Nothing material |
| 10 | Secure, trustworthy AI infrastructure; data-security rules for training; defences against deepfakes and model vulnerabilities (item 13) | Yes, security chapter | Mentions deepfake abuse specifically |

On a strict reading, Shanghai has created little new law. What it has created is a local checklist that tells banks which national obligations its examiners will test first.

## The four deployment forms

The most practically important sentence is in item 10. Banks must file or register public-facing generative AI models "including but not limited to" self-developed, fine-tuned, privately deployed and API-called cases.

This closes a common argument. Banks that call a third-party model through an API, or that fine-tune an open-weight model on-premises, sometimes treat the filing as the provider's problem. Shanghai's wording makes it the bank's problem whenever the service faces the public. Combined with the "before launch" reporting duty, it creates a two-step gate for any customer-facing generative AI: filing or registration with the cyberspace authority, then a report to the Shanghai office before go-live.

For internal-only tools, neither gate applies on this wording, unless the tool falls into a high-risk scenario. NFRA's item (16) defines high-risk applications broadly: generative AI used in fund transactions, asset valuation, credit approval, underwriting and claims, risk management, and scenarios directly tied to customer interests or the formation of financial contracts. An internal credit-memo drafting agent is therefore inside the high-risk regime even though it never faces a customer.

## The decoupling sentence: supported, not required

Item 10 also says Shanghai "supports" (支持) banks in decoupling the model base from upper-layer applications and preparing alternatives such as multi-model deployment and human takeover, to ensure business continuity.

Some commentary has read this as an obligation. It is not. The verb is "support", in a sentence that sits apart from the surrounding "shall" duties. A bank that fails to decouple is not in breach.

I would still treat it as the most valuable sentence in the document. A bank whose applications are hard-wired to one model cannot meet the human-takeover and emergency-stop duties in item 10 or NFRA item (17) without halting the service. Decoupling is how the mandatory duties become achievable. It is also the best defence against provider concentration, a theme we explore in [one model, many banks](/en/articles/bank-ai-provider-concentration-common-mode-risk).

## How Shanghai compares with its neighbours

| Criterion | Shanghai measures (Sep 2026) | Taiwan FSC agentic AI consultation (Oct 2026) | Hong Kong SFC survey (Nov 2026) |
|---|---|---|---|
| Legal force | Local implementation of binding national guidance | Consultation, non-binding | Survey report; guidance planned |
| Scope | All AI, with generative AI focus | AI agents connected to operational systems | All AI at large firms |
| High-risk trigger | Use in credit, valuation, trading, claims, risk management, customer-interest scenarios | Three axes: data, action impact, reach | Authority to access, decide and act |
| Approval body | Risk management committee | Use-case owner and governance roles | Firm governance |
| Pre-launch duty | Report to Shanghai office before launch | Shadow run and security testing | None specified |
| Agents specifically | "Steadily explore" financial agents | Entire document | Section on agentic AI |

Shanghai regulates through approval and reporting; Taiwan through engineering controls; Hong Kong through supervisory expectations. A bank operating across all three needs one internal standard that meets the strictest element of each. Our [reading of Taiwan's consultation](/en/articles/taiwan-fsc-agentic-ai-consultation-digital-employee) and [the SFC survey](/en/articles/hong-kong-sfc-ai-survey-workflow-governance) cover those regimes.

## Our view

Three judgments.

First, the measures are more useful as a signal of enforcement priorities than as new law. When a local office picks five items from a 31-item national guidance and repeats them with timing attached, those are the items it will ask about. Banks should build evidence for those items first.

Second, the risk-committee approval requirement will create a bottleneck that many banks have not planned for. Because NFRA's definition of high-risk includes credit approval, risk management and anything directly affecting customer interests, a large share of useful banking AI qualifies. A risk committee that meets quarterly cannot approve use cases at the speed product teams want. Banks need a standing approval pathway with delegated criteria, or the obligation will either slow adoption or be met on paper.

Third, the document is thin on agents. It "supports steady exploration" of financial agents and says nothing about agent identity, tool permissions or kill switches. The obligations were written for models that produce content. As agents begin to act, the human-intervention duty will need to be read as a requirement to stop and reverse actions, not just to review outputs. We describe what that takes in [can banks stop their AI agents](/en/articles/can-banks-stop-their-ai-agents).

## What banks should do: a three-phase plan

**Phase 1 (first 90 days): inventory and classify.**
1. Build a register of every AI application, recording deployment form (self-built, fine-tuned, private, API), whether it is public-facing, and whether it falls into NFRA's high-risk list.
2. For every public-facing generative AI service, confirm cyberspace-authority filing or registration status, regardless of who built the model.
3. List every external AI provider and bring each into IT outsourcing management with a named owner.

**Phase 2 (90–180 days): gates and evidence.**
4. Create a standing risk-committee approval pathway for high-risk scenarios, with documented admission criteria and a delegated fast track for low-variance changes.
5. Make "report to the Shanghai office" a mandatory step in the launch checklist for public-facing and high-risk generative AI, with the report filed before go-live.
6. For each high-risk application, document the human intervention point, the emergency stop condition and the manual fallback process, and test them.

**Phase 3 (180–360 days): resilience and decoupling.**
7. Put a model gateway between applications and models so that a model can be swapped or switched off without rewriting the application.
8. Run a periodic security assessment and audit cycle, including deepfake and prompt-injection testing.
9. Extend the model risk policy to cover agents' tool permissions and action logs, ahead of the rules catching up.

## FAQ

### What are Shanghai's 16 AI measures for banks?
They are the *Several Measures to Promote AI Application in Shanghai's Banking and Insurance Sectors*, issued by the NFRA Shanghai Office as Hu Jin Fa [2026] No. 19, signed on 18 September 2026 and published on 24 September. They implement NFRA's national guidance on safe AI development and application from June 2026.

### Which of the measures are mandatory?
Mandatory "shall" language is concentrated in items 10 to 13: data compliance, filing of public-facing generative AI, risk-committee approval of high-risk scenarios, security audits, human intervention, pre-launch reporting, outsourcing controls, model risk management and AI security. The other items mainly encourage or support.

### Do banks need to file models they access by API?
For public-facing generative AI services, yes on Shanghai's wording: filing or registration covers self-developed, fine-tuned, privately deployed and API-called models. Internal-only tools are not covered by that sentence, though they may still be high-risk applications.

### Is model decoupling required in Shanghai?
No. The measures say the regulator "supports" decoupling the model base from applications and preparing multi-model and human-takeover alternatives. It is not an obligation, but it is the most practical way to meet the mandatory human-intervention and continuity duties.

### What counts as a high-risk AI application?
Under NFRA's national guidance, generative AI used in fund transactions, asset valuation, credit approval, underwriting and claims, risk management, and scenarios directly tied to customer interests or the formation of financial contracts. High-risk applications need risk-management-committee approval before implementation.
