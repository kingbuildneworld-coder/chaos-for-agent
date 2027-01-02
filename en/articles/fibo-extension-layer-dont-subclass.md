---
title: "Don't Subclass FIBO: How to Build a Bank's NPL Workout Extension Layer That Survives FIBO Releases"
date: 2026-12-23
lang: en
zh_slug: fibo-extension-layer-design
description: "FIBO class IRIs are unversioned and do disappear between quarterly releases. A four-part design for a bank NPL workout ontology: SKOS facets, ACTUS-style mappings, declared lossy mappings and a self-owned lifecycle."
tags: ["Ontology", "NPL workout", "FIBO", "Knowledge graph", "Data architecture"]
schema_type: Article
author: "Chao Pih"
references:
  - title: "FIBO CONTRIBUTING.md (maturity levels), commit 9a7b90c"
    url: "https://github.com/edmcouncil/fibo/blob/9a7b90ccc64ef9df0762121ff058c9d27fd46037/CONTRIBUTING.md"
    source: "EDM Council, FIBO repository, 1 October 2026"
  - title: "ACTUSContractTermMapping.rdf"
    url: "https://github.com/edmcouncil/fibo/blob/9a7b90ccc64ef9df0762121ff058c9d27fd46037/ACTUS/ACTUSContractTermMapping.rdf"
    source: "EDM Council, FIBO repository, 1 October 2026"
  - title: "FND/Agreements/Contracts.rdf"
    url: "https://github.com/edmcouncil/fibo/blob/9a7b90ccc64ef9df0762121ff058c9d27fd46037/FND/Agreements/Contracts.rdf"
    source: "EDM Council, FIBO repository, 1 October 2026"
  - title: "LOAN/LoansGeneral/Loans.rdf"
    url: "https://github.com/edmcouncil/fibo/blob/9a7b90ccc64ef9df0762121ff058c9d27fd46037/LOAN/LoansGeneral/Loans.rdf"
    source: "EDM Council, FIBO repository, 1 October 2026"
  - title: "FIBO releases"
    url: "https://github.com/edmcouncil/fibo/releases"
    source: "EDM Council, GitHub"
  - title: "SKOS Simple Knowledge Organization System Reference"
    url: "https://www.w3.org/TR/skos-reference/"
    source: "W3C Recommendation, 18 August 2009"
---

**Bottom line:** A bank building an NPL workout ontology should reference FIBO, not inherit from it. FIBO class IRIs carry no version, FIBO makes no backward-compatibility promise, and classes do disappear between quarterly releases: comparing the 2025 Q3 and Q4 releases, we counted 65 class IRIs removed and 23 added. A subclass link to a removed IRI fails silently. The durable design keeps the bank's own classes and lifecycle, and points at FIBO through mappings that can be repaired.

*As of December 2026*

The argument in four points: **FIBO is unstable at the class level: IRIs are unversioned and there is no changelog or compatibility guarantee in the repository.** **FIBO itself maps to external standards such as ACTUS by documented mappings rather than subclassing, and banks should copy that pattern.** **Three FIBO concepts look reusable for workout but mean something else: CollateralAgreement, ContractThirdParty and AppraisedValue.** **Where a bank's categories are richer than FIBO's, such as lien priority, the mapping is lossy and must say so explicitly.**

## Why subclassing looks right and goes wrong

The textbook way to extend an ontology is `rdfs:subClassOf`: declare `bank:MortgageCollateralAgreement` a subclass of FIBO's collateral agreement and inherit its semantics. It is how many vendor and in-house models are built.

The problem is that inheritance binds your model to a specific class IRI. If that IRI is renamed, moved or deleted upstream, your triples still parse. Nothing errors. Your reasoner simply stops inferring what you thought it inferred, and queries that relied on the superclass silently return fewer rows.

We compared two FIBO quarterly releases, 2025 Q3 and 2025 Q4, by extracting every `owl:Class` IRI from the RDF files. Q3 declared 3,039 class IRIs; Q4 declared 2,997. Between them, 65 IRIs disappeared and 23 appeared. The removals clustered in places (12), funds (12), functional entities (11) and organizations (11), with smaller numbers in debt and derivatives. Some were genuine deletions, others moves to a different namespace. To a model that subclassed them, both look the same: a dangling reference.

