---
title: "AI Risk Runs Three Ways: A Systemic Governance Framework for Banks"
date: 2026-12-23
lang: en
zh_slug: banking-ai-governance-systemic-framework
description: "Bank AI governance that only polices the models a bank uses misses two-thirds of the risk. A framework covering AI used by banks, AI used against them, and AI they finance, with 2026 evidence and actions."
tags: ["AI Governance", "Banking Regulation", "Cyber Risk", "Third-Party Risk", "Model Risk Management", "Climate Risk", "Financial Stability"]
schema_type: Article
author: "Chao Pih"
references:
  - title: "Anthropic's Mythos sends US banks rushing to plug cyber holes"
    url: "https://www.channelnewsasia.com/business/anthropics-mythos-sends-us-banks-rushing-plug-cyber-holes-6116361"
    source: "Reuters via CNA, 2026-05-12"
  - title: "Bank of America had to bring in 1,000 contractors to patch all the bugs Mythos identified"
    url: "https://www.theregister.com/security/2026/10/15/bank-of-america-had-to-bring-in-1000-contractors-to-patch-all-the-bugs-mythos-identified/5303275"
    source: "The Register, 2026-10-15"
  - title: "Sound Practices for Responsible Adoption of Artificial Intelligence (AI): Final report"
    url: "https://www.fsb.org/uploads/P151026-1.pdf"
    source: "Financial Stability Board, 2026-10-15"
  - title: "Artificial intelligence in UK financial services - 2026"
    url: "https://www.bankofengland.co.uk/report/2026/artificial-intelligence-in-uk-financial-services-2026"
    source: "Bank of England and Financial Conduct Authority, 2026-10-26"
  - title: "Energy and AI: Executive summary"
    url: "https://www.iea.org/reports/energy-and-ai/executive-summary"
    source: "International Energy Agency, 2025-04-10"
  - title: "NIST Releases First 3 Finalized Post-Quantum Encryption Standards"
    url: "https://www.nist.gov/news-events/news/2024/08/nist-releases-first-3-finalized-post-quantum-encryption-standards"
    source: "NIST, 2024-08-13"
  - title: "Navigating the AI Act"
    url: "https://digital-strategy.ec.europa.eu/en/faqs/navigating-ai-act"
    source: "European Commission, updated 2026-12-02"
  - title: "Supervisory Guidance on Model Risk Management (revised interagency guidance)"
    url: "https://www.fdic.gov/model-risk-management-revised-guidance.pdf"
    source: "Federal Reserve, FDIC, OCC, 2026-04-17"
  - title: "Guiding Opinions on the Safe Development and Application of Artificial Intelligence in the Banking and Insurance Sectors (Jin Fa [2026] No. 8), full text"
    url: "https://www.hunan.gov.cn/zqt/zcsd/202606/t20260622_34008933.html"
    source: "National Financial Regulatory Administration, reprinted by Hunan Provincial Government, 2026-06-22"
---

**Bottom line:** Most bank AI governance programmes answer one question: how do we control the AI we use? 2026 showed that this covers only one of three directions in which AI risk reaches a bank. AI is also used *against* banks, as the Mythos vulnerability wave proved, and banks *finance* the AI build-out, which puts concentrated, energy-hungry and fast-depreciating exposures on their balance sheets. A governance framework that closes the loop across all three directions, and assigns clear accountability in each, is now the minimum for a large bank.

*As of December 2026.*

## Why a single-direction framework fails

Banks are unusually exposed to AI: their failures spill into the wider system, their customer decisions carry legal weight, and their core technology is often decades old. The Financial Stability Board's October 2026 sound practices list four AI vulnerabilities with systemic potential: third-party dependency and concentration, market correlations, cyber risk, and model risk and governance.

Read those four carefully and only one, model risk, is fully about the AI a bank itself deploys. Cyber risk is largely about AI in the hands of others. Concentration and correlation are about the shape of the AI industry, which banks both depend on and fund. That is the case for a three-direction framework:

- **Forward:** AI the bank uses, in credit, fraud, AML, operations and customer service.
- **Reverse:** AI used against the bank, by attackers, or by defenders whose findings force the bank to act at machine speed.
- **Lateral:** AI the bank finances or depends on as an industry, where credit, concentration and climate exposures build up quietly.

| Dimension | Forward (AI the bank uses) | Reverse (AI used against the bank) | Lateral (AI the bank finances and depends on) |
|---|---|---|---|
| Core question | Can we justify and control model outputs? | Can we defend and patch at machine speed? | Are our exposures to the AI economy sized and diversified? |
| 2026 evidence | 56% of UK firms' AI systems are generative; 80% run agents | Mythos surfaced hundreds to thousands of flaws per bank | Top three cloud providers hold 79% of UK firms' relationships |
| Main rulebooks | NFRA guidance; EU AI Act; US MRM guidance; PRA SS1/23 | Operational resilience and cyber rules; FSB sound practices | Credit risk, large exposures, climate disclosure, third-party rules |
| Owner | CRO and model risk function | CISO and CIO | CRO with credit and sustainability teams |
| Typical gap | Ongoing monitoring of deployed models | Patch capacity and legacy estate | Treating AI infrastructure as just another sector |

