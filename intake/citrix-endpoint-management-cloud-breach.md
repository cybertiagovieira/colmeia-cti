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
    accessed: 2026-12-29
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
produced_by:
  bee: forager
  run: 2026-12-29-forager-001
  task: TASK-20261229-forager-weekly
validated_by: []
created: 2026-12-29
last_updated: 2026-12-29
review_by: 2027-03-29
attack_ids: [T1190]
cve_ids: [CVE-2026-90436]
sectors: [financial-services]
geographies: []
related: []
raf_link: []
---

## Summary

An attacker breached the Citrix Endpoint Management cloud service on 2026-12-24 and stole customer data, including credentials and API keys that organisations use to manage employee devices. A bank using the service should treat the secrets it stored there as exposed.

## Facts

- Citrix says the attacker broke into one of its cloud services on Christmas Eve and stole customer data. [1][2]
- Stolen data includes credentials and API keys; Citrix urges customers to rotate them. [2]
- The attacker exploited an Apache Axis flaw in the service. [3]
- (search) The flaw is CVE-2026-90436. Citrix bulletin CTX697472 (2026-12-28) reports exploitation of unmitigated self-hosted XenMobile Server; fixes are the 10.15 RP15 and 10.16 RP10 hotfixes. [4]
- (search) CISA added CVE-2026-90436 to KEV on 2026-11-18, 36 days before the intrusion.

## Inferences

- It is likely (55-80%) that stolen device-management secrets will be tried against customer tenants, as Microsoft reported after the Ivanti ITSM credential exposure (draft in pull request 10).
- A provider running a KEV-listed flaw more than a month after listing is evidence of weak provider patching; first-line reliance on provider attestations should be challenged.

## Uncertainties

- **Evidence basis:** the source pages were not opened (hosts blocked). Facts are what the publishers' own item text in the 2026-12-29 feed snapshot states, unless marked (search).
- The number and sector of affected customers is not known; no bank is named.
- Apparent conflict: the bulletin says cloud customers need no action to remediate the CVE, while press reports Citrix urging rotation. The two address different things (patching and exposed secrets); confirm in the Citrix pages.
- Publishers relay Citrix's own statement, so independence is at publisher level only.

## 2LoD implications

- **Operational vulnerability:** device-management secrets, directory and VPN credentials stored with a SaaS provider.
- **Systemic or concentration risk:** one provider's compromise exposes many customers' device fleets at once.
- **Geopolitical or macro-financial threat:** no attribution reported.
- **Material financial and regulatory impact:** possible ICT third-party incident assessment under DORA for customers in the EU; no loss reported.

## Change log

- 2026-12-29 — created by forager (run 2026-12-29-forager-001)
