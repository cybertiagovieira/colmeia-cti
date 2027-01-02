---
id: incident--nexi-card-data-breach
type: incident
title: "Nexi cyber incident, December 2026"
aliases: []
status: draft
proposal: new
tlp: CLEAR
confidence: low
materiality: non-material
sources:
  - url: https://www.nexigroup.com/content/dam/corp/downloads/media/press-release/2026/2026-12-25-pr-press-note.pdf
    title: "Clarifications regarding today's media reports, Milan, 25 December 2026"
    publisher: Nexi
    published: 2026-12-25
    accessed: 2026-12-29
    reliability: B
    credibility: 2
  - url: https://insurancejournal.com/news/international/2026/12/28/897215.htm
    title: "Nexi Says Cyber Incident Affected About 42,000 Transactions"
    publisher: Insurance Journal
    published: 2026-12-28
    accessed: 2026-12-29
    reliability: C
    credibility: 3
  - url: https://crisismonitor.gr/en/2026/12/25/nexi-card-data-theft-42000-transactions-greece/
    title: "Nexi says card data linked to 42,000 transactions was stolen; no confirmed impact in Greece"
    publisher: Crisis Monitor
    published: 2026-12-25
    accessed: 2026-12-29
    reliability: D
    credibility: 3
produced_by:
  bee: forager
  run: 2026-12-29-forager-001
  task: TASK-20261229-forager-weekly
validated_by: []
created: 2026-12-29
last_updated: 2027-01-02
review_by: 2027-03-29
attack_ids: []
cve_ids: []
sectors: [financial-services]
geographies: [Italy, European Union]
related: [theme--bank-cyber-incidents-december-2026]
raf_link: []
---

## Summary

Nexi, a large European payment processor, reportedly said that card data tied to about 42,000 transactions was affected by a cyber incident. No source page could be opened, so the account is uncorroborated.

## Facts

None of these pages was opened; each point rests on search extracts and is uncorroborated.

- Nexi's clarification of 2026-12-25, as relayed by Insurance Journal, puts the affected transactions at about 42,000, or 0.0001% of roughly 42 billion a year. [1][2]
- Card security codes were taken in a limited number of cases. [2]
- Nexi detected the unauthorised access on 2026-12-10, before this digest's window. [2]

## Inferences

- If confirmed, card-not-present fraud is the most direct misuse path.

## Uncertainties

- **Evidence basis:** www.nexigroup.com, insurancejournal.com and crisismonitor.gr were not opened. Access dates are the dates of the search extracts. Corroboration missing: two independent publishers, opened. Marked non-material until then.
- Search extracts refer to an earlier Nexi notice dated 2026-12-21 (not opened); the disclosure timeline is not established.
- The number of cards, the issuing banks and the entry point are not disclosed in what was read.
- Insurance Journal may carry agency copy; the original publisher is to be named and graded once opened.

## 2LoD implications

- **Operational vulnerability:** card data handling at an outsourced processor.
- **Systemic or concentration risk:** concentration of European acquiring and processing in few providers.
- **Geopolitical or macro-financial threat:** none reported.
- **Material financial and regulatory impact:** if confirmed, card reissue and fraud monitoring cost for issuers; provider notification duties under DORA where applicable.

## Change log

- 2026-12-29 — created by forager (run 2026-12-29-forager-001)
- 2027-01-02 — corrected after guard and architect verdicts (run 2027-01-02-forager-002): claims attributed and numbered, confidence low, neutral title
