---
title: "Everything Is a Plugin: What DeepSeek Harness's Architecture Teaches Bank Risk Platforms"
date: 2026-12-23
lang: en
zh_slug: deepseek-harness-bank-risk-management
description: "DeepSeek Harness is a developer preview, not a bank platform. But its plugin runtime, 'model-visible means logged' rule and fail-closed approvals map neatly onto bank control requirements. How to use the design in credit, AML and market risk."
tags: ["Harness engineering", "AI agents", "Model risk", "AI governance", "Operational risk"]
schema_type: Article
author: "Chao Pih"
references:
  - title: "deepseek-ai/deepseek-harness repository and README"
    url: "https://github.com/deepseek-ai/deepseek-harness"
    source: "DeepSeek AI, GitHub, 2026"
  - title: "DeepSeek Harness Architecture"
    url: "https://github.com/deepseek-ai/deepseek-harness/blob/master/docs/architecture.md"
    source: "DeepSeek AI, GitHub"
  - title: "User Approval (subsystem reference)"
    url: "https://deepseek-harness.github.io/deepseek-harness/en/reference/subsystems/approval"
    source: "DeepSeek Harness documentation"
  - title: "DeepSeek Harness safety notice"
    url: "https://github.com/deepseek-ai/deepseek-harness/blob/master/SAFETY.md"
    source: "DeepSeek AI, GitHub"
  - title: "DeepSeek Harness open-source plugins"
    url: "https://thenewstack.io/deepseek-harness-open-source-plugins/"
    source: "The New Stack, August 2026"
  - title: "SR 26-2: Revised Guidance on Model Risk Management"
    url: "https://www.federalreserve.gov/supervisionreg/srletters/SR2602.htm"
    source: "Board of Governors of the Federal Reserve System, 17 April 2026"
---

**Bottom line:** DeepSeek Harness (dsh), open-sourced under the MIT licence on 13 August 2026, is a developer preview that its own safety notice says is not ready for production. Banks should not deploy it as shipped. Its architecture is still worth studying, because three design rules in it, everything is a replaceable plugin, anything the model sees is logged, and approvals fail closed, are exactly the properties a bank risk platform needs from any agent runtime.

*As of December 2026*

What to take away: **In dsh, the model adapter, the tool registry, the session log and even the agent loop are plugins, so a bank could swap any layer without forking the core.** **Its "model-visible means logged" rule makes every model request reconstructable from the session log, which is what record-keeping and model validation require.** **Its approval service pairs every request with an audit event and treats "no answer" as a denial.** **Use these as acceptance criteria for whatever agent runtime you buy or build; for workout-specific limits, see our [red-lines analysis](/en/articles/deepseek-harness-npl-workout-red-lines).**

## What dsh is

The repository describes DeepSeek Harness as an open-source agent harness built on an "everything-is-a-plugin" architecture, powered by the Cordis framework. The README warns that it is in developer preview and that "there will be compatibility-breaking changes", and asks users to read the safety notice before running it. It runs locally as a web UI or desktop application.

The architecture document is more interesting than the product. In Cordis, plugins contribute services, typed events and reversible effects to a shared context. "Every part of the product is a plugin, including the model adapter, the tool registry", and the session machinery. Most shipped profiles stack a base bundle that contributes model adapters, tools, persistence, sandbox and approval policy, settings, credentials and telemetry.

## Three design rules that matter to banks

### Rule 1: everything is replaceable

Because the model adapter is a plugin registered on a shared service, adding a provider means registering an adapter, not changing the loop. The same holds for tools, persistence and approval policy.

For a bank, this is a direct answer to two supervisory concerns. **Provider concentration:** if the model can be swapped by configuration, a bank can test alternatives, fail over and avoid being locked into one supplier, a risk we discuss in [one model, many banks](/en/articles/bank-ai-provider-concentration-common-mode-risk). **Control placement:** if tool execution and approval are plugins, the bank can insert its own entitlement checks and policies at defined seams instead of patching a vendor's code.

