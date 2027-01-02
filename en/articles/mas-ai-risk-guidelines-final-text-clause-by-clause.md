---
title: "MAS's Final AI Risk Guidelines, Clause by Clause: The Scope Test, the Inherent-Risk Trigger and What Banks Must Build by 2027"
date: 2026-12-23
lang: en
zh_slug: mas-airg-deep-analysis
description: "A close reading of the Monetary Authority of Singapore's final Guidelines on AI Risk Management (7 October 2026): the six sections, the new impact-based scope test, use-case materiality, third-party AI and the agent clauses, with a draft-to-final comparison and a bank action plan."
tags: ["AI governance", "Model risk", "Bank regulation", "AI agents", "Third-party risk"]
schema_type: Article
author: "Chao Pih"
references:
  - title: "Guidelines on Artificial Intelligence Risk Management (final text, PDF)"
    url: "https://www.mas.gov.sg/-/media/mas-media-library/regulation/guidelines/bd/guidelines-on-artificial-intelligence-risk-management-for-financial-institutions/guidelines-on-artificial-intelligence-risk-management.pdf"
    source: "Monetary Authority of Singapore, 7 October 2026"
  - title: "Response to Feedback Received on Guidelines on Artificial Intelligence Risk Management (PDF)"
    url: "https://www.mas.gov.sg/-/media/mas-media-library/publications/consultations/bd/2025/response-to-feedback-received-on-guidelines-on-artificial-intelligence-risk-management.pdf"
    source: "Monetary Authority of Singapore, 7 October 2026"
  - title: "MAS Sets Out Supervisory Expectations on Responsible AI Adoption by Financial Institutions"
    url: "https://www.mas.gov.sg/news/media-releases/2026/mas-sets-out-supervisory-expectations-on-responsible-ai-adoption-by-financial-institutions"
    source: "Monetary Authority of Singapore, 7 October 2026"
  - title: "AIRG: what changed from the consultation to the final"
    url: "https://quaintitative.com/airg-what-changed/"
    source: "Quaintitative (Gary Ang), 7 October 2026"
  - title: "The MAS AIRG: what the consultation feedback changed, and why"
    url: "https://quaintitative.com/airg-response-to-feedback/"
    source: "Quaintitative (Gary Ang), 8 October 2026"
  - title: "The MAS AIRG: consultation draft vs final, clause by clause"
    url: "https://quaintitative.com/airg-draft-vs-final/"
    source: "Quaintitative (Gary Ang), October 2026"
---

**Bottom line:** Singapore's final AI risk guidelines keep the draft's architecture but move three levers that drive cost: who gets the full regime (now an impact test), what gets rated (the use case) and what triggers the heaviest controls (inherent risk). Governance and inventory are due 7 October 2027, lifecycle controls 7 October 2028, and high-risk use cases sooner.

*As of December 2026*

**Only AI whose failure is "unlikely to have a material adverse impact" may stay on basic policies.** **High-materiality controls trigger on inherent risk, so a human reviewer does not exempt a credit model.** **Vendor self-attestations do not count, and the bank keeps primary accountability for third-party AI.** **Agents get no chapter, but appear in inventory, testing and monitoring clauses.**

## What the document is and how it is built

The Guidelines on Artificial Intelligence Risk Management (the AIRG) were issued on 7 October 2026 after a consultation that opened in November 2025. They run to six sections: an introduction with definitions and a risk taxonomy (section 1), application and proportionality (2), board and senior management oversight (3), identification, inventory and materiality assessment (4), AI life cycle controls (5), and capability and capacity (6).

The timing is in para 1.8: the guidelines take effect on 7 October 2027, with sections 3 and 4 expected from that date and sections 5 and 6 "by 7 October 2028". The phasing was a concession. MAS's Response to Feedback says many respondents found the proposed 12-month transition too short, with 18–24 months the most common request, and MAS agreed. It then added the caveat that matters: an institution "should apply appropriate lifecycle controls for its high risk use cases as soon as possible, and not delay application until the end of the 24-month transition period" (RtF 13.5).

