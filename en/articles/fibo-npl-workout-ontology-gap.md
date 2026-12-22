---
title: "FIBO Has No NPL Workout Ontology: What Banks Can Reuse, What They Must Build, and Where Governance Bites"
date: 2026-12-23
lang: en
zh_slug: fibo-asset-preservation-ontology
description: "A file-level audit of EDM Council's FIBO shows no model for bank NPL workout. Which FIBO classes are safe to reuse, what banks must model themselves, and the standards, maturity and terminology traps."
tags: ["FIBO", "Ontology", "Knowledge graphs", "NPL workout", "Collateral management", "Data standards", "Semantic web"]
schema_type: Article
author: "Chao Pih"
references:
  - title: "FIBO LoanEvents.rdf at commit 9a7b90c (LoanDefaultProceeding definition)"
    url: "https://github.com/edmcouncil/fibo/blob/9a7b90ccc64ef9df0762121ff058c9d27fd46037/LOAN/LoansGeneral/LoanEvents.rdf"
    source: "EDM Council, GitHub, commit of 1 October 2026"
  - title: "FIBO README at commit 9a7b90c"
    url: "https://raw.githubusercontent.com/edmcouncil/fibo/9a7b90ccc64ef9df0762121ff058c9d27fd46037/README.md"
    source: "EDM Council, GitHub, 1 October 2026"
  - title: "FIBO LICENSE (MIT)"
    url: "https://raw.githubusercontent.com/edmcouncil/fibo/9a7b90ccc64ef9df0762121ff058c9d27fd46037/LICENSE"
    source: "EDM Council, GitHub"
  - title: "OMG Finance category: specifications"
    url: "https://www.omg.org/spec/category/finance/About-finance"
    source: "Object Management Group, accessed December 2026"
  - title: "EDM Association Completes Acquisition of Assets of Object Management Group"
    url: "https://edmcouncil.org/announcement/edm-association-completes-acquisition-of-object-management-group-creating-worlds-largest-data-and-standards-community"
    source: "EDM Association, 1 October 2025"
  - title: "Overview of the FINOS CDM"
    url: "https://cdm.finos.org/docs/cdm-overview"
    source: "FINOS, accessed December 2026"
  - title: "Final Report: Guidelines on management of non-performing and forborne exposures (EBA/GL/2018/06)"
    url: "https://www.eba.europa.eu/sites/default/files/documents/10180/2425705/371ff4ba-d7db-4fa9-a3c7-231cb9c2a26a/Final%20Guidelines%20on%20management%20of%20non-performing%20and%20forborne%20exposures.pdf"
    source: "European Banking Authority, 31 October 2018"
  - title: "UCC § 9-515: Duration and effectiveness of financing statement"
    url: "https://www.law.cornell.edu/ucc/9/9-515"
    source: "Legal Information Institute, Cornell Law School"
---

**Bottom line:** The Financial Industry Business Ontology (FIBO) does not model non-performing loan (NPL) workout. Default stages, collections, forbearance, foreclosure, write-off, collateral operations, perfection and recovery waterfalls are all missing, and FIBO's own source says so. Banks can reuse FIBO's foundations, its party and contract concepts, and a short list of collateral and lien classes. They should reference those classes, not inherit from them, and build the workout lifecycle in a layer they own.

*As of December 2026. All FIBO findings were checked against the edmcouncil/fibo repository at commit 9a7b90c (1 October 2026), which holds 295 `.rdf` ontology files.*

## The evidence is in FIBO itself

The closest FIBO class to workout is `LoanDefaultProceeding`, in `LOAN/LoansGeneral/LoanEvents.rdf`. Its `skos:definition` begins with the literal text `[no definition]`. What follows reads like meeting notes. It says default handling is "typically part of mortgagte servicing", that it spans "Collections Default admin Foreclosure Reselling", that it "requires subject matter experts in this area", and that "we would have to model a process flow". It ends with "Do State Diagram. Stages of loan." The typos are in the source. Nobody has edited this text into a definition.

The rest of the file matches. `LoanEvents.rdf` carries the maturity level `Provisional` and declares eight classes in total. Default appears as a boolean datatype property, `inDefault` ("Whether the loan is in default"), not as a set of states. A `hasDefaultAmount` property carries explanatory notes from a proof of concept, with field codes from an external reporting template. That is useful history, but it is not a model.

A term search across all 295 ontology files backs this up:

| Term | Files containing it | What the hits are |
|---|---|---|
| workout | 0 | — |
| repossess | 0 | — |
| charge-off / write-off | 0 / 0 | — |
| security interest | 0 | — |
| perfection | 0 | — |
| blanket lien | 0 | — |
| forbearance | 1 | Contract-law sense ("acceptance, forbearance, or some other consideration"), not loan forbearance |
| encumbrance | 1 | An explanatory note on real-estate ownership |
| foreclos* | 5 | Mostly a "foreclosure record" public-record category for loan applications |
| collections | 100 | 99 are imports of the OMG Commons `Collections` namespace; the other is the stub note above |

