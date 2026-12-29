---
id: incident--bank-of-valletta-customer-data-breach
type: incident
title: "Bank of Valletta customer data breach and digital banking suspension"
aliases: []
status: draft
proposal: new
tlp: CLEAR
confidence: moderate
materiality: non-material
sources:
  - url: https://www.independent.com.mt/articles/2026-12-28/local-news/BOV-suspends-certain-banking-services-a-precautionary-measure-6736295788
    title: "BOV says 'confidentiality of certain customer information affected' in latest attack"
    publisher: The Malta Independent
    published: 2026-12-28
    accessed: 2026-12-29
    reliability: C
    credibility: 3
  - url: https://newsbook.com.mt/en/bov-suspends-online-banking-again-following-cybersecurity-incident/
    title: "BOV confirms customer data breach as online and mobile banking remain suspended"
    publisher: Newsbook
    accessed: 2026-12-29
    reliability: C
    credibility: 3
  - url: https://tvmnews.mt/en/news/bov-and-aps-restore-online-services-following-cyber-attacks/
    title: "BOV and APS restore online services following cyber attacks"
    publisher: TVMnews
    accessed: 2026-12-29
    reliability: C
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
geographies: [Malta, European Union]
related: [theme--bank-cyber-incidents-december-2026]
raf_link: []
---

## Summary

Bank of Valletta, a euro-area bank, confirmed that customer information was affected by a cyber incident and kept online and mobile banking suspended. It is the second suspension within days, after an earlier one that also touched APS Bank.

## Facts

- The bank said the confidentiality of certain customer information was affected. [1]
- Online and mobile banking remained suspended after the breach was confirmed. [2]
- An earlier suspension at BOV and APS Bank had been resolved, reportedly by 2026-12-24. [3]
- The bank reports no evidence of unauthorised transactions; cards and branches kept working (search extract).

## Inferences

- Restoring service and then suspending it again within days raises the possibility that the first response did not remove the cause. Not confirmed.

## Uncertainties

- **Evidence basis:** the source pages were not opened (hosts blocked). Facts come from web-search extracts. Kept non-material until the guard or a later run opens two of them.
- The number of customers, the data types and the entry point are not disclosed.
- No statement from the MFSA, the Central Bank of Malta or the ECB was found.
- Service status after 2026-12-29 is unknown.

## 2LoD implications

- **Operational vulnerability:** containment and recovery testing before digital channels are reopened.
- **Systemic or concentration risk:** two banks in one small market were disrupted in the same period.
- **Geopolitical or macro-financial threat:** no attribution reported.
- **Material financial and regulatory impact:** DORA incident classification and GDPR notification are the likely regulatory routes; status unknown.

## Change log

- 2026-12-29 — created by forager (run 2026-12-29-forager-001)
