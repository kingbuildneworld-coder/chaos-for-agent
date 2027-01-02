---
title: "From Assistant to Colleague: General-Purpose AI Agents Hit Banks Three Ways at Once"
date: 2026-12-23
lang: en
zh_slug: general-agent-wave-banking-impact
description: "Meta's Muse, OpenAI's Dots and xAI's Grok Bot turned 2026 into the year of always-on general agents. For banks they arrive as counterparty, as API customer and as internal tool at once. A framework for each role and its controls."
tags: ["AI agents", "Agentic payments", "Open banking", "AI governance", "Operational risk"]
schema_type: Article
author: "Chao Pih"
references:
  - title: "Introducing dots"
    url: "https://openai.com/index/introducing-dots/"
    source: "OpenAI, 29 September 2026 (updated 3 November and 14 December 2026)"
  - title: "OpenAI DevDay 2026: Live updates and announcements"
    url: "https://www.cnbc.com/2026/09/29/openai-devday-2026-live-updates.html"
    source: "CNBC, 29 September 2026"
  - title: "Introducing Muse: The World's First Personal AI Agent Built for Everyone"
    url: "https://about.meta.com/news/2026/09/introducing-muse"
    source: "Meta, 8 September 2026"
  - title: "xAI推出Grok Bot智能体平台，可自主处理工作任务"
    url: "https://m.thepaper.cn/newsDetail_forward_33778907"
    source: "The Paper (Pengpai), 14 August 2026"
  - title: "OpenAI's Dots Are Always-On AI Agents—and Its Answer to Meta's Muse"
    url: "https://www.wired.com/story/openai-dots-always-on-ai-agents-that-proactively-help"
    source: "WIRED, 29 September 2026"
  - title: "How To Secure Agents for the Masses"
    url: "http://www.deeplearning.ai/the-batch/how-to-secure-agents-for-the-masses"
    source: "The Batch (DeepLearning.AI), 18 September 2026"
---

**Bottom line:** In the second half of 2026, three of the largest AI companies shipped always-on agents that work in the background, hold their own cloud computers and act across thousands of apps. For banks, these agents arrive in three roles at once: as the customer's representative on the other side of a transaction, as a new kind of API customer, and as a tool the bank's own staff will use. Each role needs a different control. Banks that treat "agents" as one topic will get all three wrong.

*As of December 2026*

The three impacts in brief: **As counterparty, the agent initiates payments for customers, so fraud, authentication and liability rules built for humans start to misfire.** **As API customer, the agent rewards banks whose services are callable and clean, and ignores banks that are not.** **As internal tool, the agent promises multi-agent workflows in credit and NPL workout but fails on exactly what banks cannot tolerate: multi-step reliability.** **The common thread is identity: a bank must know which agent is acting, for whom, with what authority.**

## A new species ships

Three launches defined the category in 2026.

**xAI's Grok Bot** (August, public beta) is a platform for teams of agents rather than a chatbot. According to *The Paper*, it was built with Cursor, runs agents in isolated cloud environments, lets them message each other, hand over tasks and report to a "director" agent, and learns workflows by shadowing a user. xAI said its own staff use it for sales follow-up, recruiting screens, invoice processing and bug fixing.

**Meta's Muse** (8 September) is a personal agent on a dedicated cloud VM, reachable through its app and WhatsApp, with connectors to email, calendars and shopping, and the ability to pay through Stripe Link. A separate component, Sentinel, approves outbound actions.

**OpenAI's Dots** (29 September, DevDay) are "remarkably capable, always-on agents built to handle everything", in OpenAI's words. Each Dot runs on GPT-6 Astra with its own cloud computer, connects to more than 4,000 apps and can be messaged in ChatGPT, Slack and Teams, according to CNBC. On 14 December OpenAI made Dots available globally on Plus, Pro and all Business plans, including in the EEA, the UK and Switzerland, and switched them on by default in Enterprise workspaces.

