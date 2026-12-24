---
title: "Fine-Tune or Harness? For an NPL Workout Agent, It Is a Question of Order"
date: 2026-12-23
lang: en
zh_slug: asset-preservation-agent-finetune-vs-harness
description: "Two 2026 papers show harness engineering and fine-tuning add up rather than substitute. For bank NPL workout agents the real choice is sequencing: data first, harness second, fine-tuning only for narrow, labelled tasks."
tags: ["NPL workout", "Harness engineering", "AI agents", "Model risk", "Fine-tuning", "AI governance"]
schema_type: Article
author: "Chao Pih"
references:
  - title: "Harness-R1: Learning to Edit Executable Runtime Harnesses from Agent Failure Trajectories (arXiv:2608.02276)"
    url: "https://arxiv.org/abs/2608.02276"
    source: "arXiv, 3 August 2026"
  - title: "Harness-Zero: Harness Distillation via Agent-as-Harness (arXiv:2609.24974, v2)"
    url: "https://arxiv.org/abs/2609.24974"
    source: "arXiv, 21 September 2026, revised 18 November 2026"
  - title: "Context Engineering: From Prompts to Corporate Multi-Agent Architecture (arXiv:2603.09619)"
    url: "https://arxiv.org/abs/2603.09619"
    source: "arXiv, March 2026"
  - title: "What Does a Harness Buy? Tokens, Mostly (arXiv:2610.04433)"
    url: "https://arxiv.org/abs/2610.04433"
    source: "arXiv, October 2026 (revised December 2026)"
  - title: "SR 26-2: Revised Guidance on Model Risk Management"
    url: "https://www.federalreserve.gov/supervisionreg/srletters/SR2602.htm"
    source: "Board of Governors of the Federal Reserve System, 17 April 2026"
  - title: "Revised Guidance on Model Risk Management (interagency attachment to SR 26-2)"
    url: "https://www.federalreserve.gov/supervisionreg/srletters/SR2602a1.pdf"
    source: "Federal Reserve, OCC and FDIC, 17 April 2026"
---

**Bottom line:** For a bank's NPL workout agent, fine-tuning the base model and engineering the harness around it are not rival strategies. The best 2026 evidence shows their gains stack, and that a good harness can later be distilled into the weights. The practical question is order: get workout data and an evaluation set online first, engineer the harness second, and fine-tune only narrow tasks that are measurable, labelled, reversible and attributable.

*As of December 2026*

Three findings drive this view. **Harness-R1 reports harness gains both before and after the target model is fine-tuned, so "harness instead of fine-tuning" is not what the data say.** **Harness-Zero shows the boundary runs the other way too: behaviour learned from an optimized harness can be moved into model weights.** **In workout, the binding constraint is usually missing data and offline process steps, not model capability.** And **a harness change can be rolled back; a fine-tuned model is a new artefact that cannot be un-trained**, which raises the bar for fine-tuning without ruling it out.

## Two layers, two kinds of change

The two options change different things, which is why "which is better?" is the wrong question.

Harness-R1's authors define the harness as the runtime system that "constructs context, mediates tools, validates actions, and recovers execution." None of that touches model parameters. Fine-tuning does the opposite: it changes the weights, and so changes what the model produces for a given context.

| Criterion | Harness engineering | Fine-tuning the base model |
|---|---|---|
| What changes | Prompts, retrieval, tool wrappers, validators, retry and recovery logic | Model weights |
| What you ship | A code and configuration change | A new model artefact with data lineage |
| Rollback | Revert to the previous version | No "un-training"; revert only by redeploying the old model |
| Main input | Callable tools, logs, a test set | A stable body of labelled examples or trajectories |
| Typical failure | Brittle rules, context bloat, cost | Overfitting to noisy labels, silent drift, hard-to-explain errors |
| Who governs it | Change management and the SDLC | Model risk management and artefact lifecycle |

For a workout unit, that last row matters as much as accuracy. Both paths need governance; they need different kinds.

## What the 2026 papers actually show

**Harness-R1 (arXiv:2608.02276, August 2026).** A separate 9-billion-parameter "harness engineer" model reads batches of the target agent's failures and writes validated, executable patches to the agent's runtime. The target agent stays frozen; fresh reruns of it supply the reward, so only the engineer is trained. Across WebShop, ALFWorld and DBBench, the authors report that vanilla Qwen3.5-9B success rises from 44.3% to 53.6%, a gain of 9.3 points. After the target agent itself is fine-tuned, a target-specific engineer still lifts the average from 59.2% to 64.2%, a further 5.0 points. In the authors' words, "these gains hold both before and after fine-tuning the target."

