---
title: "One Vocabulary, Two Reasoning Layers: Building an Ontology and Knowledge Graph for NPL Workout Agents"
date: 2026-12-23
lang: en
zh_slug: asset-preservation-agent-ontology-knowledge-graph
description: "NPL portfolio sales run as a staged pipeline; write-offs run as a criteria checklist. An NPL workout agent needs a shared entity vocabulary but separate reasoning layers for each. A design grounded in China's rules, with a SHACL-based pipeline and a fast-start checklist."
tags: ["Ontology", "NPL workout", "Knowledge graph", "AI agents", "SHACL"]
schema_type: Article
author: "Chao Pih"
references:
  - title: "金融企业不良资产批量转让管理办法 (财金〔2012〕6号)"
    url: "https://fjcqjy.com/html/qggzfg/3I3V04R3RVU8HM06U9W4.shtml"
    source: "Ministry of Finance and CBRC, 18 January 2012 (reproduced by Fujian Property Rights Exchange)"
  - title: "金融企业呆账核销管理办法（2013年修订版）(财金〔2013〕146号)"
    url: "https://policy.mofcom.gov.cn/claw/clawContent.shtml?id=5557"
    source: "Ministry of Finance, 2013 (MOFCOM legal database)"
  - title: "中国银保监会办公厅关于开展不良贷款转让试点工作的通知 (银保监办便函〔2021〕26号)"
    url: "https://www.yindeng.com.cn/sczy/sczy_jgzc/202412/t20241210_853965736.html"
    source: "CBIRC General Office, 7 January 2021 (Banking Credit Asset Registration and Exchange Center)"
  - title: "不良资产批量转让实务注解"
    url: "http://www.jieming-angel.com/home/detail?id=1077674f-e18c-4b0d-8c51-ef2f6d4eebb0"
    source: "Fasheng Financial Investment Legal Services, 14 December 2023"
  - title: "Shapes Constraint Language (SHACL)"
    url: "https://www.w3.org/TR/shacl/"
    source: "W3C Recommendation, 20 July 2017"
  - title: "pySHACL: Python SHACL Validator"
    url: "https://pypi.org/project/pyshacl/"
    source: "PyPI, version 0.40.2"
---

**Bottom line:** An NPL workout agent cannot run on a single, all-purpose ontology. In China's rules, a portfolio sale is a staged pipeline whose correctness depends on sequence and completeness, while a write-off is a checklist whose correctness depends on matching criteria to evidence. The two should share one entity vocabulary (borrower, guarantor, collateral, claim, contract, court document) but keep separate reasoning layers. Start with competency questions and SHACL shapes, not class diagrams.

*As of December 2026*

The design in four points: **Model sales as stages: China's batch-sale rules define a fixed sequence from packaging to public notice, with required artefacts at each step.** **Model write-offs as criteria-evidence pairs: the 2013 write-off rules list 19 criteria for general claims, each with the evidence it requires.** **Share the vocabulary, not the inference: "is this stage complete?" and "is this criterion met?" are different questions with different failure modes.** **Encode rules as SHACL shapes so violations are machine-checkable, and keep valuation, buyer selection and write-off approval with people.**

## Two workout jobs that look alike and are not

"NPL workout" covers many activities. Two of the most document-heavy in Chinese banks are selling non-performing loans and writing them off. Both involve the same parties and the same files. Their logic is opposite.

**Selling a portfolio** is governed for state-owned and state-controlled financial institutions by the *Administrative Measures for Batch Transfer of Non-Performing Assets of Financial Enterprises* (Cai Jin [2012] No. 6). The measures define a batch transfer as packaging non-performing assets of 10 or more accounts or items for directed sale to asset management companies; practitioners note that a 2017 supervisory letter reduced the threshold to 3. The procedure is a sequence: packaging, seller due diligence, valuation, a transfer plan, internal approval, invitation to offer, buyer due diligence, selection of the buyer and signing, implementation and public notice. Several steps carry hard numbers: due-diligence samples must cover at least 80% of each batch's amount, and where payment is in instalments the first payment must be at least 30% of the price.