Two lessons follow. First, the gaps are real, not a search artefact. Second, keyword hits overstate coverage. A count of 100 files for "collections" would suggest rich debt-collection modelling. There is none.

## Two terminology traps

**FIBO's "credit events" are not a bank's default definition.** `FBC/DebtAndEquities/CreditEvents.rdf` defines `CreditEvent` broadly, as a sudden change in credit standing. Its subclasses and properties are failure to pay, bankruptcy, moratorium, repudiation, obligation acceleration, obligation restructuring, grace periods, default threshold amounts and default-interest compounding. That is the vocabulary of bond and credit-derivative documentation: was an obligation breached, and did that trigger something? A bank's NPE status is different. It turns on days past due, unlikeliness-to-pay indicators, forbearance status and cure periods, the criteria the EBA sets out in its NPE guidelines. Mapping one onto the other without care produces a wrong default model that still looks plausible.

**Text search is not a coverage test.** The "collections" result above is the clearest case. The general rule: confirm each hit by reading its `rdfs:label` and `skos:definition`, and check which namespace a term actually belongs to.

## What banks can reuse

FIBO does carry useful pieces. These are the ones that hold up when you read their definitions:

| Need | FIBO element | What it gives you | Fitness for workout |
|---|---|---|---|
| Parties, roles, contracts, jurisdictions | FND and FBC foundations (parties, agreements, contract third parties) | Shared identity for "customer", "contract" and "court" across systems | High: reuse as is |
| Collateral as a concept | `Collateral` (FBC Debt): "something pledged as security to ensure fulfillment of an obligation" | A common anchor class | Medium: anchor only |
| Collateral types | `PhysicalCollateral`, `NonPhysicalCollateral` (disjoint) | A two-value split | Low: far too coarse for a bank's collateral catalogue |
| Collateral value at a date | `CollateralValueAsOfDate` (subclass of `AppraisedValue`) | A dated appraisal | Medium |
| Valuation activity | `CollateralValuation` (LoanEvents, Provisional) | Defined as valuation of *real property* only | Low |
| Secured lending | `SecuredLoan` and related classes | Instrument-level anchor | Medium |
| Lien ranking | `LenderLienPosition` classifier with two individuals, `PrimaryLienPosition` and `SubordinateLienPosition` | First vs "secondary or lower" | Low: no ordinal rank, no inter-creditor waterfall |
| Liens on property | `isLienOn` (Mortgage Origination) | A label and nothing else: no domain, range or definition | Very low |
| Court process skeleton | `LegalProceeding`, `CourtJudgment`, `hasJudgementAmount` | A generic event and a judgment amount | Medium: skeleton only |
| Servicing role | `Servicer`: "party that collects principal and interest payments on behalf of the lender" | A role, not a process | Medium |
| Negative pledge | `NegativePledge` (subclass of `Guaranty`) | A defined covenant concept | Medium (it exists, contrary to some summaries) |
| Delinquency parameters | ACTUS contract terms such as `nonPerformingDate`, `delinquencyPeriod`, `delinquencyRate` | Cash-flow contract parameters | Low: parameters, not lifecycle states |

One modelling detail is worth knowing before you import anything. The `CollateralAgreement` IRI is declared in `FND/Agreements/Contracts.rdf` with a general definition (a written contract supplementing another contract). It then gets extra collateral restrictions in `FBC/DebtAndEquities/Debt.rdf`. So what the class means depends on which modules you load. Pin your import closure, and test what a reasoner infers with and without FBC.

## What banks must build

Everything that makes workout operational is outside FIBO:

- **NPE status and lifecycle.** Performing, forborne, non-performing, cure and exit states, with days-past-due buckets and unlikeliness-to-pay triggers. The EBA sample segments early arrears (1–90 days), late arrears (90–180) and debt recovery (over 180, including legal cases).
- **Workout strategies and decisions.** Forbearance measures, restructuring, consensual sale, enforcement, the NPV comparison of options the EBA expects (para. 143), and the approval trail.
- **Collateral catalogue and operations.** A multi-facet taxonomy (asset class, legal form, liquidity, jurisdiction), haircuts, loan-to-value, revaluation cycles, substitution, release and concentration. EBA para. 227 expects collateral databases with "sufficient depth and breadth" to support monitoring and reporting.
- **Perfection and priority.** Registrations, their expiry and renewal, competing claims, and the recovery waterfall. Under UCC § 9-515, a US financing statement lapses after five years unless continued in the six-month window before lapse. Once lapsed, the interest is deemed never perfected against a purchaser for value. FIBO has nothing that would let you reason about that.
- **Write-off, impairment and recoveries**, including post-write-off recoveries and their accounting links.

