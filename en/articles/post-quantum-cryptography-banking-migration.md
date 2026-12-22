---
title: "The Post-Quantum Clock Has a Date on It: Why Banks Should Plan to 2030, Not 2035"
date: 2026-12-23
lang: en
zh_slug: post-quantum-cryptography-banking-migration
description: "Bank post-quantum migration now has dates: US federal and EU high-risk systems by 2030, UK by 2035. What the deadlines, BIS Project Leap results and December 2026 lattice findings mean for banks."
tags: ["post-quantum cryptography", "PQC migration", "banking cybersecurity", "cryptographic agility", "operational resilience", "payment systems"]
schema_type: Article
author: "Chao Pih"
references:
  - title: "Announcing Approval of Three Federal Information Processing Standards (FIPS) for Post-Quantum Cryptography"
    url: "https://www.nist.gov/news-events/news/2024/08/announcing-approval-three-federal-information-processing-standards-fips"
    source: "NIST, 13 August 2024"
  - title: "Executive Order 14412: Securing the Nation Against Advanced Cryptographic Attacks"
    url: "https://www.federalregister.gov/documents/2026/06/25/2026-12909/securing-the-nation-against-advanced-cryptographic-attacks"
    source: "Federal Register (91 FR 38483), 25 June 2026"
  - title: "Timelines for migration to post-quantum cryptography"
    url: "https://www.ncsc.gov.uk/guidance/pqc-migration-timelines"
    source: "UK National Cyber Security Centre, 20 March 2025"
  - title: "EU reinforces its cybersecurity with post-quantum cryptography"
    url: "https://digital-strategy.ec.europa.eu/en/news/eu-reinforces-its-cybersecurity-post-quantum-cryptography"
    source: "European Commission, 23 June 2025"
  - title: "Preparing for Quantum Technologies: Key Considerations for Financial Sector Participants"
    url: "https://www.bancaditalia.it/media/notizie/2026/G7_Key_Considerations_for_Financial_Sector_Participants_May_2026.pdf"
    source: "G7 Central Bank Quantum Technologies Working Group (via Banca d'Italia), May 2026"
  - title: "Project Leap phase 2: quantum-proofing payment systems"
    url: "https://www.bis.org/publications/project-leap-phase-2-quantum-proofing-payment-systems"
    source: "BIS Innovation Hub, 11 December 2025"
  - title: "HKMA launches quantum preparedness whitepaper and index to support banking sector's readiness for quantum era"
    url: "https://www.hkma.gov.hk/eng/news-and-media/press-releases/2026/07/20260727-3/"
    source: "Hong Kong Monetary Authority, 27 July 2026"
  - title: "Position Paper of the German Banking Industry Committee on the Impact of the Development of Quantum Computers on Cryptography"
    url: "https://die-dk.de/media/files/DK_Position_Quantencomputing_20260921.pdf"
    source: "German Banking Industry Committee (Die Deutsche Kreditwirtschaft), September 2026"
  - title: "Initial Assessment of Anthropic's Findings on Lattice Cryptography"
    url: "https://cirg.org/statements/1/"
    source: "Cryptography Incident Review Group, 30 November 2026"
  - title: "NSA Advises Immediate Transition to Post-Quantum Cryptography to Protect National Security Systems"
    url: "https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/"
    source: "US National Security Agency, 2 December 2026"
---

**Bottom line:** The post-quantum migration in banking has moved from "start preparing" to fixed dates. The US requires federal high-value systems to use post-quantum key establishment by the end of 2030, and the EU wants critical infrastructure and high-risk use cases migrated by the same date. The UK target for finishing is 2035. A bank that plans to 2035 will miss the dates its supervisors, counterparties and suppliers are actually working to. The real constraint is not the algorithms, which are standardised. It is the inventory, the hardware refresh cycles and the counterparties a bank does not control.

*As of December 2026.*

## Why this is a 2026 problem, not a Q-Day problem

