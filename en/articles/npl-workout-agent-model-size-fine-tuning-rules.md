---
title: "How Big Should an NPL Workout Agent's Model Be? Size It by Error Source, Not by Leaderboard"
date: 2026-12-23
lang: en
zh_slug: asset-preservation-model-scale-selection-finetune
description: "Claims that a small fine-tuned model beats one 100 times larger are about narrow tasks. For a bank NPL workout agent, choose model size by where errors come from: format, multi-step tool use, missing knowledge or judgement. A practical sizing and fine-tuning rulebook."
tags: ["NPL workout", "Fine-tuning", "AI agents", "Model risk", "Reinforcement learning"]
schema_type: Article
author: "Chao Pih"
references:
  - title: "QLoRA: Efficient Finetuning of Quantized LLMs (arXiv:2305.14314)"
    url: "https://arxiv.org/abs/2305.14314"
    source: "arXiv, May 2023"
  - title: "DeepSeekMath: Pushing the Limits of Mathematical Reasoning in Open Language Models (arXiv:2402.03300)"
    url: "https://arxiv.org/abs/2402.03300"
    source: "arXiv, February 2024"
  - title: "OpenPipe ART: Agent Reinforcement Trainer"
    url: "https://github.com/OpenPipe/ART"
    source: "OpenPipe, GitHub"
  - title: "Harness-R1: Learning to Edit Executable Runtime Harnesses from Agent Failure Trajectories (arXiv:2608.02276)"
    url: "https://arxiv.org/abs/2608.02276"
    source: "arXiv, August 2026"
  - title: "SR 26-2: Revised Guidance on Model Risk Management"
    url: "https://www.federalreserve.gov/supervisionreg/srletters/SR2602.htm"
    source: "Board of Governors of the Federal Reserve System, 17 April 2026"
---

**Bottom line:** "A small model fine-tuned on your task beats a model 100 times bigger" is a claim about narrow, well-specified tasks, not a law. For a bank's NPL workout agent, which spans document reading, multi-step tool use, legal knowledge and judgement, the right model size follows from where its errors come from. Fix format errors with a small model and supervised fine-tuning, multi-step tool errors with reinforcement fine-tuning, knowledge gaps with retrieval, and judgement errors by handing the decision back to a person.

*As of December 2026*

Four rules: **Classify errors before choosing parameters: format, procedure, knowledge and judgement errors need different fixes.** **Supervised fine-tuning teaches what a good output looks like; reinforcement fine-tuning, such as GRPO, teaches how to succeed at a multi-step task.** **No amount of fine-tuning fixes missing facts; retrieval does.** **Sizing ends with hardware: a 4-bit quantised model can be fine-tuned far more cheaply than its full-precision size implies.**

## The claim and what it really shows

The social-media version runs like this: a carefully prompted frontier agent still fails 30–40% of the time and never learns from its mistakes; a small open model, first fine-tuned on examples and then trained with reinforcement learning on the task, overtakes it. Demonstrations usually involve a narrow tool-use task with a clear success signal.

Nothing in that is false for the demonstrated task. The mistake is in generalising it. Narrow tasks have three properties that favour small, specialised models: a short action space, an automatic way to score success, and little dependence on broad world knowledge. NPL workout has some sub-tasks like that and many that are not.

## Four kinds of error, four fixes

A practical way to size an NPL workout agent is to run a candidate model on a representative set of tasks, label every failure by cause, and let the distribution decide.

| Error source | Workout example | Primary fix | Model size implication |
|---|---|---|---|
| Format and convention | Wrong date format in a court filing; missing mandatory field in a collateral record | Supervised fine-tuning (SFT) on correct examples; schema validation | Small models (a few billion parameters) are usually enough |
| Multi-step procedure | Calls the asset-tracing tool before identifying all guarantors; retries a failed call in a loop | Better harness first; then reinforcement fine-tuning (RFT) with task rewards | Mid-size models benefit most; size alone helps less than training on trajectories |
| Missing knowledge | Does not know a new enforcement rule or a local court's practice | Retrieval from a maintained knowledge base | Size barely matters; freshness does |
| Judgement | Whether to settle, sue or sell; how to price a package | Keep with a human; agent prepares options and evidence | Not a model-size problem |