A 2021 pilot notice from the CBIRC (Yin Bao Jian Ban Bian Han [2021] No. 26) opened single-name corporate loans and batches of personal loans to transfer, and added prohibitions: transfers must be "genuine, clean and complete", with no side agreements or repurchase clauses outside the contract.

**Writing off a loan** is governed by the *Administrative Measures on Write-off of Bad Debts of Financial Enterprises* (Cai Jin [2013] No. 146). Here the structure is a table, not a pipeline. Annex 1 lists 19 criteria under which a general claim or equity investment can be recognised as a bad debt, each paired with the materials required to prove it. The principles include strict criteria, conclusive evidence, accountability, layered approval, confidentiality and "write off the account but keep the case" (账销案存): written-off claims stay on an off-balance-sheet register and recovery continues.

| Dimension | Portfolio sale | Write-off |
|---|---|---|
| Driving logic | Sequence of stages | Criteria to be matched |
| Output | A path through stages | A checklist with evidence |
| Unit | A package (10+ items, or 3+ after 2017) | A single claim |
| Key evidence | Due-diligence report, valuation, contract | Court rulings, recovery records, legal opinions |
| What a machine does well | Completeness and order checks | Evidence completeness and cross-checks |
| What people must keep | Valuation, pricing, buyer selection | Recognition judgement and approval |

## The ontology: four layers

A design that respects this difference has four layers.

1. **Entity vocabulary (shared).** Borrower, guarantor, collateral, claim, loan contract, guarantee contract, court document, enforcement case, valuation report. This is where interoperability lives and where standards such as FIBO are referenced (see our note on [extending FIBO without subclassing](/en/articles/fibo-extension-layer-dont-subclass)).
2. **Process layer (sale).** Stages as classes, a "precedes" relation between them, and required artefacts as constraints on each stage.
3. **Criteria layer (write-off).** Each criterion as an individual, linked to its trigger conditions and required evidence types.
4. **Evidence layer (shared).** Documents with provenance: source system, date, issuing authority, and which claim they relate to.

The knowledge graph then carries three kinds of edges: **structural** (this guarantor guarantees that claim), **procedural** (this package is at the valuation stage) and **evidential** (this court ruling supports criterion 7 for that claim).

## A counter-intuitive rule: do not share the reasoning layer

It is tempting to build one inference layer over everything. Resist it.

The sale layer asks: are all stages present, in order, with their artefacts? Its typical failure is a missing step or a step done out of order, for example invitations issued before internal approval.

The write-off layer asks: does at least one criterion match, and is every required piece of evidence present, valid and consistent? Its typical failure is weak evidence, for example a court termination ruling for a guarantor but not for the borrower.

A shared reasoner mixes these failure modes and makes explanations harder. Two small, separate validation suites are easier to test, explain to auditors and change when the rules change.

## Tooling: what exists and what to watch

The validation layer can be built with mature, open tools. W3C's **SHACL** standard expresses constraints such as "every package at the 'invitation' stage must have an approved transfer plan" or "a claim proposed under criterion 7 must have an enforcement ruling dated more than one year earlier". Python's **pySHACL** (version 0.40.2 on PyPI) validates RDF graphs against SHACL shapes, and libraries such as rdflib handle the graph.

The modelling layer is where large language models can help, by drafting candidate classes, extracting entities from documents and proposing mappings. They also fail in predictable ways: inventing relations that sound right, conflating similar legal concepts, and producing confident but unsupported mappings. Every LLM-proposed element should pass through human review and a SHACL check before entering the production graph.

A workable pipeline looks like this:

1. Extract entities and dates from loan files, court documents and recovery records (LLM plus rules).
2. Map extracted entities to the shared vocabulary; queue low-confidence mappings for review.
3. Build or update the graph with provenance on every triple.
4. Run the sale or write-off SHACL suite as appropriate.
5. Produce a gap report: missing stages, missing or conflicting evidence.
6. Route the report to the responsible officer for decision.

