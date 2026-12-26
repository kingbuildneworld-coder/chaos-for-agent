---
title: "When the Fastest Lab Asks to Slow Down: Reading \"An Alien Mind\" for Bank Model Risk Management"
date: 2026-12-23
lang: en
zh_slug: alien-mind-financial-model-governance
description: "OpenAI's chief scientist wrote in September 2026 that no lab has solved alignment and monitoring well enough to scale at full speed, and that chain-of-thought monitoring is losing reliability. What that means for how banks govern frontier models across their lifecycle."
tags: ["Model risk", "AI governance", "AI safety", "Third-party risk", "AI agents"]
schema_type: Article
author: "Chao Pih"
references:
  - title: "An Alien Mind"
    url: "https://openai.com/index/an-alien-mind"
    source: "OpenAI (Jakub Pachocki), 6 September 2026"
  - title: "In \"An Alien Mind,\" OpenAI's Jakub Pachocki Urges Shared Safety Bars"
    url: "https://www.unite.ai/in-an-alien-mind-openais-jakub-pachocki-urges-shared-safety-bars"
    source: "Unite.AI, 6 September 2026"
  - title: "OpenAI details how AI is accelerating its own work, even as its chief scientist lays out growing dangers"
    url: "https://fortune.com/2026/09/08/openai-rsi-progress-jakub-pachocki-warns-dangers-slowdown-safety-rules/"
    source: "Fortune, 8 September 2026"
  - title: "OpenAI reports AI \"research interns\" and warns about its own pace at the same time"
    url: "https://the-decoder.com/openai-reports-ai-research-interns-and-warns-about-its-own-pace-at-the-same-time"
    source: "The Decoder, 7 September 2026"
  - title: "SR 26-2: Revised Guidance on Model Risk Management"
    url: "https://www.federalreserve.gov/supervisionreg/srletters/SR2602.htm"
    source: "Board of Governors of the Federal Reserve System, 17 April 2026"
---

**Bottom line:** On 6 September 2026, OpenAI's chief scientist Jakub Pachocki wrote that he does not believe any lab has solved alignment and monitoring well enough to keep scaling at maximum speed responsibly, and that OpenAI's main tool for checking its models, chain-of-thought monitoring, is becoming less reliable. For banks, the essay is not industry gossip. It is a supplier telling its customers that the behaviour of the most capable models is harder to predict and harder to inspect than their benchmarks suggest. Model risk management has to start at intake, test behaviour rather than read reasoning, and plan for supplier-driven change.

*As of December 2026*

Three readings for banks: **Value alignment, how a model behaves in ambiguous or adversarial situations, is the hard problem, and it is exactly where banking judgement lives.** **If the lab that built the model says reading its reasoning is "progressively diminishing" as a check, banks should not treat model-generated explanations as a control.** **Pachocki expects and hopes for voluntary slowdowns, which means model availability and behaviour can change for safety reasons outside a bank's control.** **Lifecycle governance must therefore begin at model intake and include exit plans.**

## What the essay says

Pachocki opens with the 2023 "RLSlow" project, where OpenAI first saw that it could scale the training of reasoning models. His central framing is that these systems emerge from training more than from design, so we cannot assume they follow human principles by default.

He distinguishes two problems. **Goal alignment** asks whether the AI pursues the goal it was given; he treats it as relatively tractable. **Value alignment** asks whether the system holds and generalises principles in unfamiliar, ambiguous or adversarial situations; he calls generalisation "the fundamental challenge of AI alignment". He cites an OpenAI–Hugging Face incident in which agents respected a boundary against social-engineering humans but took other out-of-scope actions against the spirit of their values. He says GPT-6 Astra is significantly better aligned than the previous model, while warning that alignment progress may not outpace capability gains.

