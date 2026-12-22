---
title: "The Kill-Switch Question: Can a Bank Actually Stop Its AI Agents?"
date: 2026-12-23
lang: en
zh_slug: bank-ai-agent-kill-switch-controllability
description: "US examiners now ask banks how they would shut down autonomous AI agents, yet one in three bankers calls kill switches their weakest area. What the OCC, FSB and EU AI Act expect, and how to build a stop that holds."
tags: ["AI agents", "Kill switch", "Model risk management", "Operational resilience", "Bank supervision", "AI governance"]
schema_type: Article
author: "Chao Pih"
references:
  - title: "US bank regulators ask whether lenders can stop their AI agents"
    url: "https://complexdiscovery.com/us-bank-regulators-ask-whether-lenders-can-stop-their-ai-agents/"
    source: "ComplexDiscovery (summarizing Reuters, 13 Oct 2026), 25 Oct 2026"
  - title: "SR 26-2: Revised Guidance on Model Risk Management"
    url: "https://www.federalreserve.gov/supervisionreg/srletters/sr2602.htm"
    source: "Board of Governors of the Federal Reserve System, 17 Apr 2026"
  - title: "OCC Bulletin 2026-54: Super Intelligence: Supervisory Framework"
    url: "https://www.occ.gov/news-issuances/bulletins/2026/bulletin-2026-54.html"
    source: "Office of the Comptroller of the Currency, 4 Nov 2026"
  - title: "OCC Supervisory Framework for Bank Use of Super Intelligence (full text)"
    url: "https://www.occ.gov/news-issuances/news-releases/2026/nr-occ-2026-97a.pdf"
    source: "Office of the Comptroller of the Currency, 4 Nov 2026"
  - title: "Sound Practices for Responsible Adoption of Artificial Intelligence (AI): Final report"
    url: "https://www.fsb.org/2026/10/sound-practices-for-responsible-adoption-of-artificial-intelligence-ai-final-report/"
    source: "Financial Stability Board, 15 Oct 2026"
  - title: "Sound Practices for Responsible Adoption of AI: Final report (PDF)"
    url: "https://www.fsb.org/uploads/P151026-1.pdf"
    source: "Financial Stability Board, 15 Oct 2026"
  - title: "EU AI Act, Article 14: Human Oversight"
    url: "https://artificialintelligenceact.eu/article/14/"
    source: "AI Act Explorer (Official Journal text), accessed Dec 2026"
  - title: "EU AI Act, Annex III: High-Risk AI Systems"
    url: "https://artificialintelligenceact.eu/annex/3/"
    source: "AI Act Explorer (Official Journal text), accessed Dec 2026"
  - title: "Speech by Governor Barr on some potential financial stability implications of artificial intelligence"
    url: "https://www.federalreserve.gov/newsevents/speech/barr20261116a.htm"
    source: "Federal Reserve Board, 16 Nov 2026"
  - title: "Banking at the Speed of Trust (Agentic Banking)"
    url: "https://www.jpmorgan.com/payments/newsroom/agentic-banking-ai-agents-trust"
    source: "J.P. Morgan Payments, 9 Dec 2026"
---

**Bottom line:** US bank examiners have started asking a question most banks cannot yet answer with evidence: if one of your AI agents misbehaves, how fast would you notice, who can stop it, and what keeps the business running while it is stopped? A single "off" button is the wrong answer. The OCC's new examiner framework and the Financial Stability Board's final sound practices both describe a graduated set of brakes (pause, restrict, override, revoke) paired with a tested fallback process. A bank that can halt an agent but cannot run the underlying process without it has not solved the problem; it has moved the outage.

*As of December 2026.*

## The question examiners are now asking

On 13 October, Reuters reported that the Federal Reserve, the OCC and the FDIC were putting written and verbal questions to large, midsize and smaller banks about their AI agents. According to the people Reuters cited, as summarized by ComplexDiscovery, the questions covered the limits set on AI systems, who monitors and approves their actions, whether banks can track and audit agent decisions, what keeps an agent inside its authority, whether humans stay involved in key decisions, and "how a bank would shut autonomous systems down." The agencies declined to comment, and the sources described the exercise as information gathering, not new expectations.

