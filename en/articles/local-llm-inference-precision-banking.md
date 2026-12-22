---
title: "Same Weights, Same GPU, Different Answer: The Inference-Stack Risk Banks Are Not Yet Validating"
date: 2026-12-23
lang: en
zh_slug: local-llm-inference-precision-banking
description: "A public test series shows one vLLM setting, a quantization choice or GPU count can change an LLM's tool calls, reproducibly. Why banks running models in-house must validate the full inference stack, not the model name."
tags: ["On-premises LLM", "Inference precision", "Quantization", "vLLM", "Model risk management", "AI agents", "Banking technology"]
schema_type: Article
author: "Chao Pih"
references:
  - title: "Why your local LLM feels dumber than it is (thread, page 1: Parts 1–3.14)"
    url: "https://forum.level1techs.com/t/why-your-local-llm-feels-dumber-than-it-is/253917"
    source: "Level1Techs Forums (author: thr3e), Aug 16–29, 2026"
  - title: "Why your local LLM feels dumber than it is (thread, page 2: KV-cache bake-off, DGX Spark GB10, embedding results)"
    url: "https://forum.level1techs.com/t/why-your-local-llm-feels-dumber-than-it-is/253917?page=2"
    source: "Level1Techs Forums, Sep 6–8, 2026"
  - title: "Defeating Nondeterminism in LLM Inference"
    url: "https://thinkingmachines.ai/blog/defeating-nondeterminism-in-llm-inference/"
    source: "Thinking Machines Lab (Horace He et al.), Sep 10, 2025"
  - title: "nvidia/Qwen3.6-27B-NVFP4 model card"
    url: "https://huggingface.co/nvidia/Qwen3.6-27B-NVFP4"
    source: "Hugging Face / NVIDIA, released Jun 26, 2026"
  - title: "SR 26-2: Revised Guidance on Model Risk Management"
    url: "https://www.federalreserve.gov/supervisionreg/srletters/SR2602.htm"
    source: "Board of Governors of the Federal Reserve System, Apr 17, 2026"
  - title: "Supervisory Guidance on Model Risk Management (interagency text)"
    url: "https://www.federalreserve.gov/frrs/guidance/supervisory-guidance-on-model-risk-management.htm"
    source: "Federal Reserve Regulatory Service, Apr 17, 2026"
---

**Bottom line:** For a self-hosted large language model, "the model" is not the weights file. It is the weights plus the quantization format, attention kernel, KV-cache precision, GPU type, GPU count and inference-engine build, and changing any one of them can change what the model does in a tool call, deterministically and reproducibly. A bank that validates a model by name and then lets operations swap kernels, quantize caches or rescale clusters is running an unvalidated model. The fix is to treat the full inference configuration as the unit of validation and to put deterministic checks between model output and any system that acts on it.

*As of December 2026. The core evidence is a public, non-peer-reviewed experiment series posted on the Level1Techs forums between August and September 2026. Facts from it are labelled as such; the banking implications are our own analysis.*

## The experiment that should worry infrastructure teams

A researcher posting as thr3e replayed a roughly 100,000-token real working session through Qwen3.6-27B, an open-weight model, on an NVIDIA RTX PRO 6000 Blackwell card. The session came from a live network-automation workstream containing multiple tool calls. It appears in no public benchmark, so no one could have tuned for it.

The setup was pinned: official BF16 weights, BF16 KV cache, one GPU, a fixed nightly vLLM build, eager execution, and CUDA graphs, prefix caching and speculative decoding all disabled. Then one setting changed: the attention backend, among FlashAttention 2, FlashInfer and Triton.

Two results matter.

First, the run was **not random**. Repeating the same backend produced bit-for-bit identical logits at every sampled position. The divergence came entirely from the arithmetic each kernel performs.

Second, the divergence had consequences. In a Cisco tool call targeting interface `GigabitEthernet0/0/1.201`, the FlashAttention 2 run targeted `GigabitEthernet0/1/4` instead. It then ran the wrong command again in two diverging branches, and reached for `show run` where the correct step was `show mac address table`. In another case a single token flip meant a requested interface description was never configured. The author's assessment: "If a simple runtime difference in cuda kernels caused this to happen in production, it could result in a critical network outage."

Disagreements between backends appeared in clusters that varied with prompt content rather than growing smoothly with context length. There is no safe context length below which the problem disappears.

## Why identical weights give different answers

