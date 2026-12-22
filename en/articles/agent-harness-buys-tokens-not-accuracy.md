---
title: "Buy the Model, Audit the Harness: A Controlled Study Finds Agent Frameworks Mostly Change the Bill"
date: 2026-12-23
lang: en
zh_slug: what-does-a-harness-buy-arxiv-2610-04433
description: "A rerun-controlled study of seven models in Claude Code, mini-SWE-agent and OpenCode finds a harness swap moves outcomes about as much as a rerun, while cost can differ 3–4x. What banks should change in procurement."
tags: ["AI agents", "Agent harness", "Model evaluation", "SWE-bench", "Model risk management", "AI cost engineering", "Banking technology"]
schema_type: Article
author: "Chao Pih"
references:
  - title: "What Does a Harness Buy? Tokens, Mostly (arXiv:2610.04433, abstract page, v3)"
    url: "https://arxiv.org/abs/2610.04433"
    source: "arXiv, submitted 3 Oct 2026, revised 21 Dec 2026"
  - title: "What Does a Harness Buy? Tokens, Mostly (full text, HTML v3)"
    url: "https://arxiv.org/html/2610.04433"
    source: "arXiv, 21 Dec 2026"
  - title: "YangzeLiu/what-does-a-harness-buy: code and trial data"
    url: "https://github.com/YangzeLiu/what-does-a-harness-buy"
    source: "GitHub, accessed Dec 2026"
  - title: "On Randomness in Agentic Evals (arXiv:2602.07150)"
    url: "https://arxiv.org/abs/2602.07150"
    source: "arXiv, Feb 2026 (v3 Mar 2026)"
  - title: "Introducing SWE-bench Verified"
    url: "https://openai.com/index/introducing-swe-bench-verified/"
    source: "OpenAI, 13 Aug 2024"
  - title: "SR 26-2: Revised Guidance on Model Risk Management"
    url: "https://www.federalreserve.gov/supervisionreg/srletters/SR2602.htm"
    source: "Board of Governors of the Federal Reserve System, 17 Apr 2026"
  - title: "Supervisory Guidance on Model Risk Management (interagency text)"
    url: "https://www.federalreserve.gov/frrs/guidance/supervisory-guidance-on-model-risk-management.htm"
    source: "Federal Reserve Regulatory Service, 17 Apr 2026"
---

**Bottom line:** When the model is held fixed, swapping the agent harness (the system prompt, tools and context management wrapped around a language model) changes task outcomes about as much as simply running the same setup again. What a harness reliably changes is the token bill, by as little as under 10% or as much as 3–4x, depending on the model. Banks buying or building AI agents should spend their capability budget on the model, spend their engineering attention on the harness's failure modes and cost, and refuse any harness comparison that does not come with a rerun.

*As of December 2026. Figures refer to version 3 of arXiv:2610.04433, revised 21 December 2026 and accepted at ICLR 2027.*

## Why the harness question matters to a bank

Every bank piloting coding agents, document agents or operations agents eventually faces the same procurement fork: which framework? Vendors sell harnesses on score gains. The paper's own introduction cites one vendor advertising a 2.4-point gain over Claude Code with the model held fixed, and leaderboards that mix harnesses freely, so that a ranking of models is also a ranking of whichever harness each submitter chose.

The problem is that a 2- or 3-point gain is small relative to how much agent benchmarks move on their own. A separate study that collected 60,000 trajectories on SWE-bench Verified found that single-run pass@1 estimates vary by 2.2 to 6.0 percentage points depending on which run is picked, with standard deviations above 1.5 points even at temperature zero. Its authors concluded that reported improvements of 2–3 points "may reflect evaluation noise rather than genuine algorithmic progress."

So the question a buyer actually needs answered is narrow and statistical: does swapping the harness move the score more than rerunning the same harness? Until this paper, nobody had measured it directly.

## How the study was built

Yangze Liu and Zhongyi Han (Shandong University) used the rerun as their yardstick. A rerun is the same model, in the same harness, on the same tasks, with nothing changed.

- **Three production harnesses at pinned versions:** Claude Code 2.1 (long system prompt, typed file tools, automatic compaction), mini-SWE-agent 2.4.6 (a single bash tool and no context management), and OpenCode 1.18 (typed tools and compaction).
- **Seven models:** Qwen3.6-35B-A3B and Qwen3.8-27B served locally in bfloat16 with vLLM; DeepSeek-V4-Flash, DeepSeek-V4.1-Flash, GLM-5.3-Flash and HY4-Preview via vendor APIs; and Claude Opus 5.5 via Anthropic's native interface.
- **Tasks:** SWE-bench Verified, a 500-task, human-screened subset of real GitHub issues released by OpenAI with the SWE-bench authors in 2024. Eight tasks needing a public web service were dropped. The remaining 492 were split into *hard45* (every task annotated at 1–4 hours or more than 4 hours) and *pool447* (the rest, 445 of them scoreable). SpreadsheetBench Verified and 150 hard DABstep data-analysis tasks were added to test whether the pattern holds outside repository repair.
- **Controls:** all runs were offline except for the model endpoint. In early web-enabled runs, 71% of DeepSeek and Qwen trials fetched the upstream fix from GitHub, so those runs were discarded. Cost was computed from each trial's own tokens at the vendor's list price.