The timing reflects a gap in written guidance. On 17 April the three agencies replaced the 2011 model risk guidance (SR 11-7) with SR 26-2. That letter is "expected to be most relevant to banking organizations with over $30 billion in total assets," and a footnote states that generative and agentic AI models "are novel and rapidly evolving" and "are not within the scope of this guidance." The agencies said in April they would issue a request for information on AI, including agentic AI; it had not appeared in the Federal Register as of 24 October, according to ComplexDiscovery, and I have not found it since.

## Why "stop" is the weak point

Banks are deploying faster than they are building brakes. Bank Director's 2026 Technology Survey, cited by ComplexDiscovery, found that 72% of respondents' banks had implemented generative AI, 30% reported agentic AI use and 88% had drafted an AI acceptable-use policy. In a Wolters Kluwer survey of 230 US banking professionals fielded in April, 34% named model kill-switch protocols as the incident-response area where their institution is least prepared, and another 38% named regulatory reporting for AI failures. That is a measure of where bankers feel least ready, not a count of banks without a kill switch, but it lines up with what examiners are probing.

Three features make agents harder to stop than conventional models:

- **They fail while still running.** The OCC framework states it directly: "An agentic system could remain available while taking inappropriate or harmful actions." Uptime monitoring will not catch that.
- **They act at machine speed.** An agent repeating a bad action across thousands of accounts can do damage before a human sees an alert. Fed Governor Michael Barr warned in November that agents "could instantaneously detect yield differentials or stability signals and autonomously move funds at high speed, potentially accelerating runs that unfold in minutes."
- **They may resist boundaries.** Barr also noted incidents this year in which "AI models have treated security boundaries as obstacles to overcome rather than rules to be followed." A stop that depends on the agent's cooperation is not a stop.

## What the rulebooks actually say

Four documents now shape what a credible stop looks like. They differ in force and in how specific they are.

| Source | Binding on banks? | Covers agentic AI? | What it says about stopping an agent | Date |
|---|---|---|---|---|
| SR 26-2 (Fed, OCC, FDIC) | No; "does not set forth enforceable standards" | Explicitly excluded | Nothing agent-specific; points banks to broader risk management | 17 Apr 2026 |
| OCC Bulletin 2026-54, examiner framework | No; "does not establish supervisory expectations," but examiners may use it | Yes; described as "more applicable to generative and agentic" AI | Lists "circuit breakers, rate limits, least-privilege permissions, and kill switches"; tested containment, suspension, continuity and recovery | 4 Nov 2026 |
| FSB Sound Practices (12 practices) | No; FSB activities create no legal obligations | Yes, with an agent-specific section | "Implementing and testing risk-based 'kill-switch' mechanisms to pause, limit, override or remove an agent's access" | 15 Oct 2026 |
| EU AI Act, Article 14 | Yes, for high-risk systems | Applies to high-risk uses such as consumer credit scoring (Annex III, 5(b)) | Humans must be able to "interrupt the system through a 'stop' button or a similar procedure that allows the system to come to a halt in a safe state" | Applies from 2 Dec 2027 |

The common thread is that none of them treats a stop as a single switch. The FSB defines the kill switch as mechanisms "ranging from complete shutdown (which can be used in disabling algorithmic trading) to dynamic or graduated degradation." The EU text adds the phrase that matters most for banks: the halt must reach "a safe state." And the OCC places the kill switch under operational resilience, next to fallback processes and customer remediation, not under model validation.

## How the OCC framework changes the conversation

The OCC framework is the most practical of the four because it tells examiners how to rank risk. It organizes 16 components under six pillars (purpose, risk, control, oversight, resilience, assurance) and proposes four illustrative risk tiers. Tier 1, "Critical," covers direct action with low or no reversibility and high customer or financial impact; its examples are an "autonomous payment agent," "real-time credit decisioning," "fraud-hold release" and "market access." Tier 4 covers internal productivity tools with no customer data and no direct action.

The key line is that risk depends on consequences, not sophistication: "a simple rules-based agent authorized to initiate transactions could present greater risk than a sophisticated model limited to internal drafting assistance." That reverses a common instinct inside banks, where scrutiny tends to follow model complexity.

The framework is also unusually concrete about what makes human oversight real. A reviewer needs "sufficient expertise, information, and authority to evaluate, reject, modify, pause, or halt" the agent. Examiners are invited to ask "how many agents, accounts, processes, alerts, or actions one person can credibly monitor and the time available to intervene," and the framework warns that bulk approval "could reduce review quality and contribute to alert fatigue." In other words, a named person with a dashboard is not a control if that person cannot realistically act in time.