The mechanism is old and well understood. Floating-point addition is not associative: `(a + b) + c` need not equal `a + (b + c)`. Thinking Machines Lab's 2025 analysis of inference nondeterminism shows that, in their test, 1,000 temperature-zero completions of one prompt on Qwen3-235B produced 80 distinct outputs, first diverging at token 103. The main cause was that kernel reduction order depends on batch size, which depends on server load. With batch-invariant kernels, all 1,000 completions matched, at a cost: their unoptimized deterministic vLLM took 55 seconds for a workload the default finished in 26, and an improved attention kernel brought that to 42.

The forum series adds the hardware dimension. FlashAttention 2 splits a long context into groups sized by the GPU's count of streaming multiprocessors. For a 27,525-token context, the author worked through the pinned heuristic: an H200 (132 multiprocessors) uses 54 groups, a B200 (148) uses 62, and the SM120 workstation card (188) uses 87. Different groups mean different rounding, and a different final BF16 value. Each platform was itself repeatable: H200 results were byte-identical across two cloud providers. The platforms simply computed different, equally deterministic answers.

On NVIDIA's DGX Spark (GB10, 48 multiprocessors), the selector chose only 21 partitions, giving 1.75% to 3.20% more error against a float64 reference than 54 to 87 partitions. When the partition count was forced to match, GB10 and SM120 produced bit-identical attention outputs in all 624 comparisons. The silicon was not the variable. The configuration the software chose for it was.

## Quantization: the format name tells you little

The series compared five versions of the same model, all with a BF16 KV cache: the official BF16 reference, Qwen's official FP8, a community INT8 weight-only build (W8A16), NVIDIA's official NVFP4, and a community AWQ 4-bit weight-only build.

On the SM120 card, the BF16, FP8 and INT8 builds completed the reference tool call correctly. NVFP4 and AWQ both failed to close their tool calls and ran `show run` where `show arp` was correct. In the high-level sampled view, NVFP4 came last, reaching roughly 50% top-1 token disagreement by 88,000 tokens of context. The author later stressed that the Part 1 charts sampled only about 3% of positions and should not be over-read. That is why Part 2 captured 100% of logits in the tool-call regions. In that capture, only NVFP4 failed the call.

The labels concealed what actually executed. On that card, vLLM classified the GPU path as lacking native FP4 support and selected weight-only FP4 through a Marlin kernel. For the official FP8 build, vLLM disabled the DeepGEMM path for that architecture and chose CUTLASS. The community INT8 build that beat both official releases was quantized with no calibration dataset. The author attributes its fidelity to keeping BF16 activations and leaving the linear-attention projections and output head unquantized.

None of this contradicts NVIDIA's own model card, which reports NVFP4 essentially level with FP8 on public benchmarks: for example, 95.4 versus 95.2 on τ²-Bench Telecom and 86.3 versus 86.1 on MMLU Pro. That evaluation was run on a GB300. The lesson is narrower and more useful. A vendor benchmark validates a format on the vendor's hardware and workload, not on yours.

When the author later measured displacement from each platform's own BF16 baseline on the GB10, across 9,060 positions from long, tool-heavy sessions, the ranking held:

| Configuration change (vs. BF16, same GPU) | Tool-call outcome on SM120 reference task | Top-1 winners changed on GB10 (of 9,060) |
|---|---|---|
| INT8 weight-only (W8A16) | Correct | 79 (0.872%) |
| FP8 KV cache | Not tested in that task | 92 (1.015%) |
| Official FP8 weights | Correct | 130 (1.435%) |
| Dynamic INT4 KV cache | INT4 KV cache did not recover (SM120 test) | 134 (1.479%) |
| AWQ 4-bit weight-only | Failed: wrong command, unclosed call | 234 (2.583%) |
| Official NVFP4 (mixed FP8/FP4) | Failed: wrong command, unclosed call | 260 (2.870%)* |

*The author flags the NVFP4 figure as not repeatability-qualified. On GB10, the mixed NVFP4 build was the only configuration that stayed non-repeatable even after kernel caches converged: on one long prompt, repeat pairs changed 47 to 57 top-1 winners.

## KV cache, topology and fine-tunes

**KV-cache quantization.** Leaving weights at BF16 and quantizing only the KV cache, the INT8 cache produced errors in tool calls but eventually recovered, while INT4 did not. A later bake-off favoured INT8 with per-token-head dynamic scaling over FP8 variants. The author's own conclusion: avoid quantizing the KV cache or activations, and if you must, W8A16 weights with an INT8 cache are "the least-bad approach."

**Tensor parallelism.** The same tool call was acceptable on one GPU, failed on two, and succeeded again on four. The author says that further debugging of such cases usually points to NCCL, the GPU communication library.

**Uncensored fine-tunes.** Four popular "abliterated" derivatives of Qwen3.8-27B were compared with the stock model. Two stayed close, at about 1.3–1.4% top-1 flips. One, AEON Ultimate, reached 5.831% and produced 36 structurally invalid continuations out of 253 explored. In one case it turned PostgreSQL port `5432` into `543ql` and then failed to close the tool envelope. The author notes this recipe bundled several modifications, so the damage cannot be blamed on abliteration alone.

