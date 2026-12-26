---
title: "Is Your Ontology a RAG Index, a Rulebook or a Skill Catalogue? Three Uses for NPL Workout Agents and One Test"
date: 2026-12-23
lang: en
zh_slug: ontology-asset-rag-or-skill
description: "Banks ask whether an ontology should feed RAG or become an agent skill. The better answer is that it plays three roles: retrieval backbone, validation constraints and capability catalogue. A three-question test decides where each piece of knowledge belongs."
tags: ["Ontology", "NPL workout", "RAG", "AI agents", "Knowledge graph", "SHACL"]
schema_type: Article
author: "Chao Pih"
references:
  - title: "OG-RAG: Ontology-grounded retrieval-augmented generation for large language models"
    url: "https://aclanthology.org/2025.emnlp-main.1674/"
    source: "EMNLP 2025, ACL Anthology"
  - title: "Ontology Learning and Knowledge Graph Construction: A Comparison of Approaches and Their Impact on RAG Performance (arXiv:2511.05991)"
    url: "https://arxiv.org/abs/2511.05991"
    source: "arXiv, November 2025"
  - title: "Knowledge-as-Skill: A Structural Design for Autonomous Knowledge-Base Use by LLM Agents (arXiv:2609.25991)"
    url: "https://arxiv.org/abs/2609.25991"
    source: "arXiv, September 2026"
  - title: "Shapes Constraint Language (SHACL)"
    url: "https://www.w3.org/TR/shacl/"
    source: "W3C Recommendation, 20 July 2017"
  - title: "金融企业呆账核销管理办法（2013年修订版）(财金〔2013〕146号)"
    url: "https://policy.mofcom.gov.cn/claw/clawContent.shtml?id=5557"
    source: "Ministry of Finance (China), 2013"
---

**Bottom line:** Asking whether an NPL workout ontology should be "a RAG knowledge base or a skill" frames a design choice as a binary. In a working agent the same ontology does three jobs: it structures retrieval, it supplies constraints that check outputs, and it tells the agent what actions and rules exist. A simple three-question test decides which job each piece of knowledge needs. Banks that put compliance rules only in the retrieval layer get agents that understand the rules and still break them.

*As of December 2026*

Four takeaways: **Retrieval, validation and capability discovery are different jobs; one ontology can feed all three, but each needs its own store and interface.** **Rules that must hold after the model answers belong in a validation layer such as SHACL, not in the prompt.** **Generative workout tasks (designing a recovery strategy) lean on retrieval and the capability catalogue; review tasks (checking a write-off) lean on validation.** **Do not paste the ontology into the context window: the model will try to redo ontology engineering at inference time, which it does badly.**

## Why the question is framed wrongly

The question usually arrives from two camps. The RAG camp sees an ontology as a way to make retrieval smarter: link chunks to entities, follow relations, return better context. The agent camp sees "skills" as the new unit of capability: packaged instructions and tools the agent can discover and invoke, so knowledge should be packaged as skills too.

Both are describing real patterns. Both miss that knowledge in a regulated process has more than one function. A write-off rule has meaning (what it says), force (what must be true afterwards) and scope (when it applies and which action it governs). Those three aspects want three different homes.

## Use 1: the retrieval backbone

The research supports using ontologies to structure retrieval. OG-RAG, published at EMNLP 2025, grounds retrieval in a domain ontology so that the model receives facts organised around the concepts a question involves, rather than loosely related text chunks. A separate November 2025 study (arXiv:2511.05991) compared vector RAG, GraphRAG and retrieval over ontology-guided knowledge graphs; it found that ontology-guided graphs incorporating chunk information were competitive with state-of-the-art frameworks and substantially outperformed vector retrieval baselines, and that ontologies learned once from relational databases performed comparably to those extracted from text, at lower LLM cost.

For workout, this is the layer for knowledge the model must understand and paraphrase: the facts of a case, prior disposals of similar collateral, the conditions under which an enforcement measure is appropriate, and the semantic content of rules that require judgement, such as when enforcement has lasted "over one year" without recovery.

## Use 2: the validation constraints

Some knowledge must not merely be understood; it must hold. A write-off file must contain the evidence its criterion requires. A transfer contract must not be accompanied by a repurchase side agreement. Contact with a debtor must respect frequency limits. These are constraints, and the right tool is a constraint language that runs after the model produces an output.

W3C's SHACL expresses such rules as shapes over a graph and returns a report of violations. Placed after generation, it turns "the model knows the rule" into "the output was checked against the rule". The difference matters in front of an auditor.

This is where the most common failure appears. Teams load China's 19 write-off criteria (from the Ministry of Finance's 2013 write-off measures) into a vector store, the agent retrieves and explains them well, and the review still passes a file that lacks a required court document. The model understood the criterion; nothing enforced it.

## Use 3: the capability catalogue

Agents increasingly decide for themselves whether to retrieve, what to look at and when to stop. That shifts the bottleneck: the agent must know what exists. The *Knowledge-as-Skill* proposal (arXiv:2609.25991, September 2026) organises a knowledge base into a discovery layer (a SKILL.md entry point), a navigation layer (an index per directory) and a knowledge layer of documents with metadata on topic, type, provenance and lifecycle. In a preliminary evaluation on the WixQA customer-support benchmark it reported higher factuality and context recall than a prior approach, with lower precision and more interaction turns; the authors caution that the comparison is directional, not controlled.

For workout, the catalogue is where the agent learns which recovery measures the bank uses, which priority rules apply to which case types, and which actions are permitted at each stage. The ontology supplies the structure; the skill format makes it discoverable.

## The three-question test

For each piece of knowledge, ask:

1. **Must the model understand and restate it?** Put it in the retrieval layer.
2. **Must it be enforced after the model answers?** Put it in the validation layer.
3. **Must the agent know it exists and when to use it?** Put it in the capability catalogue.

A single regulation can answer yes to all three. Then it becomes three artefacts: its interpretation in retrieval, its hard conditions as SHACL shapes, and its scope in the catalogue. That is not duplication; it is three projections of one source, which should be generated from the same governed ontology so they stay in sync.

## One rule, three projections (illustrative)

Take the enforcement criterion in China's 2013 write-off measures: a claim may be recognised as a bad debt where the borrower and guarantors have assets but compulsory enforcement has continued for more than a year without recovery, or a court has terminated, ended or suspended enforcement.

- **Retrieval projection.** A passage explaining the criterion, linked in the knowledge graph to the concepts "enforcement case", "court ruling" and "guarantor", plus past files where it was used. The model retrieves this to explain to an officer why a claim might qualify.
- **Validation projection.** A SHACL shape: any claim proposed under this criterion must link to an enforcement case for the borrower, the case's start date must be more than one year before the proposal date, or there must be a termination or suspension ruling, and each guarantor must be covered the same way. If not, the review fails with a named gap.
- **Catalogue projection.** An entry stating that this criterion exists, that it applies to claims in the write-off workflow at the "recognition" stage, and which tool assembles its evidence pack.

The three are generated from one ontology entry. When the rule or its interpretation changes, all three update together, and a test suite confirms the shape still catches the historical cases it should.

## How the mix differs by task

| Layer | Recovery-strategy design (generative) | Write-off or sale review (judgement) |
|---|---|---|
| Retrieval | Large: case facts, precedents, measure conditions | Small: mainly explaining evidence gaps |
| Validation | Small: timing errors (limitation periods), required documents | Large: criteria matching, evidence completeness, prohibited assets, side-agreement bans |
| Capability catalogue | Large: available measures, priority rules, allowed actions per stage | Small: the review steps are fixed |
| Main failure if mis-allocated | Plausible but infeasible strategies | Fluent explanations of rules that were not enforced |

The table explains a pattern banks report: the same agent framework performs well at drafting strategies and poorly at compliance review. The knowledge for review was placed in the retrieval layer, where the model can read it but nothing can make it hold.

## Three boundaries not to cross

**The ontology must not be generated by the model unsupervised.** Everything else rests on it. LLMs are useful for drafting candidate terms and mappings, but their outputs need expert review and validation before they become the model that constrains the agent. See our [two-scenario ontology design for workout agents](/en/articles/npl-workout-ontology-knowledge-graph-two-scenarios) for a pipeline with review gates.

**All three layers must exist; they need not all be ontologies.** A rules engine can do validation without OWL or SHACL. What a regulated agent cannot do without is some enforcement layer. An agent that only retrieves is an assistant, not a control.

**Do not stuff the ontology into the prompt.** Serialising hundreds of triples into context gives the model more to read and no better way to use it. The ontology's value reaches the model through structured retrieval paths, through enforced checks and through a navigable catalogue, not through raw text.

## Our view

The "RAG or skill" debate is really a debate about where control lives. Retrieval improves what the model knows. Skills improve what the model can find and do. Neither, by itself, guarantees what the model's output will satisfy. In banking, that third property is the one regulators ask about.

I would design every workout agent backwards from the validation layer: list the conditions an output must satisfy, encode them, and only then decide what the model needs to retrieve and discover to have a good chance of satisfying them. That ordering also makes the agent auditable, because the checks are explicit and repeatable. It is the same reasoning behind our view that, for workout agents, [harness engineering usually comes before fine-tuning](/en/articles/fine-tune-or-harness-npl-workout-agent).

## What banks should do

1. **Inventory workout knowledge by function,** tagging each rule, fact and procedure with retrieval, validation and catalogue needs.
2. **Generate all three layers from one governed source** so that a rule change updates interpretation, constraint and scope together.
3. **Move every hard compliance condition into validation,** and fail closed when a check cannot run.
4. **Build a capability catalogue** of permitted measures and stage rules in a discoverable skill format.
5. **Measure layers separately:** retrieval by recall and faithfulness, validation by missed and false violations, the catalogue by whether the agent picks the right action.
6. **Keep the ontology out of the prompt** and give the model structured access instead.

## FAQ

### Should an ontology be used for RAG or as an agent skill?
Both, and also for validation. An ontology can structure retrieval, supply machine-checkable constraints and describe the actions and rules an agent can use. Each function needs its own store and interface, ideally generated from the same governed ontology.

### Does ontology-grounded retrieval outperform vector RAG?
Published studies suggest it can. A 2025 comparison found ontology-guided knowledge graphs with chunk information competitive with state-of-the-art frameworks and substantially better than vector-retrieval baselines. Results depend on the domain and construction method, so banks should test on their own data.

### Where should compliance rules live in an AI agent?
Hard rules that must hold after the model answers should live in a validation layer, such as SHACL shapes or a rules engine, that checks outputs and blocks or flags violations. Putting them only in retrieval lets the model explain rules without enforcing them.

### What is Knowledge-as-Skill?
It is a 2026 proposal (arXiv:2609.25991) to organise a knowledge base so an agent can discover and navigate it: a SKILL.md entry point, a per-directory index and documents with metadata on topic, type, provenance and lifecycle. Its evaluation is preliminary and not a controlled comparison.

### Can I just put the ontology in the prompt?
It is not recommended. Large serialised ontologies consume context and invite the model to reinterpret the structure. Give the model structured retrieval and validated outputs instead.
