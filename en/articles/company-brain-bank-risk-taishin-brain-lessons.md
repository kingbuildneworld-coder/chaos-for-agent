---
title: "A Company Brain for Risk Control: What Taishin Brain Shows Banks, and Five Lines AI Should Not Cross"
date: 2026-12-23
lang: en
zh_slug: company-brain-bank-risk-control
description: "A 'company brain' turns how a bank actually decides into context people and agents can use. Taishin Bank's in-house AI offers a testable sample: AI does lookup, calculation, checking and writing; every step is measured and reversible; humans decide. Six lessons and five red lines."
tags: ["AI governance", "AI agents", "Credit risk", "Knowledge management", "Taiwan"]
schema_type: Article
author: "Chao Pih"
references:
  - title: "Company Brain: AI will become commonplace, but the way companies operate won't"
    url: "https://be.nttdata.com/insights/blog/company-brain-ai-will-become-commonplace-but-the-way-companies-operate-wont"
    source: "NTT DATA (Pablo Sáez), 2026"
  - title: "Enterprise AI connecting based on Company Brain"
    url: "https://www.samsungsds.com/kr/insights/enterprise-ai-connecting-based-on-company-brain.html"
    source: "Samsung SDS Insights, 2026"
  - title: "2026金融前瞻10年論壇》台新銀行數位科技長李正國：台新腦實際應用 將算力效率作為ESG指標管理"
    url: "https://www.ctee.com.tw/news/20260922700084-439901"
    source: "Commercial Times (Taiwan), 22 September 2026"
  - title: "台新銀行數位科技長李正國：善用AI強化風險控管"
    url: "https://www.ctee.com.tw/news/20261207700291-439901"
    source: "Commercial Times (Taiwan), 7 December 2026"
  - title: "How Taishin Bank used AI to amplify human expertise in credit analysis"
    url: "https://www.moodys.com/web/en/us/insights/banking/how-taishin-bank-used-ai-to-amplify-human-expertise-in-credit-analysis.html"
    source: "Moody's (vendor case study), 18 March 2026"
  - title: "supermemoryai/company-brain"
    url: "https://github.com/supermemoryai/company-brain"
    source: "GitHub"
---

**Bottom line:** A "company brain" is not a smarter model; it is the bank's own way of deciding, made available to people and AI agents as governed context. Taishin Bank in Taiwan offers the most testable banking sample so far: its in-house "Taishin Brain" leaves processes unchanged, hands lookup, calculation, checking and writing to AI, and requires every deployment to be measured and rolled back on its own. For risk control, the lesson to copy is that discipline, not the feature list.

*As of December 2026*

The core points: **Company brain addresses "AI doesn't know how we do things here", which matters more as models become similar.** **Taishin's rule is that each AI insertion can be measured separately and reversed separately.** **Deterministic checks such as accounting identities sit inside the AI flow, and human review stays mandatory at AML and other critical points.** **Vendor-reported efficiency figures are useful signals but not evidence for a risk business case until independently checked.**

## What a company brain is

NTT DATA calls it "operational memory": the processes, rules, policies, decisions, exceptions, experience and historical context that let agents understand "how we do things here", beyond data and semantics. Samsung SDS describes a similar idea as organisational memory infrastructure connecting enterprise AI to that context. Open-source projects, such as supermemory's company-brain repository, implement pieces of it: connectors to work tools, memory, retrieval and permissions.

Three premises explain the interest. Models are converging, so a bank's differentiation shifts to its context. AI tools adopted team by team create context silos, where three assistants give three answers about the same customer. And much of a bank's risk judgement lives in experts' heads, not in policy documents.

## The Taishin sample

Taishin Bank's chief digital officer, Lee Cheng-kuo, described "Taishin Brain" at the Commercial Times' financial outlook forum in September 2026 and again in December. According to those reports:

- **Design principle.** The core is not redesigning existing processes but embedding AI into their most labour-intensive steps, without changing what customers and staff do, by handing "lookup, calculation, checking and writing" to AI, "so that each deployment can be measured separately and rolled back separately."
- **Customer service.** Quality inspection moved from manual sampling to AI review of every call, with people reviewing only cases the AI is unsure about. A knowledge base organises scattered rules into "knowledge cards" for terms, regulations and eligibility questions.
- **Credit.** In personal loans, AI reads income documents and checks the plausibility of figures, and helps identify related parties. In SME lending, AI reads financial statements, maps them to system fields and uses the accounting identity to check that the balance sheet balances, reducing keying errors.
- **Limits.** Under regulatory and risk requirements, human review remains at critical points such as AML and alert accounts. In lending and wealth management, AI "prepares but does not judge".
- **Controls.** Data whitelists, version control of scripts, banned-word and product whitelists, numerical consistency checks, and logging of data, prompts and model versions make each recommendation traceable; when key data is missing or stale, the system blocks rather than answer from old data. In December, Lee added that models, tools and AI agents are registered before use and that "only what can be audited can be accelerated."

Earlier, Taishin's holding company said Taishin Brain started in 2023 as an on-premises, finance-specific language model. A Moody's case study from March 2026, which is a vendor's account, reports that Taishin cut credit report production from 20 hours to 4.

## The four boundaries Taishin drew for itself

| Boundary | Taishin's position (as reported) | Why it matters for risk |
|---|---|---|
| Process change | Do not redesign the process; insert AI into steps | Keeps existing controls intact |
| Decision rights | In lending and wealth, AI prepares, people judge | Accountability stays with licensed staff |
| Critical checkpoints | AML and alert accounts keep human review | Regulatory requirement and fraud exposure |
| Stale or missing data | Block, do not answer | Prevents confident errors from old context |

## Six lessons for bank risk control

**1. Register context silos as a model risk.** If different AI tools give different conclusions about the same customer, the bank has inconsistent decision inputs. That is unexplainable and unrepeatable, which is a model risk finding, not an IT nuisance.

**2. Make "measured separately, reversible separately" an approval condition.** A step whose effect cannot be measured on its own, or which cannot be turned off without stopping the whole process, should not go live. Otherwise the first incident forces a choice between running with a known fault and shutting down a business line. Our [kill-switch analysis](/en/articles/can-banks-stop-their-ai-agents) makes the same point for agents.

**3. Put deterministic checks first.** The accounting identity check is the least sophisticated and most valuable control in the sample. Its correctness does not depend on model probability. Let deterministic rules decide "does this reconcile?", let the model handle "read and fill correctly", and let people decide "should we?".

**4. Distinguish organisational memory from a knowledge base.** A knowledge base holds what is written down: policies and procedures, periodically revised. Organisational memory holds what is used but rarely written: how exceptions are handled, which signals experienced underwriters weight, why past cases were declined. The second is harder to capture and more valuable.

**5. Start capturing experience from exceptions.** Experienced credit officers retire and move. The judgement most at risk of loss is exception handling, so structure that first: the case, the deviation, the reasoning, the outcome.

**6. Put resource use into acceptance criteria.** Taishin reports managing on-premises compute efficiency as an ESG metric. More practically, model validation can include resource consumption per unit of business, which becomes a factor in deciding whether a use case should continue.

## A worked example: an SME credit file (illustrative)

Consider how these lessons combine on one SME loan application. The borrower uploads three years of financial statements and bank statements. The AI reads the statements and maps each line to the bank's spreading template; a deterministic check confirms that assets equal liabilities plus equity for every year and that the statements tie to the bank-statement cash balances within a tolerance. If either check fails, the file stops and goes to an analyst with the break highlighted; the AI does not "fix" the numbers.

Next, the AI retrieves the bank's sector policy and, from the company brain, three past cases with similar profiles, including one that was approved as an exception and later defaulted, with the credit committee's notes on why. It drafts the credit memo, citing each source, and flags that the current case shares the feature that preceded the earlier default.

