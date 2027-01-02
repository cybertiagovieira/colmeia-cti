---
id: incident--citrix-endpoint-management-cloud-breach
type: incident
title: "Citrix Endpoint Management cloud breach exposes customer credentials"
aliases: []
status: draft
proposal: new
tlp: CLEAR
confidence: moderate
materiality: material
sources:
  - url: https://therecord.media/citrix-cyberattack-breach-cloud
    title: "Citrix says breach exposed customers' device management credentials"
    publisher: The Record
    published: 2026-12-29
    accessed: 2027-01-02
    reliability: B
    credibility: 3
  - url: https://www.bleepingcomputer.com/news/security/citrix-urges-customers-to-rotate-api-keys-access-tokens-after-cloud-breach/
    title: "Citrix discloses breach, urges customers to rotate credentials"
    publisher: BleepingComputer
    published: 2026-12-29
    accessed: 2026-12-29
    reliability: B
    credibility: 3
  - url: https://www.securityweek.com/citrix-cloud-service-hacked-via-known-apache-vulnerability/
    title: "Citrix Cloud Service Hacked via Known Apache Vulnerability"
    publisher: SecurityWeek
    published: 2026-12-29
    accessed: 2026-12-29
    reliability: B
    credibility: 3
  - url: https://support.citrix.com/external/article/CTX697472/citrix-security-advisory-for-impact-of-c.html
    title: "Citrix Security Advisory for Impact of CVE-2026-90436 on Citrix Endpoint Management - XenMobile Server"
    publisher: Citrix
    published: 2026-12-28
    accessed: 2026-12-29
    reliability: A
    credibility: 2
  - url: https://fieldeffect.com/blog/citrix-cloud-breach-exposes-customer-credentials
    title: "Apache Axis flaw exploited in Citrix Endpoint Management"
    publisher: Field Effect
    published: 2026-12-29
    accessed: 2027-01-02
    reliability: B
    credibility: 3
  - url: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
    title: "Known Exploited Vulnerabilities Catalog"
    publisher: CISA
    accessed: 2027-01-02
    reliability: A
    credibility: 1
produced_by:
  bee: forager
  run: 2026-12-29-forager-001
  task: TASK-20261229-forager-weekly
validated_by: []
created: 2026-12-29
last_updated: 2027-01-02
review_by: 2027-03-29
attack_ids: [T1190]
cve_ids: [CVE-2026-90436]
sectors: []
geographies: []
related: [incident--ivanti-itsm-integration-credential-exposure]
raf_link: []
---

## Summary

An attacker breached the Citrix Endpoint Management cloud service on 2026-12-24 and stole customer data, including credentials and keys that organisations use to manage employee devices. A bank using the service should treat the secrets it stored there as exposed.

## Facts

- Citrix says an attacker broke into one of its cloud services on 2026-12-24 and stole customer data; it disclosed this on 2026-12-28. [1][5] BleepingComputer's item text says the same (page not opened). [2]
- The potentially compromised data includes credentials, tokens, certificates and keys. Citrix says it treats every credential and key stored for an affected customer as exposed, and advises all cloud customers, notified or not, to replace them. [1][5]
- The attacker exploited CVE-2026-90436, a flaw in Apache Axis 1.x. [1][5] SecurityWeek's item text reports an Apache Axis flaw (page not opened). [3]
- CISA added CVE-2026-90436 to KEV on 2026-11-18 [6], 36 days before the intrusion. [1][5]
- Self-hosted XenMobile Server was not part of the cloud breach, but Citrix says the same flaw is exploited against unpatched installations. [1][5] Fixed releases are the 10.15 RP15 and 10.16 RP10 hotfixes or later. [5] The Citrix bulletin CTX697472 itself was not opened. [4]
- Citrix says it rebuilt the service and removed the vulnerable component. It has not attributed the attack or said whether stolen credentials have been used. [1]

## Inferences

- It is likely (55-80%) that stolen device-management secrets will be tried against customer tenants, by analogy with the Ivanti ITSM credential exposure, where Ivanti and Microsoft report that shared credentials were used against customers (see incident--ivanti-itsm-integration-credential-exposure).
- A provider running a KEV-listed flaw more than a month after listing is evidence of weak provider patching; first-line reliance on provider attestations should be challenged.

## Uncertainties

- **Evidence basis:** [1], [5] and [6] were opened on 2027-01-02. [2] to [4] were not opened (the guard reports HTTP 403 for [2] and [3] and a blocked host for [4]).
- The Record and Field Effect both relay Citrix, the breached party, so independence is at publisher level only.
- The number and sector of affected customers is not known; no affected customer is named.
- Cloud and self-hosted customers need different actions: the former to replace exposed secrets, the latter to patch and check for compromise. [5]

## 2LoD implications

- **Operational vulnerability:** device-management secrets, directory and VPN credentials stored with a SaaS provider.
- **Systemic or concentration risk:** one provider's compromise exposes many customers' device fleets at once.
- **Geopolitical or macro-financial threat:** no attribution reported.
- **Material financial and regulatory impact:** possible ICT third-party incident assessment under DORA for customers in the EU; no loss reported.

## Change log

- 2026-12-29 — created by forager (run 2026-12-29-forager-001)
- 2027-01-02 — corrected after guard and architect verdicts (run 2027-01-02-forager-002): added Field Effect and KEV, facts numbered, linked to the merged Ivanti draft, sector label removed