Three structural facts make this predictable rather than accidental:

- **Class IRIs are not versioned.** The only version identifier is at ontology level (`owl:versionIRI`). You cannot pin a class.
- **There is no compatibility commitment in the repository.** We found no changelog file and no backward-compatibility guarantee. `CONTRIBUTING.md` defines a "Release" ontology as one that has "passed the most rigorous tests for completeness, consistency, and correctness", which is a quality bar, not a stability promise.
- **Maturity is per ontology, not per class.** Classes inherit the maturity of the file they live in, so a class can move between files and change maturity with it.

## A worked example of silent breakage

`CollateralAgreement` shows the risk in one concept. In the 2025 Q3 release, the debt ontology (`FBC/DebtAndEquities/Debt.rdf`) declared `CollateralAgreement` under two prefixes: its own debt namespace and the contracts namespace. In Q4, the debt-namespace IRI was gone; only the contracts-namespace class, defined in `FND/Agreements/Contracts.rdf` as a written contract "related to another contract designed to provide clarity and additional protection for all parties involved", remained.

A bank that had subclassed the debt-namespace IRI in 2025 would have had a broken link after one release, with no error message. The lesson is not that FIBO is badly maintained. It is an actively developed open standard, and change is normal. The lesson is that inheritance is the wrong coupling for a model you need to run in production for years.

## Three concepts that look reusable but are not

For NPL workout specifically, three FIBO concepts invite misuse.

**ContractThirdParty.** It looks like the natural home for guarantors, receivers or enforcement agents. FIBO defines it as a "party that is indirectly involved in, but not a counterparty to, an agreement". A guarantor is a party to the guarantee; using this class for them gets the legal relationship wrong.

**AppraisedValue.** It sounds like a valuation event. In FIBO it is a subclass of `MarketValue`, defined as an "estimated value of some asset as of a given point in time": an amount, not an appraisal activity. A workout model needs the appraisal as an event with an appraiser, a method, a date and a report. Inheriting `AppraisedValue` gives you none of that.

**DefaultEvent.** FIBO's default event lives in the credit events ontology as a subclass of `ObligationSpecificCreditEvent`, the vocabulary of credit derivatives. A bank's workout lifecycle (past due, default by internal definition, legal default, enforcement, disposal, write-off) is a different, richer process and should not be hung on a derivatives credit-event hierarchy.

For the wider gap analysis of what FIBO does and does not cover in workout, see our [audit of FIBO and NPL workout](/en/articles/fibo-npl-workout-ontology-gap). This article is about the design that follows from it.

## The design: four parts

### Part 1: classify collateral with SKOS facets, not an OWL class tree

Collateral categories in a bank change with products, regulation and local law. An OWL class tree makes every change a schema change. Instead, model collateral types as a SKOS concept scheme with facets (asset type, legal form of security, jurisdiction, valuation method) and attach concepts to collateral records. SKOS concepts can be added, deprecated and mapped (`skos:exactMatch`, `skos:closeMatch`, `skos:broadMatch`) without touching the class model. The W3C SKOS reference provides exactly these mapping properties for this purpose.

### Part 2: map the way FIBO maps to ACTUS

FIBO already shows the pattern. Its `ACTUSContractTermMapping.rdf` documents, for each ACTUS contract term, a parameter mapping that describes a path through FIBO properties from the contract to the value, for example from a contract to its effective date. The external term is the subject; FIBO is what it points to. Nothing in ACTUS subclasses FIBO.

A bank should do the same. Bank concepts are first-class entities in the bank namespace. Each carries a mapping record pointing to the FIBO class or individual it corresponds to, with the mapping type and the FIBO release it was checked against. When FIBO changes, you repair one mapping record, not your class hierarchy.

### Part 3: own the ordinal codes, and declare lossy mappings

Lien priority is the clearest case. A bank tracks first, second, third and further-ranking charges because recovery depends on the order. FIBO's loan ontology offers named individuals such as `SubordinateLienPosition`. Mapping the bank's third and fourth priorities onto that single value collapses distinctions the workout team relies on.

