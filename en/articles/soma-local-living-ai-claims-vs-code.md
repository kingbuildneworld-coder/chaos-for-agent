---
title: "Soma, Read Closely: What a 'Living AI Body' Repository Actually Proves"
date: 2026-12-23
lang: en
description: "Soma, a three-week-old open-source project, promises a local 'living AI' that compresses, sleeps, dreams and self-improves on a Mac. A read of its code shows solid versioning and verification plumbing, but headline numbers that come from toy benchmarks and a self-defined index."
tags: ["Soma", "Recursive self-improvement", "Local LLM", "Holographic memory", "Continual learning", "AI agents", "Open source review"]
schema_type: Article
author: "Chao Pih"
references:
  - title: "xirtus/soma: README"
    url: "https://github.com/xirtus/soma/blob/main/README.md"
    source: "GitHub, accessed 23 Dec 2026"
  - title: "soma/grand_benchmark.py (40-Wave Grand Benchmark and composite index)"
    url: "https://github.com/xirtus/soma/blob/main/packages/soma-harness/soma/grand_benchmark.py"
    source: "GitHub, accessed 23 Dec 2026"
  - title: "egm/holographic_scale.py (holographic memory density benchmark)"
    url: "https://github.com/xirtus/soma/blob/main/egm/egm/holographic_scale.py"
    source: "GitHub, accessed 23 Dec 2026"
  - title: "HARNESS_PROGRESS.md (verification record, 14 Dec 2026)"
    url: "https://github.com/xirtus/soma/blob/main/HARNESS_PROGRESS.md"
    source: "GitHub, accessed 23 Dec 2026"
  - title: "ROADMAP.md (SOMA Master Roadmap)"
    url: "https://github.com/xirtus/soma/blob/main/ROADMAP.md"
    source: "GitHub, accessed 23 Dec 2026"
  - title: "xirtus/soma repository"
    url: "https://github.com/xirtus/soma"
    source: "GitHub, accessed 23 Dec 2026"
---

**Bottom line:** Soma is worth reading for its engineering ideas, not for its numbers. The repository has real, tested plumbing: content-addressed bundles, signed epochs, atomic rollback and cross-language parity tests. The headline claims are a different matter. "609.5× compression", "52.5% → 95.0% autonomous RSI" and a "97.03 / 100 Composite Soma RSI Index" come from small synthetic benchmarks scored against weak baselines and combined into an index the project defines itself. None of them shows that a language model on your laptop got better at real work.

**The best idea in the project is a memory rule:** never burn live, exact context (ports, paths, schemas) straight into neural weights. Keep it in an exact, undoable store, and consolidate into weights only offline, against a frozen teacher, behind a verifier gate.

**The biggest gap is evidence at model scale.** The only end-to-end learning result I found is a roadmap line reporting 0/24 → 10/24 → 14/24 held-out Rust tasks over two nights, with no variance, baseline or reproduction details.

**The project's own verification notes are more careful than its README.** They say the coding-eval numbers "measure harness correctness, not coding ability" and that "no claim of training speed or model improvement follows."

*As of 23 December 2026. Figures are from the repository and have not been reproduced independently.*

## What Soma is

Soma (github.com/xirtus/soma) is an open-source project created on 6 December 2026. By 23 December it had 77 stars and 12 forks. The README describes it as "a local, 4-tier living AI body and microkernel encephalon for Apple Silicon, SexOS and legacy GPUs." Almost all activity comes from one developer: the GitHub contributors list shows the account xirtus with 363 contributions, and the 100 most recent commits are split between "Andreas Xirtus" (95) and "macq" (5). The code is mostly Rust, with Python and MLX for offline training. Licensing is split: contract formats, the Fnords tooling, the hub and the eval runner are Apache-2.0, while the harness and the `egm` package are GPL-3.0-or-later.

The pitch starts from a claim about frontier models: they "burn 80–90% of their weights acting as a lossy encyclopedia," commit irreversibly left to right, and forget everything when a session ends. The README gives no source for the 80–90% figure. Soma's answer is to split the system into a pure-Rust "body" and a versioned `.soma/` "encephalon" with four tiers:

| Tier | Name in the README | What it is supposed to do |
|---|---|---|
| 0 | Frozen immutable spine | A small open-weight model (Qwen3 0.6B or 1.7B is named), never modified in place |
| 1 | World-model critic ("RSI-JEPA") | A sub-millisecond critic that taps a mid-layer hidden state and predicts whether a candidate will pass the compiler or tests, so doomed candidates are pruned before slow tools run |
| 2 | `.lobe` cartridges and `.handbook` tables | Hot-swappable QLoRA adapters, 16 KB "holographic" memory blocks, and BLAKE3-verified fact tables enforced as hard constraints during decoding |
| 3 | Live plasticity and sleep | An exact working graph plus sliding KV cache while awake, bounded test-time training on overflow, and overnight "sleep" that distills verified experience into new adapters |