The threat is well understood. A large, fault-tolerant quantum computer running Shor's algorithm would break the public-key schemes that banking trust is built on: RSA, Diffie-Hellman and elliptic-curve cryptography. Those schemes sit under TLS sessions, certificate hierarchies, payment message signatures, card authentication and the APIs between banks and fintechs. No such machine exists today. The G7 central bank working group on quantum technologies says plainly that none exists. It also reports that expert assessments see a "non-negligible probability" that one could emerge within the coming decade.

Two facts make the timing urgent even though the date of the threat is uncertain.

First, **harvest-now, decrypt-later** attacks are happening now. An adversary who records encrypted traffic today can decrypt it once the capability exists. Executive Order 14412 names this risk in its first paragraph. Banking data often needs to stay confidential for longer than any migration programme takes: mortgage files, account histories, cross-border payment records and supervisory submissions.

Second, **migrations are slow**. The UK National Cyber Security Centre (NCSC) expects large organisations to need two to three years just for discovery, assessment and an initial plan, and another two to three years for the first migration work. Add the time it takes to replace hardware security modules, payment terminals and cards, and a bank starting in 2027 is already tight against a 2030 milestone.

So the planning question is not "when will Q-Day arrive?" It is "will we be finished before our data's confidentiality window closes and before our regulators' dates pass?" For most banks, both answers point to the end of this decade.

## The deadlines are now concrete

Until 2025, most guidance said "begin preparing." That has changed. The table below sets out the dates that now matter to a globally active bank.

| Jurisdiction / body | Instrument | Key dates | Binding on banks? |
|---|---|---|---|
| United States | Executive Order 14412 (signed 22 June 2026) | Federal high-value assets and high-impact systems: PQC key establishment by **31 Dec 2030**, PQC signatures by **31 Dec 2031**. FAR rule to require covered contractors to comply with PQC-inclusive FIPS by **31 Dec 2030** | Indirectly, through federal contracting and the sector-risk agencies that support critical infrastructure |
| European Union | NIS Cooperation Group coordinated roadmap (June 2025) | Member states start the transition by **end-2026**. Critical-infrastructure protection and high-risk use cases no later than **end-2030**. As many systems as feasible by **2035** | A recommendation, with supervisory hooks through NIS2 and DORA |
| United Kingdom | NCSC migration timelines (March 2025) | Discovery and initial plan by **2028**. Highest-priority migration by **2031**. Complete by **2035** | Guidance; regulators are expected to align with it |
| Germany | German Banking Industry Committee (GBIC) position, September 2026 | Cryptographic inventory at every institution by **end-2027**. Migration scenarios with fallbacks by **end-2030**. BSI sunset dates for classical key agreement **2031** and classical signatures **2035** | An industry standard; BSI guidance is the reference |
| Hong Kong | HKMA Quantum Preparedness Index (July 2026) | Target of full sector readiness (score 10/10) by **2030** | A supervisory expectation |

Two points stand out. The year **2030** is the common anchor: the US federal deadline, the EU high-risk milestone and the HKMA target all land there. And the US order reaches banks through procurement and critical-infrastructure channels even though it is addressed to federal agencies. Any bank that sells services to federal agencies, or relies on vendors that do, will see PQC requirements arrive in contracts.

## The standards are ready, but they are heavier

NIST approved three post-quantum standards on 13 August 2024:

- FIPS 203, ML-KEM, for key establishment
- FIPS 204, ML-DSA, a lattice-based signature scheme
- FIPS 205, SLH-DSA, a hash-based signature scheme

According to GBIC's September 2026 paper, a fourth algorithm (FN-DSA, derived from FALCON) is expected to be finalised in 2027. A backup key-establishment scheme, HQC, was selected in March 2025, also with finalisation expected in 2027.

The engineering cost shows up in sizes. The figures below come straight from the FIPS documents:

