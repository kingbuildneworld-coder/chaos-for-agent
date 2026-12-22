---
title: "Who Pays When an AI Agent Moves the Money? Banks Wrote the Contracts Before the Law Was Settled"
date: 2026-12-23
lang: en
zh_slug: agentic-payments-who-is-liable
description: "US banks now tell customers they own whatever their AI agents do, but Regulation E, card network rules and missing evidence make that allocation fragile. Where liability really sits, and what banks should build instead."
tags: ["Agentic payments", "AI agents", "Regulation E", "Liability", "Consumer protection", "Banking risk"]
schema_type: Article
author: "Chao Pih"
references:
  - title: "Who's responsible for what an AI agent does with your money? No one's sure (The Verge, via wpnews)"
    url: "https://wpnews.pro/news/whos-responsible-for-what-an-ai-agent-does-with-your-money-no-ones-sure"
    source: "The Verge (republished by wpnews), 17 Dec 2026"
  - title: "More banks say customers using AI agents are on their own — even if they get hacked"
    url: "https://techcrunch.com/2026/11/18/more-banks-says-customers-using-ai-agents-are-on-their-own-even-if-they-get-hacked/"
    source: "TechCrunch, 18 Nov 2026"
  - title: "Banks Are Changing Their Terms of Service to Ban AI Agents — and Make You Responsible if They Go Rogue"
    url: "https://money.com/bank-ai-agent-policies-liability/"
    source: "Money, 16 Dec 2026"
  - title: "§ 1005.6 Liability of consumer for unauthorized transfers (Regulation E)"
    url: "https://www.consumerfinance.gov/rules-policy/regulations/1005/6/"
    source: "Consumer Financial Protection Bureau, current regulation"
  - title: "When AI Makes Payments: Understanding Regulation E Exposure for Credit Unions"
    url: "https://www.americascreditunions.org/blogs/compliance/when-ai-makes-payments-understanding-regulation-e-exposure-credit-unions"
    source: "America's Credit Unions, 5 Nov 2026"
  - title: "ACU Urges CFPB to Clarify Issue Around AI Agents"
    url: "https://thecudaily.com/dcuc-welcomes-reduced-operating-fee-renews-call-for-longer-exam-cycles-for-some-cus"
    source: "Credit Union Daily, 18 Dec 2026"
  - title: "Principles for AI Agents Accessing Customers' Bank Accounts"
    url: "https://bpi.com/principles-for-ai-agents-accessing-customers-bank-accounts/"
    source: "Bank Policy Institute, 8 Dec 2026"
  - title: "When the Customer Is a Bot: Managing Legal Risk as AI Agents Act for Consumers"
    url: "https://www.mcguirewoods.com/client-resources/alerts/2026/12/when-the-customer-is-a-bot-managing-legal-risk-as-ai-agents-act-for-consumers/"
    source: "McGuireWoods, 22 Dec 2026"
  - title: "Banking at the Speed of Trust (Agentic Banking)"
    url: "https://www.jpmorgan.com/payments/newsroom/agentic-banking-ai-agents-trust"
    source: "J.P. Morgan Payments, 9 Dec 2026"
  - title: "Visa Core Rules and Visa Product and Service Rules (Section 4.1.23, Agentic Platform Requirements)"
    url: "https://usa.visa.com/dam/VCOM/download/about-visa/visa-rules-public.pdf"
    source: "Visa, edition of 24 Oct 2026"
---

**Bottom line:** Over the past three months the largest US banks have rewritten their online-banking contracts to say that whatever a customer's AI agent does is the customer's responsibility. That allocation is weaker than it looks. Federal payment law cannot be waived by contract, nobody has decided whether a credential-holding agent counts as someone the customer "furnished" access to, and the evidence needed to settle a dispute usually sits with the AI provider, not the bank. Liability will end up following the channel: agents that log in with a customer's password will keep producing disputes nobody can resolve cleanly, while agents with their own credentials, explicit mandates and auditable records give every party a defensible position.

*As of December 2026.*

## What the banks changed, and how fast

The rewrite happened in roughly ten weeks. According to TechCrunch, JPMorgan and Bank of America announced policies in October, and Citi changed its Online User Agreement in mid-November. Citi told TechCrunch that customers "who choose to grant account access to third-party AI agents are responsible for activities conducted through those agents." Citizens emailed customers with a similar warning.

The details differ in ways that matter:

- **Citi** goes furthest. It treats agent actions as authorized by the customer even when credentials leak after being shared, and states that "Citi shall have no responsibility or other obligation to investigate the authority or validity of any such actions" (as quoted by The Verge).
- **PNC**, effective 19 December, says that "subject to applicable law, you're responsible for the activity of any agent you authorize, including transactions it initiates and information it accesses or shares."
- **Bank of America** has an updated agreement effective 25 January that, per Money, puts the customer on the hook "whether or not you authorized such activity or such AI agent acted beyond the scope of access or permissions that you approved."
- **Chase** bars third parties, including agents, from using customer login credentials, but still allows approved connections. **Wells Fargo** and **U.S. Bank** say they can treat an agent's actions as authorized once the customer gives it access, subject to applicable law.