## Finding 1: No harness leads, and a swap looks like a rerun

On hard45, each of the three harnesses posts the highest pass rate on some model. Averaged over the seven models, Claude Code is 0.4 points above mini-SWE-agent and 1.5 above OpenCode, and all three 95% confidence intervals cover zero. On pool447, the task set large enough to bound a difference, eight of twelve single-model harness differences fall within 5 points. Claude Code and mini-SWE-agent, which send the most and the least text per step, differ by 0.2 points on average (90% interval −0.9 to +1.2).

The flip-rate comparison is the cleanest result. A flip is a task that passes in one run and fails in the other:

| Comparison on hard45 (median) | Share of tasks whose outcome flips |
|---|---|
| Rerun (nothing changed) | 13% |
| Harness swap (same model) | 13% |
| Model swap (same harness) | 26% |

Behaviour agrees with outcomes. Measured by Jaccard similarity of the files an agent edits, two trials from a rerun score 0.80, a harness swap 0.79 and a model swap 0.74. Nor do harnesses own a reliable set of tasks: among tasks where a pair of harnesses disagreed in both of two runs, 5 went to the same harness both times and 7 switched, which is about what chance would give. For a model swap, 10 of 15 went to the same model both times.

Even the most favourable setting for a "home advantage" did not produce one. With Claude Opus 5.5 running natively in all three harnesses, Claude Code passed 36, 37 and 36 hard45 tasks across three runs, against 37 for mini-SWE-agent and 38 for OpenCode. DeepSeek's own command-line harness with DeepSeek-V4-Flash passed 21 of 45, inside the range of the three general harnesses.

## Finding 2: Real harness effects exist, but they belong to pairings

The paper does not claim harnesses never matter. It finds effects in specific model–harness pairings, and their direction flips with the model:

- **A loss:** with Qwen3.8-27B on pool447, OpenCode trails the other two harnesses by 8 to 9 points. The trials point to the output cap. Claude Code hit its cap in 52 trials and prompted the model to continue; OpenCode does not continue a truncated response, and 34 of its trials ended that way, all but one of them failing. Raising the cap lifted OpenCode's passes from 86 to 99 of 146 trials on the affected tasks (p = 0.076, short of significance).
- **A gain:** with DeepSeek-V4.1-Flash on hard45, the same OpenCode passed 27 of 45 tasks in both runs against 21 and 20 for mini-SWE-agent, a 14-point lead (90% interval 7 to 23).
- **Context overflow:** mini-SWE-agent has no compaction, so with Qwen3.8-27B on hard45 it ran out of context in 11 of 45 trials, while the two compacting harnesses lost at most one. Most of those were tasks the other harnesses also failed.
- **Reasoning settings:** turning off thinking for Qwen3.6-35B-A3B on hard45 cost mini-SWE-agent 11 points but moved Claude Code and OpenCode by +2.2 and +3.4.

The paper also shows how a single run can manufacture a finding. With DeepSeek-V4.1-Flash on pool447, the three harnesses were within 0.2 points in the first run; in the second, mini-SWE-agent was 3.4 points below OpenCode, significant within that run (Holm-corrected p = 0.024). Pooled over both runs, nothing was significant.

## Finding 3: The harness writes the invoice

Cost is where harnesses diverge reliably, and the size of the gap depends on the model.

| Model, task set | Claude Code | mini-SWE-agent | OpenCode | Highest ÷ lowest, per trial |
|---|---|---|---|---|
| GLM-5.3-Flash, hard45 (CNY per trial, run / rerun) | 1.81 / 2.09 | 0.97 / 1.06 | 0.56 / 0.52 | 3.2x / 4.0x |
| HY4-Preview, hard45 (CNY) | 2.86 / 2.42 | 4.13 / 3.20 | 2.41 / 1.63 | 1.7x / 2.0x |
| DeepSeek-V4-Flash, hard45 (CNY) | 0.98 | 1.02 | 0.66 | 1.5x |
| DeepSeek-V4.1-Flash, pool447 (CNY) | 0.143 | 0.148 | 0.147 | 1.03x |
| Claude Opus 5.5, hard45 (USD) | 0.42 | 0.39 | 0.39 | 1.08x |

For GLM-5.3-Flash, the extra spend bought nothing detectable: over two runs Claude Code passed 41 of 90 trials and OpenCode 36, and a solved task cost 4.28 CNY under Claude Code against 1.36 CNY under OpenCode.

