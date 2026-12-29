---
id: incident--ansible-galaxy-registry-breach
type: incident
title: "Red Hat Ansible Galaxy registry breach"
aliases: []
status: draft
proposal: new
tlp: CLEAR
confidence: moderate
materiality: material
sources:
  - url: https://www.bleepingcomputer.com/news/security/red-hat-takes-ansible-galaxy-offline-following-security-breach/
    title: "Red Hat takes Ansible Galaxy offline following security breach"
    publisher: BleepingComputer
    published: 2026-12-29
    accessed: 2026-12-29
    reliability: B
    credibility: 3
  - url: https://www.securityweek.com/red-hat-investigating-ansible-galaxy-hack/
    title: "Red Hat Investigating Ansible Galaxy Hack"
    publisher: SecurityWeek
    published: 2026-12-29
    accessed: 2026-12-29
    reliability: B
    credibility: 3
  - url: https://lava.security/blog/ansible-galaxy-zero-day-breach
    title: "Ansible Galaxy Registry Breach: Full Technical Details"
    publisher: Lava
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
attack_ids: [T1190]
cve_ids: []
sectors: [financial-services]
geographies: []
related: []
raf_link: []
---

## Summary

Red Hat took the Ansible Galaxy community hub offline while it investigates a breach reported by the security firm Lava. Galaxy content is widely used to automate infrastructure, so this is a software supply-chain question for any bank that pulls collections from it.

## Facts

- Red Hat took Ansible Galaxy offline while investigating a breach that Lava reported. [1]
- A zero-day flaw let an attacker run code during collection imports and expose API tokens, GitHub tokens and admin credentials in public logs. [2]
- (search) Lava dates the intrusion to 2026-12-07 and its discovery to 2026-12-26. [3]

## Inferences

- Collections downloaded since 2026-12-07 warrant review until Red Hat reports on integrity. Tampering is possible but not reported.

## Uncertainties

- **Evidence basis:** the source pages were not opened (hosts blocked). Facts are what the publishers' own item text in the 2026-12-29 feed snapshot states, unless marked (search).
- (search) Red Hat has not published a root cause or said whether any published collection was altered.
- The zero-day detail originates with Lava.

## 2LoD implications

- **Operational vulnerability:** automation pipelines that pull unpinned public content with privileged credentials.
- **Systemic or concentration risk:** a shared registry feeds many institutions and their providers.
- **Geopolitical or macro-financial threat:** no attribution reported.
- **Material financial and regulatory impact:** no loss reported; possible change-management and third-party evidence requests.

## Change log

- 2026-12-29 — created by forager (run 2026-12-29-forager-001)
