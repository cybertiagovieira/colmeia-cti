---
id: campaign--china-erp-bank-payment-link-attacks
type: campaign
title: "ERP-to-bank payment links in China: attack pattern reported by Caixin, uncorroborated"
aliases: []
status: draft
proposal: new
tlp: CLEAR
confidence: low
materiality: non-material
sources:
  - url: https://labs.cloudsecurityalliance.org/research/csa-research-note-erp-bank-direct-payment-channel-risk-20261/
    title: "ERP-to-Bank Payment Channel Attacks: Lessons for the AI Era"
    publisher: Cloud Security Alliance
    accessed: 2026-12-29
    reliability: B
    credibility: 3
  - url: https://insurancejournal.com/news/international/2026/12/28/897120.htm
    title: "China Tightens Corporate Payment Controls Following Cyberattacks"
    publisher: Insurance Journal
    published: 2026-12-28
    accessed: 2026-12-29
    reliability: C
    credibility: 3
  - url: https://sapinsider.org/articles/china-ai-attacks-erp-bank-payment-links/
    title: "China AI Attacks Target ERP-to-Bank Payment Links"
    publisher: SAPinsider
    accessed: 2026-12-29
    reliability: C
    credibility: 3
produced_by:
  bee: forager
  run: 2026-12-29-forager-001
  task: TASK-20261229-forager-weekly
validated_by: []
created: 2026-12-29
last_updated: 2027-01-02
review_by: 2027-03-29
attack_ids: [T1190]
cve_ids: []
sectors: [financial-services]
geographies: [China]
related: [theme--bank-cyber-incidents-december-2026]
raf_link: []
---

## Summary

Caixin reports that attackers targeted settlement accounts at more than 50 Chinese payment institutions by compromising corporate ERP and office systems and sending payment instructions through existing bank connections. This is a single original report and remains uncorroborated.

## Facts

- Settlement accounts linked to more than 50 third-party payment institutions were targeted, according to Caixin. [2]
- Attackers exploited ERP and office automation systems, altered code and sent unauthorised payment instructions through existing bank connections (search extract).
- Some lenders are adding verification for new payees (search extract).

## Inferences

- None drawn on spread or scale: one uncorroborated report does not support them. If confirmed, the pattern would matter for any bank offering host-to-host corporate payment channels.

## Uncertainties

- **Evidence basis:** the source pages were not opened (hosts blocked). Facts come from web-search extracts. Kept non-material until the guard or a later run opens two of them.
- All coverage traces to Caixin, so there is one original source despite several publishers.
- Targeted does not mean robbed: one confirmed loss of several million yuan is reported.
- The use of AI tools is asserted in reporting; the evidence for it was not seen.

## 2LoD implications

- **Operational vulnerability:** trust placed in instructions from authenticated corporate channels.
- **Systemic or concentration risk:** shared ERP products create a common entry point across many clients.
- **Geopolitical or macro-financial threat:** no attribution reported.
- **Material financial and regulatory impact:** liability disputes and fraud losses in corporate payments.

## Change log

- 2026-12-29 — created by forager (run 2026-12-29-forager-001)
- 2027-01-02 — retitled and estimate removed to meet the law 6 exception for single-publisher claims
