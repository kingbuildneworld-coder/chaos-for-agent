---
title: "What Kind of Forward Deployed Engineer Does a Bank's NPL Workout Unit Need?"
date: 2026-12-23
lang: en
zh_slug: fde-bank-asset-preservation
description: "Forward deployed engineers, Palantir's model now copied by OpenAI, Anthropic and AWS, are being sold to banks. For NPL workout they only work if they combine engineering, workout practice and audit discipline, and if the bank owns what they build."
tags: ["NPL workout", "AI agents", "Operating model", "AI governance", "Vendor management"]
schema_type: Article
author: "Chao Pih"
references:
  - title: "What are Forward Deployed Engineers, and why are they so in demand?"
    url: "https://newsletter.pragmaticengineer.com/p/forward-deployed-engineers"
    source: "The Pragmatic Engineer, 12 August 2025"
  - title: "What Is Forward-Deployed Engineering?"
    url: "https://www.idc.com/resource-center/definitions/what-is-forward-deployed-engineering"
    source: "IDC, 5 November 2026"
  - title: "AWS, Anthropic race to deploy specialized engineers to prove AI payoff"
    url: "https://www.cnbc.com/2026/10/15/aws-anthropic-racing-to-deploy-army-of-specialized-ai-engineers.html"
    source: "CNBC, 15 October 2026"
  - title: "What FDE means at OpenAI"
    url: "https://openai.com/index/forward-deployed-engineering-means"
    source: "OpenAI, 22 October 2026"
  - title: "FDE openings over time: OpenAI, Palantir and Anthropic"
    url: "https://joinplank.com/research/fde-openings"
    source: "Plank Research, 16 December 2026"
---

**Bottom line:** Forward deployed engineers (FDEs), the embedded-engineer model Palantir built and AI labs copied in 2025–2026, are now being offered to banks as the way to turn AI pilots into production. In NPL workout they can help, because the binding constraint is not the model but undigitised processes and scattered evidence. But the useful FDE for workout is a rare combination of engineer, workout practitioner and auditor, and the bank must own what gets built, or it will rent its own process back from a vendor.

*As of December 2026*

The short version: **An FDE is an engineer embedded with a customer who works backwards from a business outcome; IDC notes the label "has outrun a single working definition".** **Demand exploded in 2026: Lightcast counted more than 7,300 US FDE postings in the first nine months, against fewer than 200 in 2023, according to CNBC.** **In workout, the first job is digitising cases and evidence, not building agents.** **Banks should contract for transferred capability and owned artefacts, not for headcount on site.**

## What an FDE is, and is not

The Pragmatic Engineer describes an FDE as a software engineer who alternates between being embedded with customer teams and working with core product engineering. Palantir shaped the role more than any other company; until 2016, by the newsletter's account, it had more FDEs (internally "Deltas") than software engineers. IDC's definition is similar: provider-employed engineers placed inside client teams to design, build, customise, integrate and deploy solutions in production, working backward from a defined business outcome.

What distinguishes an FDE from a contractor or a consultant is the feedback loop. A contractor builds what the client specifies. A consultant recommends. An FDE builds against an outcome, and what they learn flows back into the provider's product. OpenAI's own description, published in October 2026, puts it bluntly: if its FDE team makes itself obsolete every couple of months as the product absorbs what they built, it is doing its job.

## Why the model is spreading now

The numbers show a market in a hurry. CNBC reported in October 2026 that US FDE postings exceeded 7,300 in the first nine months of the year, up from fewer than 200 in 2023, citing Lightcast; that AWS had committed $1 billion to its forward deployed initiative; and that Anthropic planned to train 10,000 FDEs by the end of 2027. Plank Research counted 191 open FDE-type roles at OpenAI, Palantir and Anthropic combined on 16 December 2026, up 2.8 times in a year. IDC reports that AWS, Microsoft, OpenAI, Anthropic, Google Cloud and Salesforce each committed capital within one year to embed engineers with customers.

The driver is the gap between pilot and production. Models are general; enterprise processes, data and systems are specific. Someone has to connect them. Vendors have concluded that the someone should be theirs.

## Why NPL workout is a natural, and difficult, FDE target

NPL workout has three features that suit embedded engineering. Cases are few, large and individual: a bank's corporate workout book may hold hundreds of cases, each with its own collateral, guarantors, litigation and negotiation history. Evidence is scattered across email, shared drives, core systems, court portals and paper. And the work combines judgement with large amounts of mechanical assembly: chasing documents, building chronologies, drafting filings.

It also has features that make FDE work hard:

- **Data is not online.** Much of the case history lives in officers' files and heads. An FDE who arrives to build an agent spends the first months building the case record the agent needs.
- **Every output must survive audit.** Recovery decisions, write-offs and sales are examined by internal audit and supervisors. An FDE culture of "ship fast, iterate" collides with evidence and approval requirements.
- **Legacy integration is slow.** Workout systems are often older and less documented than front-office systems.
- **Incentives are unclear.** Workout officers are measured on recoveries, not on helping engineers. Without management backing, FDEs get polite meetings and no access.

## The capability profile

| Capability | What it means in workout | Why it matters |
|---|---|---|
| Engineering | Agent and harness development, data pipelines, document extraction, integration with case and core systems | Builds the system |
| Workout practice | Arrears-to-recovery lifecycle, collateral and guarantee law, enforcement procedures, sale and write-off rules | Knows what "correct" looks like |
| Evidence and audit discipline | Provenance on every fact, reproducible outputs, approval trails | Makes outputs usable in governance |
| Model risk literacy | Evaluation sets, change control, validation evidence | Gets the system through model risk review |
| Facilitation | Working with officers, legal and risk; translating between them | Gets access and adoption |