Around this sits the body: verifiers (`rustc`, `cargo`, QEMU, Blender), a disk-backed verbatim span archive, and immutable epochs that can be rolled back "in 1 millisecond" by flipping a manifest.

## The idea worth keeping: separate exact memory from learned memory

Strip away the biological vocabulary and the core design is sensible. The README states it as a rule: "Never burn live single-turn context straight into neural weights." Weights blur exact identifiers, cannot be undone cleanly, and risk "closed-loop self-writing collapse" if a model trains on its own outputs.

Soma's response has three timescales:

1. **Wake:** exact entities and constraints live in a typed working graph and a sliding KV window; raw text lives in a hashed archive outside the prompt. A recalled memory that fails a verifier is marked "labile" and patched without touching weights.
2. **Overflow:** when context fills up, bounded test-time training on one projection (`down_proj`) absorbs structural patterns while the spine stays frozen.
3. **Sleep:** high-surprise, high-conflict memories are replayed against a frozen copy of the base model with contrastive preference training, gated by verifiers, then compiled into a new adapter. The epoch flips atomically, so the change can be reverted.

This matches lessons the field has learned the hard way. Exact facts belong in retrieval or tables, not in weights. Self-training without an anchor drifts. Any self-modification needs a verifier and a rollback path. For anyone building agents that learn on the job, including in regulated settings where every change must be explainable and reversible, this staging is a reasonable blueprint.

The plumbing that supports it appears real. The 14 December verification record reports that, on macOS arm64 with MLX on Metal, 60 Rust core tests, 6 cross-language parity tests, 21 recovery and coding-eval tests and 162 portable tests passed, and that the same 162 portable tests and 6 parity tests passed on Linux arm64. It also documents two failures in a broad 496-test run and how they were fixed without relaxing thresholds. That is careful engineering practice.

## Where the numbers come from

The README's benchmark table is where a close read matters. I opened the code behind three headline figures.

### "609.5× compression, 97.67% recall"

The holographic memory benchmark stores 1,500 synthetic relational triples in a 16 KB vector using block-sparse holographic reduced representations. The compression ratio in `holographic_scale.py` is defined against "naive dense N x N float32": the number of symbols squared, times 4 bytes, divided by the memory size. With about 1,580 symbols, a full float32 adjacency matrix is about 10 MB, so 16 KB looks like a 600-fold saving.

That baseline is a strawman. Nobody stores 1,500 facts as a dense matrix over every pair of symbols. A plain list of 1,500 triples with 32-bit IDs takes 18,000 bytes, about the same as the 16 KB vector, and with 16-bit IDs it takes 9,000 bytes. The list is also exact, while the holographic store recalls 97.67%. The benchmark's default setting also draws targets from 64 candidates (`n_targets=64`), so "recall" means picking the right answer from a small known set through a cleanup step, not open-ended retrieval.

Holographic memory has real strengths: it is fixed-size, superposable, differentiable and fast on a GPU. "609.5× compression" is not one of them.

### "Dual-loop autonomous RSI: 52.5% → 95.0%"

This sounds like recursive self-improvement. The code in `grand_benchmark.py` shows what it is. The world has six nodes (`kernel`, `driver`, `mmio_reg`, `dma_buf`, `user_proc`, `sandbox`), two relations (`access`, `control`) and a hidden rule based on privilege tiers, which gives 72 possible edges. A learner with an 8-dimensional embedding and a 16-unit hidden layer starts from 10 seed observations, trains for 140 steps, proposes 14 new probes per round for two rounds, and gets each probe labelled by the rule. Held-out accuracy rises from 52.5% to 95.0%.

That is active learning on a 72-item toy problem with a perfect oracle. It is a fine unit test for a query-synthesis loop. It says nothing about a language model improving itself.

### "97.03 / 100 Composite Soma RSI Index"

The composite index is computed in about 0.3 seconds by the same file. It combines four "pillars":

- **"post_training_craft":** the average of 3-hop recall on the synthetic memory benchmark, the toy RSI held-out accuracy above, and a curriculum "verification rate".
- **"judge_harness":** the toy RSI held-out AUROC.
- **"holographic_compression":** the strawman compression ratio.
- **"epistemic_autonomy":** a weighted mix (0.45, 0.30, 0.25) of the same toy AUROC, the same verification rate and a Pareto "hypervolume proxy".

Each raw value is then mapped onto a 0–100 scale using baseline, reference and optimum anchors set by the project. The index reuses the same toy result in three of its four pillars, and every input is synthetic. A score of 97 on it means the self-tests pass, which is useful for regression testing. Presenting it as an "RSI index" in a badge invites a very different reading.

