---
id: incident--ansible-galaxy-registry-breach
type: incident
title: "Ansible Galaxy security incident, December 2026"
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
  - url: https://github.com/ansible-community/status-page/issues/42
    title: "Ansible Community status page, issue 42"
    publisher: Ansible Community
    accessed: 2027-01-02
    reliability: A
    credibility: 2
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
sectors: []
geographies: []
related: []
raf_link: []
---

## Summary

Red Hat took the Ansible Galaxy community hub offline while it investigated a security breach reported by the security firm Lava. The operator reportedly restored limited service on 2026-12-30. Galaxy content is widely used to automate infrastructure, so this is a software supply-chain question for any bank that pulls collections from it.

## Facts

- BleepingComputer reports that Red Hat took Ansible Galaxy offline while investigating a breach that Lava had reported. [1] SecurityWeek's headline reports that Red Hat was investigating. [2]
- Lava's account, as relayed by SecurityWeek (one origin, uncorroborated): a zero-day flaw let an attacker run code during collection imports and expose API tokens, GitHub tokens and admin credentials in public logs. [2]
- Lava reportedly dates the intrusion to 2026-12-07 and its discovery to 2026-12-26 (search extract; one origin, uncorroborated). [3]
- **Update, 2027-01-02 (operator's status page; one origin, uncorroborated):** limited service since 2026-12-30, with downloads on and uploads off; tokens invalidated; no evidence of tampering found so far; the review continues. [4] The forager did not open this page; the guard reports having opened it on 2027-01-02.

## Inferences

- Collections pulled shortly before the registry went offline warrant review until the operator closes its review. The window is not established: Lava's start date is uncorroborated.

## Uncertainties

- **Evidence basis:** no source page was opened by the forager. [1] and [2] are cited only for what their own item text in the 2026-12-29 feed snapshot states; [3] is a search extract; [4] is as the guard reports it. The github.com page is outside this session's access.
- Downloads being available again does not by itself show that published content is intact; the operator's review is not final.
- No root cause statement from the operator is recorded here.
- The zero-day and exposed-credential details originate with Lava, so no ATT&CK technique is mapped.

## 2LoD implications

- **Operational vulnerability:** automation pipelines that pull unpinned public content with privileged credentials.
- **Systemic or concentration risk:** a shared registry feeds many institutions and their providers.
- **Geopolitical or macro-financial threat:** no attribution reported.
- **Material financial and regulatory impact:** no loss reported; possible change-management and third-party evidence requests.

## Change log

- 2026-12-29 — created by forager (run 2026-12-29-forager-001)
- 2027-01-02 — corrected after guard and architect verdicts (run 2027-01-02-forager-002): operator status cited as reported by the guard, Lava details attributed and marked uncorroborated, sector label and T1190 removed, neutral title
