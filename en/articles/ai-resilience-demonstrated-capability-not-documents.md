---
title: "From Documented Compliance to Demonstrated Capability: How Supervisors Will Test Banks' AI Resilience"
date: 2026-12-23
lang: en
zh_slug: bank-ai-resilience-demonstrated-capability-supervision
description: "Supervisors in India, the UK and the euro area signalled in late 2026 that AI governance will be judged by what banks can demonstrate: recovering services, intervening in misbehaving agents, controlling customer agents. A test plan banks can run before supervisors do."
tags: ["AI governance", "Operational resilience", "Bank regulation", "AI agents", "Supervision"]
schema_type: Article
author: "Chao Pih"
references:
  - title: "A supervisory perspective on innovation, resilience and public trust"
    url: "https://www.bis.org/speeches/20261215-supervisory-perspective-innovation-resilience-and-public-trust"
    source: "BIS (speech by Swaminathan J, Deputy Governor, Reserve Bank of India, delivered 20 November 2026)"
  - title: "Personal AI agents: good practice and areas for improvement"
    url: "https://www.fca.org.uk/publications/good-and-poor-practice/personal-ai-agents"
    source: "Financial Conduct Authority, 30 November 2026"
  - title: "Agentic AI (FCA AI approach)"
    url: "https://www.fca.org.uk/firms/innovation/ai-approach/agentic-ai"
    source: "Financial Conduct Authority"
  - title: "Bank resilience in the age of AI and emerging risks to cryptography"
    url: "https://www.ecb.europa.eu/press/key/date/2026/html/ecb.sp261209~e64049f200.en.html"
    source: "ECB, speech by Frank Elderson, 9 December 2026"
  - title: "国家金融监督管理总局关于银行业保险业人工智能安全开发应用的指导意见 (金发〔2026〕8号)"
    url: "https://www.nfra.gov.cn/cn/view/pages/ItemDetail.html?docId=1261784&itemId=928"
    source: "National Financial Regulatory Administration, 18 June 2026"
---

**Bottom line:** In the last weeks of 2026, supervisors on three continents converged on one message: a bank's AI governance will be judged by what it can demonstrate, not by what it has written down. The Reserve Bank of India's Deputy Governor Swaminathan J called it a shift "from documented compliance to demonstrated capability". The ECB is analysing CEO-level action plans on AI-enabled cyber threats, and the UK FCA has published early good and poor practice for firms dealing with consumers' AI agents. Banks should run the tests themselves before a supervisor asks.

*As of December 2026*

Four signals in brief: **Supervisors will ask whether a bank can actually recover a critical service and actually intervene when an automated system misbehaves, not whether a policy exists.** **Agentic AI changes consent and authentication: a bank must be able to tell a customer's intended transaction from an agent using the customer's credentials for something the customer did not intend.** **Dependencies on shared technology providers and widely used AI models are becoming a supervisory concentration risk in their own right.** **"Institutions may delegate tasks to technology, but they cannot delegate responsibility for the consequences."**

## Three supervisory shifts

Swaminathan J, a Deputy Governor of the Reserve Bank of India, set out the clearest framing in a keynote in Singapore on 20 November 2026, published by the BIS on 15 December. He described three shifts in supervision.

**First, from documented compliance to demonstrated capability.** "A bank may have an elaborate operational resilience policy, but can it actually recover a critical service under stress? It may have a comprehensive AI governance framework, but can its management identify and intervene when an automated system behaves unexpectedly?" Supervision, he said, must test whether institutions deliver what their policies promise, with realistic scenarios, recovery exercises and tests of how boards respond when assumptions fail.

**Second, from financial interconnectedness to technological interdependencies.** Critical dependencies now extend to common technology providers, shared digital infrastructure and "potentially, widely used AI models", creating concentrations not captured by conventional measures.

**Third, from reacting to innovation to anticipating its consequences.** Supervisors need their own technology capabilities and earlier engagement with new business models.

On agentic AI specifically, he asked a question every bank should be able to answer: if a customer asks an AI assistant to analyse spending, does that authorise it to buy something or move funds? And how does a bank's transaction monitoring "distinguish between a customer authorised transaction and an autonomous agent using the customer's legitimate credentials to perform certain actions not actually intended by the customer?" Institutions, he said, must establish what an agent is authorised to do, enforce those boundaries, and give customers effective means to monitor, restrict or revoke that authority. He also warned that reliance on similar models and data could make institutions' responses more correlated.

## The same message elsewhere

**Euro area.** ECB Supervisory Board Vice-Chair Frank Elderson said on 9 December that the ECB had asked CEOs of significant banks in July to develop action plans for AI-enabled cyber threats, submitted by the end of October, which it is now analysing, with a workshop and public communication planned for early 2027. He noted that around 40% of major incidents reported under DORA originate from third-party providers, and that boards should be able to answer: if a critical technology provider went down tomorrow, which services could we keep running?

**United Kingdom.** On 30 November 2026, the FCA published early examples of good practice and areas for improvement for firms interacting with personal AI agents that act for consumers. It warns that agents "may not do what consumers ask, or intend them to do", that consumers may lack the protections they expect for resulting losses, and that weak network segregation or overly broad permissions could let compromised agents spread risk. Firms should consider "what AI agents can and cannot safely be permitted to do".

**China.** NFRA's June 2026 guidance requires human monitoring and intervention at key steps of high-risk AI applications, emergency stop and model-exit conditions, and backup systems or manual fallback processes. These are, in effect, demonstration requirements: a stop condition that has never been exercised is not evidence.

## What "demonstrated capability" means in practice

