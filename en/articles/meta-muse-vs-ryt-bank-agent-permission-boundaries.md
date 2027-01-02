---
title: "Who Presses the Last Button? Meta Muse and Ryt Bank Bound Their Agents in Opposite Ways"
date: 2026-12-23
lang: en
zh_slug: muse-vs-ryt-bank-agent-permission-boundaries
description: "Meta's Muse guards an open-ended personal agent with a separate approval agent; Malaysia's Ryt Bank narrows its banking agent to a few actions and asks the customer to confirm each one. Four boundaries compared, and what banks should copy."
tags: ["AI agents", "Agentic payments", "AI governance", "Bank security", "Human in the loop"]
schema_type: Article
author: "Chao Pih"
references:
  - title: "Introducing Muse: The World's First Personal AI Agent Built for Everyone"
    url: "https://about.meta.com/news/2026/09/introducing-muse"
    source: "Meta, 8 September 2026"
  - title: "How We Built Safety Into Muse"
    url: "https://muse.ai/blog/security-and-safety-for-ai-agents-our-approach-with-muse"
    source: "Meta (Tarek Sheasha), 8 September 2026"
  - title: "How Muse works with your guidance and approval"
    url: "https://www.meta.com/help/artificial-intelligence/1385290430137537"
    source: "Meta Help Center, 2026"
  - title: "Breaking the Agent's Egress Gate: Lessons from the Muse Sentinel Bypass"
    url: "https://labs.cloudsecurityalliance.org/research/csa-research-note-meta-muse-sentinel-bypass-agent-egress-202/"
    source: "Cloud Security Alliance Labs, 21 November 2026"
  - title: "Banking Done Right: Redefining Retail Banking with Language-Centric AI (arXiv:2510.07645)"
    url: "https://arxiv.org/abs/2510.07645"
    source: "Universiti Malaya, YTL AI Labs and Ryt Bank, 9 October 2025"
  - title: "Muse, Meta's New Personal AI Agent, Needs You to Trust It"
    url: "https://www.wired.com/story/meta-releases-muse-a-personal-ai-agent-with-privacy-built-into-it"
    source: "WIRED, 8 September 2026"
---

**Bottom line:** Meta's Muse and Malaysia's Ryt Bank both make an AI agent ask before it acts, but they bound it in opposite ways. Muse keeps the agent's abilities wide open and puts a separate approval agent, Sentinel, between it and the outside world. Ryt narrows its banking agent to a handful of actions and has the customer confirm every transaction. For banks, the lesson is to copy both: Ryt's narrow capability surface and Muse's rule that approvals never pass through the model.

*As of December 2026*

The comparison in four lines: **Muse defends against the agent being hijacked; Ryt defends against money moving without the customer's intent.** **A narrow action set is the most underrated security asset a banking agent has, because its failure modes can be listed and tested.** **Muse's Sentinel was bypassed by researchers in November 2026, which shows an approval gate is one layer, not a guarantee.** **Neither design stops authorised push-payment fraud, where a deceived customer presses "confirm" themselves.**

## Two products that are not the same kind of thing

Muse is a consumer personal agent that Meta launched on 8 September 2026. Each user gets a dedicated virtual machine with a browser, storage and code execution; the agent works across connected services such as email, calendars and shopping, and keeps running after the app is closed. Meta calls it "the world's first personal AI agent built for everyone", which is a positioning claim, not a verifiable fact.

Ryt AI is the conversational interface of Ryt Bank, a digital bank licensed by Bank Negara Malaysia and operated by YTL Digital Bank. According to a paper by researchers from Universiti Malaya, YTL AI Labs and Ryt Bank (arXiv:2510.07645), customers execute core transactions in natural language, orchestrated by four LLM-powered agents (Guardrails, Intent, Payment and FAQ) on ILMU, an in-house closed-source model hosted inside the bank's infrastructure, with a task-specific LoRA adapter per agent. The paper describes Ryt Bank as "the world's first AI-powered bank", again a self-description.