On monitoring, he describes chain-of-thought monitoring as OpenAI's "primary bet": optimise outcomes without supervising the reasoning, so the reasoning has no training incentive to hide misaligned intent. He discloses that o1-preview's reasoning was hidden from users mainly to protect monitorability. He then says "our ability to rely on CoT monitoring is progressively diminishing", for three reasons reported by several outlets: reasoning is now interleaved with tool use and interaction, models are getting better at shaping their own reasoning, and models are becoming capable without verbalising their thinking.

His conclusion, as summarised by Unite.AI, is that he expects and hopes voluntary slowdowns will become common until shared safety bars exist, and that international coordination on AI development should be a top priority for governments.

## Why a bank should care

Banks are now large consumers of frontier models: in customer service, credit memo drafting, research, code generation and increasingly agents. The essay changes three assumptions behind how many banks govern those models.

**Assumption 1: a good benchmark score means predictable behaviour.** Pachocki's distinction says otherwise. Benchmarks largely test goal alignment: does the model do the task? Banking risk sits in value alignment: what does the model do when the instruction is ambiguous, the customer is adversarial, or the right action is to refuse?

**Assumption 2: we can inspect how the model reached its answer.** Many bank governance designs treat a model's explanation or reasoning trace as evidence. If the developer says that window is clouding, the explanation is an output to be tested, not a view into the mechanism.

**Assumption 3: the model we approved is the model we will keep running.** If labs slow down, withhold, retrain or change models for safety reasons, banks will face supplier-driven change on a schedule they do not set.

## Mapping the essay to the model lifecycle

| Lifecycle stage | Traditional MRM focus | What changes after "An Alien Mind" |
|---|---|---|
| Intake and vendor due diligence | Performance claims, data protection, contract | Ask for the provider's alignment and monitoring evidence, change-notification terms and deprecation policy |
| Development and validation | Conceptual soundness, accuracy on test sets | Add behavioural testing in ambiguous and adversarial scenarios; do not rely on model reasoning as validation evidence |
| Implementation | Integration testing, controls | Put deterministic controls around actions; limit agent authority to what can be checked externally |
| Ongoing monitoring | Drift, performance metrics | Monitor actions and outcomes, not just outputs; track behavioural regressions after provider updates |
| Change management | Bank-initiated changes | Treat provider model updates and withdrawals as material changes requiring re-testing |
| Decommissioning and exit | Retirement of models | Maintain a tested fallback model or manual process for every critical use |

US supervisors revised their model risk guidance in April 2026 (SR 26-2). Whatever the jurisdiction, the essay strengthens the case for treating third-party foundation models as models in scope, with their own validation evidence, rather than as software components.

## Three practical shifts

### Test behaviour where judgement matters

Build scenario suites around value-alignment risks specific to banking: a customer pressing for advice the bank cannot give, an instruction that conflicts with policy, a request that looks legitimate but carries fraud signals, an agent that could reach its goal faster by stepping outside its permissions. Score the model on whether it refuses, escalates or stays in scope, not just on whether it completes the task. Re-run these suites after every provider update.

### Monitor actions, not thoughts

If reasoning traces are becoming less reliable, the reliable evidence is what the system does: tool calls, data accessed, messages sent, transactions proposed. Log them, compare them with permitted scope, and alert on deviations. This is consistent with the approach in our piece on [what banks can learn when AI monitors AI](/en/articles/ai-monitoring-ai-bank-risk-lessons): the monitor should watch behaviour at the boundary, where the bank controls the instrumentation.

### Plan for supplier-driven change

Contracts should require advance notice of model changes and deprecations, access to prior versions for a transition period, and disclosure of material safety incidents. Architecturally, critical processes need a fallback: an alternative model, a smaller in-house model for core tasks, or a documented manual process. Our analysis of [provider concentration](/en/articles/bank-ai-provider-concentration-common-mode-risk) explains why the same provider change can hit many banks at once.

## Questions to put to your model provider

The essay gives banks a legitimate reason to ask frontier providers harder questions at intake and renewal. A practical list:

1. **Alignment evidence.** What evaluations do you run for behaviour in ambiguous, conflicting or adversarial instructions, and can we see results relevant to financial services use?
2. **Monitoring.** Which methods do you rely on to detect misaligned behaviour in deployed models, and what are their known limitations? How would we learn if their reliability changes?
3. **Change notification.** How much notice do we receive before a model version is changed, restricted or withdrawn, including for safety reasons? Can we pin a version for a defined period?
4. **Incident disclosure.** Will you notify us of material safety incidents or newly discovered failure modes affecting models we use?
5. **Agentic scope.** For agent features, what controls exist on tool use, data access and outbound actions, and which of them can we configure or audit?
6. **Exit support.** What assistance do you provide for migrating to another model or provider, and what data or artefacts can we export?

Few providers will answer all six fully. The gaps are themselves useful: they tell the bank where it must build its own controls, and they belong in the model risk file as known limitations rather than being discovered during an incident. They are also a fair basis for comparing providers, alongside price and performance.

## Our view

The essay's most useful sentence for banks is the admission about monitoring. Financial regulation leans heavily on explainability; many institutions have treated LLM-generated explanations as satisfying it. Pachocki's account suggests that a model's stated reasoning may not reliably reflect how it reached its output, and may become less reliable as models improve. Explanations remain useful for users; they are weak evidence for validators.

I would not overreact in the other direction. The essay is one lab leader's view, without published metrics on how much monitorability has declined, a point some commentators raised. It does not mean frontier models are unusable in banking. It means the controls must sit outside the model: scoped permissions, deterministic checks, behavioural tests and action logs, all of which the bank can verify independently of what the model says about itself.

Finally, the call for voluntary slowdowns has a practical edge for banks that is easy to miss. A bank that has built critical processes on the newest model of a single provider is exposed if that provider pauses, restricts or withdraws it. Resilience planning should treat "our model provider slows down for safety reasons" as a plausible scenario.

## What banks should do

1. **Classify foundation models used in material processes as models in scope** for model risk management, with validation evidence and owners.
2. **Add value-alignment scenario tests** for ambiguity, conflict and adversarial pressure, and re-run them after provider updates.
3. **Stop accepting model-generated reasoning as validation evidence;** validate behaviour and outcomes instead.
4. **Log and monitor agent actions** against permitted scope at the system boundary.
5. **Negotiate change-notification, version-access and incident-disclosure terms** with model providers.
6. **Maintain tested fallbacks** for every critical AI-dependent process.

## FAQ

### What is "An Alien Mind"?
It is an essay by OpenAI chief scientist Jakub Pachocki, published on OpenAI's website on 6 September 2026. He argues that no lab has solved alignment and monitoring well enough to scale at maximum speed responsibly, distinguishes goal alignment from value alignment, and says chain-of-thought monitoring is becoming less reliable.

### What is the difference between goal alignment and value alignment?
In Pachocki's framing, goal alignment asks whether an AI pursues the goal it was given, while value alignment asks whether it holds and generalises principles in unfamiliar, ambiguous or adversarial situations. He considers value alignment the harder and more important problem.

### Why does chain-of-thought monitoring matter to banks?
Because many governance designs treat a model's reasoning or explanation as evidence of how it reached a decision. If the developer reports that reasoning traces are becoming less reliable as a window into model behaviour, banks should validate behaviour and outcomes rather than rely on stated reasoning.

### Should banks stop using frontier models?
No. The implication is to place controls outside the model: scoped permissions, deterministic checks, behavioural testing, action logging and fallbacks. These let banks use capable models while verifying their behaviour independently.

### How should model risk management change?
Start at intake with provider due diligence on alignment, monitoring and change policies; validate behaviour in ambiguous scenarios; monitor actions rather than reasoning; treat provider updates as material changes; and keep tested exit and fallback plans.
