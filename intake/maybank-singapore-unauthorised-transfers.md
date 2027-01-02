---
id: incident--maybank-singapore-unauthorised-transfers
type: incident
title: "Maybank Singapore web banking incident, December 2026"
aliases: []
status: draft
proposal: new
tlp: CLEAR
confidence: low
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
  - url: https://therecord.media/singapore-cyberattacks-hiv-ai
    title: "Singapore grapples with wave of cyberattacks as HIV treatment provider discloses ransom demand"
    publisher: The Record
    published: 2026-12-30
    accessed: 2027-01-02
    reliability: B
    credibility: 3
  - url: https://sg.news.yahoo.com/maybank-cyberbreach-stemmed-weakness-bank-144823608.html
    title: "Maybank cyberbreach stemmed from weakness in authentication process: MAS, CSA"
    publisher: Yahoo News Singapore
    accessed: 2027-01-02
    reliability: C
    credibility: 3
  - url: https://www.thestar.com.my/aseanplus/aseanplus-news/2026/12/31/maybank-singapore-reimburses-customers-whose-funds-were-transferred-without-authorisation-in-cyberattack
    title: "Maybank Singapore reimburses customers whose funds were transferred without authorisation in cyberattack"
    publisher: The Star
    published: 2026-12-31
    accessed: 2027-01-02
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
geographies: [Singapore, Malaysia]
related: [theme--bank-cyber-incidents-december-2026]
raf_link: []
---

## Summary

The Record reports that Maybank Singapore said an attack on its online banking platform led to the loss of 227,000 dollars in unauthorised transfers (one publisher opened; uncorroborated). Other outlets, not opened, put the affected customers at about 1,160 and report that web banking was suspended.

## Facts

- Maybank Singapore said on 2026-12-27 that an attack on its online banking platform led to the loss of "$227,000" in unauthorised transfers. The Record; uncorroborated. [4]
- The Star and Yahoo News Singapore report about 1,160 affected customers and S$227,000 in unauthorised transfers (not opened). [1][3]
- Tempo and Yahoo News Singapore report that the Monetary Authority of Singapore (MAS) is following up with the bank (not opened). [2][3]
- Search extracts of The Star and Yahoo News Singapore pages say 138 customers had unauthorised transfers, web banking access was restricted from 2026-12-25 and the bank would reimburse them (not opened; uncorroborated). [1][3][6]
- **Update, 2027-01-02 (search extracts, not opened; uncorroborated):** MAS and the Cyber Security Agency reportedly said on 2026-12-30 that the incident stemmed from weaknesses in the authentication process of the bank's consumer internet banking application, and that affected customers had been reimbursed. [5][6] The Record links to a joint MAS and CSA release on cyber defences [4]; that release was not opened.

## Inferences

- None drawn on method. If the regulators' account is confirmed, the weakness was in internet-banking authentication and not only in customer credentials.

## Uncertainties

- **Evidence basis:** only [4] was opened (2027-01-02). The other sources rest on search extracts. Corroboration missing: a second independent publisher, opened; the MAS and CSA release (www.mas.gov.sg does not resolve from this session). Marked non-material until then.
- The Record writes "$227,000" without naming the currency.
- How the weaknesses were used, and whether customer credentials were also compromised, is not established.
- The outlets appear to relay the bank and the regulators, so they may not add independent origins.

## 2LoD implications

- **Operational vulnerability:** web-banking authentication, transaction authorisation and fraud detection.
- **Systemic or concentration risk:** if the weakness is confirmed, banks should check their own second-factor flows.
- **Geopolitical or macro-financial threat:** no attribution reported.
- **Material financial and regulatory impact:** reimbursement, channel suspension and supervisory scrutiny.

## Change log

- 2026-12-29 — created by forager (run 2026-12-29-forager-001)
- 2027-01-02 — corrected after guard and architect verdicts (run 2027-01-02-forager-002): added The Record, reported MAS and CSA authentication finding and reimbursement, claims attributed and numbered, confidence low, neutral title, channel inference replaced
