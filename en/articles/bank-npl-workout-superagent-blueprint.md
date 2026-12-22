---
title: "An Event-Driven Agent for NPL Workout: A Blueprint That Leaves the Legal Calls to People"
date: 2026-12-23
lang: en
zh_slug: bank-asset-preservation-superagent-blueprint
description: "How to build a bank NPL workout agent on an event-driven design like DeepSeek's dsh-superagent: what counts as an event, how to scope each work order, what the agent must never do, and a three-stage rollout."
tags: ["NPL workout", "AI agents", "Credit risk", "Collateral management", "Agent governance", "Bank operations"]
schema_type: Article
author: "Chao Pih"
references:
  - title: "deepseek-ai/dsh-superagent-prototype (README)"
    url: "https://github.com/deepseek-ai/dsh-superagent-prototype"
    source: "DeepSeek, GitHub repository, accessed December 2026"
  - title: "dsh-superagent 000 Philosophy"
    url: "https://raw.githubusercontent.com/deepseek-ai/dsh-superagent-prototype/main/docs/000-philosophy.md"
    source: "DeepSeek, GitHub, accessed December 2026"
  - title: "dsh-superagent 001 Domain model"
    url: "https://raw.githubusercontent.com/deepseek-ai/dsh-superagent-prototype/main/docs/001-domain.md"
    source: "DeepSeek, GitHub, accessed December 2026"
  - title: "dsh-superagent 002 Authorization"
    url: "https://raw.githubusercontent.com/deepseek-ai/dsh-superagent-prototype/main/docs/002-authorization.md"
    source: "DeepSeek, GitHub, accessed December 2026"
  - title: "dsh-superagent 003 Execution"
    url: "https://raw.githubusercontent.com/deepseek-ai/dsh-superagent-prototype/main/docs/003-execution.md"
    source: "DeepSeek, GitHub, accessed December 2026"
  - title: "Final Report: Guidelines on management of non-performing and forborne exposures (EBA/GL/2018/06)"
    url: "https://www.eba.europa.eu/sites/default/files/documents/10180/2425705/371ff4ba-d7db-4fa9-a3c7-231cb9c2a26a/Final%20Guidelines%20on%20management%20of%20non-performing%20and%20forborne%20exposures.pdf"
    source: "European Banking Authority, 31 October 2018"
  - title: "ECB publishes supervisory banking statistics on significant institutions for the third quarter of 2026"
    url: "https://www.bankingsupervision.europa.eu/press/pr/date/2026/html/ssm.pr261216~71e8e7ca40.en.html"
    source: "ECB Banking Supervision, 16 December 2026"
  - title: "UCC § 9-515: Duration and effectiveness of financing statement"
    url: "https://www.law.cornell.edu/ucc/9/9-515"
    source: "Legal Information Institute, Cornell Law School"
  - title: "关于财产查封，你须知的十问十答 (Ten questions on court seizure of property)"
    url: "https://www.chinacourt.cn/article/detail/2023/10/id/7584846.shtml"
    source: "China Court Network (Shanghai Minhang Court), 19 October 2023"
---

**Bottom line:** The hard part of non-performing loan (NPL) workout is not drafting documents. It is tracking hundreds of live cases and thousands of deadlines across a dozen systems, while a few experienced people make the decisions with legal effect. An event-driven agent design, with DeepSeek's open-source dsh-superagent prototype as the reference, fits that problem well: events open scoped work orders, a written mandate limits how far each order may go, and people see only what needs a decision. Build it so the agent watches, assembles and drafts, and never files, signs, commits or moves money. Roll it out in observe mode first.

*As of December 2026.*

## Why workout is an attention problem, not a model problem

Workout volumes look small as a ratio and large in practice. ECB data for the third quarter of 2026 put the aggregate NPL ratio of directly supervised euro-area banks at 2.17%. The NPL stock rose by €5.44 billion in the quarter. Segment ratios are much higher: 4.78% for SME loans and 4.30% for loans collateralised by commercial real estate.

Supervisors already describe the operating model an agent would have to fit into. The EBA's guidelines on non-performing and forborne exposures (EBA/GL/2018/06) ask banks to:

- run dedicated workout units that are independent of loan origination, both in client contact and in decisions (para. 63);
- consider automated processes for homogeneous retail NPE portfolios (para. 67);
- keep all NPE data central, complete and current, with "automated notifications" available to workout staff (paras. 84–85);
- choose between workout options by comparing net present values (para. 143).

The EBA's sample segmentation separates early arrears (1–90 days past due), late arrears (90–180) and debt recovery (over 180, including legal cases). Most of an agent's value sits in that last bucket.

What makes the work punishing is the clock. Two examples from different legal systems show the point:

