---
title: "Executive Order 14409 and the Banks: A 30-Day Window, a Treasury Clearinghouse and a Criminal-Law Edge for AI Agents"
date: 2026-12-23
lang: en
zh_slug: june-2-ai-executive-order-banking-impact
description: "EO 14409 asks frontier labs for voluntary 30-day pre-release access, builds a Treasury-led vulnerability clearinghouse and targets AI-agent intrusions under federal criminal law. What it means for bank cyber, vendor and agent controls."
tags: ["AI governance", "Bank regulation", "AI agents", "Cybersecurity", "Frontier models"]
schema_type: Article
author: "Chao Pih"
references:
  - title: "Executive Order 14409: Promoting Advanced Artificial Intelligence Innovation and Security"
    url: "https://www.whitehouse.gov/presidential-actions/2026/06/promoting-advanced-artificial-intelligence-innovation-and-security/"
    source: "The White House, 2026-06-02"
  - title: "Oversight by Invitation: Trump's AI Security Order Returns, Sixty Days Lighter"
    url: "https://www.joneswalker.com/en/insights/blogs/ai-law-blog/oversight-by-invitation-trumps-ai-security-order-returns-sixty-days-lighter.html"
    source: "Jones Walker LLP, 2026-06-03"
  - title: "Trump delays AI security executive order, saying language 'could have been a blocker'"
    url: "https://techcrunch.com/2026/05/21/trump-delays-ai-security-executive-order-i-dont-want-to-get-in-the-way-of-that-leading/"
    source: "TechCrunch, 2026-05-21"
  - title: "Treasury Secretary and Federal Reserve Chair Warn Bank CEOs About Cybersecurity Risks Posed by Anthropic's New AI Model"
    url: "https://www.sullcrom.com/insights/memo/2026/April/Treasury-Secretary-Federal-Reserve-Chair-Warn-Bank-CEOs-About-Cybersecurity-Risks-Posed-Anthropics-New-AI-Model"
    source: "Sullivan & Cromwell, 2026-04-15"
  - title: "White House Launches Gold Eagle Initiative for Unprecedented Cybersecurity Vulnerability Coordination"
    url: "https://www.whitehouse.gov/releases/2026/07/white-house-launches-gold-eagle-initiative-for-unprecedented-cybersecurity-vulnerability-coordination/"
    source: "The White House, 2026-07-14"
  - title: "The catch in Trump's new bank cybersecurity hub"
    url: "https://www.americanbanker.com/news/the-catch-in-trumps-new-bank-cybersecurity-hub"
    source: "American Banker, 2026-07-16"
  - title: "Executive Order 14409 Explained: AI Cybersecurity Directives, Deadlines and What Has Happened Since"
    url: "https://www.ai-governance-jobs.com/grc-careers-insights/executive-order-14409-ai-cybersecurity/"
    source: "GRC Careers, 2026-12-13"
  - title: "Request for Information Regarding Information Technology Exams"
    url: "https://www.federalregister.gov/documents/2026/12/01/2026-24372/request-for-information-regarding-information-technology-exams"
    source: "FDIC / Federal Register, 2026-12-01"
  - title: "Bessent says banks are fortified against AI cyber attacks"
    url: "https://www.americanbanker.com/news/bessent-says-banks-are-fortified-against-ai-cyber-attacks"
    source: "American Banker, 2026-12-16"
  - title: "Response to Request for Information Regarding Artificial Intelligence Risks and Modernization in Financial Services"
    url: "https://www.aba.com/-/media/documents/letters-to-congress-and-regulators/ltrhfsc20260814.pdf"
    source: "American Bankers Association, 2026-08-14"
---

**Bottom line:** Executive Order 14409 is a cybersecurity order, not an AI licensing regime, and banks should read it that way. **Its frontier-model review is voluntary and capped at 30 days, so it gives banks no assurance about the models they buy.** **The parts that bite are elsewhere: a Treasury-led vulnerability clearinghouse that will accelerate the patch cycle, and a federal enforcement priority aimed squarely at AI agents that access systems without authorization.** Banks that treat the order as "a lab problem" will miss both.