### A worked example (illustrative)

Take the rule that a batch may only be offered to buyers after its transfer plan has been approved. In SHACL, a shape targets every package recorded at the invitation stage and requires that it link to a transfer plan whose status is "approved" and whose approval date precedes the invitation date. A second shape requires the package's due-diligence sample amount divided by the package principal to be at least 0.8. A write-off shape for the enforcement criterion targets every claim proposed under it and requires at least one court document of type "enforcement termination" or "enforcement suspension" linked to the borrower and, where there is one, to each guarantor.

None of these shapes decides anything. Each produces a validation report that names the package or claim, the rule and the missing or conflicting fact. That report is exactly what a workout officer needs before signing, and it is reproducible: run the same shapes on the same graph next month and the result is the same, which a model-generated summary cannot promise.

## Where automation stops

The agent's job is to make the human decision fast and well-founded, not to make it. In the sale scenario, valuation and pricing, the choice of buyer and the approval of the plan remain human. In the write-off scenario, the recognition judgement and every level of approval remain human. The 2013 measures say expressly that write-offs follow layered review and approval, and that no outside institution or individual may interfere beyond what laws and the measures provide.

What the agent can own is checking: package completeness, sequence integrity, evidence presence, date logic and cross-document consistency. For the broader architecture of a workout agent, see our [event-driven NPL workout agent blueprint](/en/articles/bank-npl-workout-superagent-blueprint).

## Our view

Most failed knowledge-graph projects in banks start with a beautiful class diagram and no questions to answer. For workout, the questions are obvious and written down in regulation: is this package ready for invitation? Which claims qualify for write-off, and what evidence is missing? Starting from those questions keeps the ontology small and useful.

The pipeline-versus-checklist distinction is, I think, general. Many banking processes are one or the other: onboarding and loan origination are pipelines; provisioning, regulatory classification and sanctions decisions are checklists. Recognising which one you are modelling decides how you reason over it.

Two cautions. The rules cited here apply to Chinese financial institutions, and the 2012 measures formally cover state-owned and state-controlled ones, with others referring to them. And the design is our proposal; it has not been tested in a production workout unit.

## What banks should do: fast-start checklist

1. **Write ten competency questions per scenario** before drawing a single class.
2. **Build the shared entity vocabulary first,** with provenance fields on every document.
3. **Translate the sale procedure into stage shapes:** one SHACL shape per stage, listing required artefacts and predecessor stages, including the 80% sampling and 30% first-payment rules.
4. **Translate the write-off annex into criteria shapes:** one shape per criterion with its required evidence types and date conditions.
5. **Run both suites on a historical sample** and compare the gap reports with what auditors actually found.
6. **Fix the human decision points in writing** and make the agent's output a gap report addressed to a named officer.

## FAQ

### Why does an NPL workout agent need an ontology at all?
Because workout decisions depend on relationships between parties, contracts, collateral, court cases and documents, and on rules that refer to those relationships. An explicit model lets an agent check completeness and evidence consistently and explain what is missing.

### What is the difference between the sale and write-off scenarios?
A portfolio sale is a fixed sequence of stages, each with required documents, so the key checks are completeness and order. A write-off is a set of criteria, each with required evidence, so the key checks are criterion match and evidence sufficiency. They share entities but need different reasoning.

### How many write-off criteria are there in China's rules?
The 2013 write-off measures (Cai Jin [2013] No. 146) list 19 criteria for recognising general claims or equity investments as bad debts, with separate annexes for bank-card overdrafts and student loans. Each criterion specifies the materials required for write-off.

### Can an LLM build the ontology automatically?
It can draft candidate classes, extract entities and propose mappings, but it also invents plausible relations and conflates legal concepts. Treat its output as proposals that must pass human review and SHACL validation before entering the production graph.

### What should stay with human decision-makers?
Valuation, pricing and buyer selection in sales; recognition judgement and approval in write-offs. The agent should produce gap reports and evidence checks that make those decisions faster and better documented.
