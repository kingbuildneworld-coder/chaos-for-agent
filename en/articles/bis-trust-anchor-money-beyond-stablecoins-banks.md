---
title: "The Trust Anchor Cannot Be Outsourced: What the BIS Says About Money Beyond Stablecoins, and What Banks Should Build"
date: 2026-12-23
lang: en
zh_slug: bis-anchoring-trust-money-beyond-stablecoins-bank
description: "The BIS argues that stablecoins fall short on singleness, elasticity and integrity, and that tokenisation should be brought into the two-tier system through a unified ledger. For banks, that points to tokenised deposits and interoperability rather than racing to issue stablecoins."
tags: ["Stablecoins", "Tokenisation", "Payments", "Bank strategy", "Central banks"]
schema_type: Article
author: "Chao Pih"
references:
  - title: "III. Anchoring trust in money: innovation beyond stablecoins"
    url: "https://www.bis.org/publications/iii-anchoring-trust-money-innovation-beyond-stablecoins"
    source: "BIS Annual Economic Report 2026, June 2026"
  - title: "The path to the next-generation monetary and financial system lies in safeguarding trust in money (press release)"
    url: "https://www.bis.org/media-releases/20260623-path-next-generation-monetary-and-financial-system-lies-safeguarding-trust-money-bis"
    source: "Bank for International Settlements, 23 June 2026"
  - title: "McKinsey's Global Banking Annual Review 2026: Precision with speed"
    url: "https://www.mckinsey.com/industries/financial-services/our-insights/global-banking-annual-review-may-2026"
    source: "McKinsey & Company, 21 May 2026"
  - title: "Bank resilience in the age of AI and emerging risks to cryptography"
    url: "https://www.ecb.europa.eu/press/key/date/2026/html/ecb.sp261209~e64049f200.en.html"
    source: "ECB, speech by Frank Elderson, 9 December 2026"
---

**Bottom line:** In its 2026 Annual Economic Report, the Bank for International Settlements argues that stablecoins show what tokenisation can do for payments but fall short on the foundations of money: singleness, elasticity and integrity. Its preferred path is to bring tokenisation into the existing two-tier system of central bank and commercial bank money, for example through a unified ledger. For commercial banks, that is both a warning and an opening: the trust anchor stays with regulated money, so the strategic play is tokenised deposits and interoperability, not imitation of stablecoin issuers.

*As of December 2026*

Four points for bank leaders: **The BIS says current stablecoin designs "fall short on foundational properties of money and threaten financial integrity".** **Wider adoption would create macro-financial problems that depend on reserve composition and foreign demand, including "stablecoin dollarisation" in emerging markets.** **The BIS wants tokenised central bank reserves, tokenised commercial bank money and supervised private monies on interoperable networks, a "unified ledger".** **Project Agorá, with eight central banks and over 40 regulated institutions, is testing a version of that architecture for cross-border payments.**

## What the BIS argues

Chapter III of the BIS Annual Economic Report 2026, "Anchoring trust in money: innovation beyond stablecoins", starts from what makes a monetary arrangement work. It names a common unit of account for prices, contracts and balance sheets; the **singleness** of money, meaning that money from different issuers trades at par and is interchangeable; an **elastic** supply of liquidity at system level in normal and stressed times; and **interoperability** across instruments and platforms. It adds **integrity**: the system must keep illicit finance out.

Against these, stablecoins, privately issued tokens on public permissionless blockchains, show strengths and gaps. They can support faster, programmable payments. But the chapter lists deviations from par in secondary markets, limits to elasticity and interoperability, and integrity weaknesses because public permissionless networks need fundamentally different rules to keep out illicit flows.

If stablecoins were adopted widely despite these shortcomings, the BIS sees macro-financial consequences that depend on how reserves are held and how much foreign demand arises. Sizeable redemptions could affect money markets and funding conditions. In emerging and developing economies, demand for foreign-currency stablecoins could reshape capital flows, affect exchange rates and challenge monetary sovereignty: a risk it calls "stablecoin dollarisation".