What unites them is not a model but a form factor: an agent with a persistent goal, its own compute, connections to the user's accounts, and permission to act without a prompt for every step.

| Product | Company | Form | Where it acts | Payment ability | Availability (as of Dec 2026) |
|---|---|---|---|---|---|
| Grok Bot | xAI (with Cursor) | Team of agents with a "director" | Apps, websites, email the user authorises | Not documented | Public beta for SuperGrok Heavy and Cursor premium tiers |
| Muse | Meta | Personal agent on a secure VM | Email, calendar, browser, shopping, WhatsApp | Yes, via Stripe Link | US users 18+ |
| Dots | OpenAI | Always-on agents with own cloud computer | 4,000+ apps; ChatGPT, Slack, Teams | Not a stated feature | Global on Plus, Pro, Business; default-on in Enterprise |

## Role one: the agent as counterparty

When a customer's agent pays a bill, buys a product or moves money between accounts, it is acting on the bank's rails for the customer. Three bank controls assume a human at the keyboard and start to misfire.

**Fraud detection.** Models trained on human behaviour flag patterns that are normal for agents (round-the-clock activity, rapid sequences of small actions) and may miss patterns that are abnormal for a compromised agent but look human-like.

**Authentication.** Strong customer authentication proves the customer is present. An always-on agent is, by design, acting when the customer is absent. Either the bank accepts delegated authority, with limits, or it forces step-up for every material action and destroys the agent's usefulness.

**Liability.** If an agent misreads an instruction or is manipulated by a malicious web page, who bears the loss: the customer, the agent provider, the bank? Existing rules on unauthorised and authorised payments were not drafted with this case in mind. We work through the options in [who pays when AI agents move money](/en/articles/who-pays-when-ai-agents-move-money).

## Role two: the agent as API customer

General agents prefer services they can call. A bank whose account opening, balance queries, payments and statements are available as clean, documented APIs is easy for an agent to use. A bank that requires screen-scraping or a mobile app session is costly, error-prone and, from the agent's point of view, close to invisible.

That turns open banking from a compliance obligation into a distribution channel. It also changes API design requirements:

- **Agent-specific credentials and scopes**, so the bank can see that a request came from a named agent acting for a named customer, with defined permissions.
- **Idempotency and clear state**, so an agent that retries after a timeout does not pay twice.
- **Machine-readable errors and limits**, so an agent can stop or escalate rather than improvise.
- **Explicit high-risk actions** that always require confirmation in the bank's own channel.

A bank that exposes conflicting paths to the same action, or inconsistent error semantics, invites agents to make mistakes on its rails.

## Role three: the agent as internal colleague

The same products will be used inside the bank, sanctioned or not. Grok Bot's "director plus specialists" pattern maps naturally onto bank workflows:

| Bank workflow | Plausible agent pattern | Main control need |
|---|---|---|
| Credit underwriting | Director agent coordinating bureau, financial-spreading and document-check agents | Model risk validation; human approval of decision |
| Ongoing loan monitoring | Always-on agent watching account flows and early-warning signals | Alert quality; escalation rules |
| NPL workout | Agents for collections contact, asset tracing and drafting legal documents | Legal accuracy; data protection; no autonomous enforcement |
| Regulatory reporting | Background agent collecting and reconciling data | Data lineage; reconciliation evidence |

These are illustrative patterns, not reported deployments. For the NPL workout case we sketched a full design in our [event-driven NPL workout agent blueprint](/en/articles/bank-npl-workout-superagent-blueprint).

The governance problem is that default-on enterprise agents arrive through productivity suites, not through the bank's model inventory. When Dots switched on by default in ChatGPT Enterprise workspaces in December, any bank using that product acquired a population of agents that can connect to apps and act. If they are not in the inventory, they are shadow AI with write access.

## The brake: multi-step reliability