**Retrieval.** Moving an embedding model from a Blackwell workstation GPU to an older Ada-generation card left the top result unchanged only 73.7% of the time in one mail-search pipeline. For banks building retrieval over policies and client files, this may be the most directly relevant number in the series.

## What the measurements do and do not prove

The author is careful about methodology, and banks should copy that care. KL divergence measures how far a distribution has moved from a baseline, "not automatically 'smarter'." BF16 "is a numerical-fidelity reference, not an oracle or correctness label," and a quantized model can produce a better answer. Most important for validation teams: "Repeating the identical deterministic run tests reproducibility, but does not make BF16 correct; correctness requires labelled answers, executable tool-call checks, or semantic grading across varied workloads."

Limits apply. This is one researcher, mostly one model family and one domain (network automation), published on a forum. The arithmetic mechanism is general. The specific rankings may not carry over to other models or tasks.

## What banks should do

The following is our analysis, not the forum author's.

**1. Validate a configuration, not a model name.** Record an inference fingerprint for every production deployment: weight hash, quantization format and excluded layers, attention backend, KV-cache dtype and scaling, GPU model, tensor- and pipeline-parallel layout, communication-library settings, engine and driver versions, kernel autotune cache, sampling parameters and chat template. Any change to the fingerprint is a model change and triggers regression testing.

**2. Treat capacity events as model changes.** Autoscaling from one GPU to two, failover to a different GPU generation, or moving to a new cloud region can change behaviour. If topology changes are not wired into change management, "validated" quietly expires.

**3. Make quantization a correctness decision.** Test each candidate format on your target hardware with your own long, tool-heavy transcripts. Prefer formats that keep activations and the KV cache at higher precision for paths that write to systems of record. Solve context-capacity problems with retrieval and chunking before quantizing the cache.

**4. Never let generated parameters reach production unchecked.** Account numbers, limits, hostnames, ports and SQL must pass schema validation and business-rule checks (does the account exist, is the limit in range) before execution. Add idempotency so a repeated wrong action cannot execute twice, and require human approval for high-impact operations. A single flipped token can change a literal, and the model may not recover from it.

**5. Test correctness, not repeatability.** "Same input, same output twice" proves determinism, which these stacks largely already have. Acceptance tests need labelled answers and executable tool-call checks, run on the bank's own workloads, including recovery steps after errors.

**6. Ask vendors for the coordinates.** When a supplier quotes benchmark parity for a quantized model, ask which GPU, kernel path and engine version produced it, and whether that matches your deployment.

In the US, the interagency model risk guidance issued with SR 26-2 in April 2026 states that generative and agentic AI models are outside its scope, and that a bank's own risk management should determine the appropriate governance for them. Its general expectations, such as outcomes analysis and ongoing monitoring of vendor products for continued accuracy, map directly onto the inference-fingerprint discipline above. Banks will need to write that mapping into their own policies.

## FAQ

### Can the same LLM weights give different answers on the same GPU?
Yes. In a public 2026 test, changing only vLLM's attention backend made Qwen3.6-27B target the wrong network interface in a tool call. Each configuration was bit-for-bit repeatable, so the difference came from kernel arithmetic, not sampling randomness.

### Is LLM inference nondeterministic or deterministic?
Usually both. Each fixed configuration tends to be deterministic, but outputs change when batch size, kernel choice, GPU type or GPU count changes. Thinking Machines Lab got 80 distinct completions from 1,000 temperature-zero runs until it used batch-invariant kernels.

### Which quantization format is safest for bank agent workloads?
No format is safe by name. In the forum tests, INT8 weight-only with BF16 activations stayed closest to BF16, and FP8 also completed the reference tool call. NVFP4 and AWQ 4-bit failed it on the tested workstation GPU.

### Should banks quantize the KV cache to fit longer contexts?
Prefer not to on paths that act on systems. In the tests, an INT4 KV cache did not recover from tool-call errors and INT8 recovered only eventually. Use retrieval and chunking first.

### Is a low KL divergence score proof that a quantized model is accurate?
No. KL divergence measures distance from a baseline, not correctness, and BF16 is itself not a correctness label. Validation needs labelled answers and executable tool-call checks on the bank's own workloads.

### Does US model risk guidance cover self-hosted LLMs?
Not directly. The April 2026 revised interagency guidance (SR 26-2) places generative and agentic AI outside its scope and leaves their governance to each bank's own risk management, though its validation and monitoring principles remain a sound template.