| Function | Scheme (parameter set) | Public key | Signature / ciphertext | Compared with today |
|---|---|---|---|---|
| Key establishment | ML-KEM-768 | 1,184 bytes | 1,088-byte ciphertext | Far larger than an elliptic-curve key share |
| Key establishment | ML-KEM-1024 | 1,568 bytes | 1,568-byte ciphertext | Highest security category |
| Signature | ML-DSA-44 | 1,312 bytes | 2,420 bytes | About 9.5× an RSA-2048 signature (256 bytes) |
| Signature | ML-DSA-65 | 1,952 bytes | 3,309 bytes | About 13× an RSA-2048 signature |
| Signature | ML-DSA-87 | 2,592 bytes | 4,627 bytes | About 18× an RSA-2048 signature |
| Signature | SLH-DSA-SHA2-128s | 32 bytes | 7,856 bytes | Tiny keys, very large signatures |

For a web browser these sizes are a nuisance. For a payment system they are a design constraint. Signatures sit in ISO 20022 message headers, certificates travel in every TLS handshake, and smart cards and hardware security modules have fixed memory and processing budgets.

## What the central banks learned by trying it

The most useful evidence for banks comes from **Project Leap**, run by the BIS Innovation Hub. In Phase 1 (2023), the Banque de France and Deutsche Bundesbank set up a hybrid, quantum-resistant channel for payment messages between their IT systems. In Phase 2 (report published 11 December 2025), the Bank of Italy, Banque de France, Bundesbank, Nexi-Colt and Swift went further. They replaced the RSA signature in the business application header of liquidity-transfer messages, on Eurosystem payment infrastructure, with a lattice signature.

All test scenarios passed. The details matter more than the headline, though:

- **Verification was slower by an order of magnitude.** Average post-quantum signature verification took 209.9 ms, against 28.1 ms for the traditional method, about 7.5 times longer. The team said more computing power may be needed.
- **The test did not use the final standard.** Time limits meant the team used CRYSTALS-Dilithium from NIST's third round rather than the standardised ML-DSA, so further testing is still needed.
- **HSMs were left out of part of the test.** No hardware security module was used on the client side, and the report notes that performance "can significantly vary depending on the type of HSM used."
- **Many components had to change.** Making the system work with updated cryptographic libraries meant modifying numerous parts of it.

The lesson is that the change is feasible, not that it is free. Every high-value payment system will need its own performance budget, HSM roadmap and staged hybrid period.

## Where banks actually stand

The best public measurement comes from Hong Kong. In July 2026 the HKMA published the first **Quantum Preparedness Index**, scoring the banking sector **2.3 out of 10** across awareness, planning, pilots and practical preparedness. About 32% of surveyed banks had not started their transition. Around half had no formal post-quantum plan, even though about half said the board had discussed quantum computing. The HKMA has since released a PQC toolkit, built with HKUST. On 21 December 2026 it set up a Quantum Finance Expert Group and opened the toolkit under a free licence to non-bank financial institutions.

Germany's banks are further along on paper. GBIC has completed an industry-wide inventory of the cryptographic procedures it governs. Its list of exposed systems reads like a map of retail banking: card payments, ATMs and point-of-sale terminals, FinTS online banking, EBICS corporate channels, PSD2 interface certificates and general TLS. GBIC also notes that it can rarely change any of these alone. It depends on Swift, EMVCo, the European Payments Council and the makers of terminals, cards, HSMs and PIN pads. That dependency, more than the algorithms, sets the pace.

GBIC also offers some good news. Symmetric cryptography holds up much better. GBIC's assessment is that card-payment symmetric procedures already migrated from Triple DES to AES need no additional quantum action, and that new applications should use 256-bit AES keys. The hard problem is public-key cryptography.

## December 2026: AI enters the cryptanalysis story

The past month added a new factor. On 30 November 2026 the Cryptography Incident Review Group (CIRG), a newly formed panel of experts, published its assessment of results Anthropic had shared about lattice cryptography. Those results included a quantum, quasi-polynomial-time algorithm against certain module-lattice problems, the family that ML-KEM and ML-DSA are built on.