Banks are the least tolerant environment for an agent that completes two steps and then fails. An assistant professor at the University of Washington's Foster School of Business put the general problem plainly to CNET (as reported by *The Paper*): the biggest problems come in multi-step tasks; if an agent completes the first two steps and fails, the user must start over; and tasks needing sequential approvals across departments are where agents perform worst.

In banking, "start over" is not always possible. A half-completed payment batch, a partially updated customer record or a court filing sent without its annex is a real-world event. That is why the evidence on agent harnesses matters: the control around the model often determines whether a multi-step process fails safe. Our review of a 2026 study on [what agent harnesses actually buy](/en/articles/agent-harness-buys-tokens-not-accuracy) suggests the gains are often in cost and consistency rather than raw accuracy, which is exactly why banks must engineer recovery rather than hope for reliability.

## Our view

The general-agent wave is real, and it will reach banks faster through employees and customers than through any bank's own roadmap. My judgments:

First, **the counterparty role is the most urgent and least prepared.** Banks have years of open banking work on data access but little on delegated action by autonomous software. The rules will be written in 2027; banks with evidence will shape them.

There is also a data point worth sitting with. OpenAI went from a limited Pro launch on 29 September to global availability, including Europe, and default-on enterprise deployment by 14 December: eleven weeks. Bank policy cycles run in quarters and years. The practical consequence is that a bank's first agent policy must be written for capabilities that already exist in its customers' and employees' hands, not for a future the bank can schedule.

Second, **API quality is becoming a competitive variable.** Agents will route around banks that are hard to call. That is a technology investment, but it is also a risk decision about which actions to expose.

Third, **internal adoption should start where reversibility is high.** Drafting, reconciliation and monitoring can tolerate a failed step; payments and enforcement cannot. Every internal agent should have a stop and a rollback before it gets write access, a theme we develop in [can banks stop their AI agents](/en/articles/can-banks-stop-their-ai-agents).

## What banks should do

1. **Map all three roles separately.** Assign an owner for agents as counterparties (payments and fraud), as API customers (digital and open banking) and as internal tools (technology risk).
2. **Inventory default-on agents in your productivity stack.** Check enterprise settings for agent features and bring every enabled agent into the AI inventory with its connectors and permissions.
3. **Issue agent identities.** For external agents, require identifiable credentials and scoped consent; for internal agents, unique service identities, never borrowed human accounts.
4. **Publish an agent API profile.** Idempotent payment endpoints, explicit limits, machine-readable errors and mandatory in-channel confirmation for high-risk actions.
5. **Recalibrate fraud models for agent traffic.** Label agent-initiated activity and build separate baselines.
6. **Pilot internally on reversible work first,** and require a tested stop-and-rollback before any write permission.

## FAQ

### What is a general-purpose AI agent?
It is an AI system that pursues goals over time, with its own compute environment, connections to the user's apps and accounts, and permission to act without a prompt for each step. Examples launched in 2026 include OpenAI's Dots, Meta's Muse and xAI's Grok Bot.

### How do general AI agents affect banks?
In three ways at once: as the customer's representative initiating transactions (counterparty), as a consumer of bank APIs (service channel), and as tools used by bank staff (internal operations). Each role needs different controls and a different owner.

### Can AI agents make payments from bank accounts?
Some can. Meta's Muse can complete purchases using Stripe Link. Others act through connected apps. Banks generally cannot yet distinguish agent-initiated activity from customer-initiated activity unless agents use dedicated credentials.

### Are enterprise AI agents switched on automatically?
In some products, yes. OpenAI said on 14 December 2026 that Dots are on by default in ChatGPT Enterprise workspaces. Banks should check administrative settings and bring any enabled agents into their AI inventory and access controls.

### What is the biggest risk of using agents inside a bank?
Multi-step reliability. An agent that fails partway through a payment run, record update or legal filing can leave a real-world mess that cannot simply be retried. Start with reversible work and require tested stop and rollback mechanisms before granting write access.