The policy prescription has two parts. First, tackle the weaknesses of current stablecoin arrangements, including through regulation across markets and jurisdictions. Second, continue integrating tokenisation into the two-tier architecture. The chapter's model is a unified ledger, which could be implemented as a system of interoperable networks, integrating tokenised central bank reserves, tokenised commercial bank money, other appropriately designed and supervised private monies, and tokenised assets. It points to Project Agorá, which brings together eight central banks and over 40 regulated institutions to test a shared cross-border platform with a unifying ledger for tokenised commercial bank deposits and jurisdiction-specific ledgers for tokenised reserves.

## Comparing the forms of digital money

| Property | Stablecoin on public chain | Tokenised commercial bank deposit | Tokenised central bank reserves (wholesale) |
|---|---|---|---|
| Issuer | Private non-bank or bank-affiliated issuer | Regulated commercial bank | Central bank |
| Singleness (trades at par) | Can deviate in secondary markets | Settles at par within the two-tier system | Defines par |
| Elasticity | Limited by reserve assets | Bank balance sheet, backed by central bank liquidity | Central bank |
| Integrity controls | Hard on permissionless networks | Bank KYC/AML applies | Central bank and participants |
| Programmability | Yes | Yes, on suitable ledgers | Yes, on suitable ledgers |
| Access | Open to anyone with a wallet | Bank customers | Eligible institutions |

The table makes the BIS's logic visible. Stablecoins offer programmability and reach; tokenised bank money offers programmability with the trust properties of the existing system. The question is whether the second can match the first on reach and convenience.

## What this means for commercial banks

**1. The deposit franchise is the strategic asset.** If the BIS vision prevails, tokenised commercial bank money is a core building block of the next system. Banks that tokenise deposits and connect them to interoperable networks keep their role in settlement and their funding base. Banks that do nothing risk deposits migrating into stablecoin reserves, a concern McKinsey's 2026 banking review also raises when it warns that fiat deposits could shift into stablecoin reserves.

**2. Interoperability is a competitive requirement, not a technical nicety.** A tokenised deposit that works only inside one bank is a closed-loop voucher. Value comes from settlement across banks and with tokenised reserves and assets. Participation in shared platforms and standards matters more than building a proprietary chain.

**3. Integrity is where banks have an edge.** The BIS's sharpest criticism of permissionless stablecoins concerns financial integrity. Banks already run KYC, sanctions screening and transaction monitoring. Programmable bank money can embed those controls at the ledger level, which is harder on open networks.

**4. Machine-initiated payments raise the stakes.** As AI agents initiate payments and sweep balances, programmable money becomes more useful and settlement speed more important. The question of which money agents use, and who is liable when they misuse it, connects this debate to agentic payments. We discuss liability in [who pays when AI agents move money](/en/articles/who-pays-when-ai-agents-move-money) and the card networks' stablecoin moves in [stablecoin settlement and three pressures on banks](/en/articles/stablecoin-settlement-three-pressures-on-banks).

**5. Emerging-market banks face a specific risk.** Where foreign-currency stablecoins attract local savers, domestic banks can lose deposits and central banks lose monetary control. Banks in such markets should engage early with their central banks on tokenised local-currency alternatives.

## A worked example: corporate treasury (illustrative)

Consider a manufacturer that pays suppliers in three countries and holds cash at two banks. Today, a cross-border supplier payment passes through correspondent banks, takes one to three days, and leaves the treasurer guessing about arrival time. A stablecoin on a public chain promises near-instant settlement, but the treasurer must manage wallet custody, on- and off-ramp costs, the issuer's reserve quality, and the question of whether the supplier's bank will accept it.

Now imagine the same payment in tokenised deposits on an interoperable platform of the kind Agorá is testing. The manufacturer's bank debits its tokenised deposit; the supplier's bank credits the supplier's tokenised deposit; the two banks settle in tokenised central bank reserves on the same platform, atomically. Sanctions screening and payment-purpose checks run as part of the transaction. The treasurer gets programmability, for example releasing payment automatically when a shipment is confirmed, without leaving regulated money.