The table also explains why "fine-tune a small model" often disappoints in workout. Teams see a high error rate, assume a capability gap, and fine-tune. If most errors were knowledge or judgement errors, fine-tuning cannot help and may make the model more confidently wrong.

## SFT and RFT do different things

**Supervised fine-tuning** shows the model input-output pairs and trains it to reproduce the outputs. It is effective for structure, terminology and house style: the shape of a demand letter, the fields in a recovery plan, the way a bank names its collateral types. It does not, by itself, teach the model to succeed at a task whose correct path depends on intermediate results.

**Reinforcement fine-tuning** lets the model attempt the task, scores the attempts and updates the model towards the better ones. **GRPO** (Group Relative Policy Optimization), introduced in the DeepSeekMath paper, scores a group of sampled answers to the same prompt and uses each answer's score relative to the group as its advantage, avoiding a separate value model. Open-source frameworks such as OpenPipe's ART package GRPO for multi-step agents and include automatic reward generation, so a team need not hand-write a reward function for every task.

For workout, the order is usually SFT first, to make outputs well-formed, then RFT on the procedural sub-tasks where success can be scored: did the agent assemble a complete evidence pack, call tools in a valid order, stop when it should?

## Do not fine-tune before you have a harness and a test set

The 2026 evidence on agent harnesses is relevant here. Harness-R1 (arXiv:2608.02276) reports that improving the runtime harness around a model lifts task success both before and after the model is fine-tuned; the gains stack. We discuss the ordering question in detail in [fine-tune or harness for an NPL workout agent](/en/articles/fine-tune-or-harness-npl-workout-agent).

Practically, that means three prerequisites before any training run:

1. **A frozen evaluation set** of real workout tasks with known-correct outcomes, reviewed by workout officers.
2. **A harness** that validates tool calls, enforces schemas and stops runaway loops, so measured errors reflect the model, not missing guardrails.
3. **Error labelling** on the baseline run, so you know which of the four error sources dominates.

Without these, you cannot tell whether fine-tuning helped, and a model risk reviewer will rightly ask.

## Sizing rules of thumb

The following are rules of thumb, not benchmarks.

- **Start small for extraction and drafting.** Document classification, field extraction and template drafting are format-heavy; small models with SFT and validation usually suffice and are cheap to run on-premises.
- **Go mid-size for orchestration.** The agent that plans a workout case, sequences tools and handles exceptions needs more reasoning headroom. Train it on trajectories, not only on final answers.
- **Use the largest model you can govern for open-ended analysis,** such as summarising a complex restructuring proposal, but keep it advisory.
- **Budget hardware from quantised sizes.** Weights take about 2 bytes per parameter at 16-bit precision and about half a byte at 4-bit. QLoRA showed that a 65-billion-parameter model can be fine-tuned on a single 48 GB GPU by training low-rank adapters on a frozen 4-bit model while preserving full 16-bit fine-tuning performance on its benchmarks. Inference memory also depends on context length and batch size, so measure with your own workloads.

## A worked sizing example (illustrative)

Consider a bank that wants an agent to prepare enforcement applications for secured corporate loans. The team runs a capable hosted model inside a basic harness on 200 closed cases and labels every failure. Suppose the result is: 40% of failures are format errors (wrong court template fields, inconsistent party names), 25% are procedural (the agent drafts the application before confirming the collateral registration status), 25% are knowledge gaps (a recent change in local court filing practice), and 10% are judgement calls (whether to apply for enforcement or negotiate first).

