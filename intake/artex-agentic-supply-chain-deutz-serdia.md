---
id: campaign--artex-agentic-supply-chain-deutz-serdia
type: campaign
title: ARTEX-linked agentic supply-chain attack via DEUTZ SerDia update channel
aliases: [ARTEX]
status: draft
proposal: new
tlp: CLEAR
confidence: low
materiality: non-material
sources:
  - url: https://www.microsoft.com/en-us/security/blog/2026/12/14/agentic-offensive-framework-used-software-supply-chain-attack-affecting-hundreds/
    title: Agentic offensive framework used in software supply chain attack affecting hundreds
    publisher: Microsoft
    published: 2026-12-14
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
attack_ids: [T1195.002, T1059.001, T1059.003, T1059.005, T1547.001, T1218.011, T1555.003, T1555.004, T1552.001, T1552.004, T1082, T1016, T1005, T1048.002]
cve_ids: []
sectors: [financial-services]
geographies: []
related: []
raf_link: []
---

## Summary

Microsoft reports a supply-chain compromise of the update-hosting channel of DEUTZ AG's SerDia diagnostic software, with credential-stealing payloads that Microsoft assesses, with low confidence, were driven by an agentic offensive framework (ARTEX or a derivative). The technique (trusted-update abuse, then credential theft and cloud pivot) is reusable against software used by banks and their providers.

## Facts

- Malicious updates were pushed through the hosting service of the SerDia update channel; the official DEUTZ domain was not reported as compromised. Activity began 2026-12-02, wide distribution from 2026-12-03. [1]
- Over a thousand devices across hundreds of enterprises were affected. [1]
- Scripts were revised and redelivered seven times in under two hours. [1]
- ARTEX was open source until removed from GitHub in October 2026 and is used by several unrelated actors. [1]
- Microsoft names no threat actor. [1]

## Inferences

- Rapid script iteration is consistent with agentic tooling, but Microsoft says the indicators alone do not prove it; keep at low confidence.
- It is likely (55-80%) that other actors reuse the same pattern against widely deployed updaters, because the framework was public.

## Uncertainties

- Single publisher (Microsoft). No independent corroboration opened; CERT-FR (CERTFR-2026-CTI-011) and press items listed in the weekly digest are unopened leads.
- Whether any financial entity was affected is unknown.

## 2LoD implications

- **Operational vulnerability:** trusted software-update channels and browser-stored credentials on specialised workstations.
- **Systemic or concentration risk:** one compromised update channel reaches hundreds of enterprises at once.
- **Geopolitical or macro-financial threat:** no attribution; lowered skill barrier through commodity agentic frameworks.
- **Material financial and regulatory impact:** not assessed; no bank impact reported.

## Change log

- 2026-12-28 — created by forager (run 2026-12-28-forager-001)
