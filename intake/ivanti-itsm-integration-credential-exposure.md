---
id: incident--ivanti-itsm-integration-credential-exposure
type: incident
title: Ivanti ITSM integration-credential exposure and Storm-3429 Entra ID abuse
aliases: [Storm-3429]
status: draft
proposal: new
tlp: CLEAR
confidence: low
materiality: non-material
sources:
  - url: https://www.microsoft.com/en-us/security/blog/2026/12/22/storm-3429-aofs-targets-ivanti-integration-credentials-microsoft-graph-reconnaissance-mailbox-access/
    title: Storm-3429 uses AOFs and targets Ivanti integration credentials for Microsoft Graph reconnaissance and mailbox access
    publisher: Microsoft
    published: 2026-12-22
    accessed: 2026-12-28
    reliability: B
    credibility: 3
produced_by:
  bee: forager
  run: 2026-12-28-forager-001
  task: TASK-20261228-forager-weekly
validated_by: []
created: 2026-12-28
last_updated: 2026-12-28
review_by: 2027-03-28
attack_ids: [T1199, T1078.004, T1098.001, T1552.008, T1555.006, T1087.004, T1069.003, T1580, T1114.002, T1119]
cve_ids: []
sectors: [financial-services]
geographies: []
related: [campaign--artex-agentic-supply-chain-deutz-serdia]
raf_link: []
---

## Summary

A database holding customer-shared integration credentials of Ivanti IT Service Management was accessed. Microsoft reports Storm-3429, assessed to use an agentic offensive framework, then used those secrets against customers' Entra ID app registrations to read directory, Intune and mailbox data. A SaaS-provider credential store becomes a path into customer tenants.

## Facts

- Ivanti reported the database access and suspended its ITSM cloud environments; its advisory is dated 2026-12-21 (per Microsoft; Ivanti page not opened). [1]
- Earliest observed sign-in 2026-12-18 08:13 UTC. [1]
- Access used stolen client secrets of single-tenant app registrations; the actor added credentials to other apps and, in some tenants, reached Azure resources (storage keys, AKS admin credentials, Key Vault). [1]
- No CVE is named; this is a credential exposure. [1]

## Inferences

- It is likely (55-80%) that any bank using Ivanti ITSM integrations with Entra ID is a candidate for review, regardless of confirmed compromise.

## Uncertainties

- Single publisher; Ivanti's advisory and the scope of affected customers are unverified.
- No financial institution is reported as affected.

## 2LoD implications

- **Operational vulnerability:** long-lived client secrets on workload identities; broad mailbox permissions.
- **Systemic or concentration risk:** one SaaS credential store exposes many customer tenants.
- **Geopolitical or macro-financial threat:** none attributed.
- **Material financial and regulatory impact:** third-party incident-notification duties may apply if a bank is a customer; not assessed.

## Change log

- 2026-12-28 — created by forager (run 2026-12-28-forager-001)
