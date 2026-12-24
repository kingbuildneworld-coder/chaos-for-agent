---
title: "Can DeepSeek Harness Run a Bank's NPL Workout? Not as Shipped"
date: 2026-12-23
lang: en
zh_slug: deepseek-harness-bank-asset-preservation
description: "DeepSeek Harness is an MIT-licensed developer preview whose own safety notice says it is not secure or production-ready. For NPL workout it fails on safety posture and three structural mismatches; parts are still worth borrowing."
tags: ["AI agents", "Harness engineering", "NPL workout", "Bank regulation", "AI governance"]
schema_type: Article
author: "Chao Pih"
references:
  - title: "deepseek-ai/deepseek-harness repository and README"
    url: "https://github.com/deepseek-ai/deepseek-harness"
    source: "DeepSeek-AI, GitHub, accessed Dec 2026"
  - title: "DeepSeek Harness SAFETY.md"
    url: "https://github.com/deepseek-ai/deepseek-harness/blob/master/SAFETY.md"
    source: "DeepSeek-AI, GitHub, accessed Dec 2026"
  - title: "User Approval (dsh-user-approval subsystem reference)"
    url: "https://deepseek-harness.github.io/deepseek-harness/en/reference/subsystems/approval"
    source: "DeepSeek Harness documentation, accessed Dec 2026"
  - title: "DeepSeek open sources an agent harness where everything is a plugin"
    url: "https://thenewstack.io/deepseek-harness-open-source-plugins/"
    source: "The New Stack, 13 Aug 2026"
  - title: "JSON Output"
    url: "https://api-docs.deepseek.com/guides/json_mode"
    source: "DeepSeek API Docs, accessed Dec 2026"
  - title: "Tool Calls (incl. strict mode, Beta)"
    url: "https://api-docs.deepseek.com/guides/tool_calls"
    source: "DeepSeek API Docs, accessed Dec 2026"
  - title: "Configure models (custom model API and gateways)"
    url: "https://deepseek-harness.github.io/deepseek-harness/en/guide/providers"
    source: "DeepSeek Harness documentation, accessed Dec 2026"
  - title: "Guiding Opinions on the Safe Development and Application of AI in Banking and Insurance (Jin Fa [2026] No. 8)"
    url: "http://www.legaldaily.com.cn/IT/content/2026-07/07/content_9419584.html"
    source: "NFRA text as republished by Legal Daily, 18 Jun 2026"
---

**Bottom line:** No bank should run its NPL workout on DeepSeek Harness as shipped. The project's own safety notice says it has not been security-audited and must not be treated as production-ready, and it fails three structural tests for workout: the wrong abstraction, the wrong input form, and too little determinism. Its approval and logging designs are still worth copying into a bank-built system.

*As of December 2026*

- **DeepSeek's own SAFETY.md: "It has not undergone a security audit and must not be treated as secure or production-ready."**
- **China's June 2026 NFRA guidance classifies asset valuation and risk management uses as high-risk, needing risk-committee approval and a human final decision.**
- **Three mismatches: a coding-agent runtime versus a legal case workflow, text-first inputs versus scanned court files, and best-effort structured output versus reproducible decisions.**
- **Salvageable parts: fail-closed approvals, a deterministic "never" policy, and the rule that anything the model sees must be in the log.**

## What DeepSeek actually released

DeepSeek open-sourced DeepSeek Harness (`dsh`) on 13 August 2026 as a Node.js agent runtime under the MIT licence, according to The New Stack's launch report. Its tagline is "everything is a plugin": the model adapter, tool registry, session log and agent loop are all replaceable plugins built on Cordis, a composition framework described in a Peking University and DeepSeek paper. The repository had about 298,800 stars and 37,700 forks when we checked in December 2026, which says a lot about developer interest and nothing about fitness for a bank.

Three facts from the project itself frame everything that follows. The README says the harness is "in developer preview and iterating rapidly" and warns, in capitals, that there "WILL BE COMPATIBILITY-BREAKING CHANGES." The project also says it cannot accept external pull requests for now, as The New Stack reported. And the SAFETY.md file is unusually frank:

> "DeepSeek Harness is experimental developer-preview software. It has not undergone a security audit and must not be treated as secure or production-ready."

The same notice says the software can execute model-generated code and commands, load third-party plugins, and access the network, processes, credentials and files made available to it, and that sandboxing and approval prompts "do not guarantee isolation or prevent damage." It recommends least privilege, disposable virtual machines and backups, and disclaims liability under the MIT licence.

A bank does not need to read further to answer the headline question. But the more useful exercise is to ask what would still be wrong if DeepSeek fixed every security issue tomorrow.

## The regulatory red lines in practice