## The claims that point at something real

Not every number is of this kind. Two deserve a fairer hearing.

**Quantization recovery.** The "Fnords" model refinery reports that Qwen3-1.7B at 4-bit, with distillation-based weight quantization (DWQ) and an unfused recovery LoRA, reaches 1.002× the float model's perplexity at under a third of its size (1,008 MB) in 39 minutes. That is a plausible result for well-tuned low-bit quantization on Apple Silicon, it uses a real model, and it can be checked. Its scope is narrow: perplexity on one model, not downstream task quality.

**The nightly loop.** The roadmap reports that `soma work` plus `soma sleep` was "proven end-to-end on real weights (0/24 → 10/24 → 14/24 held-out Rust tasks across two nights)." This is the closest thing in the repository to evidence that the sleep-and-consolidate idea works on an actual model. With 24 tasks and no reported seeds, confidence intervals, baseline (for example, the same compute spent on ordinary fine-tuning on the same traces) or reproduction script linked from the claim, it should be treated as an anecdote.

## How Soma compares with mainstream approaches

| Question | Mainstream practice (late 2026) | Soma's design | Evidence in the repo |
|---|---|---|---|
| Where do exact facts live? | Retrieval, tools, structured stores | `.handbook` tables enforced as hard constraints; hashed span archive | Plumbing tested; no task-level comparison with retrieval |
| How does a model adapt mid-session? | In-context learning, KV cache, occasional test-time training research | Working graph plus bounded test-time training on one projection | Described; no model-scale results found |
| How are improvements made permanent? | Offline fine-tuning or adapters with evals | Overnight replay against a frozen teacher, verifier-gated, compiled to an adapter | 0/24 → 14/24 on 24 tasks, single report |
| How are changes reverted? | Model registry and redeploy | Immutable epochs, atomic manifest flip | Implemented and tested |
| How is progress measured? | Public benchmarks, held-out suites, variance | Self-defined composite index from synthetic tests | Index reuses toy results |

## How to read a project like this

Soma is an example of a pattern that is becoming common as AI coding agents make large codebases cheap to produce. Branch names such as `archive/project-thread-…` and a vocabulary of "waves" and "megawaves" suggest that much of the code was written in agent-driven sessions. That is my inference from the repository, not something the project states. The result is a lot of working code and very confident prose, and the two can drift apart.

Four checks get to the truth quickly:

1. **Open the benchmark file behind each headline number** and look for the baseline and the data. Here, that showed a dense-matrix baseline and a six-node world.
2. **Look for a composite score built from the project's own tests.** A high self-score shows the tests pass, not that the system is capable.
3. **Find the one result on a real model and real tasks,** and ask for n, variance and a baseline. Here, that is 24 Rust tasks.
4. **Read the verification notes, not just the README.** Soma's own notes are honest about scope; the README is not.

None of this makes Soma worthless. Its central rule, keeping exact, reversible memory separate from slow, verified consolidation into weights, is a good one. Its versioning and verification layer is a solid starting point. What it has not yet shown is that the loop makes a model meaningfully better at anything a user would pay for.

## FAQ

**What is Soma?**
An open-source project created on 6 December 2026 that wraps a small frozen open-weight model (such as Qwen3 0.6B or 1.7B) in a Rust runtime with exact memory stores, hot-swappable adapters, a fast critic and an overnight "sleep" phase that turns verified experience into new adapters.

**Is the 97.03 / 100 "RSI index" a measure of self-improvement?**
No. It is computed in about 0.3 seconds from synthetic tests inside the repository, and the same toy active-learning result feeds three of its four components. It shows the self-tests pass.

**Is the 609.5× compression claim real?**
The arithmetic is correct, but the baseline is a dense float32 matrix over every pair of symbols. A simple list of the same 1,500 triples takes about the same space and is exact, while the holographic store recalls 97.67%.

**Is anything in Soma useful today?**
Yes. The content-addressed bundles, signed and immutable epochs, atomic rollback, parity tests and the rule of keeping exact context out of weights are sound ideas. The quantization-recovery tooling also reports a plausible, checkable result on a real model.

**What would convince a skeptic?**
A reproducible run on a public held-out task suite, with several seeds, confidence intervals, and a baseline that spends the same compute on ordinary fine-tuning or retrieval. The 24-task nightly result is the place to start.

## Method and sources

I read the repository's README, ROADMAP and verification record, and the source of the two benchmark files behind the headline figures, on 23 December 2026, using the GitHub API for stars, forks, contributors and commit history. I did not run the code. Statements about agent-written code, the strength of baselines and what the numbers do or do not show are my analysis.
