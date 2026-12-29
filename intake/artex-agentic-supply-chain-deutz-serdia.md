---
id: campaign--artex-agentic-supply-chain-deutz-serdia
type: campaign
title: Credential theft via DEUTZ SerDia updater (agentic framework, potentially ARTEX-derived)
aliases: []
status: draft
proposal: new
tlp: CLEAR
confidence: low
materiality: material
sources:
  - url: https://www.microsoft.com/en-us/security/blog/2026/12/14/agentic-offensive-framework-used-software-supply-chain-attack-affecting-hundreds/
    title: Agentic offensive framework used in software supply chain attack affecting hundreds
    publisher: Microsoft
    published: 2026-12-14
    accessed: 2026-12-29
    reliability: B
    credibility: 3
  - url: https://fieldeffect.com/blog/credential-stealing-vbs-malware-deutz
    title: Credential-stealing VBS malware references DEUTZ
    publisher: Field Effect
    published: 2026-12-04
    accessed: 2026-12-29
    reliability: C
    credibility: 3
  - url: https://www.cert.cyber.gouv.fr/uploads/CERTFR-2026-CTI-011.pdf
    title: Menace associée aux environnements agentiques offensifs et recommandations (CERTFR-2026-CTI-011)
    publisher: CERT-FR (ANSSI)
    published: 2026-12-21
    accessed: 2026-12-29
    reliability: A
    credibility: 2
produced_by:
  bee: forager
  run: 2026-12-28-forager-001
  task: TASK-20261228-forager-weekly
validated_by: []
created: 2026-12-28
last_updated: 2026-12-29
review_by: 2027-03-28
attack_ids: [T1195.002, T1059.001, T1059.003, T1059.005, T1547.001, T1218.011, T1555.003, T1555.004, T1552.001, T1552.004, T1082, T1016, T1005, T1048.002]
cve_ids: []
sectors: [financial-services]
geographies: []
related: []
raf_link: []
---

## Summary

Microsoft and Field Effect each report credential-stealing VBScript malware on Windows endpoints that references DEUTZ and its SerDia diagnostic software. Microsoft reports that the hosting service of the SerDia update channel was breached, and assesses that an agentic offensive framework was used, with lower confidence that it was ARTEX-derived; Field Effect had not determined how the malware was delivered. Trusted-updater abuse and theft of browser, Windows, SSH and cloud credentials are relevant to software used by banks and their providers.

## Facts

**Observed by both Microsoft [1] and Field Effect [2]**

- VBScript files under `C:\ProgramData\zz9911probe\`, in several versions, referring to DEUTZ. [1][2]
- The scripts collect browser, Windows Credential Manager and DPAPI data, SSH keys, and Amazon Web Services and Git credentials, and upload to a path on `deutz-diagnose[.]de`. [1][2]

**Field Effect only [2]** (published 2026-12-04)

- VBS malware detected on 2026-12-03 across multiple client environments; it also collects stored Wi-Fi keys.
- `DeutzUpdateTool.exe`, the SerDia update tool, was uploading more data than it downloaded on affected endpoints; Field Effect had not determined what was sent, where, or whether it relates to the malware.
- The updater re-delivers the files after antivirus quarantine. Field Effect also states that delivery and execution are still under investigation, and that it has not determined whether DEUTZ or Sontheim software is involved in delivery; it was investigating a potential compromise of an update channel.

**Microsoft only [1]** (not confirmed by a second publisher)

- Threat actors breached the hosting service of the company's update channel and pushed malicious updates; the official `deutz[.]com` domain shows no indication of impact. Microsoft could not confirm that the specific update script was compromised and calls it the likely path.
- First beacons installed from 2026-12-02 19:00 UTC; wide distribution from 2026-12-03 01:00 UTC.
- Over a thousand devices across hundreds of enterprises were affected.
- The collection script was revised and redelivered seven times in under two hours.
- The listed targets are capabilities found in the scripts, not a confirmed inventory of stolen data.
- Microsoft assesses that an agentic offensive framework, potentially ARTEX-derived, was used; it has lower confidence in attributing the activity to a specific framework.
- ARTEX is a formerly open-source framework used by multiple unrelated actors, so its use does not by itself link the operation to a campaign or actor. Since its removal from GitHub in October 2026 it has persisted through community forks, localized versions, archived copies and closed sources.
- The post names no threat actor.

**Behaviour behind the ATT&CK ids** (mapping and descriptions from Microsoft [1])

- T1195.002: payloads delivered through the diagnostic software updater (Field Effect maps the same id to re-delivery by the updater [2]).
- T1059.005: Windows Script Host runs the campaign VBScript files.
- T1059.001: a hidden PowerShell helper, run with execution-policy bypass, attempts browser-key recovery.
- T1059.003: `cmd.exe` used for discovery and registry queries.
- T1547.001: scripts and a shortcut written to the all-users Startup folder and launched at sign-in.
- T1218.011: campaign DLLs invoked through `rundll32`.
- T1555.003: browser credential databases collected and DPAPI key recovery attempted (also [2]).
- T1555.004: stored Windows credentials enumerated and credential-store files targeted (also [2]).
- T1552.001: AWS, Git, netrc and remote-access configuration files targeted.
- T1552.004: SSH private keys and selected key files targeted (also [2]).
- T1082 and T1016: `whoami`, `ipconfig` and installed-program enumeration.
- T1005: files copied and staged locally.
- T1048.002: HTTPS POST of text and base64-encoded files to a collector. Field Effect maps this exfiltration to T1041 instead. [2]

**Context**

- CERT-FR's report of 2026-12-21 names Artex among agentic offensive environments and reports more mass compromises facilitated by them in 2026. It does not mention DEUTZ or SerDia. [3]

## Inferences

- Rapid script iteration is consistent with agentic tooling, but Microsoft says iterative scripts and naming patterns alone do not prove that a framework directed the operation; confidence stays low.
- It is likely (55-80%) that other actors reuse agentic frameworks of this family, because ARTEX persists through forks and archived copies and is used by unrelated actors [1]. This judgement is about the framework, not about further compromise of software updaters.

## Uncertainties

- The breach of the update channel, the start time, the scale, the seven revisions and the framework assessment rest on Microsoft alone. Press coverage that repeats Microsoft is not a second source.
- **Disagreement or gap on `deutz-diagnose[.]de`:** Microsoft treats it as the domain the legitimate updater pulls from, which was breached; Field Effect calls it the upload destination, had not determined who operates it, and reports from public records that it appears to use DNS infrastructure separate from DEUTZ and Sontheim, with a first TLS certificate on 2026-10-29. The two posts are ten days apart.
- Whether any financial entity was affected is unknown.
- **Grading:** Microsoft is graded credibility 3, below its default of 2, because its delivery, scale and attribution findings are not confirmed by the other source. Field Effect is not in the source registry; C3 is provisional.

## 2LoD implications

- **Operational vulnerability:** trusted software-update channels and credentials stored in browsers and Windows on specialised workstations.
- **Systemic or concentration risk:** per Microsoft, one update channel reached hundreds of enterprises.
- **Geopolitical or macro-financial threat:** no attribution; agentic frameworks lower the skill barrier (CERT-FR [3]).
- **Material financial and regulatory impact:** not assessed; no bank impact reported.

## Change log

- 2026-12-28 — created by forager (run 2026-12-28-forager-001)
- 2026-12-29 — corrected after guard and architect verdicts (run 2026-12-29-forager-002): added Field Effect and CERT-FR, separated single-source claims, fixed the framework assessment, removed cloud pivot and the ARTEX alias, described ATT&CK behaviour, set material