The example shows where banks can win and where they can lose. They win if the tokenised-deposit route is as fast and programmable as the stablecoin route and works across banks. They lose if it works only inside one bank, takes months to onboard, or costs more. The deciding factors are interoperability and product design, not the underlying technology. Pricing matters too: if correspondent fees simply move onto the new rails, the treasurer has little reason to switch, and the stablecoin route keeps its appeal.

## Questions for the board

A bank's board does not need to master ledger architectures, but it should be able to answer five questions:

1. What share of our deposits, by segment, could plausibly migrate into stablecoins or other digital money over three years, and what would that do to funding costs?
2. Which client use cases (treasury, cross-border, securities settlement, machine-initiated payments) justify tokenised deposits first?
3. Which shared platforms and standards are we part of, and which are we watching?
4. How do our AML and sanctions controls work when money is programmable and moves in seconds?
5. Who in the bank owns the digital-money strategy, and how does it link to payments, treasury and risk?

## Our view

The BIS chapter is a policy argument from the central banks' bank, and it should be read as such. Its conclusions favour the institutions it represents. That does not make it wrong. The singleness and integrity arguments are serious, and the chapter's own observation that stablecoins can deviate from par in secondary markets supports them.

Where I think banks should be careful is in reading the chapter as protection. A unified ledger is a direction, not a timetable. Meanwhile, stablecoins are being built into card networks and commerce, and AI agents will use whatever money is easiest to program and fastest to settle. Banks cannot wait for a public-sector architecture to arrive; they have to make tokenised deposits useful now, in real use cases, while staying compatible with the shared platforms that may follow.

The practical test for a bank's digital money strategy is simple: can a corporate client or an AI agent use your tokenised deposit to pay a counterparty at another bank, instantly, at par, with compliance built in? If not, the BIS's argument helps the system but not your franchise. And if it can, the bank has turned a policy debate into a product its clients can use today.

## What banks should do

1. **Decide your tokenised-deposit position,** including the use cases (treasury, cross-border, securities settlement) where it adds value first.
2. **Join interoperable initiatives and standards** rather than building closed systems; follow Project Agorá and domestic equivalents.
3. **Model deposit migration** into stablecoin reserves under different adoption scenarios and include it in liquidity planning.
4. **Design compliance into programmable money:** KYC, sanctions and monitoring at the ledger level.
5. **Prepare for agent-initiated payments** with clear rules on which forms of money agents may use and with what limits.
6. **In emerging markets, engage central banks early** on local-currency tokenised alternatives to foreign stablecoins.

## FAQ

### What does the BIS say about stablecoins in 2026?
In Chapter III of its 2026 Annual Economic Report, the BIS says stablecoins show tokenisation's potential for faster, programmable payments, but current designs fall short on foundational properties of money, including singleness, elasticity and integrity, and wider adoption would raise macro-financial challenges.

### What is the singleness of money?
It is the property that money from different issuers is interchangeable at par, so a unit held at one bank is worth the same as a unit at another or at the central bank. The BIS notes that stablecoins can deviate from par in secondary markets.

### What is a unified ledger?
It is the BIS's proposed architecture that would bring tokenised central bank reserves, tokenised commercial bank money, other supervised private monies and tokenised assets together on interoperable networks, preserving the two-tier monetary system while gaining the benefits of tokenisation.

### What is Project Agorá?
It is a BIS-led project bringing together eight central banks and over 40 regulated financial institutions to test a shared cross-border platform with a unifying ledger for tokenised commercial bank deposits and jurisdiction-specific ledgers for tokenised central bank reserves.

### What should commercial banks do in response?
Develop tokenised deposits for concrete use cases, prioritise interoperability through shared platforms and standards, build compliance into programmable money, model deposit migration to stablecoins, and set policies for AI agents' use of digital money.