The recurring qualifier, "subject to applicable law," is where the real liability question lives.

## Why the contract does not settle it

### Regulation E cannot be signed away

For consumer electronic fund transfers (debit cards, ACH, online transfers), Regulation E sets the consumer's maximum loss on an *unauthorized* transfer: up to $50 if the consumer reports within two business days of learning of a lost or stolen access device, up to $500 if later, and potentially unlimited for transfers after 60 days from the statement that first showed the problem. The CFPB's official interpretation is explicit that "no agreement between the consumer and an institution may impose greater liability on the consumer for an unauthorized transfer than the limits provided in Regulation E," and that consumer negligence cannot be used to increase it.

So a bank cannot contract its way out of Reg E. What it can try to do is win the threshold argument: that the transfer was never "unauthorized" in the first place.

### The "furnished access" exclusion is the battleground

Reg E excludes from "unauthorized" any transfer made by a person to whom the consumer furnished the access device, until the consumer tells the bank that person is no longer authorized. Official commentary makes the consumer fully liable when that person exceeds the authority given. America's Credit Unions points out that Reg E defines "person" to include organizations, so an agent owned by a corporation could fit inside the exclusion.

But the same commentary treats access obtained through fraud as unauthorized, and CFPB guidance treats fraudulently induced credentials the same way. McGuireWoods' 22 December alert puts it plainly: "No regulator or court appears to have addressed which side of this line a credential-holding AI agent falls on, particularly an agent that a fraudster hijacked or manipulated." A prompt-injected agent is the hard case. The customer furnished access, but a third party steered the transfer.

Credit cards run on different rules. Regulation Z caps cardholder liability for unauthorized use at $50 and decides whether someone had "actual, implied, or apparent authority" under state law. A cardholder who hands a card to someone who then exceeds their authority stays liable until they tell the issuer. Card networks have already picked a side for their own rules: Visa's October 2026 rulebook (section 4.1.23.10) states that "a Cardholder is responsible for any actions taken by an Agentic Payment Provider as part of an Agentic Transaction as if the Cardholder initiated the Transaction." It also requires the agent provider to keep an order confirmation available to the cardholder for at least 120 days.

### Authorization is not the only route to bank liability

A Columbia Center for Law and the Economy brief published 21 December argues that even authorized transfers can trigger bank obligations, because banks are also liable for "errors" under the Electronic Fund Transfer Act. Under Reg E's error-resolution clock, an institution generally has 10 business days to investigate, or up to 45 days with provisional credit, as the credit-union trade group's letter to the CFPB noted. A blanket "no obligation to investigate" clause sits awkwardly next to that duty.

## The evidence gap nobody controls

The deeper problem is proof. A bank sees a login, a device fingerprint, a payee and an amount. It does not see what the customer told the agent, how the agent broke the task down, or whether a web page injected instructions halfway through. Arizona State law professor Tracy Pearl told The Verge that without a customer's chat logs, banks "are not equipped to investigate whether an agent's action was authorized and reverse transactions."

The AI providers, meanwhile, have capped their own exposure. OpenAI's terms limit its liability to $100 or the amount the user paid in the previous 12 months; Meta's cap is $250. Walmart's agent terms disclaim responsibility for "out-of-scope or misaligned actions taken by an agent." The result is a three-way standoff in which each party's contract points at another.

America's Credit Unions made this concrete in an eight-page letter to the CFPB on 16 December. It warned that credit unions may not be able to tell an authorized agent from one using stolen credentials or one manipulated by a third party, and that investigators may need instructions, logs and consent records "held by AI providers that credit unions have no legal right to obtain."

## Five proposals on the table

Every party now has a position. They differ mainly in where the default liability lands and who must hold the evidence.

| Approach | Who bears loss when an agent exceeds instructions | Who bears loss when an agent is hijacked or manipulated | Evidence expectation | Status |
|---|---|---|---|---|
| Bank account terms (Citi, PNC, BofA, Wells Fargo) | Customer | Customer (Citi explicitly includes leaked credentials) | Bank disclaims duty to investigate (Citi) | In force or rolling out, Nov 2026–Jan 2027 |
| Regulation E as written | Customer, if access was "furnished" (untested for agents) | Unsettled; fraud-induced access is treated as unauthorized | Bank bears error-investigation duty | In force; no agent-specific guidance |
| Visa network rules (4.1.23) | Cardholder, "as if the Cardholder initiated" | Not addressed separately; normal disputes still apply | Agent provider keeps order confirmation for 120 days | In force, Oct 2026 edition |
| Bank Policy Institute principles | Customer, for authorized agent transactions | AI provider, which should not be able to disclaim liability for unauthorized acts or compromised systems | Protected records of authorizations, instructions and transactions | Proposed standard, 8 Dec 2026 |
| America's Credit Unions request to CFPB | Customer, under a rebuttable presumption for AI-specific credentials | Consumer can rebut by showing fraud | Investigation may rely on AI-specific credentials; missing AI-provider records should not make it unreasonable | Request letter, 16 Dec 2026 |