## How to bind to FIBO without getting locked in

We recommend three layers:

1. **Reuse.** Reference the FIBO foundations and the specific classes in the table above. Do not edit them.
2. **Map.** Keep the bank's own codes (collateral types, lien ranks, status codes) as its own individuals or SKOS concept schemes. Link them to FIBO concepts with explicit mapping statements. Do not declare them as subclasses of FIBO classes. Use SKOS for the collateral catalogue, because a real taxonomy needs several facets, not one class tree. Express lien rank as a bank-owned ordinal, not by extending FIBO's two-value classifier.
3. **Own.** Put the workout lifecycle, strategies, collateral operations, perfection and waterfall in a namespace the bank controls and versions.

Write cross-layer links out explicitly rather than relying on a reasoner to infer them. FIBO's loan modules include Provisional files and properties with no domain or range. Automated inference over incomplete axioms produces confident errors.

## Governance traps

**Only parts of FIBO are OMG standards, and LOAN is not one of them.** OMG's finance catalogue lists four formal FIBO specifications: Business Entities 1.1 (January 2018), Financial Business and Commerce 1.0 (July 2017), Foundations 1.2 (December 2017) and Indices and Indicators 1.0 (July 2017). The LOAN domain, where `LoanEvents.rdf` sits, is published through EDM Council's GitHub releases, not as an OMG specification.

**Maturity is uneven.** Across the repository, ontology files declare 157 `Release`, 36 `Provisional` and 4 `Informative` maturity levels. Treat Provisional content as unstable.

**The standards bodies are now one organisation.** EDM Association (formerly EDM Council) completed its acquisition of the Object Management Group's assets on 1 October 2025. The group that publishes FIBO and the group that standardised parts of it are now the same. Moving to another OMG specification therefore does not spread governance risk.

**The licence is permissive.** The repository's licence is MIT, copyright 2020 Enterprise Data Management Council. You may use, modify and redistribute it, including in proprietary models, as long as you keep the copyright and permission notice. Licensing is not what blocks a bank. Model coverage and change management are.

**The obvious alternative does not cover this domain either.** FINOS's Common Domain Model states its scope as OTC derivatives, cash securities, securities financing and commodities. Its collateral work centres on eligibility schedules and margin workflows. It is worth evaluating for trading-side collateral, not for loan workout.

## Our view

Asking "can we use FIBO for our NPL workout ontology?" sets the wrong test. FIBO is worth using for shared foundations: parties, contracts, jurisdictions, and a few collateral and lien anchors that let the workout model talk to the rest of the bank's data. Everything that drives recovery value is outside it, and the ontology's own stub says so. Treat FIBO as an external vocabulary you map to, pin a commit, and put your modelling effort into the lifecycle, collateral operations and perfection layer. That layer is where supervisors look and where money is recovered.

Two practical rules. Never let a FIBO class be the parent of a class your workflows depend on. And re-run a definition-level check, not a keyword count, every time you upgrade the FIBO release you pin.

## FAQ

### Does FIBO include an ontology for non-performing loans or loan workout?
No. As of commit 9a7b90c (October 2026), its only default-handling class, `LoanDefaultProceeding`, has a definition that begins "[no definition]" and calls for subject-matter experts and a process model. Terms such as workout, write-off, repossession and perfection do not appear in any of its 295 ontology files.

### Which FIBO classes are safe for a bank collateral model?
Use the foundations (parties, agreements, jurisdictions) plus `Collateral`, `CollateralValueAsOfDate`, `SecuredLoan`, `LegalProceeding`, `CourtJudgment` and `Servicer` as reference anchors. Do not rely on `PhysicalCollateral`/`NonPhysicalCollateral` as your taxonomy, or on `LenderLienPosition` for ranking. They are too coarse.

### Can FIBO's CreditEvent classes represent bank default status?
Not directly. They model bond and derivative-style credit events such as failure to pay, repudiation, moratorium and obligation acceleration. Bank NPE status turns on days past due, unlikeliness to pay, forbearance and cure, and needs its own state model.

### Is the FIBO LOAN domain an OMG standard?
No. OMG lists four formal FIBO specifications, all from 2017–2018: Business Entities, Financial Business and Commerce, Foundations, and Indices and Indicators. LOAN is distributed through EDM Council's GitHub releases.

### Can a bank build a proprietary ontology on FIBO?
Yes. FIBO is MIT-licensed, which permits modification and redistribution, including in proprietary work, as long as the copyright and licence notice is kept.

### Should bank classes subclass FIBO classes?
We advise against it for anything workflow-critical. Keep bank codes in your own namespace or SKOS schemes, map them to FIBO explicitly, and pin the FIBO commit you depend on. That way upstream changes cannot silently change your inferences.