The consultation drew a broad response. Annex A of the Response lists 95 named respondents, plus 11 who asked for their identity to be kept confidential and 29 who asked for both identity and submission to be withheld.

| Section | Content | Expected by |
|---|---|---|
| 1 Introduction | Definition of AI, model/system/use case, risk taxonomy | n/a |
| 2 Application | Impact-based scope test, basic policies | 7 Oct 2027 |
| 3 Oversight | Board (5 duties), senior management (7 duties), local accountability | 7 Oct 2027 |
| 4 Key systems | Identification, inventory, risk materiality | 7 Oct 2027 |
| 5 Life cycle controls | Contingency, data, explainability, fairness, oversight, third party, selection, testing, cyber, documentation, pre-deployment review, monitoring, change and retirement | 7 Oct 2028 (high-risk sooner) |
| 6 Capability and capacity | People, technology infrastructure | 7 Oct 2028 |

## Scope: what counts as AI, and who may stay basic

Para 1.3 defines AI as "machine-based systems or models that derive outputs through learned premises such as the data or inputs it receives." Footnote 6 puts machine learning, deep learning, NLP, computer vision, generative AI and "AI agents (including multi-agent systems)" inside; it puts rule-based systems, hand-specified formulae and fixed-instruction RPA outside. The Response confirms logistic regression and gradient boosting are in. The practical consequence for banks is blunt: a scorecard fitted by logistic regression is AI under this text, so "it is only a regression" is not an exemption.

Para 1.4 then separates the three units the rest of the document allocates duties to: a model (a method converting assumptions and inputs into outputs), a system (one or more models plus other components) and a use case (the real-world context the model or system is applied to).

The biggest drafting change is the scope test in section 2. The consultation keyed the full regime to whether AI was an "integrated part of business processes". The final text replaces that with an impact test: an institution may apply basic governance policies only "if the poor performance or unavailability of the AI services or tools used by the FI is unlikely to have a material adverse impact on the FI, its customers or other stakeholders" (2.3). Para 2.4 lists six uses that generally qualify, all assistive and internal or human-reviewed: drafting customer emails, summarising documents for internal reference, initial document review, generating formulas and charts, image generation for marketing, and staff chatbots for finding internal policies. Footnote 13 attaches a condition: humans should review outputs before use.

Even the basic track has content. Para 2.5 requires a named senior manager accountable for AI oversight, permitted and prohibited uses (including a ban on entering confidential or client data into public AI tools), an approved tool list with an approval process, staff education, compliance checks, and periodic and trigger-based review of whether the institution still qualifies. The Response adds that firms not yet using AI need these policies too, mainly to manage shadow AI.

Our reading: for a bank, almost anything touching credit, AML, trading, pricing or customer communications will fail the impact test. The basic track is realistically limited to office copilots whose output a human checks.

## Oversight: board, senior management and the Singapore desk

Para 3.4 gives the board (or a delegated committee) five duties, including approving the "strategic direction for AI use" and ensuring that risks from AI use are "explicitly addressed within the FI's risk appetite framework". The draft confined that to material risks; the final drops the qualifier. Footnote 18 suggests quantitative appetite measures such as thresholds on the number or financial impact of AI incidents, the number of material use cases dependent on a single provider, and the number of material use cases breaching performance thresholds.

Senior management gets seven duties in 3.5, including an escalation process for AI incidents, which footnote 20 defines as incidents involving "a failure, malfunction, or poor performance" of the underlying system or model. Two drafting choices matter for international groups. MAS dropped the proposed mandatory cross-functional AI committee; existing structures are fine if coordination is demonstrable. And new para 3.6 makes local senior management "accountable for ensuring that group frameworks, if adopted for Singapore, adequately address local considerations", with timely data, clear escalation paths and the ability to "demonstrate to MAS how they discharge their oversight responsibilities". A global AI policy alone will not satisfy a Singapore examiner.

## Section 4: identification, inventory, materiality

These are the 2027 deliverables, and everything in section 5 depends on them.

**Identification (4.2–4.4).** It must cover all business areas and "minimally cover such AI in services provided by material third-party service providers", including SaaS "which may not be explicitly sold as AI" (footnote 21). A designated control function is "the final arbiter on whether a given use constitutes AI use." New para 4.4 accepts that identification will be incomplete, but requires that "residual risks from unidentified AI use remain within the FI's risk appetite", with mitigants such as staff guidance and data loss prevention.