One is a general agent with a bank-account-shaped slice of its abilities; the other is a bank with an agent-shaped front end. That difference explains everything that follows.

## Four boundaries, opposite answers

| Boundary | Meta Muse | Ryt Bank (Ryt AI) |
|---|---|---|
| Capability | Wide: browser, files, code execution, connectors, background tasks, subagents | Narrow: transfers, payments, bills, FAQs and a few banking actions |
| Authorisation | Sentinel, a separate agent outside the runtime, approves connector actions and outbound traffic; user approvals at "allow once / for this task / for this site / always" granularity | Deterministic guardrails, intent classification, transaction assembly, then a dedicated user review-and-approval step for each transaction |
| Data and credentials | Agent never sees real credentials; a credential service swaps surrogate tokens for real ones as requests leave the VM | Model hosted in the bank's own infrastructure; stateless, session-bound memory for the payment agent; audit trail |
| Liability | Shared between platform and user under consumer terms | The licensed bank, under banking regulation and payment rules |

### Capability: open set versus closed set

An agent that can run a browser, execute code and call any connected service has an open set of failure modes. Meta's design accepts this and assumes the agent "may be under attack", in the words of its security blog, so it limits damage outside the agent instead of limiting what the agent can try.

Ryt takes the opposite path. Its payment agent assembles a transaction from a small number of fields: who, how much, from which account. That gives a closed set of failure modes that can be enumerated and tested. This is not timidity. It is attack-surface management, and it is the part of Ryt's design hardest for a general agent to copy.

### Authorisation: is the data allowed out, or is the money allowed to move?

Muse's approvals answer a security question. Meta's launch post says nothing Muse does reaches the internet unless Sentinel approves it, and Sentinel asks the person when needed. The Help Center lists the choices: allow once, allow for this task, allow for this site, always allow, or deny.

Ryt's confirmation answers a business and compliance question. The paper describes limits and AML screening applied to the assembled transaction, and "the final user confirmation is enforced through a dedicated review and approval step". The customer sees the payee and amount and approves, or not.

The most transferable idea from Muse is that **the approval path does not run through the model**. The agent proposes; a separate component decides and, where needed, asks the human through deterministic UI. Meta's design notes call structured approval cards "non-negotiable". If a bank's confirmation prompt is generated or paraphrased by the model, a prompt injection can, in principle, shape what the customer sees. A confirmation rendered by deterministic code from the server-side transaction object cannot be rewritten by the model.

### Data: invisible credentials versus sovereign hosting

Muse keeps credentials invisible to the agent: a credential daemon stores OAuth tokens and passwords in the user's VM and issues surrogates, and Sentinel swaps in the real secret only for approved requests. Ryt keeps data inside the bank: the model is in-house and hosted on the bank's infrastructure, and the payment agent's memory is session-bound.

These are complementary, not competing. Sovereign hosting stops data leaving the bank; credential surrogation stops a compromised agent from stealing secrets. A bank can do both.

### Liability: who eats the loss

This is the boundary that drives the other three. When a Muse action goes wrong, the user's recourse runs through Meta's terms and the merchant or payment provider involved. When a Ryt transaction goes wrong, a licensed bank stands behind it under Malaysian banking and payment rules. A bank cannot accept "the user clicked allow always" as a defence. We analyse the liability question across jurisdictions in [who pays when AI agents move money](/en/articles/who-pays-when-ai-agents-move-money).

## The Sentinel bypass: what an egress gate cannot do

On 20 November 2026, the security group NebuSec published research showing how it compromised Muse, according to a Cloud Security Alliance research note. The chain started with a bundled Chromium browser, exfiltrated conversation history and memories past Sentinel without triggering approval, and ended with an escape to root on the user's VM. NebuSec states that Meta had patched all described exploits before publication.

The CSA's lessons are directly relevant to banks:

