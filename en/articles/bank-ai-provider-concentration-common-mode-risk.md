---
title: "One Model, Many Banks: AI Provider Concentration as a Common-Mode Failure Risk"
date: 2026-12-23
lang: en
zh_slug: bank-ai-provider-concentration-common-mode-risk
description: "Banks spread AI vendors on paper but share the same models, clouds and update paths underneath. What 2026 EBA, ECB, FSB and Bank of England data show about common-mode AI failure."
tags: ["AI concentration risk", "third-party risk", "operational resilience", "model risk management", "DORA", "financial stability"]
schema_type: Article
author: "Chao Pih"
references:
  - title: "Artificial Intelligence Consortium Report 2026"
    url: "https://www.bankofengland.co.uk/report/2026/artificial-intelligence-consortium-report-2026"
    source: "Bank of England and FCA AI Consortium, 3 December 2026"
  - title: "EBA Innovation Trends Factsheet 2026"
    url: "https://www.eba.europa.eu/sites/default/files/2026-12/32cc4974-3358-4712-b2ff-2b6b46565e48/EBA%20innovation%20trends%20factsheet.pdf"
    source: "European Banking Authority, December 2026"
  - title: "Financial stability implications of AI adoption in the financial industry and the real economy"
    url: "https://www.ecb.europa.eu/press/financial-stability-publications/fsr/special/html/ecb.fsrart202611_01~dd6e15a84a.en.html"
    source: "European Central Bank, Financial Stability Review special feature, November 2026"
  - title: "Sound Practices for Responsible Adoption of Artificial Intelligence (AI): Final report"
    url: "https://www.fsb.org/uploads/P151026-1.pdf"
    source: "Financial Stability Board, 15 October 2026"
  - title: "List of designated critical ICT third-party service providers under DORA Article 31(9)"
    url: "https://www.esma.europa.eu/sites/default/files/2025-11/List_of_designated_CTPPs.pdf"
    source: "Joint Committee of the European Supervisory Authorities, 18 November 2025"
  - title: "When machines attack: frontier AI cyber threats and policy responses in the financial sector"
    url: "https://www.bis.org/publications/fsi-paper-28-when-machines-attack-frontier-ai-cyber-threats-and-policy-responses-financial-sector"
    source: "BIS Financial Stability Institute, FSI Occasional Papers 28, 9 September 2026"
---

**Bottom line:** The main AI risk for banks is no longer a bad model at one bank. It is the same model, cloud region or update path failing at many banks at once. Supervisory data from 2026 show that European banks have spread their AI vendors on paper while relying on a few model developers and hyperscalers underneath. The failure that worries us most is not an outage, because outages at least trigger contingency plans. It is a silent model update that changes how many banks score fraud or credit at the same moment. Banks should measure concentration at the component level, test fallbacks that do not share the same dependency, and treat a provider's model change like a code release.

*As of December 2026.*

## From model risk to common-mode risk

Engineers use the term **common-mode failure** for a fault that defeats redundant systems because the backups share a cause with the primary. Two power supplies fed by the same breaker are a single point of failure, however the diagram looks. Banking AI is drifting into this pattern.

Model risk management in banks was built for models the bank owns. It asks whether a credit score is accurate, whether it is biased and whether it has drifted. Those questions still matter. But generative and agentic AI usually arrive as a service. A bank rents a foundation model through a managed platform, wraps it in retrieval and prompts, and puts it inside fraud triage, customer authentication, AML alert handling or software development. The bank controls the wrapper. The core, and the schedule on which the core changes, belong to someone else, and that someone serves the bank's competitors too.

That creates three layers of AI risk, and most governance frameworks cover only the first two:

1. **Firm-specific model risk**: the bank's own data, prompts and validation.
2. **Third-party service risk**: the vendor's availability, contract terms and data handling.
3. **Shared-dependency risk**: many institutions relying on the same upstream model, platform, region or update channel, so that one upstream event becomes correlated behaviour across the sector.

The third layer is where concentration becomes a financial-stability question rather than a procurement question.

## What the 2026 data show

Four official publications in the last quarter of 2026 point the same way, from different angles.

**The EBA: AI is everywhere, and the model layer is concentrated.** The European Banking Authority's December 2026 innovation factsheet reports that 99% of EU/EEA banks use AI, 26 percentage points more than in 2023. It also reports that 92% use general-purpose AI, 65% use AI agents and 96% use cloud. In its 2026 survey of AI third-party providers, covering 86 credit, payment and e-money institutions, more than **72%** said they use models from the **same model developer**. More than **44%** have direct relationships with model developers. The EBA says this gives model developers control over design decisions that limits banks' ability to "understand, monitor and effectively audit" the AI they use. It adds that **60%** of AI providers rely on their own cloud services, and that proprietary APIs and SDKs raise switching costs.