**Inventory (4.5–4.9).** It must be accurate "to the extent possible or practicable", linked to data and vendor registers through consistent identifiers, and capture attributes such as purpose, approved scope, data, dependencies, lifecycle status, materiality rating and owners. Footnote 25 adds agent attributes: "agent-specific identifiers, information on the tools and systems the agent can access, its components, and the guardrails imposed to manage risk."

**Materiality (4.10–4.13).** Assessment is anchored on the use case, covers both inherent and residual risk, and minimally weighs three dimensions: impact, complexity (now including explainability and, for bought AI, visibility into the technology and data) and reliance (including the autonomy granted and the degree of human oversight). Residual risk must meet appetite before deployment.

Then comes the line most implementation teams will underestimate. Asked whether high-materiality requirements such as independent validation and contingency plans trigger on inherent or residual risk, MAS answered: "The requirements specific to AI use cases of high risk materiality, including more rigorous lifecycle controls, are to be applied based on inherent risk materiality" (RtF 7.21). Controls can make residual risk acceptable; they cannot make a high-impact use case low-materiality.

## Section 5: the lifecycle controls that matter most for banks

Section 5 spans paras 5.3 to 5.26. We group it into thirteen control areas; MAS does not number them that way. Five deserve attention beyond the obvious.

**Contingency and kill switches (5.3, 5.23).** High-risk use cases need fallback options, such as alternative systems or manual processes, tested "under a range of operating conditions". Where kill switches exist, "clear contingency activation protocols" must be "tested regularly", and for high-materiality AI firms should "consider implementing" them. We covered the engineering side in [Can banks actually stop their AI agents?](/en/articles/can-banks-stop-their-ai-agents).

**Human oversight (5.9).** MAS explicitly asks firms to "take into account automation bias and decision fatigue as the use of AI increases in speed and scale", and to review oversight decisions and interventions, including near misses, "to assess the effectiveness of human oversight." That converts a reviewer from a control into something that must itself be evidenced.

**Third-party AI (5.10–5.11).** This is where the text hardened. Contracts must give "a risk-appropriate degree of visibility over the introduction of AI and subsequent updates"; firms must test vendor AI on their own use cases and data and run "compensatory testing" where disclosure is thin. Certifications count only if done "by independent and competent parties (i.e. not self-attestations)". Eight assessment areas follow, including supply-chain provenance for open-source models and concentration risk, a theme we examined in [bank AI provider concentration](/en/articles/bank-ai-provider-concentration-common-mode-risk). The Response adds that AIRG materiality is not outsourcing materiality: third-party AI is not automatically a material outsourcing arrangement, and the two frameworks are read together.

**Testing guardrails, not listing them (5.14–5.15).** Firms must set "clear, measurable thresholds" agreed by business owners, developers and reviewers, and testing of generative AI and agents "should cover their key failure modes and the effectiveness of associated guardrails."

**Monitoring the agent's path (5.23).** Beyond drift checks and tiered thresholds, monitoring should cover, where relevant, "reasoning processes, actions taken, tools used", and logging prompts, responses, model versions and reasoning is offered as enhanced documentation for generative AI and agents.

High-materiality use cases also need "formal independent validation before deployment" (5.19) and "regular re-validations by independent parties" (5.24). Vendor-pushed updates fall under change management (5.25), with "compensating controls, such as enhanced monitoring" where significant changes can land without prior review.

## Draft versus final: where MAS moved

| Issue | November 2025 consultation | Final, 7 October 2026 |
|---|---|---|
| Scope test | Full regime if AI is an "integrated part of business processes" | Full regime unless failure or unavailability is unlikely to have material adverse impact |
| Unit of materiality | Largely model-level | Anchored on the use case, taking in systems and models |
| Risk appetite | Material AI risks | All risks from AI use |
| AI committee | Mandatory where exposure is material | Dropped; coordination must be demonstrable |
| Third-party AI | Broad expectations | Primary accountability, no self-attestation, limit/suspend/replace |
| Guardrails | Listed as controls | Effectiveness must be tested for GenAI and agents |
| Portfolio-wide aggregate review | Proposed | Dropped; re-validation scaled to materiality |
| Timeline | 12 months | Sections 3–4 by Oct 2027; 5–6 by Oct 2028 |