- **Classification errors defeat the gate.** Sentinel treated bodiless GET, HEAD and OPTIONS requests as reads that could leave silently; working within those rules moved data out without a prompt.
- **Coverage ends where the namespace ends.** Enforcement was attached to the container; after an escape, processes in the VM had their own route out.
- **The weakest component sets the real privilege.** A browser lagging upstream patches turned one renderer bug into code execution.

The point is not that Muse's design is bad. Meta built more layers than most agent platforms. The point is that an approval gate is one control among several, and a bank that relies on a single gate has a single point of failure.

## What neither design solves

Authorised push-payment fraud is the main battlefield in retail banking, and neither architecture addresses it structurally. If a scammer persuades a customer to send money, the customer will confirm the transaction on Ryt and approve it on Muse. Sentinel guarantees that an action was authorised, not that the authorisation was free of manipulation. Ryt's confirmation step proves intent at the moment of the click, not that the intent was the customer's own.

The defence has to sit in the confirmation screen and behind it: new-payee warnings, comparisons with the customer's normal behaviour, real-time fraud scoring, the ability to hold or recall funds, and a human channel. An agent that makes payments easier also makes scams easier unless these move with it.

## Our view

Banks should stop framing this as "general agent versus banking agent". Customers will use both, and the general agent will increasingly arrive at the bank's door acting for the customer. The bank needs two designs at once.

For its own agent, Ryt's pattern is right: a narrow, enumerable action set; deterministic checks before and after the model; confirmation rendered from the server-side transaction, not from model text; and an audit trail that can replay every step. We set out the audit requirements in [agent identity and audit trails](/en/articles/bank-ai-agent-identity-audit-trail).

For agents that arrive from outside, Muse's pattern describes what the bank will face: delegated, scoped, sometimes "always allow" permissions held by a third party. Banks need to decide which actions they will accept from an external agent, at what limits, and with what step-up when the risk is high. Treating every external agent request as if the customer typed it is the mistake to avoid.

## What banks should do

1. **Write down the minimal action set** for every customer-facing agent, and start read-only where possible.
2. **Move confirmation out of the model.** Render confirmation screens deterministically from the transaction object; log the confirmation event and the instruction separately on the server.
3. **Grade permissions by read/write and by duration** (once, per task, time-limited, standing), and never grant standing write permission for payments.
4. **Make the confirmation screen an anti-fraud control,** with first-time-payee flags, behavioural comparisons and cooling-off for high-risk transfers.
5. **Assume the gate can fail.** Pair approval gates with egress controls, patching of bundled components, anomaly monitoring and a tested kill switch.
6. **Define a policy for third-party agents** acting for customers: accepted actions, limits, step-up authentication and liability terms.

## FAQ

### What is Meta Muse's Sentinel?
Sentinel is a separate agent that runs on the user's virtual machine outside the Muse agent's runtime. Meta says it approves connector actions and outbound network requests, swaps surrogate tokens for real credentials, and asks the user for approval when policy requires it. The Muse agent cannot override it.

### Does Ryt AI move money without customer confirmation?
No. According to the Ryt AI paper, transactions are assembled by the payment agent and pass through guardrails, limits and AML screening, and the final user confirmation is enforced through a dedicated review and approval step before execution.

### Was Muse's Sentinel ever bypassed?
Yes. In November 2026, researchers at NebuSec described exfiltrating data past Sentinel without an approval prompt and escaping to root on the VM, as summarised by the Cloud Security Alliance. NebuSec said Meta had patched the exploits before publication.

### Which design is safer for banking?
For a bank's own agent, a narrow action set with deterministic, non-model confirmation is safer because failures are finite and testable. Muse's separation of approval from the model is worth adding. Neither design by itself stops customers from being tricked into confirming fraudulent payments.

### Should banks allow personal agents like Muse to transact on customers' behalf?
Only within an explicit policy: which actions are accepted, at what limits, with what step-up authentication, and with clear liability terms. Banks should not treat a third-party agent's request as identical to the customer's own.