## Forward: governing the AI the bank uses

**The regulatory floor is uneven.** China's National Financial Regulatory Administration (NFRA) issued guidance in June 2026 that treats generative AI in credit approval, asset valuation, trading and risk management as high-risk, requiring risk management committee approval and human final decisions where explainability is insufficient. The EU AI Act classifies creditworthiness assessment of individuals as high-risk, with obligations from 2 December 2027 and fines of up to €35 million or 7% of global turnover for prohibited practices, €15 million or 3% for other breaches, and €7.5 million or 1% for supplying misleading information. In the US, the revised interagency model risk guidance of April 2026 replaced SR 11-7 but explicitly placed generative and agentic AI outside its scope.

**The practice gap is in the corridor, not the door.** The Bank of England and FCA's 2026 survey of 196 firms found that generative AI now accounts for 56% of reported AI systems and 80% of respondents have deployed AI agents. More than 90% use human approval and pre-deployment review. But ongoing monitoring, leakage testing and periodic recertification are each reported by only about half, and only 52% monitor drift or bias indicators. Fewer than half have incident-response playbooks for AI.

**Agents change the control model.** The same survey shows restraint so far: only 2% of firms run agents with broad autonomy, and no more than 9% expect agents to approve or decline customer outcomes, execute trades, move payments or change limits within a year. The FSB warns that highly autonomous agents "may act unpredictably or outside intended boundaries," producing unauthorised actions. The NFRA lists the specific agent threats: memory poisoning, identity privilege escalation, tool misuse and runaway execution. Our view is that three design rules should be non-negotiable before any agent touches money or customer records: least privilege, complete action logging, and mandatory human authorisation for irreversible actions.

**Third parties are where understanding thins out.** Third-party systems were 39% of all reported AI systems but 53% of high-materiality ones in the UK survey. For high-materiality third-party systems, only 24% of firms claimed deep knowledge, while 81% relied on vendor assurance and contracts. Applying model risk principles to vendor models was the single most-cited governance challenge, at 54%.

## Reverse: when AI is pointed at the bank

The defining banking event of 2026 was not a model failure inside a bank. It was a model outside the bank finding the bank's weaknesses faster than the bank could fix them.

In May, Reuters reported that a handful of the largest US lenders with access to Anthropic's restricted Mythos model were rushing to fix flaws it had surfaced, with "several hundred to thousands" of low-to-moderate vulnerabilities to remediate. The model proved especially good at **chaining several lower-risk weaknesses into a high-risk one**, and at finding flaws in proprietary and open-source code, pressuring banks to upgrade software at the end of vendor support. Some fixes previously scheduled over weeks were being done in days, raising the prospect of more frequent system downtime. Larger banks shared findings with smaller ones that lacked access, partly because, as one source put it, smaller banks lack both the budget and the compute to run the model.

Two quotes from that reporting capture the shift. Nitin Seth of Incedo said cyber risk "is moving to machine speed, while much of bank defense still operates at human speed," and that it "breaks a long-standing assumption in banking security—that vulnerabilities can remain hidden for extended periods before they are discovered and weaponized."

The cost became visible in October. Bank of America's CEO said the bank brought in 1,000 contractors, on top of 3,000 internal technical staff, to work through Mythos-related patching, and cited "a couple of hundred million plus" in remediation costs, a figure that also bundled anti-money-laundering remediation.

Supervisors had already named the mechanism. The FSB notes that some advanced models can "chain vulnerabilities together" and reverse-engineer patches, compressing "the timeline from vulnerability discovery to exploitation." In the UK survey, 88% of firms expected frontier AI cyber capabilities to have a moderate or high impact on their risk profile within two years, and 64% said vulnerability management and patching had received the biggest increase in management attention.

What this means for governance:

1. **Patch capacity is now a risk metric.** Time-to-remediate for critical findings, and the backlog of unsupported software, belong in the board risk report next to capital and liquidity.
2. **Legacy modernisation is a security programme.** Mythos found most leverage in old code. Core-system replacement can no longer be framed purely as an efficiency case.
3. **Defence must also run at machine speed.** In the UK survey, 75% of firms expect to use AI-enabled tooling in security operations and 71% in vulnerability identification within two years. That is the right direction, but each defensive model is itself a forward-direction model that needs governance.
4. **Information sharing should be formal.** The 2026 flow from large to small banks was valuable but ad hoc; sector-level channels would narrow the gap between banks with and without frontier-model access.

**On cryptography, precision matters.** We have found no authoritative evidence that current AI models can break modern public-key or post-quantum encryption, and banks should not plan as if they can. The real long-horizon threat is quantum computing and the "harvest now, decrypt later" problem. NIST finalised its first three post-quantum standards (FIPS 203, 204 and 205) in August 2024, urged administrators to begin transitioning "as soon as possible," and noted some experts expect a cryptographically relevant quantum computer within a decade. The governance task is crypto-agility: knowing where every algorithm and key lives, and being able to swap them without rebuilding systems.