Sources: final text and Response to Feedback; Gary Ang's draft-versus-final comparison at Quaintitative.

## Our view

The final AIRG is less prescriptive than the draft and more demanding in practice. MAS eased the things that were burdensome in form (the committee, model-selection documentation, the portfolio review) and held the things that are expensive in substance: inventory completeness for embedded vendor AI, inherent-risk triggering, independent validation and third-party accountability.

The inherent-risk answer is the most consequential sentence MAS wrote, and it sits in the Response, not the guidelines. Banks that planned to reach the basic track or a lower tier by adding human review will find that route closed. Combined with 5.9's scepticism about automation bias, MAS is signalling that "a human approves it" is a starting point for evidence, not a substitute for it.

The weakest part is agents. MAS points firms to IMDA's agentic framework as a reference and promises to consult in 2027, which leaves inventory attributes and monitoring as the only hard hooks. Banks running agents in production should not read that as permission to wait; read 5.15 and 5.23 as already applying.

## What banks should do

1. **Run the scope test now.** Classify every AI use against 2.3 and document why each basic-track item qualifies; expect the basic list to be short.
2. **Build the inventory from vendors outward.** Start with material third-party providers and SaaS with embedded AI; add agent attributes (identifiers, tool access, guardrails) from day one.
3. **Rate on inherent risk first.** Record inherent and residual materiality separately, and route anything inherently high to independent validation and contingency planning regardless of mitigants.
4. **Re-paper key AI contracts.** Add notification of AI introduction and updates, audit rights, performance commitments and consent before AI is added. Plan compensating monitoring where vendors can update models unilaterally.
5. **Turn guardrails into test cases.** For each GenAI or agent use case, define failure modes, measurable thresholds and a test that proves the guardrail fires.
6. **Evidence human oversight.** Track override rates, review time and near misses; where reviewers approve nearly everything in seconds, treat the control as unproven. Our [three-direction governance framework](/en/articles/banking-ai-governance-three-directions-framework) shows where this sits in the wider governance model.

## FAQ

### When do the MAS AI risk management guidelines take effect?

The guidelines take effect on 7 October 2027. Sections 3 and 4 (oversight, identification, inventory and materiality assessment) are expected from that date, and sections 5 and 6 (lifecycle controls and capability) by 7 October 2028. MAS expects controls for high-risk use cases to be applied as soon as possible rather than at the 2028 deadline.

### Which institutions can apply only basic AI governance policies under the MAS AIRG?

Only those whose AI, if it performed poorly or became unavailable, is unlikely to have a material adverse impact on the institution, its customers or other stakeholders (para 2.3). MAS lists assistive internal uses such as email drafting and document summarisation as examples. Basic policies still require a named senior manager, permitted and prohibited uses, an approved tool list, training and periodic review.

### Does adding human review lower an AI use case's risk materiality under the MAS guidelines?

It can lower residual risk, but not the trigger for high-materiality controls. MAS's Response to Feedback states that requirements specific to high-materiality use cases, such as independent validation and contingency plans, are applied based on inherent risk materiality. A high-impact credit or AML use case keeps those controls even with a human in the loop.

### How does the MAS AIRG treat third-party and vendor AI?

The institution retains primary accountability for third-party AI. It must test vendor AI on its own use cases and data, rely only on independent and competent external assessments rather than vendor self-attestations, and consider limiting, suspending or replacing a provider if residual risk cannot be kept within appetite. Identification must at least cover AI embedded in services from material third-party providers.

### Does the MAS AIRG regulate AI agents specifically?

Not in a dedicated section. Agents are within the definition of AI, and the text adds agent-specific inventory attributes, requires testing of guardrail effectiveness and extends monitoring to reasoning processes, actions and tools used. MAS has said it intends to consult the financial sector on additional agentic AI guidance in 2027.