*As of December 2026*

**Key points up front:** the 30-day window is a negotiated number, not a safety standard; **Gold Eagle, the clearinghouse, has been live since July 14, 2026, and sits awkwardly next to Treasury's promise that bank scan results stay private**; and **Section 4 turns an agent's permission boundary into a legal boundary**.

## What the order actually says

President Trump signed *Promoting Advanced Artificial Intelligence Innovation and Security* on June 2, 2026. It became Executive Order 14409 and runs five short sections. Three matter to a bank.

**Section 2** gives federal bodies 30 or 60 days to harden government systems. For the private sector, two clauses stand out. Section 2(c)(iii) tells CISA to "facilitate access to cybersecurity tools and services including, where appropriate, covered frontier models" for "operators of critical infrastructure such as rural hospitals, community banks, and local utilities." Section 2(d) tells the Secretary of the Treasury to form an "AI cybersecurity clearinghouse, in voluntary collaboration with the AI industry and operators of critical infrastructure" that coordinates scanning, validates vulnerabilities and prioritizes patch distribution.

**Section 3** is the frontier-model piece. Within 60 days, Treasury, the NSA (via the Department of War) and CISA were to build a *classified* benchmarking process for models' cyber capabilities and set the threshold for a "covered frontier model." The NSA Director makes the designation. Developers may then give the government access to covered models "for a period of up to 30 days before they plan to release such models to other trusted partners." Section 3(c) closes the door on anything stronger: nothing in the section authorizes "a mandatory governmental licensing, preclearance, or permitting requirement."

**Section 4** directs the Attorney General to prioritize enforcement of 18 U.S.C. 1028 (identity fraud), 1030 (the Computer Fraud and Abuse Act) and 1343 (wire fraud) against anyone who uses AI to access or damage a computer without authorization, "including employing AI agents to unlawfully access data or information."

## Why 30 days, and why it matters less than it looks

The number is political. A draft circulated in May was pulled hours before its signing. TechCrunch, citing CNN, reported that a key sticking point was a proposed requirement to share advanced models with the government "between 14 and 90 days ahead of launch," and quoted the President: "I don't want to do anything that's going to get in the way of that leading." The signed text keeps the structure and settles on "up to 30."

Jones Walker's analysis is the sharpest reading of what that compression means: "If the review window were performing meaningful safety work, cutting it by two-thirds would be a real concession of that work." The firm also points out two softer edges. The clock starts at release "to other trusted partners," an undefined group the developer largely controls. And the developers most likely to volunteer are the ones already running internal safety evaluations.

For a bank, the practical consequence is simple. **A model's participation in the Section 3 window is not a control you can rely on.** The benchmark is classified, the threshold is not public, and the GRC Careers tracker found no public record of either the benchmark or the voluntary framework as of December 8, 2026, more than four months after the 60-day deadline of August 1. Your third-party risk file cannot cite something you cannot see.

## The trigger was a bank-sector scare

This order did not come out of nowhere, and the banking link is direct. On April 7, 2026, Anthropic announced Claude Mythos Preview and said it had found zero-day vulnerabilities "in every major operating system and every major web browser." The same day, Treasury Secretary Scott Bessent and Fed Chair Jerome Powell convened a closed-door meeting with the CEOs of some of the largest US banks on the cyber risk, as Sullivan & Cromwell's memo records. Anthropic held Mythos back from general release and distributed it through Project Glasswing, initially to about 40 organizations. On the day EO 14409 was signed, Jones Walker notes, Anthropic expanded that program to roughly 150 more organizations in more than fifteen countries.

That sequence explains the order's shape. Washington's first instinct was not to regulate the model but to get defenders patched before attackers caught up. Banks were the first sector called in, which is why Treasury, not Commerce, ended up running the clearinghouse.

## Gold Eagle: useful, fast and legally untidy

The clearinghouse exists. The White House announced it as "Gold Eagle" on July 14, 2026, run by the White House, Treasury, DHS through CISA and the Department of War. The release said it "has already begun to intake and prioritize identified cybersecurity vulnerabilities from across industries and sectors." Bessent's statement in it was explicitly about "our financial institutions."