Two cautions. These are the paper's own results, not independent replications. And the two gains start from different baselines, so you cannot conclude that harness work matters less after fine-tuning just because 5.0 is smaller than 9.3. The combined path (fine-tune, then harness) ends highest of all the configurations reported.

**Harness-Zero (arXiv:2609.24974, revised November 2026).** This paper runs the arrow the other way. It treats a domain-optimized harness as a teacher at training time. A "harnessing agent" corrects the student model's responses inside the target harness's action space, turning harness guidance into training demonstrations. After fine-tuning on those trajectories, the specialized harness is removed at deployment. The authors report that the base model's macro-average task success rises from 23.3% to 44.3% with the specialized harness removed, higher than the 41.7% it reached with that harness still attached, while inference tokens fall by 27% to 86%.

The lesson for banks is not "harnesses are temporary." It is that a well-instrumented harness produces exactly the trajectories you would later want for fine-tuning. Harness work is not wasted if you fine-tune later; it is the input.

**How this squares with "harnesses mostly buy tokens."** Our earlier analysis of a controlled study ([Buy the Model, Audit the Harness](/en/articles/agent-harness-buys-tokens-not-accuracy)) found that swapping one general-purpose coding harness for another moved outcomes about as much as a rerun. There is no contradiction. That study compared off-the-shelf harnesses on a fixed model. Harness-R1 and Harness-Zero study harnesses *optimized against a specific agent's failures*. A generic framework swap buys little; targeted harness edits driven by your own failure logs can buy a lot. Procurement should treat the two very differently.

**Context engineering as the floor.** A March 2026 paper (arXiv:2603.09619) argues that prompt engineering is "necessary but insufficient" for multi-step agents and proposes five context-quality criteria: relevance, sufficiency, isolation, economy and provenance. Provenance is the one workout teams should underline. Every figure the agent cites, whether a filing deadline, a lien rank or an outstanding balance, has to trace back to a source document. A harness that cannot show where a number came from is not ready for a workout file, however good the model is.

## Sort workout tasks before you choose

Workout is not one task. We find four types useful, judged on four tests: can success be **measured** repeatably; is there a **stable label** (a consistent, owned historical decision); can an error be **reversed**; and can a gain or loss be **attributed** to the model's output rather than to negotiation, courts or markets.

| Task type | Workout examples (illustrative) | Harness sufficient? | Fine-tune? | Where the four tests land |
|---|---|---|---|---|
| Process and tool | Case status updates, collateral register checks, document completeness, deadline monitoring | Yes; do this first | Rarely | All four pass, because the rule is the answer |
| Drafting to a house style | Demand letters, internal approval memos, regulatory returns | Usually, with templates and validators | Only to lock in a proprietary style | Reversibility depends on whether the draft has left the bank |
| Narrow classification | Collateral type coding, missing-document detection, skip-trace lead ranking, litigation triage | Good baseline, limited ceiling | The best candidate | All four can pass |
| Judgement | Sue or settle, accept a deed in lieu, sell the claim | No; prepare options and evidence only | No | Not reversible, not attributable |

Two conclusions follow. "Should workout fine-tune?" has no department-level answer; it has a task-level one, and usually only for the third row. And the fourth row is where fine-tuning is most dangerous. A model trained on past sue-or-settle decisions learns past outcomes, which were driven by borrower behaviour, court backlogs and collateral markets, not by the quality of the decision. You would be training on noise and calling it expertise.

## The real constraint is data, not the model

Fine-tuning needs labels. In many workout units the historical decisions that would serve as labels sit in credit committee minutes, scanned files, spreadsheets and the memories of senior staff. Until a task's past outcomes can be pulled with one definition from one system, there is no training set. There is also no clean way to accept or reject a fine-tuned model, because you cannot tell whether a metric moved because of the model or because a manual step changed.

A harness needs much less: callable tools and observable logs. That is why the harness is almost always feasible first, and why the work of putting a process online pays twice. It makes the harness possible now and creates the labelled data that fine-tuning needs later.

A useful test before any fine-tuning proposal: *can we extract this task's historical decisions today, under a single definition, with an owner who will vouch for them?* If not, fine-tuning is not "deferred." It has no input.

## Governance: a ladder, not a gate

US supervisors rewrote their model risk guidance this year. SR 26-2, issued on 17 April 2026 by the Federal Reserve, OCC and FDIC, replaces SR 11-7 and is aimed mainly at banks with over $30 billion in assets. Three passages matter here.

