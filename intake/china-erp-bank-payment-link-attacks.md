---
id: campaign--china-erp-bank-payment-link-attacks
type: campaign
title: "China ERP-to-bank payment links: single-origin report under verification"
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
attack_ids: []
cve_ids: []
sectors: [financial-services]
geographies: [China]
related: [theme--bank-cyber-incidents-december-2026]
raf_link: []
---

## Summary

Caixin reports that attackers targeted settlement accounts at more than 50 Chinese payment institutions by compromising corporate ERP and office systems and sending payment instructions through existing bank connections. This is a single original report and remains uncorroborated.

## Facts

Every point below is what Caixin reports, as relayed. One origin; uncorroborated; no page opened (search extracts).

- Settlement accounts linked to more than 50 third-party payment institutions were targeted. [2]
- Attackers exploited ERP and office automation systems, altered code and sent unauthorised payment instructions through existing bank connections. [1][2][3]
- Some lenders are adding verification for payments to newly added payees. [2]
- At least one company reportedly lost several million yuan. [1]

## Inferences

- None drawn on spread or scale: one uncorroborated report does not support them.

## Uncertainties

- **Evidence basis:** none of the source pages was opened; the original Caixin article was not found. Access dates are the dates of the search extracts. Corroboration missing: a second origin. Marked non-material until then.
- All coverage found traces the core account to Caixin.
- Search extracts also mention a police bureau alert and a notice from the ERP vendor Kingdee to its customers. Neither was opened, and neither is used here as a second origin.
- Whether the ERP or office systems were internet-facing is not established, so no ATT&CK technique is mapped.
- The use of AI tools is asserted in reporting; no evidence for it was seen.

## 2LoD implications

- **Operational vulnerability:** if confirmed, trust placed in instructions from authenticated corporate channels.
- **Systemic or concentration risk:** if confirmed, shared ERP products could give a common entry point across many clients.
- **Geopolitical or macro-financial threat:** no attribution reported.
- **Material financial and regulatory impact:** if confirmed, liability disputes and fraud losses in corporate payments.

## Change log

- 2026-12-29 — created by forager (run 2026-12-29-forager-001)
- 2027-01-02 — retitled and estimate removed to meet the law 6 exception for single-publisher claims
- 2027-01-02 — corrected after guard and architect verdicts (run 2027-01-02-forager-002): neutral title, every claim attributed to Caixin and numbered, loss wording fixed, 2LoD lines conditional, T1190 removed