The analyst reviews, edits and recommends; the approver decides. Every input the AI used, the model version and the prompt are logged with the memo. If the bank later finds that the exception-case retrieval misleads more than it helps, it can switch off that single step and measure the effect, without touching statement reading or the reconciliation checks. That is "measured separately, rolled back separately" in practice.

## Five lines not to automate

The following are our judgements, informed by the sample.

1. **Exception paths.** Exceptions are where the risk is. The AI can surface and document them; a person decides.
2. **Credit and pricing decisions.** AI prepares memos, checks and comparisons; the approval and its accountability stay with authorised staff.
3. **AML dispositions for suspicious activity.** Triage and evidence assembly can be automated; closing or filing decisions keep human review, as Taishin's practice and most regulators require.
4. **Customer suitability.** Whether a product suits a customer is a regulated judgement; Taishin's wealth copilot explicitly does not judge it.
5. **Overrides of deterministic checks.** If a reconciliation fails, the AI must not "explain it away". Only a person with authority can accept a break, and the acceptance must be logged.

## How the approaches compare

| Approach | What it captures | Strength | Weakness |
|---|---|---|---|
| Model fine-tuning on bank data | Patterns in historical text | Fluency in house language | Hard to update; opaque; can encode bad habits |
| Retrieval over policy documents | Written rules | Easy to update and cite | Misses unwritten practice |
| Company brain (governed operational memory) | Rules plus decisions, exceptions and context, with permissions | Shared context for people and agents | Requires curation, ownership and access control |
| Deterministic rules engine | Hard constraints | Predictable and auditable | Cannot read unstructured inputs |

In practice, a sound risk platform combines the last three and uses fine-tuning sparingly.

## Our view

The Taishin sample is valuable because it is modest. It does not claim autonomous underwriting. It claims to remove manual lookup, keying and checking while keeping judgement with people and making every insertion reversible. That is the right ambition for risk control in 2026, and it is achievable for most banks without frontier models or large budgets.

The phrase "company brain" will be sold hard in 2027. Banks should ask vendors three questions: how is context permissioned, so that an agent sees only what its user may see? How is it versioned, so that a decision can be reconstructed with the context that existed at the time? And who owns it, so that the bank's operational memory does not end up as a vendor's asset?

## What banks should do

1. **Map where risk judgement lives:** policies, systems, and people's heads, especially for exceptions.
2. **Adopt the separate-measure, separate-rollback rule** as a condition for every AI insertion.
3. **Embed deterministic checks** (reconciliations, identities, thresholds) in each AI-assisted step.
4. **Register models, tools and agents** before use, and log data, prompt and model versions per output.
5. **Block on missing or stale data** rather than letting AI answer from old context.
6. **Write the five red lines into policy** and test them in audits.

## FAQ

### What is a company brain in banking?
It is governed operational memory: the bank's rules, decisions, exceptions and context made available to staff and AI agents with permissions and versioning. Its purpose is to make AI act consistently with how the bank actually works, not just with general knowledge.

### What is Taishin Brain?
It is Taishin's in-house AI platform, begun in 2023 as an on-premises, finance-specific language model. As described by Taishin Bank's chief digital officer in 2026, it supports customer service and credit processes by handling lookup, calculation, checking and writing, with each deployment measured and reversible.

### Does Taishin let AI approve loans?
No. According to public remarks, in lending and wealth management AI "prepares but does not judge", and human review remains at critical points such as anti-money laundering and alert accounts.

### Why are deterministic checks important in AI workflows?
Because they do not depend on model probability. An accounting identity or reconciliation either holds or not, which makes it a reliable gate in an AI-assisted process and a clear audit point.

### Are vendor-reported efficiency gains reliable?
They are useful indicators but not independent evidence. Figures from vendor case studies or marketing should be validated against the bank's own baseline measurements before being used to justify risk-related investments.