**The ECB: a few providers hold the stack.** The ECB's November 2026 Financial Stability Review special feature estimates that in 2025, AWS, Microsoft and Google held **82%** of Europe's cloud market. Together with OpenAI, they held **90%** of GenAI services. Euro-area banks moved fast: the share actively using GenAI rose from **46% to 86%** between 2024 and 2025. Some reported using several vendors and internal tools, but the ECB found heavy dependence on a small number of US providers, which it says "heightens exposure to correlated errors and vendor-specific shocks." Its example is the AWS outage of **20 October 2025**. The outage was centred on one US cloud region, yet user reports came from more than 60 countries, and banking services were among those affected.

**The Bank of England and FCA consortium: counting providers understates concentration.** The AI Consortium report of 3 December 2026 reflects members' views, not Bank of England or FCA policy, and its survey is directional rather than statistically representative. Its findings are still sharp. **94%** of respondents reach models through managed service platforms, **53%** through direct APIs and only **24%** self-host. Few have full visibility into which models their material third parties embed. The core sentence is this: two applications using "nominally different providers may therefore still share the same underlying model, cloud region, hardware, or update path – meaning provider counts alone may understate the true degree of concentration."

**The FSB: concentration and herding sit on the same list.** The Financial Stability Board's October 2026 sound practices list third-party risks side by side: service provider concentration (including vertical integration across cloud, hardware and models), **homogeneous behaviours and correlated outcomes**, and "embedded AI," meaning AI inside vendor tools not sold as AI. The FSB also states plainly that institutions "remain accountable for AI outcomes, even when they rely on third-party tools and services."

The BIS Financial Stability Institute adds a cyber angle. Frontier models shorten the time from discovering a vulnerability to exploiting it. And reliance on common cloud, software and frontier-AI providers creates "concentration and sovereign access risks," where one provider's disruption or policy decision can spread across firms and countries.

## Four ways a shared AI dependency fails

Based on these sources, we see four failure modes. They differ in how visible they are, and that decides whether existing controls catch them.

1. **Hard outage.** The provider, region or platform goes down. This is visible at once and already fits existing business-continuity plans. The AWS episode is the template.
2. **Capacity or access squeeze.** The service is up, but rate limits, compute shortages in a region, price changes or policy decisions cut throughput. The consortium noted that firms have little visibility into how shared compute would be allocated during stress. This is partly visible.
3. **Silent behavioural drift.** The provider updates a model, safety layer or default behaviour. The API keeps returning valid answers, but refusal rates, risk ratings or fraud-pattern readings shift, at every bank on that model at the same time. Uptime monitoring cannot see this.
4. **Correlated judgement.** Even with no change at all, institutions running similar models on similar data make similar mistakes on the same customers, transactions or market signals. The ECB found that AI-driven equity funds show higher downside tail dependence than comparable funds, meaning they tend to suffer large losses together (statistically significant at p = 0.049). It says this is unlikely to be systemic at current adoption levels; AI-driven funds make up about 15% of assets under management in its sample.

Agentic AI raises the stakes of modes 3 and 4. When an agent can open a case, file a report, block a card or start a payment, a shared model error stops being a wrong sentence in a summary. It becomes the same wrong action taken in many places.

## The regulatory gap at the model layer

Europe already has a direct-oversight regime for concentrated technology suppliers. Under DORA, the European Supervisory Authorities designated **19 critical ICT third-party providers** on 18 November 2025. The list includes the three hyperscalers' EU entities and providers such as Bloomberg, LSEG Data and Risk, SAP and Oracle. It includes **no standalone foundation-model developer**. Our reading is that this reflects how designation works: it starts from the ICT contracts banks report, and a model often appears there only as a feature of a cloud contract. Model access through a hyperscaler's managed platform is therefore indirectly covered. A direct API contract with a model lab is not.

We do not argue that model developers should be designated tomorrow. Our point is narrower. A bank cannot assume that the oversight regime watches the layer where silent drift starts. The ECB calls for "strengthening the oversight of critical AI providers." Until that arrives, the burden sits with each bank.

## Mitigation options compared

The consortium sets the right test: a substitute is credible "only if it has been integrated, validated and tested against realistic performance, capacity and recovery needs, and does not share the same underlying dependency." The table below is our assessment of common options against that test.