Few people have all five. In practice the FDE is a small pod: an engineer with a workout practitioner seconded from the bank, and a risk or audit partner who reviews outputs as they are built.

## Contract for capability, not presence

The commercial risk is that an FDE engagement becomes a long-term dependency. The vendor's engineers learn the bank's process, encode it in the vendor's platform, and the bank can neither maintain nor move it. Some of that is fine; much of the value of an FDE comes from the vendor's product. The question is which artefacts the bank must own.

| Engagement model | Typical deliverable | Who owns process knowledge | Lock-in risk | Fit for workout |
|---|---|---|---|---|
| Traditional outsourcing / body shop | Code to specification | Vendor staff | Medium | Poor: specs are the hard part |
| Management consulting | Recommendations | Shared, decays quickly | Low | Partial: no build |
| Vendor FDE, vendor-owned artefacts | Working system on vendor platform | Vendor | High | Fast start, costly exit |
| Vendor FDE with transfer clauses | Working system plus bank-owned evaluation sets, data models, rules and runbooks | Bank | Moderate | Best balance |
| In-house FDE team | Working system | Bank | Low | Best long-term; slow to staff |

## A 90-day pilot plan (illustrative)

A realistic first engagement is narrow. The plan below is our illustration, not a vendor's offer.

**Days 1–30: map and digitise.** The pod picks one case type, for example secured corporate loans in enforcement, and 30 to 50 closed cases. It maps the steps officers actually take, the documents they collect and where each comes from. It builds a structured case record for the sample, with provenance on every fact, and agrees with the workout head what "done well" means for each step.

**Days 31–60: build the evaluation set and the harness.** From the closed cases the pod writes test tasks with known-correct outcomes: assemble the evidence pack, draft the chronology, flag missing documents. It builds a harness that validates every tool call and output against the bank's rules and logs every step. The first agent runs only against this test set.

**Days 61–90: shadow live cases.** The agent runs alongside officers on new cases without acting on its own. Officers mark every output as used, corrected or discarded. The pod tracks time saved, errors caught and errors introduced, and the risk reviewer checks whether outputs would survive audit.

At day 90 the bank decides on evidence, not enthusiasm: expand to more case types, fix and repeat, or stop. Whatever the decision, the case records, evaluation set, rules and logs stay with the bank.

## Our view

The FDE model is right about one thing that banks often get wrong: AI value in workout comes from working inside the process, not from buying a product and hoping officers use it. It is wrong, or at least incomplete, about another: in a regulated function, the process knowledge that FDEs extract is itself a controlled asset. Rules, evidence standards, evaluation sets and decision points should live in the bank's own repositories, under its own change control, whatever platform executes them.

I would sequence any engagement the same way we recommend sequencing workout AI generally: digitise cases and evidence first, build the harness and evaluation set second, and only then consider model customisation. Our pieces on [fine-tuning versus harness work](/en/articles/fine-tune-or-harness-npl-workout-agent) and the [event-driven NPL workout agent](/en/articles/bank-npl-workout-superagent-blueprint) set out that order.

The hiring numbers also carry a warning. When everyone is buying the same scarce skill, quality varies. IDC's observation that the label no longer tells a buyer what they are getting should be read as advice: interview the people, not the brand.

## What banks should do

1. **Define the outcome before the engagement:** for example, cut the time to assemble an enforcement application from weeks to days, with an audit-ready evidence pack.
2. **Staff a joint pod:** vendor engineer, seconded workout officer and a risk or audit reviewer from day one.
3. **Make digitisation the first milestone:** a structured case record with provenance for a pilot portfolio.
4. **Write ownership into the contract:** the bank owns evaluation sets, data models, rule definitions, prompts and runbooks, in its own repositories.
5. **Put FDE output through model risk and change control** from the first release, not at the end.
6. **Plan the exit:** require documentation and knowledge transfer so that an in-house team can run and change the system.

## FAQ

### What is a forward deployed engineer?
A forward deployed engineer is a software engineer employed by a technology provider who works embedded with a customer to build and deploy solutions that achieve a defined business outcome, feeding lessons back into the provider's product. The model originated at Palantir and has been adopted by OpenAI, Anthropic, AWS and others.

### How fast is demand for FDEs growing?
CNBC, citing Lightcast, reported that US job postings for forward deployed engineers exceeded 7,300 in the first nine months of 2026, compared with fewer than 200 in 2023. Plank Research counted 191 FDE-type openings at OpenAI, Palantir and Anthropic combined in mid-December 2026.

### Why would a bank's NPL workout unit need FDEs?
Because the main obstacle to AI in workout is not model capability but scattered evidence, undigitised case histories and legacy systems. Embedded engineers who work inside the process can build the case records, harnesses and tools that make AI usable there.

### What skills should a workout FDE team have?
Engineering, workout practice, evidence and audit discipline, model risk literacy and facilitation. Few individuals have all of them, so the practical unit is a joint pod of a vendor engineer, a bank workout officer and a risk or audit reviewer.

### How can banks avoid lock-in with FDE vendors?
By contracting for bank ownership of evaluation sets, data models, rules, prompts and runbooks, keeping them in bank repositories under bank change control, and requiring documentation and knowledge transfer for an eventual in-house team.

### How should success of an FDE pilot in workout be measured?
By outcomes on real cases, not by demos: time to assemble evidence packs and filings, errors caught and introduced, the share of agent outputs officers use without correction, and whether outputs pass internal audit review. Each measure should be compared with a baseline taken from closed cases before the pilot started.