There is a catch, and American Banker named it two days later. Gold Eagle's mandate is to coordinate and share vulnerability findings across government. That sits awkwardly against Treasury's existing promise that banks' scan results stay private and away from regulators. Avi Gesser of Debevoise & Plimpton put the risk plainly: sharing highly sensitive vulnerabilities "without knowing exactly who is going to get access to that data, and what it can be used for."

Our reading: participation is voluntary in law but will not stay voluntary in practice. Once examiners know a clearinghouse exists and that a known-exploited vulnerability was in it, "we did not subscribe" will be a weak answer in a post-incident review.

## Section 4 is the clause your agent program should read

Most commentary treats Section 4 as boilerplate. It is the only part of the order that points outward at private conduct, and it names AI agents. Jones Walker flags the mechanism that should worry banks running agents: an autonomous agent "that exceeds its authorization profile, calling a third-party API beyond its license or reaching data it was never scoped to touch, can wander into the same statutory territory at machine speed." CFAA liability still turns on intent, and the Supreme Court's *Van Buren* decision narrowed "exceeds authorized access," so accidental drift is unlikely to become a prosecution. But a federal enforcement priority changes how a bank's own permissions look in a dispute, a regulatory inquiry or a counterparty claim.

Two exposures follow. First, **outbound**: your agents touching other firms' systems, such as screen-scraping a counterparty portal, calling an aggregator API beyond contract terms or pulling data from a public court registry at volume during NPL workout. Second, **inbound**: other firms' agents touching yours. Many large banks already refuse to let arbitrary outside agents authenticate. Section 4 gives a bank one more argument when it refuses access: a stated federal priority against unauthorized agent access. We covered the shutdown side of this in [Can banks stop their AI agents?](/en/articles/can-banks-stop-their-ai-agents) and the payments liability side in [Who pays when AI agents move money?](/en/articles/who-pays-when-ai-agents-move-money).

## The order at a glance, for a bank

| Provision | Who must act | Federal deadline | Binding on banks? | Status we could verify (Dec 2026) | What it changes for a bank |
|---|---|---|---|---|---|
| Sec. 2(c) CISA directives and tool access | DHS/CISA | July 2, 2026 | No (federal agencies) | BOD 26-04 issued June 10, 2026 for federal systems | Community banks may get access to AI defensive tools, "where appropriate" |
| Sec. 2(d) AI cybersecurity clearinghouse | Treasury with NSA, CISA | July 2, 2026 | No, voluntary collaboration | Gold Eagle announced July 14, 2026 | Faster, centrally prioritized patch flow; data-sharing questions |
| Sec. 3(a) classified cyber benchmark | Treasury, NSA, CISA | Aug. 1, 2026 | No | No public record found | Nothing a bank can cite in vendor due diligence |
| Sec. 3(b) voluntary 30-day access | Developers, if they opt in | Aug. 1, 2026 (design) | No | No public record of the framework | No assurance about purchased models |
| Sec. 3(c) no licensing | n/a | n/a | n/a | In force | Rules out a federal "FDA for AI" under this order |
| Sec. 4 criminal enforcement priority | Attorney General | None | Applies to everyone via existing law | No public action found | Agent permission scope becomes a legal artifact |

Status column draws on the White House, CISA and GRC Careers' December 8, 2026 review.

## Supervisors are already moving the same direction

The order binds agencies, not banks, but bank supervisors are importing its logic. On December 1, 2026, the FDIC published a request for information on IT examinations, with comments due January 15, 2027. It says frontier models and agentic systems introduce "rapid vulnerability discovery, automated exploitation, and more convincing social engineering," and asks directly how examiners should evaluate whether institutions "strike the appropriate balance between speed and caution when patching the increasing number of vulnerabilities uncovered through frontier SI." It also asks how to judge compensating controls "when exploit activity precedes availability of patches from third-party service providers."

That question is the operational heart of EO 14409 for banks. A clearinghouse that finds more vulnerabilities faster is only as good as a core processor's patch cadence. Most community banks do not control that cadence. The ABA made the same point in an August letter to the House Financial Services Committee, asking that the process "focus on core service providers that deliver essential back-end infrastructure for banks."