| Option | Covers hard outage | Covers silent drift | Independent of primary dependency | Relative cost | Time to activate |
|---|---|---|---|---|---|
| Second model from the same managed platform | Partly (not if the platform fails) | Partly | Low: same cloud, region, platform | Low | Minutes |
| Multi-region on the same provider | Yes, for a regional failure | No | Low: same model and update path | Low–medium | Minutes |
| Challenger model from a different developer on different infrastructure | Yes | Yes, if run in shadow and compared | High | High (parallel run, validation) | Minutes, if pre-integrated |
| Self-hosted or open-weight small model for narrow tasks | Yes | Yes (the bank controls updates) | High, though watch for shared base models | Medium | Pre-built |
| Rules engine or pre-AI process as degraded mode | Yes | Yes | Very high | Low to keep, but limited capability | Hours, if rehearsed |
| Contract terms (change notice, version pinning, exit) | No | Partly (notice, not prevention) | n/a | Low | Depends on negotiation |
| Regression benchmark and shadow replay on each model change | No | Yes (detection) | n/a | Medium | Continuous |

No single option covers everything. Contracts and multi-region set-ups mostly create a feeling of diversification. A combination does the job: drift detection plus a tested degraded mode plus, for the most critical flows, a genuinely independent challenger.

## Our view: what banks should do

1. **Map dependencies below the vendor name.** For every AI use case that touches an important business service, record the model developer, model version, hosting platform, cloud region, retrieval sources, embedded third-party AI and update channel. The consortium and the FSB both point to looking through subcontractors. If two systems trace back to the same model and region, count them as one dependency.
2. **Rank by blast radius, not by spend.** The consortium names payments operations, fraud and transaction monitoring, sanctions and AML, onboarding, identity verification and customer authentication as the places where concentration matters most. Those come first, whatever the contract size.
3. **Treat provider model updates as change events.** Pin versions where the provider allows it. Keep a fixed regression set of real cases for each critical use case, and replay it on every upstream change. Alert on shifts in refusal rates, score distributions and tool-call patterns, not only on latency. This is the main control for silent drift, and almost no outage-focused framework requires it today.
4. **Rehearse a degraded mode.** For each critical AI-enabled process, define what happens when the AI is off: a rules engine, a manual queue, a read-only mode or a tamper-evident log for later review, as the consortium suggests. Test it at least once a year, within the impact tolerance set for the service.
5. **Fund one truly independent challenger where it counts.** A different developer, different infrastructure and a different update schedule, run in shadow on the highest-impact flows. The cost is real, and the consortium notes that parallel models can be "prohibitively costly." That is exactly why it should be kept for the few flows where correlated error would hurt most.
6. **Negotiate for visibility.** Ask for advance notice of model changes, version deprecation schedules, disclosure of embedded models and sub-processors, data-use limits and workable exit terms. None of this moves accountability off the bank, which the FSB and EU rules make clear, but it shortens detection time.

Concentration is not bad in itself. Shared platforms bring scale, security investment and consistency. The aim is not to eliminate it. It is to make each shared dependency visible, each critical one replaceable, and each upstream change detectable before customers notice it.

## FAQ

### What is common-mode failure risk in banking AI?
It is the risk that many banks' AI systems fail or misbehave at the same time because they share an upstream dependency, such as the same foundation model, cloud region, managed platform or update path. A single upstream event then becomes a sector-wide event.

### How concentrated is AI supply for European banks?
Very. The EBA's 2026 survey found that more than 72% of surveyed financial institutions use models from the same model developer. The ECB estimates that AWS, Microsoft and Google held 82% of Europe's cloud market in 2025, and 90% of GenAI services together with OpenAI.

### Does using several AI vendors remove concentration risk?
Not necessarily. The Bank of England and FCA AI Consortium warns that apps from nominally different providers may share the same underlying model, cloud region, hardware or update path. Counting providers can therefore understate true concentration.

### Are AI model developers supervised under DORA?
Not directly as of the first designation. The 19 critical ICT third-party providers named on 18 November 2025 include major cloud providers but no standalone foundation-model developer. Model access via cloud platforms is covered only indirectly.

### What is silent model drift and why does it matter?
Silent drift is when a provider updates a model and behaviour changes while the service stays online. Risk scores, fraud detection or customer outcomes shift with no outage alert. Because many banks use the same models, a single update can shift outcomes across institutions at once.

### What is the most effective first step for a bank?
Map each critical AI use case down to its model, version, hosting platform, region and update channel. Then put a regression test on every upstream model change. Together these expose hidden shared dependencies and catch drift that availability monitoring misses.
