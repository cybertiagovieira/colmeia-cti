---
id: incident--bank-of-valletta-customer-data-breach
type: incident
title: "Bank of Valletta cyber incident, December 2026"
aliases: []
status: draft
proposal: new
tlp: CLEAR
confidence: low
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
  - url: https://therecord.media/european-banks-shut-online-services-amid-ai-fears
    title: "European banks shut off online services as cyberattacks surge"
    publisher: The Record
    published: 2026-12-31
    accessed: 2027-01-02
    reliability: B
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
geographies: [Malta, European Union]
related: [theme--bank-cyber-incidents-december-2026]
raf_link: []
---

## Summary

The Record reports that Bank of Valletta, a euro-area bank, confirmed a cyber incident affecting the confidentiality of customer information (one publisher opened; uncorroborated). Maltese outlets, not opened, report that online and mobile banking were suspended for a second time within days.

## Facts

- The bank confirmed on 2026-12-28 a cyber incident affecting the confidentiality of customers' information and said it had not identified any unauthorised transactions. The Record; uncorroborated. [4] The Malta Independent's headline (not opened) carries the same statement on confidentiality. [1]
- Newsbook reports that online and mobile banking remained suspended after the confirmation (not opened; uncorroborated). [2]
- TVMnews reports that an earlier suspension at BOV and APS Bank had been resolved, reportedly by 2026-12-24 (not opened; uncorroborated). [3]
- **Update, 2027-01-02 (The Record, 2026-12-31; uncorroborated):** the Malta Financial Services Authority and the Central Bank of Malta said on 2026-12-30 that cyber incidents had increased significantly in the last quarter and that banks had confirmed client funds remained adequately safeguarded. APS Bank restricted international access to its online services. [4]

## Inferences

- None drawn: the sequence of suspensions rests on pages not opened.

## Uncertainties

- **Evidence basis:** only [4] was opened (2027-01-02). [1] to [3] rest on search extracts. Corroboration missing: a second independent publisher, opened. Marked non-material until then.
- The number of customers, the data types and the entry point are not disclosed in what was read.
- The regulators' statement, as reported, does not name Bank of Valletta's incident; no ECB statement on this bank was found.
- Current service status is not established.

## 2LoD implications

- **Operational vulnerability:** containment and recovery testing before digital channels are reopened.
- **Systemic or concentration risk:** if confirmed, two banks in one small market restricted services in the same period.
- **Geopolitical or macro-financial threat:** no attribution reported.
- **Material financial and regulatory impact:** DORA incident classification and GDPR notification are the likely regulatory routes; status unknown.

## Change log

- 2026-12-29 — created by forager (run 2026-12-29-forager-001)
- 2027-01-02 — corrected after guard and architect verdicts (run 2027-01-02-forager-002): added The Record and the MFSA and central bank statement, claims attributed and numbered, confidence low, neutral title, second-suspension inference removed