That profile points to a split design. A small model with SFT and a schema validator takes over template filling, removing most of the first group cheaply and on-premises. The harness gains a precondition check that blocks drafting until registration status is confirmed, which fixes much of the second group without any training. A maintained knowledge base of court practice, with dates and sources, addresses the third. The fourth group becomes an explicit decision step for the workout officer, with the agent supplying the case facts and options.

Only if procedural errors persist after the harness change does RFT on the orchestration model become worth its cost. In this example the largest model is not needed for any production step; it remains useful for prototyping and for generating candidate training examples that officers review.

## Comparing the options

| Option | Best for | Data needed | Governance burden | Main risk |
|---|---|---|---|---|
| Large hosted model, prompt only | Broad analysis, early prototyping | None beyond prompts | Third-party and data-transfer controls | Cost, data residency, no learning from errors |
| Small model + SFT | Extraction, drafting, classification | Hundreds to thousands of labelled examples | New model artefact to validate | Overfitting to noisy labels |
| Mid-size model + SFT + RFT | Multi-step tool use with scorable outcomes | Task environment and reward signal | Training pipeline, reward design review | Reward hacking; brittle outside training tasks |
| Any model + retrieval | Fresh rules, case facts, precedents | Curated, versioned knowledge base | Content governance | Stale or wrong sources |

## Our view

Model size is the last decision in this chain, not the first. Banks that start from leaderboards spend money on capacity they cannot use and still fail on knowledge and judgement. Banks that start from error sources often find that a modest model, a disciplined harness and good retrieval solve most of the problem, and that the remaining hard cases should go to people anyway.

Fine-tuned models are also new artefacts under model risk management. US supervisors revised their model risk guidance in April 2026 (SR 26-2); whatever the jurisdiction, a bank must be able to show the training data, the evaluation, the change from the previous version and the rollback path. That is another reason to fine-tune only where the error analysis proves it is needed. A harness change or a knowledge-base update can be reverted in minutes; a fine-tuned model in production carries its training data, its evaluation history and its approval trail for as long as it runs.

## What banks should do

1. **Build the evaluation set first** from closed workout cases, with officer-reviewed outcomes.
2. **Run a baseline and label every failure** as format, procedure, knowledge or judgement.
3. **Fix knowledge errors with retrieval** and judgement errors with human decision points before touching weights.
4. **Apply SFT to format-heavy sub-tasks** using small models, and validate outputs against schemas.
5. **Apply RFT only to procedural sub-tasks with scorable success,** and review reward design for loopholes.
6. **Size hardware from quantised footprints** and measure inference memory on real case lengths.
7. **Register every fine-tuned model** in the model inventory with data lineage and a rollback plan.

## FAQ

### Can a small fine-tuned model really beat a much larger model?
On narrow, well-specified tasks with clear success signals, yes, that has been demonstrated. It does not generalise to broad workflows such as NPL workout, which also depend on fresh knowledge and human judgement that fine-tuning cannot supply.

### What is the difference between SFT and RFT?
Supervised fine-tuning trains a model to reproduce example outputs and is good for format and style. Reinforcement fine-tuning lets the model attempt a task, scores the attempts and reinforces the better ones, which suits multi-step tasks where the right path depends on intermediate results.

### What is GRPO?
Group Relative Policy Optimization is a reinforcement-learning method introduced in the DeepSeekMath paper. It samples several answers to the same prompt, scores them, and uses each answer's score relative to the group as the learning signal, without a separate value model.

### How much GPU memory do I need to fine-tune?
It depends on method and precision. The QLoRA paper fine-tuned a 65-billion-parameter model on a single 48 GB GPU by training adapters on a 4-bit quantised base. Smaller models need proportionally less; inference memory also depends on context length and batch size.

### Should a bank fine-tune before building a harness?
Generally no. Build an evaluation set and a harness first, label baseline errors, and fine-tune only where errors are format or procedural and measurable. Harness improvements and fine-tuning gains have been shown to stack, so the harness is not wasted.