| Capability | Documented version (not enough) | Demonstrated version (what supervisors will want) |
|---|---|---|
| Stop a misbehaving agent | Kill-switch policy and RACI | Timed drill: detect, decide, stop, confirm no further actions, in production-like conditions |
| Recover a critical service | Business continuity plan | Recovery exercise within impact tolerance, including the AI component and its provider |
| Distinguish agent from customer | Authentication policy | Transaction monitoring that flags agent-initiated activity and tests of unintended-action scenarios |
| Customer control over agents | Terms and conditions | Working functions for customers to see, restrict and revoke agent permissions |
| Third-party concentration | Outsourcing register | Mapped dependencies including fourth parties; tested exit or substitution |
| Board oversight | Board-approved AI policy | Board tabletop exercise where an AI assumption fails |
| Model change | Change management procedure | Evidence of re-testing after a provider model update |

## Why the shift is happening now

Three reasons stand out.

**Agents act.** As Swaminathan put it, the move from systems that recommend to systems that initiate actions changes the nature of consent, authentication and accountability. A model that drafts a memo can be governed by review; an agent that moves money must be governed by boundaries that hold at run time.

**Failures propagate.** Shared providers and similar models mean one incident or one shared error can hit many institutions at once. We discuss this in [one model, many banks](/en/articles/bank-ai-provider-concentration-common-mode-risk).

**Paper has failed before.** Operational resilience regimes already moved from plans to tested impact tolerances after outages showed that documented plans did not work. AI is following the same path faster.

## What evidence to keep

Demonstrated capability is only useful if it leaves evidence a supervisor can inspect. For each test, banks should retain a compact evidence pack:

- **The scenario:** what was simulated, why it is plausible, and which services, agents and providers were in scope.
- **Timings:** when the problem was injected, when it was detected and by what, when a decision was taken and by whom, when the system stopped or recovered.
- **System records:** logs showing the agent's actions before and after the stop, the approvals in force, and confirmation that no further actions executed after the stop.
- **Customer impact:** which customers or transactions were affected, what they saw, and how they were remediated.
- **Gaps and actions:** what did not work, who owns the fix, and the date of the re-test.

Two practices make the packs credible. First, run some tests unannounced to the teams involved, as resilience regimes already do for incident response. Second, re-run the same scenario after fixes, so the evidence shows improvement rather than a one-off success.

The packs also serve the bank internally. A board that sees timed results from real drills can ask better questions than one that sees a policy approval request, and model risk and operational risk teams can share the same evidence rather than running parallel reviews.

## Our view

The shift is right, and it is uncomfortable for banks that have invested in governance frameworks without investing in the plumbing that makes them work. The weakest point in most AI programmes is rarely the policy. It is the inability to answer simple operational questions quickly: which agents are running now, what they can touch, who can stop them, and how long it takes.

The customer-agent question will be the hardest. Banks cannot yet reliably tell when a customer's own AI agent is acting, and today's authentication was designed to prove a human was present. Supervisors are now asking banks to detect and control something their systems were not built to see. The practical path is to give agents a recognised channel (their own credentials, scoped consents, limits) so they can be seen and governed. That also gives customers what the RBI speech asks for: a place to see, restrict and revoke what their agents may do. We develop the liability side of this in [who pays when AI agents move money](/en/articles/who-pays-when-ai-agents-move-money).

## A test plan banks can run now

1. **Agent stop drill (quarterly).** Pick a production agent; inject a scenario of unexpected behaviour; measure time to detect, decide and stop; verify no further actions occurred; record evidence. See our [kill-switch analysis](/en/articles/can-banks-stop-their-ai-agents).
2. **Provider outage exercise (semi-annual).** Simulate the loss of your main AI model provider and your main cloud region; measure which services continue and how fast fallbacks engage.
3. **Unintended-agent-action test.** Using test accounts, have an authorised agent attempt an action outside the customer's stated intent; check whether monitoring flags it and whether the customer can see and revoke it.
4. **Model update regression.** When a provider updates a model, re-run behavioural tests before the new version reaches material processes; keep the evidence.
5. **Board tabletop (annual).** Walk the board through an AI failure that combines a misbehaving agent, a provider outage and customer harm; record decisions and gaps.
6. **Dependency mapping refresh.** Map critical services to providers and fourth parties, including shared AI models; mark single points of failure.

## FAQ

### What does "demonstrated capability" mean for bank AI governance?
It means supervisors will test whether a bank can actually do what its policies promise, such as stopping a misbehaving AI system, recovering a critical service or controlling customers' AI agents, rather than accepting written frameworks as proof.

### Who used the phrase "from documented compliance to demonstrated capability"?
Swaminathan J, Deputy Governor of the Reserve Bank of India, in a keynote delivered in Singapore on 20 November 2026 and published by the BIS on 15 December 2026, as the first of three shifts in supervision.

### What did the FCA publish about AI agents?
On 30 November 2026, the FCA published early examples of good practice and areas for improvement for agentic service providers and financial firms interacting with personal AI agents that act for consumers, warning that agents may not do what consumers intend and that firms should consider what agents can safely be permitted to do.

### How can a bank tell if a transaction was made by a customer's AI agent?
Often it cannot today, because agents may use the customer's own credentials. Supervisors expect banks to address this. Practical steps include giving agents distinct credentials and scoped consents, labelling agent-initiated activity, and letting customers monitor and revoke agent permissions.

### What should banks test first?
An agent stop drill and a provider outage exercise. Both are concrete, measurable and directly answer the questions supervisors are now asking about intervention and recovery.
