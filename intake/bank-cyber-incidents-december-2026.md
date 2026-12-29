---
id: theme--bank-cyber-incidents-december-2026
type: theme
title: "Cluster of cyber incidents and precautionary shutdowns at banks, December 2026"
aliases: []
status: draft
proposal: new
tlp: CLEAR
confidence: moderate
materiality: non-material
sources:
  - url: https://www.thestar.com.my/tech/tech-news/2026/12/23/singapore-puts-banks-on-heightened-alert-as-cyber-hacks-rise
    title: "Singapore puts banks on heightened alert as cyber hacks rise"
    publisher: The Star
    published: 2026-12-23
    accessed: 2026-12-29
    reliability: C
    credibility: 3
  - url: https://www.bloomberg.com/news/articles/2026-12-07/stanchart-restores-mobile-banking-services-after-major-outage
    title: "StanChart Suffers Extended Online Outage After Cyberattacks"
    publisher: Bloomberg
    published: 2026-12-07
    accessed: 2026-12-29
    reliability: B
    credibility: 3
  - url: https://asia.nikkei.com/spotlight/cybersecurity/cyberattacks-disrupt-bangladesh-banks-amid-digital-finance-boom
    title: "Cyberattacks disrupt Bangladesh banks amid digital finance boom"
    publisher: Nikkei Asia
    accessed: 2026-12-29
    reliability: B
    credibility: 3
  - url: https://www.dhakatribune.com/business/428203/over-two-dozen-banks-suspend-or-limit-digital
    title: "Over two dozen banks suspend or limit digital services amid cyber threat fears"
    publisher: Dhaka Tribune
    accessed: 2026-12-29
    reliability: C
    credibility: 3
  - url: https://finance.yahoo.com/technology/ai/articles/bank-cyprus-shuts-digital-services-204823258.html
    title: "Bank of Cyprus shuts some digital services after possible cyber attack"
    publisher: Yahoo Finance
    accessed: 2026-12-29
    reliability: C
    credibility: 3
  - url: https://telanganatoday.com/bank-of-maharashtra-shares-fall-on-cyberattack-allegations
    title: "Bank of Maharashtra shares fall on cyberattack allegations"
    publisher: Telangana Today
    accessed: 2026-12-29
    reliability: C
    credibility: 3
  - url: https://crisismonitor.gr/en/2026/12/24/unchecked-dias-bank-of-greece-part-of-the-problem/
    title: "DIAS data breach tests Bank of Greece oversight"
    publisher: Crisis Monitor
    published: 2026-12-24
    accessed: 2026-12-29
    reliability: D
    credibility: 3
produced_by:
  bee: forager
  run: 2026-12-29-forager-001
  task: TASK-20261229-forager-weekly
validated_by: []
created: 2026-12-29
last_updated: 2026-12-29
review_by: 2027-03-29
attack_ids: []
cve_ids: []
sectors: [financial-services]
geographies: [Singapore, Bangladesh, India, Malta, Cyprus, Greece, Italy, Japan, China]
related: [incident--maybank-singapore-unauthorised-transfers, incident--bank-of-valletta-customer-data-breach, incident--nexi-card-data-breach, incident--japan-post-bank-remittance-breach, campaign--china-erp-bank-payment-link-attacks]
raf_link: []
---

## Summary

In December 2026 banks and payment operators in Asia and Europe reported intrusions, data theft or precautionary suspension of digital channels, and MAS put Singapore's financial sector on heightened alert. No source found shows a common actor or cause. The shared effect is loss of digital channels, often by the bank's own decision.

## Facts

- MAS placed the financial sector on heightened alert, reported 2026-12-23. [1]
- Standard Chartered had an extended online outage in early December; Bloomberg links it to attempted cyberattacks. [2]
- Bangladesh: more than two dozen banks suspended or limited digital services. [3][4]
- Bank of Cyprus shut some digital services on 2026-12-27 after a possible attack. [5]
- Bank of Maharashtra shares fell after a reported cyber fraud; reports put it at 92.54 crore rupees through its MahaPay corporate payment system between 2026-12-14 and 17 (search extract). [6]
- DIAS, the Greek interbank payment operator, had a personal data breach detected on 2026-12-21 (search extract). [7]
- Separate drafts cover Maybank Singapore, Bank of Valletta, Nexi, Japan Post Bank and the Chinese payment institutions.

## Inferences

- Coincidence, copycat activity and shared tooling all remain open. A single coordinated campaign is not supported by the evidence found.
- It is likely (55-80%) that more banks will suspend channels as a precaution in the coming days, given supervisory alerts and the recent pattern.
- Heightened reporting may explain part of the apparent increase.

## Uncertainties

- **Evidence basis:** the source pages were not opened (hosts blocked). Facts come from web-search extracts. Kept non-material until the guard or a later run opens two of them.
- Counts for Bangladesh vary between 12 affected (confirmed by the central bank) and more than 30 suspended or restricted. Suspension is not compromise.
- Claims that attacks were AI-powered are widespread in the press; one extract notes officials have not shown evidence of a sharp rise in AI-driven attacks on banks.
- No ECB, Bank of England or FS-ISAC statement was found.

## 2LoD implications

- **Operational vulnerability:** ability to run payments and customer service while digital channels are deliberately closed.
- **Systemic or concentration risk:** simultaneous suspensions can shift demand to cash, cards and other banks.
- **Geopolitical or macro-financial threat:** customer confidence; central banks reportedly advise keeping emergency cash.
- **Material financial and regulatory impact:** channel downtime, reimbursement and supervisory inquiries; test impact tolerances for multi-day suspension.

## Change log

- 2026-12-29 — created by forager (run 2026-12-29-forager-001)