First, scope. A footnote in the guidance states that "generative AI and agentic AI models are novel and rapidly evolving" and "are not within the scope of this guidance." It adds that a bank's risk management and governance practices should still guide controls for tools and systems not covered. A workout agent built on a large language model is therefore governed by the bank's own framework, not exempt from governance. Choosing not to fine-tune does not save that cost.

Second, customization. On vendor products, the guidance says that where models "are customized to fit a banking organization's specific business needs," sound practice involves "documenting, justifying, and evaluating adjustments made to customize the model as part of model validation." Fine-tuning a vendor's open-weight base model is customization in the plainest sense. Expect to document what data went in, why, and how the result differs from the base.

Third, cadence. The guidance says the "timing, nature, and frequency of validation activities vary" with model purpose and the frequency and scope of model changes. Banks set the frequency, but they should write down why.

Put together, this gives a ladder. Harness changes go through change management, with versioning and rollback. A fine-tuned model goes through artefact governance: training data lineage, base-model version, hyperparameters, evaluation results and a retirement plan. The second rung is higher, not forbidden.

## Our view

We think most workout teams that ask "should we fine-tune?" are a year early. The useful sequence is:

1. **Put the process online and build an evaluation set.** Pick a task, extract its historical cases under one definition, and score a baseline.
2. **Engineer the harness.** Context assembly, tool access, action validation, failure recovery, source provenance and an execution log.
3. **Measure what the harness bought.** Use the same evaluation set, and rerun it to separate signal from noise.
4. **Shortlist narrow tasks.** Keep only those that pass all four tests: measurable, labelled, reversible, attributable. These are "and" conditions, not "or." Without stable labels you are supervising the model with your own guesses.
5. **Fine-tune, using harness trajectories as training data.** Document the customization as the guidance expects.
6. **Iterate in both directions.** Failure logs improve the harness; the improved harness produces better trajectories; occasionally those are worth distilling into weights.

Step 6 does not mean everything ends in fine-tuning. For most process and drafting tasks, the harness is the destination.

The kill switch and control questions do not go away under either path; we cover them in [Can Banks Stop Their AI Agents?](/en/articles/can-banks-stop-their-ai-agents). For the event-driven design such a harness would sit in, see our [NPL workout agent blueprint](/en/articles/bank-npl-workout-superagent-blueprint).

## What banks should do

- **Workout heads:** classify your top 20 tasks into the four types above. Name an owner for each historical decision set that could become a label.
- **Data teams:** for the first two process tasks, make outcomes extractable from one system under one definition. That is the precondition for everything else.
- **Engineering:** put harness changes under normal change control with rollback. Log every tool call, input source and output, so trajectories exist when you need them.
- **Model risk:** write an inventory of generative and agentic systems, and record where each system's output goes. An agent's draft that feeds a provisioning or rating model inherits more scrutiny than one that feeds a filing checklist.
- **Before any fine-tuning:** require a written comparison against the best harness-only baseline on the same evaluation set, with reruns, and a statement of what the customization changes.

## FAQ

### Does a good agent harness make fine-tuning unnecessary?

Not according to the strongest 2026 evidence. Harness-R1 reports that its learned harness edits raise success both on an unmodified model (44.3% to 53.6%) and on an already fine-tuned one (59.2% to 64.2%). The two approaches stack. For many workout process tasks, though, a well-built harness is enough and fine-tuning adds little.

### Can harness improvements be moved into model weights?

Yes, according to Harness-Zero. It uses an optimized harness as a training-time guide, fine-tunes on the corrected trajectories, then removes the specialized harness at deployment. The authors report task success rising from 23.3% to 44.3% with the harness removed, versus 41.7% with it attached. The results are the authors' own and have not been independently replicated.

### Which NPL workout tasks are worth fine-tuning?

Narrow classification tasks are the best candidates: collateral type coding, missing-document detection, lead ranking or litigation triage. They should pass four tests: success can be measured, historical labels are stable and owned, errors can be reversed, and gains can be attributed to the model. Judgement calls such as whether to sue or settle fail the last two tests.

### Does SR 26-2 apply to a generative AI workout agent?

The interagency guidance issued with SR 26-2 says generative and agentic AI models are not within its scope. It also says a bank's own risk management and governance practices should guide controls for systems it does not cover. So an LLM-based workout agent still needs governance. Its principle on documenting customized vendor models is a reasonable template for fine-tuning.

### Why is a fine-tuned model harder to govern than a harness change?

A harness change is code and configuration that can be versioned and rolled back. A fine-tuned model is a new artefact whose behaviour depends on its training data, base version and hyperparameters. Errors learned during training travel with the artefact. That calls for lineage records, validation and monitoring, which is a higher bar but not a prohibition.
