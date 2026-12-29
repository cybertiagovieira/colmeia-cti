---
id: incident--nexi-card-data-breach
type: incident
title: "Nexi card data theft affecting about 42,000 transactions"
aliases: []
status: draft
proposal: new
tlp: CLEAR
confidence: moderate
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
last_updated: 2026-12-29
review_by: 2027-03-29
attack_ids: []
cve_ids: []
sectors: [financial-services]
geographies: [Italy, European Union]
related: [theme--bank-cyber-incidents-december-2026]
raf_link: []
---

## Summary

Nexi, a large European payment processor, said card data tied to about 42,000 transactions was affected by a cyber incident. The volume is small against its annual flow, but Nexi is a shared provider for many European banks.

## Facts

- About 42,000 transactions were affected, which Nexi puts at 0.0001% of roughly 42 billion a year. [1][2]
- Security codes were taken in a limited number of cases; the breach was detected on 2026-12-10 (search extract).

## Inferences

- Card-not-present fraud is the most direct misuse path; Nexi says strong authentication limits it.

## Uncertainties

- **Evidence basis:** the source pages were not opened (hosts blocked). Facts come from web-search extracts. Kept non-material until the guard or a later run opens two of them.
- The number of cards, the issuing banks and the entry point are not disclosed.
- The gap between detection (2026-12-10) and public clarification (2026-12-25) is not explained.

## 2LoD implications

- **Operational vulnerability:** card data handling at an outsourced processor.
- **Systemic or concentration risk:** concentration of European acquiring and processing in few providers.
- **Geopolitical or macro-financial threat:** none reported.
- **Material financial and regulatory impact:** card reissue and fraud monitoring cost for issuers; provider notification duties under DORA where applicable.

## Change log

- 2026-12-29 — created by forager (run 2026-12-29-forager-001)