CIRG's reading is measured. Against the actual NIST parameter sets, the new attack needs vastly more computation than the best attacks already known, which were themselves far beyond practical reach. CIRG called the scale "galactic." Its significance is asymptotic, and Anthropic reported no improvement in classical attacks. CIRG's recommendations still matter for anyone designing a bank's cryptography:

- keep going with the PQC transition, because delay prolongs reliance on RSA and ECC, which need far fewer quantum resources to break;
- choose the **highest security level each application can support**;
- prefer **hybrids that combine different mathematical foundations**;
- design systems so that individual schemes can be **replaced quickly**.

On 2 December, US agencies issued a joint statement saying recent AI advances do not present an immediate, widespread threat to the cryptography in use. The same day, the NSA told National Security System owners to "immediately accelerate" their transition, and singled out firmware signatures and hardware roots of trust as the hardest to change once systems are deployed.

## Our view: what banks should do now

Our reading of the evidence is that the risk to a bank's plan is not choosing the wrong algorithm. It is finishing on time with no room to change course. Five priorities follow.

1. **Treat 2030 as the deadline for anything long-lived or payment-critical.** That covers key establishment on external channels, interbank messaging and stored data with confidentiality needs longer than ten years. Leave 2035 as the backstop for the long tail only.
2. **Finish the inventory by end-2027, and make it machine-readable.** GBIC's date is a sensible global benchmark. EO 14412 also directs CISA to define minimum elements for a cryptographic bill of materials. Banks should require one from vendors rather than wait for it.
3. **Buy agility, not just algorithms.** The December lattice findings did not break anything, but they cut long-run confidence in one mathematical family. HSMs, certificate authorities and payment gateways procured from 2027 should support algorithm swaps in the field, larger key sizes and hybrid modes. An HSM that can only run ML-DSA-44 is a liability.
4. **Budget for performance as a first-class constraint.** Leap's order-of-magnitude verification slowdown was measured on one flow. Banks should benchmark their own highest-throughput signing and verification paths, including real HSMs, before committing to dates.
5. **Push the dependency map outward.** The G7 working group's central point is that migration is "not a simple substitution exercise" and requires coordination with counterparties and service providers. Contracts signed now should include PQC roadmaps, cryptographic bills of materials and dates. Banks should also tell suppliers what they need, as the NCSC recommends.

One more point is easy to miss. AI agents that move money authenticate with the same public-key machinery: TLS client certificates, signed tool calls and token-signing keys. Agent identity and authorisation chains belong in the cryptographic inventory from day one, not as a later add-on.

## FAQ

### When do banks need to complete post-quantum migration?
No single global deadline exists, but the dates have converged. The EU expects critical infrastructure and high-risk use cases to migrate by the end of 2030. The US requires federal high-value systems to use PQC key establishment by 31 December 2030. The UK NCSC targets full completion by 2035.

### Which post-quantum algorithms should banks use?
The NIST standards: ML-KEM (FIPS 203) for key establishment, and ML-DSA (FIPS 204) or SLH-DSA (FIPS 205) for signatures. Expert reviewers now also recommend using the highest security level each application can support, and hybrid designs.

### Does the December 2026 lattice research mean ML-KEM and ML-DSA are broken?
No. The Cryptography Incident Review Group found that the attack needs vastly more computation than earlier attacks that were already impractical. It recommends continuing the migration, while choosing higher security levels and building cryptographic agility.

### Do banks need to replace AES or other symmetric encryption?
Generally no. Germany's banking committee judges that AES-based symmetric procedures give sufficient quantum protection, and recommends 256-bit keys for new applications. The urgent work is replacing RSA, Diffie-Hellman and elliptic-curve cryptography.

### How much slower is post-quantum cryptography in payment systems?
In BIS Project Leap Phase 2, average post-quantum signature verification took 209.9 ms against 28.1 ms for traditional cryptography, about 7.5 times longer. Results will vary with the HSM and the system design.

### How prepared are banks today?
Not very, on the best available measure. The HKMA's first Quantum Preparedness Index scored Hong Kong's banking sector 2.3 out of 10. About 32% of banks had not started and around half had no formal post-quantum plan.
