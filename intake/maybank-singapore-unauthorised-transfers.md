---
id: incident--maybank-singapore-unauthorised-transfers
type: incident
title: "Maybank Singapore web banking attack and unauthorised transfers"
aliases: []
status: draft
proposal: new
tlp: CLEAR
confidence: moderate
materiality: non-material
sources:
  - url: https://www.thestar.com.my/aseanplus/aseanplus-news/2026/12/28/maybank-singapore-says-1160-customers-affected-and-rm726400-lost-in-unauthorised-transfers
    title: "Maybank Singapore says 1,160 customers affected and RM726,400 lost in unauthorised transfers"
    publisher: The Star
    published: 2026-12-28
    accessed: 2026-12-29
    reliability: C
    credibility: 3
  - url: https://en.tempo.co/read/2126435/mas-probes-maybank-singapore-cyberattack-affecting-1160-customers
    title: "MAS Probes Maybank Singapore Cyberattack Affecting 1,160 Customers"
    publisher: Tempo
    accessed: 2026-12-29
    reliability: C
    credibility: 3
  - url: https://sg.news.yahoo.com/maybank-singapore-hit-cyberattack-unauthorised-151300010.html
    title: "MAS closely following up with Maybank Singapore on cyberattack, unauthorised fund transfers of $227k"
    publisher: Yahoo News Singapore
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
geographies: [Singapore, Malaysia]
related: [theme--bank-cyber-incidents-december-2026]
raf_link: []
---

## Summary

Maybank Singapore suspended web banking after detecting unusual transactions on 2026-12-24. About 1,160 customers were affected and S$227,000 left accounts without authorisation. The sum is small; the direct customer loss and supervisory follow-up are what matter.

## Facts

- About 1,160 customers were affected; unauthorised transfers totalled about S$227,000 (RM726,400). [1][3]
- The Monetary Authority of Singapore (MAS) is following up with the bank. [2][3]
- 138 customers had unauthorised transfers; web banking was suspended from 2026-12-25 and the bank said it would reimburse losses (search extract).

## Inferences

- Web banking was the affected channel and mobile was reported available, so channel-specific weakness is plausible; the evidence does not settle it.

## Uncertainties

- **Evidence basis:** the source pages were not opened (hosts blocked). Facts come from web-search extracts. Kept non-material until the guard or a later run opens two of them.
- How the transfers were made and whether credentials were compromised is not disclosed.
- One extract reads as 138 transactions and another as 138 customers.

## 2LoD implications

- **Operational vulnerability:** web-banking transaction authorisation and fraud detection.
- **Systemic or concentration risk:** MAS alerted other institutions, which suggests concern about reuse of the method.
- **Geopolitical or macro-financial threat:** no attribution reported.
- **Material financial and regulatory impact:** reimbursement, channel suspension and supervisory scrutiny.

## Change log

- 2026-12-29 — created by forager (run 2026-12-29-forager-001)