NPL workout touches several categories that China's National Financial Regulatory Administration singled out in its June 2026 guidance on AI in banking and insurance (Jin Fa [2026] No. 8). Banks outside China face similar expectations under different labels, but the Chinese text is unusually specific, so we use it as the test.

- **High-risk classification.** Generative-AI uses involving asset valuation, credit approval, risk management, or anything that directly affects customer interests or the conclusion of financial contracts are high-risk and must be approved by the institution's risk management committee. Recovery valuation and settlement negotiation sit squarely inside that definition.
- **Human final decision.** Where explainability is insufficient, AI in high-risk scenarios may only be an auxiliary tool, with humans making the final decision. Key decisions need a human review node and full retention of original data, reasoning paths and threshold-trigger records.
- **Open-source governance.** Banks must keep an open-source software ledger, review and assess imported components, and perform code audits, vulnerability scans and security testing to prevent supply-chain poisoning.
- **Logs and data.** Model development and change records must be kept for no less than the life of the business. Names, ID numbers, phone numbers and card numbers may not be used to train or optimise generative models.
- **Agent-specific threats.** The guidance names memory poisoning, identity overreach, tool abuse and runaway execution as risks banks must defend against.

A self-declared unaudited preview with a rapidly changing codebase and no external contribution path is hard to put through a code-audit and supply-chain process, because the thing being audited will not hold still.

## Mismatch one: the abstraction is a coding agent

Out of the box, DeepSeek Harness is shaped for software work. The New Stack describes four presets: Standard (filesystem tools, shell, web search, subagents, plan mode), Minimal (only `bash` and a text editor), Code (the model writes a TypeScript program against a generated SDK), and Creator (for building presets). The architecture documentation's extension table talks about shells, terminals, filesystems, background jobs and sandbox backends.

NPL workout is not a coding task. It is a case workflow with a legal state machine: demand, default notice, filing, attachment, judgment, enforcement, auction, settlement, write-off. Each transition has a deadline set by statute or court, and missing one can forfeit a claim or a lien priority. The primitives a workout system needs are case, party, claim, collateral, deadline and authority, and the actions are things like "file," "accept settlement" and "release security."

The harness can host such tools, since everything is a plugin, but the bank would be writing the entire domain layer itself. At that point the bank is using the harness as an event bus and plugin loader, and has to justify why an unaudited preview is the right base for that. The default shell and filesystem tools, meanwhile, are exactly the capabilities a workout agent should never have.

## Mismatch two: workout evidence is paper, not text

A typical workout file contains loan agreements, guarantee deeds, mortgage registrations, appraisal reports, court summonses, judgments, enforcement rulings and auction notices. Many arrive as scans or photographs. Accuracy on a party name, a case number or a priority date decides whether an action succeeds.

The harness treats image input as a model property that the operator declares. Its provider documentation says a model's `input` setting "states a claim about your endpoint rather than checking it": declaring image support for a model that does not serve it is not caught by the harness, and the provider simply rejects the request. Nothing in the harness performs document intake, OCR quality checks, field extraction with confidence scores, or reconciliation against a court registry. All of that would be bank-built.

This matters because the NFRA guidance requires retaining original data for key decisions. An agent that reads a blurry court notice and writes a confident date into a memo, with no extraction record, breaks the evidence chain at its first link.

## Mismatch three: decisions need reproducibility

Workout decisions are reviewed months later. Reviewers expect that the same inputs lead to the same recommendation, or at least that any difference can be explained.

The underlying model APIs are candid about their limits. DeepSeek's JSON Output guide warns that if output cannot be recognised as JSON, the API replaces it with spaces, so the returned content "may contain only spaces (appearing empty, even when `finish_reason` is `stop`)," and advises handling blank content in code, for example by retrying. Its Tool Calls guide marks `strict` schema-adherence mode as Beta, available only through a separate beta endpoint, with unsupported schema keywords such as `minLength` and `maxItems`.

The harness's session log helps with a different problem. Its architecture rule is that "every model request must be reconstructable from the log," which gives replay of what happened. It does not give re-derivation, meaning that re-running a case yields the same answer. For a recovery valuation, that gap has to be closed by keeping the arithmetic and rule checks in deterministic code and letting the model draft only the narrative around them.

## How the gaps line up

| Workout requirement | What DeepSeek Harness provides (per its docs) | Gap a bank must close |
|---|---|---|
| Production security posture | Self-declared unaudited developer preview; breaking changes expected | Independent audit, frozen fork, internal maintenance |
| Domain model for cases, claims, deadlines | General plugin runtime with coding-agent presets | Full workout tool layer and case state machine |
| Reliable document intake | Image input as an operator-declared model capability | OCR, field extraction with confidence, registry checks |
| Reproducible structured outputs | Model APIs with best-effort JSON; strict tool mode in Beta | Deterministic calculators and validators around the model |
| Human authority over irreversible steps | Fail-closed approval service with per-action grants | Mapping to the bank's delegation-of-authority matrix |
| Evidence retention | Append-only session log; "model-visible means logged" | Retention for business lifetime, WORM storage, PII controls |
| Model sovereignty | Custom gateways and self-hosted endpoints supported | Internal gateway, filed or approved models only |