| Jurisdiction | Protective measure | Fixed term | What happens if it lapses |
|---|---|---|---|
| China (SPC Civil Procedure Interpretation) | Freeze of bank deposits | Up to 1 year | Seizure ends; a queued seizure by another creditor takes effect |
| China | Seizure of movables | Up to 2 years | Same |
| China | Seizure of real estate, equity, other property rights | Up to 3 years | Same; renewal application expected at least 7 days before expiry |
| United States (UCC § 9-515) | Filed financing statement | 5 years | Security interest becomes unperfected and is deemed never perfected against a purchaser for value; continuation can be filed only in the 6 months before lapse |

Both regimes show the same failure mode. A missed renewal is not just a late task. It can move the bank down the priority order, or out of it, without anyone deciding anything. That is a monitoring problem. Machines are good at monitoring, and people are bad at it at scale.

## What dsh-superagent actually is

dsh-superagent is a research prototype published by DeepSeek under the MIT licence. Its README calls it "Research prototype for reference only, not an official DeepSeek product." As published, it is a coding agent for one GitHub repository, with optional Feishu input; nothing in it is about banking. Its value for workout teams is its domain model and its authorisation rules, which are unusually explicit.

Its stated principle is to "take as little human attention as possible, and give as much value as possible." Three design consequences matter here:

1. **It acts only when asked or when a written rule allows it.** Proactive work starts in a mode that only records what the agent would have done.
2. **It stops by impact, not by effort.** In the project's words, a change that needs a design decision "stops with a clear question."
3. **The panel shows only what needs a person.** A healthy state takes no space.

The domain model has a small set of concepts. A **Source** produces immutable **Triggers**, grouped into **Threads**. An **Eval** with two layers (a deterministic gate, then a model assessment) decides whether a batch of Triggers asks for work. Its possible decisions are accept, stop, ignore or unavailable. An accept creates a **Ticket** carrying a **Mandate**: the policy version, scope, strength and matched rules. An **Executor** runs each Ticket in its own session and directory. **Subscriptions** send later events on related Threads to live Tickets as context. **Channels** carry results back out.

## Mapping the model onto workout

| dsh-superagent concept | Workout equivalent | Design note |
|---|---|---|
| Source | Court asset-search returns, seizure/lien registers, collateral price feeds, corporate-registry changes, e-service of court documents, collections system, inbound mail | One identity and read position per source, so a restart does not replay events |
| Trigger | "Real-estate seizure on loan X expires in 30 days"; "pledged shares closed 8% below the margin line"; "deposit of 470,000 found at another bank" | The unit of audit and of idempotence: one event accepted twice still opens one ticket |
| Thread | All events for one obligor or one case | Gives the assessment a continuous history |
| Eval (gate + assessment) | Rule matching: renewal, top-up demand, asset-trace check, enforcement start, credit-risk escalation | The gate is deterministic: who may originate work, and with what strength |
| Mandate | "Draft the renewal application and evidence pack; do not file" | Records the policy version it was granted under |
| Ticket | One workout action: renewal, margin call, asset trace, auction follow-up, insolvency claim pack | One case file per ticket |
| Subscription | A live case automatically receives new judgments, new pledges and competing seizures on the same obligor | Context only; it grants no new authority |
| Channel | Case-management system, relationship-manager messaging, email to panel law firms | Outbound legal documents always pass a person |
| Panel | Only cases awaiting an answer, a review, or blocked | Healthy, running tickets stay off screen |

Two properties transfer directly from the prototype. First, the prototype treats a Mandate as immutable: wider scope needs a new Ticket. That is the right control for workout. A ticket opened to draft a renewal cannot drift into contacting the debtor. Second, a policy change does not cancel live work. It sends each affected ticket a policy-changed notice. When the bank revises its workout policy, open cases learn of it without leaving half-finished actions behind.

## Five event families and what each may trigger

1. **Deadline events.** Seizure and freeze expiry, limitation periods, enforcement filing windows, auction notice periods, UCC continuation windows. Default rule: assemble the renewal or filing pack and route it to the case owner for sign-off.
2. **Value events.** Pledged securities or commodities crossing a warning or liquidation line, collateral revaluations, guarantor deterioration. Default rule: compute the shortfall and draft the top-up notice. Crossing a liquidation line goes to a human decision.
3. **Asset-trace events.** New enforcement cases against the obligor, new equity pledges, property title changes, new investments, account search returns. Default rule: link the asset to the exposure, open a verification ticket, and propose enforcement where an attachable asset appears.
4. **Court events.** Served documents, hearing notices, objection rulings, competing seizures, accepted insolvency petitions. Default rule: extract the deadlines and the required response, and flag whether an objection or claim is still in time. The legal judgement stays with counsel.
5. **Borrower-behaviour events.** Broken payment promises, loss of contact, changes in guarantor willingness, adverse media. Default rule: log it and escalate to the collections ticket. Never make an outbound promise.

## Where to draw the mandate line

This is the design decision that matters most. The prototype's rule, "stop by impact, not by effort," translates cleanly. In a bank, impact means legal effect or money moving.