Two things stand out. First, the Bank Policy Institute does not endorse the most aggressive bank terms: it wants AI providers liable for "acts of AI agents without express customer authorization" and for "compromises of the AI provider's ecosystem." Second, every serious proposal converges on the same mechanism: a credential issued specifically to the agent, which turns an unanswerable question ("did the customer mean this?") into an answerable one ("was this inside the mandate attached to this token?").

## Regulators are asking, not answering

The supervisory response so far is questions. New York's Department of Financial Services issued a request for information on consumer-facing agentic AI on 3 December, covering use cases, data, "agent actions and controls" and cybersecurity, with comments open until 16 February 2027. Federal Reserve Governor Michael Barr said on 16 November that "major banks now report finding AI agents attempting to take actions in retail customer accounts, without the bank being able to verify authenticity, consent, and alignment with customer instructions," and called for "strict authentication, explicit consent verification for specific actions, technical controls limiting agent capabilities." Senator Ruben Gallego asked regulators on 2 December when banks must investigate or reimburse agent-caused losses; at a Senate hearing, the Fed's vice chair for supervision, Michelle Bowman, said she was unsure who would be liable and suggested courts might have to decide (as reported by Money).

Outside the US the picture is similar. The Reserve Bank of Australia's December 2026 issues paper records stakeholder concern that "existing frameworks may not clearly allocate liability" when an agent makes a mistaken or unauthorized payment, but judges formal regulation "premature."

## Our view

**The blanket terms will not hold for the hardest cases.** This is a judgment, not a prediction of any specific ruling. Where an agent was hijacked by a third party, Reg E's treatment of fraud-induced access and its anti-waiver rule give consumers a credible argument, and a bank that has contractually declined to investigate will struggle to show it met its error-resolution duty. Where the agent simply misread a clear instruction, the "furnished access" logic will likely favor the bank. The terms mainly shift the burden of *starting* a dispute, not the final outcome.

**Liability will follow the channel, not the technology.** J.P. Morgan's December paper draws the line: letting an agent read data and letting it move money "are different decisions," and for money movement, "handing over a login does not provide" permission. Its proposed principles allocate "responsibility to the party best able to manage the risk." That principle produces a coherent split: shared passwords leave the customer exposed and the bank unable to verify; a declared agent with scoped credentials makes the provider answerable for staying inside its mandate and the bank answerable for honoring it.

**The evidence standard is the real product.** Whoever defines the minimum "delegation record" (who the agent is, what it was allowed to do, what the customer confirmed, when authority was revoked) will effectively define liability, because disputes will be won by whoever holds that record.

## What banks should do now

1. **Separate read from write.** Offer sanctioned, read-only agent access first. Anthropic's personal finance tool is explicitly "read-only," per TechCrunch.
2. **Issue agent-specific credentials.** Tokens tied to a declared agent, a payee list, amount and time limits, and instant revocation. This is the precondition for the presumption of authorization the credit unions want.
3. **Require a delegation record from providers by contract.** Instructions, confirmations and tool calls for any money-moving action, retained at least as long as dispute windows run.
4. **Keep the error-resolution process intact.** Accept agent disputes, triage them (misinterpretation, scope breach, hijack, bank or merchant error), and use provisional credit where the law requires it. A refusal to investigate is the clause most likely to draw supervisory attention.
5. **Price the residual risk.** Agent-initiated transfers belong in fraud models, loss forecasts and, per Barr's warning about runs that "unfold in minutes," liquidity stress scenarios.

## FAQ

### Is a customer liable if their AI agent makes a payment they did not intend?
Often, but not always. If the customer gave the agent access, US banks' new terms and Regulation E's "furnished access" exclusion point toward customer liability, but no court or regulator has applied that rule to AI agents, and fraud-induced access is treated as unauthorized.

### Can a bank use its terms of service to waive Regulation E protections?
No. Regulation E's official interpretation says no agreement may impose greater liability on a consumer for an unauthorized transfer than the regulation allows. Bank terms that shift agent losses to customers are expressly "subject to applicable law."

### What happens if a hacker hijacks a customer's AI agent?
It is unsettled. Citi's terms treat leaked-credential activity as customer-authorized, but the Bank Policy Institute says AI providers should be liable for compromises of their systems, and Reg E treats access obtained through fraud as unauthorized.

### How do card network rules treat AI agent purchases?
Visa's October 2026 rules make the cardholder responsible for an agent provider's actions "as if the Cardholder initiated the Transaction," while keeping normal dispute rights and requiring a 120-day order confirmation.

### What is the safest way for banks to allow AI agents?
Give agents their own scoped, revocable credentials through approved channels instead of shared passwords, separate read access from money movement, and require providers to keep auditable records of instructions and approvals.

### Has the CFPB issued rules on AI agent payments?
Not as of December 2026. America's Credit Unions asked the CFPB on 16 December to clarify how Regulations E and Z apply to agent-initiated transactions; New York DFS has an open request for information.