## Lateral: the AI economy on the balance sheet

Banks are lenders to, investors in and customers of the AI industry at once, yet most leave this direction to the credit committee without a governance lens.

**Concentration is visible in dependency.** In the UK survey, the top three cloud and compute providers accounted for 79% of firms' reported relationships, and 98% of respondents used at least one of them. Of cloud and compute relationships, 37% were judged both highly critical and hard to substitute, and only about a third of those had tested exit plans. Model API provision is less concentrated but still high, at 54% for the top three. The FSB warns that reliance on common models, data and infrastructure can produce correlated behaviour, herding and procyclicality. Our view: when the same few firms appear in a bank's operational dependency map *and* its loan, bond and equity books, the exposures should be aggregated and reviewed together, the way wrong-way risk is reviewed in counterparty credit.

**Energy makes the build-out a climate exposure.** The IEA estimates data centres used about 415 TWh of electricity in 2024, around 1.5% of global consumption, and projects more than a doubling to about 945 TWh by 2030, slightly more than Japan's total consumption today. Data-centre investment reached about half a trillion dollars in 2024, and emissions from data-centre electricity use are projected to rise from 180 million tonnes to 300 million tonnes by 2035 in the IEA's base case. For banks financing data centres, power generation and grid assets, this is a credit question (grid delays, power costs, asset obsolescence) as much as a climate one. The UK survey suggests disclosure lags: 57% of firms consider the sustainability impact of their own AI use, but 82% do not report it externally.

**Supply-chain fragility is credit risk.** The IEA notes, for example, that China accounts for around 99% of refined gallium supply, a metal increasingly used in advanced chips and power electronics. Lending to AI infrastructure without stress-testing single-point supply dependencies is lending against an assumption.

## Accountability runs both ways

A systemic framework needs a clear statement of who answers for what. We frame it as two-way responsibility.

**Inward responsibility** is the bank's duty to control what it deploys. The NFRA's principle of "whoever uses it is responsible" is the clearest statement; the FSB agrees that financial institutions "remain accountable for AI outcomes, even when they rely on third-party tools and services."

**Outward responsibility** is the bank's duty to the system and to customers: sharing threat intelligence, avoiding herd behaviour from common models, and keeping human channels for customers who cannot or will not use AI-first interfaces. Efficiency gains that quietly exclude them are a conduct risk, not a saving.

## What banks should do

Our recommendations, in priority order for 2027:

1. **Map AI risk in all three directions** and assign one accountable executive to each, reporting to a single board committee.
2. **Shift forward controls from the gate to the corridor**: fund continuous monitoring and recertification for every high-materiality model, especially vendor models.
3. **Hard-code agent guardrails**: least privilege, full action logs and human authorisation for irreversible actions. Require independent red-team testing as an acceptance condition for any third-party foundation model.
4. **Report patch velocity and legacy exposure to the board** as cyber risk appetite metrics, and tie core-system modernisation to the security case.
5. **Build crypto-agility now**: complete a cryptographic inventory and a migration plan to NIST's post-quantum standards, prioritising long-lived sensitive data.
6. **Aggregate AI-sector exposures**: combine operational dependency on major cloud and model providers with credit and investment exposure to the same groups, and stress-test both together.
7. **Put AI's energy footprint into credit analysis** for data-centre and power lending, and begin disclosing the bank's own AI sustainability impact.
8. **Protect access**: keep staffed service channels and monitor complaints for signs of AI-driven exclusion.

## FAQ

### What are the three directions of AI risk for banks?

Forward risk comes from AI the bank uses, such as credit and fraud models. Reverse risk comes from AI used against the bank, such as models that find and chain software vulnerabilities. Lateral risk comes from the bank's financing of, and dependence on, a concentrated AI industry.

### What did the Mythos episode show about bank cyber risk?

Reuters reported in May 2026 that Anthropic's Mythos surfaced hundreds to thousands of vulnerabilities at large US banks and was adept at chaining low-risk flaws into high-risk ones. Banks shortened patch cycles from weeks to days, and Bank of America later added 1,000 contractors to its remediation effort.

### Can AI models break bank encryption today?

There is no authoritative evidence that current AI models can break modern or post-quantum encryption. The credible long-term threat is quantum computing; NIST finalised its first post-quantum standards in August 2024 and urged organisations to start migrating immediately.

### How concentrated is banks' dependence on AI providers?

In the Bank of England and FCA's 2026 survey, the top three cloud and compute providers accounted for 79% of firms' reported relationships, and 37% of those relationships were rated highly critical and hard to substitute.

### What are the EU AI Act penalties relevant to banks?

Up to €35 million or 7% of global turnover for prohibited practices, €15 million or 3% for other breaches including high-risk obligations, and €7.5 million or 1% for supplying incorrect or misleading information to authorities.