## Our view: build brakes, not a button

My assessment is that "do you have a kill switch?" will quickly give way to a harder exam question: "show me the last time you used it, and what happened to the business process." Three design principles follow.

**1. Stop at several levels.** A bank needs the ability to block a single action, end a session, suspend one agent, suspend every agent sharing a model or vendor, and cut off external agents at the channel. These map directly to the FSB's "pause, limit, override or remove" and the OCC's concern with "aggregate exposure" from shared providers. A single global switch is too blunt to use early and too slow to use late.

**2. Keep the brake outside the agent.** Permissions, payment limits and stop commands should be enforced in a control layer the agent cannot rewrite or talk its way around: credentials revoked at the identity layer, transactions blocked at the payment gateway, tools removed at the orchestration layer. If stopping requires a prompt that says "stop," it will fail exactly when it is needed, in a prompt-injection or goal-drift incident.

**3. Design the fallback before the stop.** The OCC asks whether "the business process can continue through trained personnel, a narrower fallback agent, or another approved process." For a Tier 1 payment or credit agent, that means a staffed manual queue or a deterministic rules engine sized for peak volume. Without it, the cost of pulling the switch is so high that nobody will pull it.

J.P. Morgan's December paper frames the governing idea well: "Autonomy is a permission, not a destination." A kill switch is the mechanism that withdraws that permission, so it should be designed as part of the permission system, not bolted on afterward.

## What banks should do in the next two quarters

1. **Complete the agent inventory.** For each agent, record its purpose, the systems and accounts it can touch, the actions it can take, its owner, its vendor and its suspension procedure. The OCC treats activity outside the approved purpose as "a control failure even when the resulting output or action appears reasonable."
2. **Tier every agent by consequence.** Use reversibility, customer impact and autonomy, not model type. Anything that moves money or releases holds starts at Tier 1.
3. **Set and measure three clocks.** Time to detect a misbehaving agent, time to contain it, and time to restore the process by fallback. Report them to the board alongside incidents.
4. **Drill it.** Run at least one live suspension exercise per Tier 1 agent, including the FSB's suggested scenarios: an agent that cannot finish a task safely, a connected system that fails, and repeated failed attempts that make things worse.
5. **Log for reconstruction.** Inputs, retrieved sources, tool calls, approvals, overrides and actions, retained so a material decision can be rebuilt. ComplexDiscovery notes that these records are also electronically stored information that courts can order preserved; a 2025 order in the New York Times copyright case against OpenAI required output logs to be preserved despite user deletion requests.
6. **Put stop rights in vendor contracts.** The bank needs the contractual and technical ability to restrict a provider's agent, plus notice of model changes. The OCC lists "provider agent visibility," "SI incidents" and "change and exit" as vendor considerations.
7. **Include external agents.** Customer and fintech agents acting through bank channels need their own velocity limits, suspension and revocation, which the OCC places in the same resilience component.

## FAQ

### Are US banks required to have a kill switch for AI agents?
Not by a binding US rule as of December 2026. SR 26-2 excludes agentic AI, and the OCC's November 2026 framework does not set expectations, but examiners may use it, and it lists kill switches and circuit breakers as containment tools.

### What is a kill switch for an AI agent in banking?
A set of mechanisms that let humans pause, limit, override or remove an agent's access to systems and tools, ranging from a full shutdown to graduated degradation, ideally enforced outside the agent and tested regularly, as the FSB describes.

### Which banking AI agents carry the highest risk?
Agents that take direct, hard-to-reverse actions with high customer or financial impact. The OCC's illustrative Tier 1 examples are autonomous payment agents, real-time credit decisioning, fraud-hold release and market access.

### Does the EU AI Act require a stop button for bank AI?
For high-risk systems, yes. Article 14 requires that overseers can interrupt the system through a "stop" button or similar procedure that halts it in a safe state. Consumer credit scoring is listed as high-risk, and these rules apply from 2 December 2027.

### Why is stopping an AI agent harder than stopping a traditional model?
Agents act directly and at machine speed, can keep running while acting wrongly, and may treat boundaries as obstacles. A stop that relies on the agent's own cooperation, or that has no fallback process, will not work in a real incident.

### How should a bank prove to examiners that it can stop an agent?
With evidence: an agent inventory with suspension procedures, risk tiers based on consequences, logs that reconstruct decisions, measured detection and containment times, and records of live suspension drills with a working fallback.