## What is worth borrowing

Two designs stand out, and both are documented in detail.

The approval subsystem is genuinely bank-like. Its outcomes form a closed set, and only `allowed-once` grants anything, and only for the specific action asked about. A missing, throwing or non-conforming answerer becomes `unavailable`, and callers deny on it. A session can be set to `never`, which rejects every ask deterministically without consulting any answerer, intended for unattended runs, and that policy is enforced inside the service so a later-registered answerer cannot bypass it. Every ask and decision is written as a paired audit event. That is close to what a bank wants for "send demand letter" or "accept settlement": one action, one grant, fail closed, logged. We discussed why stoppability must be designed this way in [our piece on kill switches for bank agents](/en/articles/can-banks-stop-their-ai-agents).

The second is the logging rule. Treating the session log as the single source of what the model saw, and requiring a new session event for any new model-visible input, is the right instinct for evidence retention.

The provider seam also helps with sovereignty and concentration. The configuration guide supports custom model APIs, company gateways and self-hosted servers, so a bank could point it only at an internal, approved model endpoint. That is relevant to the [common-mode risk of depending on one AI provider](/en/articles/bank-ai-provider-concentration-common-mode-risk).

## Our view

The honest reading of DeepSeek's documentation is that the authors agree with us. They call the repository "an idea, an official showcase, and a source of inspiration, but not a mandate," in The New Stack's quotation, and they say not to rely on it as the sole security control. Banks should take them at their word.

We also think the debate over whether to adopt a particular open-source harness for workout is the wrong debate. The hard parts of a workout agent are the case model, the deadline engine, the document intake, the authority matrix and the evaluation set. A harness supplies none of them. Choosing a harness first tends to bend those domain components around the harness's assumptions, which here are a developer's laptop and a code repository.

Where DeepSeek Harness does have a place is in a sandbox: an isolated research environment where an analytics team uses it on de-identified historical cases to prototype extraction prompts or test approval flows. That use stays outside the high-risk classification because nothing it produces reaches a live decision.

## What banks should do

1. **Classify before experimenting.** Record any workout-related AI use in the AI application inventory and decide its risk tier before code runs, as the NFRA guidance requires.
2. **Keep the preview out of production.** Use DeepSeek Harness only in disposable, network-restricted environments with de-identified data and no live credentials.
3. **Copy the approval semantics.** Implement per-action, one-time, fail-closed grants mapped to the bank's delegation-of-authority matrix in the bank's own workflow engine.
4. **Make the log the evidence.** Require that every model-visible input is a logged event, and retain those logs for the life of the case.
5. **Separate arithmetic from language.** Put recovery calculations, deadline computations and lien rankings in deterministic, validated code; let models draft and summarise.
6. **Build document intake first.** Invest in OCR, field-level confidence and registry reconciliation before any agent reads a court file.
7. **If you fork, own it.** A bank that forks any open-source harness must log it in the open-source ledger, audit and pin it, and staff its maintenance, since external contributions are not accepted upstream.

## FAQ

### Is DeepSeek Harness production-ready?

No, by its own account. The project's SAFETY.md says it is experimental developer-preview software that has not undergone a security audit and must not be treated as secure or production-ready. The README also warns of compatibility-breaking changes.

### Why is NPL workout considered high-risk AI use?

Workout involves valuing collateral, deciding recovery strategy and negotiating settlements, which affect customer interests and financial contracts. China's NFRA guidance of June 2026 classifies generative-AI uses involving asset valuation and risk management as high-risk, requiring risk-committee approval and human final decisions where explainability is insufficient.

### What parts of DeepSeek Harness are useful to banks?

The approval subsystem and the logging rule. Approvals grant only one specific action, fail closed when no answer is available, and can be set to reject everything deterministically. The session log is designed so every model request can be reconstructed, which supports evidence retention.

### Can DeepSeek Harness run with a bank's own model?

Yes. Its documentation supports custom model APIs, including company gateways and self-hosted servers, over OpenAI, Anthropic or Gemini-style protocols. That lets a bank keep traffic on approved internal endpoints, though it does not change the harness's preview status.

### Does structured output from DeepSeek's API guarantee valid data?

No. DeepSeek's JSON Output documentation says content that cannot be recognised as JSON is replaced with spaces, so a response may appear empty, and the strict tool-calling mode is labelled Beta. Banks should validate every structured output in deterministic code before it reaches a decision.