That is acceptable only if the mapping says so. Record the mapping with an explicit loss annotation (for example, `bank:mappingLoss "ranks 3+ collapsed"`) so that any downstream use of the FIBO-aligned view knows it has lost information. Silently applying a lossy mapping is the most likely accident in this whole design.

### Part 4: build the workout lifecycle yourself

The lifecycle of a non-performing exposure (early arrears, restructuring, default, legal action, enforcement, sale, write-off, recovery after write-off) is the core of workout and is absent from FIBO. Model it as the bank's own state machine, with states, allowed transitions and the events that trigger them. Map individual states to FIBO concepts where a genuine match exists, and leave the rest unmapped rather than force a fit.

## Comparing the three integration patterns

| Criterion | Subclass FIBO | Import and copy FIBO terms | Reference by mapping (recommended) |
|---|---|---|---|
| Effort to start | Low | Medium | Medium |
| Effect of upstream IRI removal | Silent loss of inference | None until resync; then manual merge | One mapping record flagged for repair |
| Version pinning | Not possible per class | By snapshot | Mapping records carry the checked release |
| Expressiveness for bank concepts | Constrained by FIBO hierarchy | Constrained by copied terms | Unconstrained |
| Interoperability with FIBO users | High while stable | Diverges over time | High, through maintained mappings |
| Governance burden | Hidden, appears at break | Periodic merges | Continuous, small, visible |

## Our view

FIBO is valuable as a shared vocabulary and as a reference point for interoperability with data vendors and regulators. It is not a foundation to build a production workout model on top of by inheritance. Treat it the way you would treat a third-party API with no stability guarantee: integrate through an adapter you own.

The cost of the mapping approach is ongoing work: someone must re-check mappings at each FIBO release. I think that cost is a feature. It turns an invisible risk into a scheduled task with an owner. A simple script that extracts class IRIs from each release and diffs them, which is how we produced the 65/23 count above, is enough to drive that task.

Two cautions on our own analysis. The class counts come from a mechanical extraction of `owl:Class` declarations and may differ slightly from counts produced with a full OWL parser. And the four-part design is our recommendation, not EDM Council guidance; it has not been validated with a reasoner against every FIBO release.

## What banks should do

1. **Ban `rdfs:subClassOf` to FIBO in production models,** except in a clearly marked experimental layer.
2. **Create a mapping registry** with, for each bank concept: FIBO target, mapping type, loss annotation if any, and the FIBO release last checked.
3. **Automate a release diff.** At each FIBO quarterly release, extract class and individual IRIs, diff against the previous release, and flag every mapping whose target changed.
4. **Model collateral types in SKOS** and keep the OWL class model small and stable.
5. **Own the workout lifecycle** as a state machine in the bank namespace.
6. **Review the three trap concepts** (ContractThirdParty, AppraisedValue, DefaultEvent) in any existing model and replace misuse.

## FAQ

### Should a bank extend FIBO by subclassing its classes?
Not for a production model. FIBO class IRIs are unversioned, the repository makes no backward-compatibility promise, and classes are removed or moved between releases. Subclass links to a removed IRI fail silently. Referencing FIBO through maintained mapping records is more robust.

### How often do FIBO classes change?
Between the 2025 Q3 and 2025 Q4 releases, our extraction found 65 class IRIs removed and 23 added, out of roughly 3,000. Some were moves to another namespace, others deletions, but either breaks a subclass link to the old IRI.

### How does FIBO itself integrate external standards?
For ACTUS, FIBO publishes a contract-term mapping file in which each ACTUS term carries a parameter mapping describing a path through FIBO properties. The external standard points at FIBO; it does not subclass it. Banks can use the same pattern.

### What is a lossy mapping and why declare it?
A lossy mapping is one where the bank's concept is more detailed than the FIBO target, such as mapping third- and fourth-ranking liens onto a single "subordinate" value. Declaring the loss in the mapping record tells downstream users and applications that detail has been dropped.

### Can FIBO model the NPL workout lifecycle?
Not directly. FIBO's default event is a credit-derivatives concept, and there is no model of arrears, restructuring, enforcement, disposal and write-off as a process. Banks should build that lifecycle themselves and map individual states to FIBO only where a real match exists.
