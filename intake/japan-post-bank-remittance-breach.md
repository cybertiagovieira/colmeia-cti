---
id: incident--japan-post-bank-remittance-breach
type: incident
title: "Japan Post Bank international remittance incident, December 2026"
aliases: []
status: draft
proposal: new
tlp: CLEAR
confidence: low
materiality: non-material
sources:
  - url: https://the420.in/japan-post-bank-international-remittance-customer-data-breach/
    title: "Japan Post Bank Suspends International Remittance Service After Customer Data Breach"
    publisher: The420
    accessed: 2026-12-29
    reliability: D
    credibility: 3
  - url: https://smartscope.blog/en/blog/japan-post-bank-international-remittance-data-breach-379-2026/
    title: "Japan Post Bank International Remittance Data Breach: 379 Senders, 360 Recipients"
    publisher: SmartScope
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
geographies: [Japan]
related: [theme--bank-cyber-incidents-december-2026]
raf_link: []
---

## Summary

The420 and SmartScope report that Japan Post Bank suspended its online international remittance service after unauthorised access that exposed data on 379 senders and 360 recipients. Neither page was opened, so the account is uncorroborated.

## Facts

Both sources are graded D, neither page was opened and each point rests on search extracts; uncorroborated.

- The online international remittance service was suspended after a customer data breach. [1]
- Data on 379 senders and 360 recipients is reported as exposed. [2]
- Unauthorised access on 2026-12-20 and 21 was found on 2026-12-24. [1][2]
- About 45,000 people are reported as registered users of the service; that is not a count of records exposed. [1][2]
- No unauthorised international transfers had been confirmed at disclosure. [1][2]

## Inferences

- If confirmed, exposed remittance details would be useful for impersonation fraud against senders and recipients.

## Uncertainties

- **Evidence basis:** the420.in and smartscope.blog were not opened. Access dates are the dates of the search extracts. Corroboration missing: two independent publishers, opened. Marked non-material until then.
- Sources are secondary outlets relaying the bank's 2026-12-25 notice, which was not opened.
- The full scope was still under investigation.

## 2LoD implications

- **Operational vulnerability:** peripheral customer portals attached to payment services.
- **Systemic or concentration risk:** none evident from this case alone.
- **Geopolitical or macro-financial threat:** none reported.
- **Material financial and regulatory impact:** service suspension and customer notification; no loss reported.

## Change log

- 2026-12-29 — created by forager (run 2026-12-29-forager-001)
- 2027-01-02 — corrected after guard and architect verdicts (run 2027-01-02-forager-002): claims attributed and numbered, neutral title