Meanwhile, Treasury's public line has softened. On December 16, 2026, Bessent said the financial industry "is the most secure industry of any industry because they are used to the cyber attacks." Banks should not mistake reassurance for a lowered bar. The FDIC RFI was published two weeks earlier.

## Our view

EO 14409 gets the diagnosis right and the instrument half right. The diagnosis is that frontier models compress the time between a vulnerability existing and it being exploited, and that the financial sector is a priority target. The good instrument is Gold Eagle, because faster, deduplicated vulnerability intelligence helps defenders who cannot afford their own frontier-model red team. The weak instrument is the 30-day window. It is voluntary, opaque and keyed to a release event the developer defines, so it says almost nothing to the downstream bank.

Our judgment is that banks should treat the order as three signals rather than three rules. Patch cycles will get shorter whether or not you join Gold Eagle. Examiners will ask about exploit-before-patch scenarios with your core providers. And unauthorized agent access, in both directions, now has a federal enforcement label on it. None of that requires waiting for the classified benchmark to surface.

We also think the concentration problem is underpriced. The same handful of frontier labs supply the defensive models the order wants to push to community banks and the offensive capability it worries about. That is a common-mode dependency of the kind we described in [Bank AI provider concentration](/en/articles/bank-ai-provider-concentration-common-mode-risk).

## What banks should do

1. **Decide on Gold Eagle deliberately.** Get counsel to write down what you would share, with whom it may flow, and how that interacts with confidential supervisory information. Then decide. A documented "not yet, because" beats drift.
2. **Re-baseline patch SLAs against the exploit-before-patch case.** For each critical vendor, record the contractual patch window and the compensating controls you would use before a patch exists. This is what FDIC question 10 asks.
3. **Inventory every agent that touches a system you do not own.** For each one, record the legal basis for access (contract, terms of service, public right) and the scope enforced technically, not just in policy.
4. **Set an inbound-agent policy.** Define which external agents may authenticate, under what credentials and logging, and how you will refuse the rest.
5. **Do not cite Section 3 in vendor due diligence.** Ask model vendors for their own pre-release testing evidence and incident history instead.
6. **Comment on the FDIC RFI by January 15, 2027,** especially on third-party patch dependency. It is the cheapest way to shape how this order lands in exams.

## FAQ

### Does Executive Order 14409 require banks to do anything?

No. The order directs federal agencies and officials, and Section 5(c) says it creates no enforceable rights. It reaches banks indirectly, through voluntary participation in the Gold Eagle clearinghouse, through tools CISA may offer community banks, and through existing criminal law that Section 4 asks the Justice Department to prioritize.

### What is a "covered frontier model" under EO 14409?

It is a model whose advanced cyber capabilities cross a threshold set by a classified benchmarking process, with the designation made by the NSA Director. The threshold is not public. Developers of such models may voluntarily give the government up to 30 days of access before releasing them to "other trusted partners."

### Why was the review window cut from 90 days to 30?

A May 2026 draft that reportedly contemplated a window of between 14 and 90 days was withdrawn hours before signing, with the President saying he did not want to impede US leadership. The signed June 2 order set "up to 30" days. Analysts such as Jones Walker read the cut as a sign the window was treated as a competitiveness cost rather than a core safeguard.

### What is Gold Eagle and should my bank join?

Gold Eagle is the AI cybersecurity clearinghouse created under Section 2(d), announced on July 14, 2026 and run with Treasury, CISA and the Department of War. It ingests, validates and prioritizes vulnerabilities and coordinates patches. Participation is voluntary; banks should weigh faster vulnerability intelligence against open questions about who can access shared findings.

### How does Section 4 affect banks using AI agents?

Section 4 makes it a federal priority to enforce the Computer Fraud and Abuse Act, wire fraud and identity fraud statutes against unauthorized access using AI, explicitly including AI agents. Banks should treat each agent's technical permission scope as a legal boundary, both for their own agents reaching outside systems and for external agents trying to reach in.