### Rule 2: model-visible means logged

The architecture document states the rule plainly: "Model-visible means logged. Every model request must be reconstructable from the log." The session log is the source of the context the model sees, and new model-visible inputs require session events. Each assistant message embeds the exact stream that produced it, and failed steps record missing tool results.

This is the property model validators and auditors ask for and rarely get. To review an AI-assisted credit or AML decision, a bank must reconstruct exactly what the model was shown, which tools it called and what came back. A runtime that cannot guarantee that cannot support adverse-action explanations, complaint handling or supervisory review. US interagency guidance revised in April 2026 (SR 26-2) keeps documentation and ongoing monitoring at the centre of model risk management; reconstructable inputs are the raw material for both.

### Rule 3: approvals are audited and fail closed

The user-approval subsystem answers one question: may this specific action proceed? Every request gets a fresh identifier that pairs an `approval/asked` audit event with its `approval/decided` event. Outcomes form a closed set: allowed once, rejected, cancelled or unavailable. Callers deny on anything but "allowed once", and a missing or misbehaving answerer becomes "unavailable" rather than opening the gate. A per-session policy can be set to "never", which rejects deterministically.

That is the four-eyes principle expressed as code: a single-use grant for a single action, with an audit pair, defaulting to no. A bank would extend it with role-based approvers and limits, but the shape is right.

## How the rules map to bank risk use cases

The following mapping is our analysis; DeepSeek does not discuss banking.

| Risk use case | What the agent does | dsh design element that helps | What the bank must add |
|---|---|---|---|
| Credit early warning | Monitors borrower news, filings and account flows; drafts watch-list memos | Tool registry plugins for data sources; full session log for each memo | Entitlements to customer data; model validation of signals; human review before rating actions |
| AML alert triage | Gathers context on alerts, drafts disposition rationale | Reconstructable context for each rationale; approvals for any case closure | Segregation of duties; regulator-ready narrative standards; no auto-closure of high-risk alerts |
| Market and liquidity risk reporting | Collects positions, reconciles, drafts commentary | Deterministic tool steps; logged inputs for every figure | Reconciliation controls; sign-off by risk owners |
| Operational risk incident analysis | Clusters incidents, drafts root-cause hypotheses | Swappable model adapters for comparison | Data classification; confidentiality controls |
| Model monitoring | Runs evaluation suites, flags drift | Plugin-based evaluators; logs of every evaluation run | Independent validation ownership |

## A worked example: AML alert triage (illustrative)

Imagine an AML analyst's assistant built on these rules. An alert arrives. The agent loop, a plugin, starts a session. Tool plugins fetch the customer profile, the last 90 days of transactions and prior alerts, each through a registry entry that carries the analyst's entitlements rather than a shared super-user account. Every fetched record enters the session log before the model sees it, so the log holds the exact context of the later rationale.

The model drafts a disposition rationale. If the draft recommends closing the alert, the closure tool requests approval. The approval service issues a fresh identifier, records an "asked" event and routes the request to the analyst. If the analyst approves, a one-time grant lets that single closure proceed and a "decided" event is written; if the approval service cannot reach anyone, the outcome is "unavailable" and the closure is denied. High-risk alert types can sit under a "never" policy, so the agent can draft but can never close them.

Six months later, a supervisor samples the case. The bank replays the session log and shows what data the model saw, which model and version produced the rationale (through the adapter record), which tools ran, and who approved the closure and when. If the bank has since switched model providers by changing the adapter plugin, the old sessions remain reconstructable because the log, not the model, is the source of truth.

None of this requires dsh itself. It requires a runtime that obeys the same three rules.

## What blocks production use

The safety notice and default configuration are the obstacles, not the architecture. As our separate analysis of the shipped defaults found, the preview is not security-audited, and its defaults are permissive for a bank environment. Any bank pilot would need, at minimum:

1. **An isolated environment** with no outbound network except approved endpoints.
2. **Bank-hosted or contractually controlled models** behind the adapter seam.
3. **Session logs written to bank storage** with retention, access control and tamper evidence.
4. **Approval policy set to deny by default** and wired to bank identity and roles.
5. **Tool plugins reviewed like code that touches production,** with least-privilege credentials.
6. **Version pinning,** given the warning about breaking changes.

## Comparing runtime choices

| Criterion | dsh as shipped | dsh hardened in a sandbox | Commercial agent platform | In-house runtime |
|---|---|---|---|---|
| Production readiness | No (developer preview) | Pilot only | Depends on vendor attestations | Depends on investment |
| Replaceable model layer | Yes, by design | Yes | Varies; often tied to vendor | Yes if designed so |
| Reconstructable model inputs | Yes, by design rule | Yes, to bank storage | Varies; check contractually | Must be designed in |
| Approval and audit pairing | Yes, fail-closed | Yes, plus bank roles | Varies | Must be designed in |
| Support and liability | None | Bank-owned | Vendor contract | Bank-owned |
| Breaking changes | Expected | Managed by pinning | Vendor-managed | Bank-managed |

## Our view

The most valuable thing about dsh for banks is not the code; it is that a major AI lab wrote down runtime rules that align with what risk functions have been asking for. "Model-visible means logged" and fail-closed approvals should be standard clauses in every agent-platform RFP a bank issues. If a vendor cannot meet them, the bank cannot reconstruct or control its agents.

I would use dsh in three ways: as a reference design for internal platform teams, as a sandbox to test agent ideas on synthetic or public data, and as a benchmark when assessing commercial platforms. I would not put it near customer data until its maintainers declare it production-ready and the bank has done its own security review.

One broader point. The harness, not the model, is where most of a bank's AI controls will live. Our review of research on [what harnesses actually buy](/en/articles/agent-harness-buys-tokens-not-accuracy) suggests their gains are often in efficiency and consistency rather than raw accuracy, but for a regulated firm consistency and reconstructability are the point.

## What banks should do

1. **Turn the three rules into RFP requirements:** swappable model adapters, reconstructable model inputs, and audited, fail-closed approvals.
2. **Prototype in a sandbox** with synthetic data to understand plugin seams before evaluating vendors.
3. **Design session logs as records** with retention, access control and tamper evidence from the start.
4. **Wire approvals to bank identity and roles,** and keep "deny" as the default outcome.
5. **Insert entitlement checks at the tool registry seam,** not inside prompts.
6. **Pin versions and track upstream changes** for any open-source runtime.

## FAQ

### What is DeepSeek Harness?
DeepSeek Harness (dsh) is an open-source agent runtime released by DeepSeek under the MIT licence in August 2026. It is built on a plugin architecture in which the model adapter, tool registry, session log and agent loop are all plugins. It is a developer preview with expected breaking changes.

### Can banks use DeepSeek Harness in production?
Not as shipped. Its safety notice says it should not be relied on for production use, and its defaults are permissive for a regulated environment. Banks can study its design and test it in isolated sandboxes with synthetic data.

### What does "model-visible means logged" mean?
It is a design rule in dsh's architecture: every model request must be reconstructable from the session log, and any new input the model can see must be recorded as a session event. For banks it means auditors and validators can see exactly what an AI-assisted decision was based on.

### How does dsh handle approvals?
Each approval request receives a unique identifier that pairs an "asked" audit event with a "decided" event. Outcomes are allowed once, rejected, cancelled or unavailable, and callers deny on anything except a one-time grant, so missing approvers result in denial.

### What should banks require from any agent runtime?
At minimum: a replaceable model layer, complete and reconstructable logs of model inputs and tool results, audited and fail-closed approvals wired to bank roles, least-privilege tool credentials and version control. These requirements apply whether the runtime is open source, commercial or built in-house.