| Action class | Examples | Agent autonomy | Reason |
|---|---|---|---|
| Internal, reversible | Event intake, deadline calendars, case-ledger updates, internal routing, filing evidence | Full (after observe period) | No external effect; errors are cheap to fix |
| Analytical drafts | Renewal applications, top-up notices, asset-trace reports, NPV comparisons of workout options, claim schedules | Draft only; a person approves | Output is reviewable before anything leaves the bank |
| External legal acts | Filing with a court or arbitrator, accepting service, lodging objections, insolvency claim figures | Never | Creates or forfeits legal rights |
| Commitments and disposals | Debtor or guarantor promises, write-downs, forbearance, debt-for-asset swaps, collateral sale, account debits | Never | Commits the bank's money or position; the EBA expects these decisions in an independent workout function |

Strength should follow the prototype's split. A request from a named case owner is explicit and opens a ticket directly. A rule-triggered candidate is inferred and stays in observe mode until reviewed. In the prototype, a bot on the allow list can produce inferred candidates but never explicit requests. The bank equivalent: a system feed can propose work, but it cannot authorise it.

## A three-stage rollout

**Stage 1: observe.** The prototype's default accept mode is `observe`: positive assessments are recorded as "would accept" and nothing is actioned. Run every source this way first. Review weekly for false positives (tickets that should not exist) and misses (deadlines the agent did not catch).

**Stage 2: draft and approve.** Turn on high-confidence deadline events first. Seizure and freeze renewals are the best start: the rule is mechanical, the value is visible, and nothing leaves the bank without sign-off. Asset-trace and value events produce reports, and a person picks the next step.

**Stage 3: auto for internal actions only.** Ledger updates, routing, reminders and archiving can run on their own. External acts and disposals never enter auto.

Move up a stage only on evidence: reviewer acceptance rate of recorded decisions, rework rate, time from event to ticket, and case backlog. Move back down after any action outside the mandate.

## Controls the prototype does not give you

The prototype is candid about its limits, and a bank should take them at face value.

- **Wrappers are not a security boundary.** The execution document says plainly that its command wrappers and directories "establish defaults, not a security boundary," and that a worker can still run a program by absolute path. In a bank, the boundary must sit in network segmentation, service accounts and API permissions. The agent reads asset-search, valuation and registry data through governed interfaces. It writes only to the case-management system and never touches core banking.
- **Data residency.** Obligor, collateral and court data are sensitive. The event bus, the model and the executors should run inside the bank's own environment, not against an external model API.
- **Structured status, not free text.** The prototype classifies every report as progress, waiting, ready, blocked, failed or dropped. It explicitly rejects inferring "waiting on a person" from free text. Keep that rule. Panels and audit trails depend on it.
- **Watch progress, not uptime.** A renewal draft untouched for three days or an auction with no movement for a month should escalate. A watchdog that only checks whether the process is alive misses this.

## Our view

The prototype is a sound reference for the runtime around a workout agent, not a product to deploy. Its domain model (immutable events, scoped mandates, one ticket per action, policy versions on every grant, a panel that shows only exceptions) matches what workout supervisors already ask for: an independent unit, central data, automated notifications and documented decisions. Banks should borrow the model and the authorisation rules, then rebuild the security perimeter themselves.

Start with one event source, seizure and lien expiry. It has the lowest false-positive risk, the clearest payoff (a lapse can cost priority) and no external action. Add value feeds and registry changes after that, and court feeds last. Do not judge the project by how many documents the agent writes. Judge it by deadlines that never lapse, and by how much case-handler time goes back to the decisions only people can make.

## FAQ

### Can an AI agent file court documents or accept service for a bank?
It should not. Filing, accepting service, lodging objections and stating insolvency claim figures create or forfeit legal rights. The agent can prepare the filing pack and compute the deadline. A qualified person must approve and submit.

### What is the best first use case for an NPL workout agent?
Expiry monitoring for seizures, freezes and lien registrations. The rules are mechanical: in China, for example, 1, 2 or 3 years depending on the asset; in the US, a 5-year financing statement with a 6-month continuation window. A missed renewal can cost priority, and the agent's output is an internal draft.

### What does "observe mode" mean in dsh-superagent?
In `observe`, the default accept mode, the agent assesses rule-triggered candidates and records a positive result as "would accept" without starting work. Teams review those records before switching to `auto`.

### Is dsh-superagent ready for production banking use?
No. Its README calls it a research prototype "for reference only, not an official DeepSeek product." Its execution document says its wrappers are not a security boundary. Banks should reuse the design, not the code as is.

### How does this fit EBA expectations for NPE management?
EBA/GL/2018/06 expects independent workout units, central NPE data with automated notifications, consideration of automation for homogeneous retail portfolios, and NPV comparison of workout options. An event-driven agent supports all four. Decisions stay inside the independent workout function.

### Should the model run on a public API?
Not for case data. Obligor, collateral and court records should stay in the bank's environment. Run the model and executors on-premises or in a dedicated private tenancy, behind the bank's own network controls.