The authors break cost into three terms. The first is the per-step preamble of system prompt and tool definitions: 16.6k tokens in Claude Code, 7.0k in OpenCode, 0.8k in mini-SWE-agent. The second is what the harness keeps in history. The third is the number of steps the model takes. Which term dominates depends on the model. With DeepSeek-V4-Flash, mini-SWE-agent took 141 steps to Claude Code's 104, its history grew with each one, and the lightest harness ended up consuming the most tokens. Cache pricing scales the bill (a cache hit costs 0.287 of full input price at GLM's vendor and 0.033 at DeepSeek's) without changing the order of the three harnesses.

## Finding 4: Most evaluation sets are too small to see harness effects

The paper's power analysis should be pinned above every AI evaluation team's desk. On 45 tasks, two runs disagree on about 6, and a paired test can only draw on those. A 13-point difference between harnesses is detected only about half the time, and no difference of any size is detected four times in five. On 445 tasks, a difference of about 5 points is detected with 80% probability. Many published harness gains are smaller than the first threshold, and some are smaller than the second.

The authors' recommendation is short: report every harness difference next to a rerun of the same configuration, and name the model it was measured on.

## Our view: what banks should do

These are our judgments, drawn from the paper's evidence. The paper studied software-engineering and data tasks, not banking workflows, so treat the mapping as an inference.

**1. Make the rerun a procurement requirement.** Any vendor claim that its agent framework "improves accuracy by X points" should come with at least two runs of the same configuration, the model it was measured on, the task count and confidence intervals. A single-run gain on a few dozen tasks is, by the paper's arithmetic, indistinguishable from noise.

**2. Put the capability budget into the model.** A model swap flipped twice as many outcomes as a harness swap (26% versus 13%), and moved the agent to different files. If the question is "how do we make the agent better at the task," the first lever is model choice and version, then harness fit to that model.

**3. Evaluate harnesses on how they lose.** Every well-measured harness effect in the paper was a way of losing tasks: a truncated response with no continuation, context overflow with no compaction, timeouts. Bank due diligence should ask concretely: what happens at the output cap, at the context limit, at a tool failure, and when the network is restricted? Those are the production failure modes, and they are testable before go-live.

**4. Treat the harness as a cost line with its own controls.** At thousands of agent tasks a day, a 3–4x per-task difference is an operating-expense decision. Track tokens per task, split into preamble, history growth and step count. Re-measure whenever the model changes, because the cheapest harness on one model was the most expensive on another.

**5. Re-validate the pairing, not the component.** Because effects belong to model–harness pairs, a change to either side, including a reasoning-mode toggle, is a change to the system. Regression tests should cover the pair.

**6. Size internal test sets to the decision.** If a bank wants to tell apart two agent configurations that differ by 5 points, its acceptance set needs to be in the hundreds of tasks, not dozens. Otherwise, the honest output of the test is "no detectable difference."

**7. Do not wait for supervisors to define this.** In the United States, SR 26-2 (17 April 2026) replaced SR 11-7 with revised interagency model risk guidance. That guidance explicitly places generative and agentic AI models outside its scope while saying a bank's own risk management should determine appropriate governance for them. Its general principles, such as effective challenge, outcomes analysis and ongoing monitoring of vendor products, translate naturally into the rerun discipline above. Banks will have to write that translation themselves.

## Limitations worth stating

The extra benchmarks outside repository repair were run with one model. On a single model, 445 tasks cannot reliably detect differences below about 5 points, so smaller single-model effects remain open. The repository notes that its scripts reproduce the v2 experiments; the trial data for the second round of runs is included, but some job files and raw trajectories were still to be released. And SWE-bench Verified is a public dataset of Python issues, which may not resemble a bank's internal codebases or workflows.

## FAQ

### Does the choice of agent harness change accuracy?
Mostly no, once the model is fixed. In arXiv:2610.04433, a harness swap flipped 13% of hard tasks at the median, the same as rerunning the identical setup. Real effects appeared only in specific model–harness pairings.

### What does an agent harness actually change?
Cost. For the same model and tasks, the most expensive of three harnesses cost under 10% more than the cheapest on some models and 3–4x more on another, driven by per-step preamble size, retained history and step count.

### Is changing the model a bigger lever than changing the harness?
Yes. Swapping the model flipped 26% of hard-task outcomes at the median, twice the 13% from swapping the harness or rerunning.

### How many tasks are needed to compare two agent frameworks?
More than most teams use. With 45 tasks, a 13-point gap is detected only about half the time. With 445 tasks, a gap of about 5 points is detected with 80% probability.

### Does a vendor's own harness give its model an advantage?
Not in this study. DeepSeek's own harness scored 21 of 45 with DeepSeek-V4-Flash, inside the range of the three general harnesses. Claude Code did not lead on hard tasks even with Claude Opus 5.5 running natively.

### How should banks govern agent frameworks under US model risk guidance?
The April 2026 interagency guidance (SR 26-2) excludes generative and agentic AI from its scope, so banks must set their own controls. Its principles of effective challenge and outcomes analysis support requiring reruns, failure-mode testing and per-task cost tracking.
