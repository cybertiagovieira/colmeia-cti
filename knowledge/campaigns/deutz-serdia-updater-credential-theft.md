---
id: campaign--deutz-serdia-updater-credential-theft
type: campaign
title: Credential theft via the DEUTZ SerDia updater
aliases: []
status: validated
tlp: CLEAR
confidence: moderate
materiality: material
sources:
  - url: https://www.microsoft.com/en-us/security/blog/2026/12/14/agentic-offensive-framework-used-software-supply-chain-attack-affecting-hundreds/
    title: Agentic offensive framework used in software supply chain attack affecting hundreds
    publisher: Microsoft
    published: 2026-12-14
    accessed: 2026-12-30
    reliability: B
    credibility: 2
  - url: https://fieldeffect.com/blog/credential-stealing-vbs-malware-deutz
    title: Credential-stealing VBS malware references DEUTZ
    publisher: Field Effect
    published: 2026-12-04
    accessed: 2026-12-30
    reliability: C
    credibility: 3
  - url: https://www.cert.cyber.gouv.fr/uploads/CERTFR-2026-CTI-011.pdf
    title: Menace associée aux environnements agentiques offensifs et recommandations (CERTFR-2026-CTI-011)
    publisher: CERT-FR (ANSSI)
    published: 2026-12-21
    accessed: 2026-12-30
    reliability: A
    credibility: 2
  - url: https://blackpointcyber.com/blog/zzstealer-abusing-the-software-supply-chain-for-credential-theft/
    title: "ZZStealer: Abusing the Software Supply Chain for Credential Theft"
    publisher: Blackpoint Cyber
    published: 2026-12-07
    accessed: 2026-12-30
    reliability: C
    credibility: 3
produced_by:
  bee: forager
  run: 2026-12-28-forager-001
  task: TASK-20261228-forager-weekly
validated_by:
  - bee: guard
    date: 2027-01-02
    report: https://github.com/cybertiagovieira/colmeia-cti/pull/10#issuecomment-8295021313
  - bee: architect
    date: 2027-01-02
    report: https://github.com/cybertiagovieira/colmeia-cti/pull/10#issuecomment-8294972085
  - bee: arbiter
    date: 2027-01-02
    report: https://github.com/cybertiagovieira/colmeia-cti/pull/10#issuecomment-8295110076
created: 2026-12-28
last_updated: 2027-01-02
review_by: 2027-03-28
attack_ids: [T1195.002, T1059.001, T1059.003, T1059.005, T1547.001, T1218.011, T1555.003, T1555.004, T1552.001, T1552.004, T1033, T1518, T1016, T1005, T1048.002]
cve_ids: []
sectors: []
geographies: []
related: []
raf_link: []
---

## Summary

Microsoft, Field Effect and Blackpoint Cyber each report credential-stealing malware on Windows endpoints linked to DEUTZ's SerDia diagnostic software. Microsoft and Blackpoint trace its delivery to the legitimate updater, `DeutzUpdateTool.exe`. Microsoft alone reports the scale and assesses that an agentic offensive framework was used, with lower confidence that it was ARTEX-derived (both uncorroborated). Trusted-updater abuse and theft of browser, Windows, SSH and cloud credentials are relevant to software used by banks and their providers.

## Facts

**Two or more publishers**

- A VBScript-based toolkit staged in `C:\ProgramData\zz9911probe\`, in several versions, referring to DEUTZ. [1][2][4]
- It targets browser and Windows Credential Manager data, DPAPI material, SSH keys, and Amazon Web Services and Git credentials, and is configured to upload to a path on `deutz-diagnose[.]de`. [1][2][4] It also targets stored Wi-Fi keys or profiles. [2][4]
- Field Effect and Blackpoint each detected it on 2026-12-03 across multiple customer environments. [2][4]
- Delivery came through the DEUTZ updater: Microsoft reports payloads written by `DeutzUpdateTool.exe`; Blackpoint traced the activity to the same process from its endpoint telemetry. [1][4]
- The update channel was compromised: Microsoft reports that threat actors breached the hosting service of the company's update channel [1]; Blackpoint presents the incident as a compromised update mechanism and reports DEUTZ statements placing it at an external service provider [4]. (The hosting-service detail is Microsoft's alone and the DEUTZ statements are relayed by Blackpoint alone; each uncorroborated.)
- `deutz-diagnose[.]de` is a domain that legitimate DEUTZ software uses. [1][4]

**Microsoft only [1]** (uncorroborated)

- First beacons installed from 2026-12-02 19:00 UTC; wide distribution from 2026-12-03 01:00 UTC.
- Over a thousand devices across hundreds of enterprises were affected.
- The collection script was revised and redelivered seven times in under two hours.
- Microsoft could not confirm that the specific update script was compromised and calls it the likely path. The official `deutz[.]com` domain shows no indication of impact.
- The listed targets are capabilities found in the scripts, not a confirmed inventory of stolen data.
- Microsoft assesses that an agentic offensive framework, potentially ARTEX-derived, was used; it has lower confidence in attributing the activity to a specific framework.
- ARTEX is a formerly open-source framework used by multiple unrelated actors, so its use does not by itself link the operation to a campaign or actor. Since its removal from GitHub in October 2026 it has persisted through community forks, localized versions, archived copies and closed sources.
- The post names no threat actor.

**Field Effect only [2]** (published 2026-12-04; uncorroborated)

- `DeutzUpdateTool.exe` was uploading more data than it downloaded on affected endpoints; Field Effect had not determined what was sent, where, or whether it relates to the malware.
- The updater re-delivers the files after antivirus quarantine. Field Effect also states that delivery and execution were still under investigation and that it had not determined whether DEUTZ or Sontheim software was involved in delivery.

**Blackpoint only [4]** (published 2026-12-07; uncorroborated)

- Blackpoint assesses that threat actors will likely continue to abuse trusted software-update channels over the next 12 months.
- Blackpoint names the toolkit ZZStealer and identified no function for receiving or executing remote commands in the components it recovered. It recorded that the PowerShell component checks for Chromium App-Bound Encryption and found no functionality able to bypass it. Microsoft reports early beacon variants that download PowerShell from `deutz-diagnose[.]de` and execute it (Microsoft only; uncorroborated) [1].
- As reported by Blackpoint (DEUTZ's own statements were not opened; its hosts are refused by the network policy): on 2026-12-03 DEUTZ said the SerDia Update Tool is operated by an external service provider, that the source of the malware was disabled, the receiving server taken offline and further distribution through the channel prevented, with updates then unavailable; on 2026-12-07 it confirmed that the incident occurred at one of its service providers.

**Behaviour behind the ATT&CK ids** (descriptions from Microsoft [1]; mapping from Microsoft except where marked as the hive's). A description that cites no other publisher is Microsoft's alone and uncorroborated.

- T1195.002: payloads delivered through the diagnostic software updater (also Blackpoint [4]; Field Effect maps the same id to re-delivery by the updater [2]).
- T1059.005: Windows Script Host runs the campaign VBScript files.
- T1059.001: a hidden PowerShell helper, run with execution-policy bypass, attempts browser-key recovery.
- T1059.003: `cmd.exe` used for discovery and registry queries.
- T1547.001: scripts and a shortcut written to the all-users Startup folder and launched at sign-in.
- T1218.011: campaign DLLs invoked through `rundll32`.
- T1555.003: browser credential databases collected and DPAPI key recovery attempted (also [2][4]).
- T1555.004: stored Windows credentials enumerated and credential-store files targeted (also [2][4]).
- T1552.001: AWS, Git, netrc and remote-access configuration files targeted.
- T1552.004: SSH private keys and selected key files targeted (also [2]).
- T1033, T1518 and T1016: `whoami`, installed-program enumeration and `ipconfig` respectively. T1033 and T1518 are the hive's mapping; Microsoft's table lists these commands under T1082 and T1016.
- T1005: files copied and staged locally.
- T1048.002: HTTPS POST of text and base64-encoded files to a collector. Field Effect maps this exfiltration to T1041 instead. [2]

**Context**

- One origin, uncorroborated: a report of 2026-12-21 by France's C4 (ANSSI, COMCYBER, DGA, DGSE and DGSI), published by CERT-FR, names Artex among agentic offensive environments and reports more mass compromises facilitated by them in 2026. It says these platforms lower the technical level needed for large attacks and have been misused by various malicious actors. It does not mention DEUTZ or SerDia. [3]

## Inferences

- Confidence is moderate that the DEUTZ updater delivered a credential stealer after a compromise of its update channel: three publishers report the malware and two trace delivery to the updater. It does not extend to the agentic-framework judgement, which stays low.
- It is likely (55-80%) that malicious actors will use agentic offensive frameworks such as ARTEX again, because Microsoft reports ARTEX in use by multiple unrelated actors [1] and France's C4 reports that such frameworks, naming Artex among them, have been misused by various malicious actors [3]. This judgement is about the frameworks, not about how this campaign was run.

## Uncertainties

- The start time, scale, seven revisions and framework assessment rest on Microsoft alone and are uncorroborated.
- **Agentic tooling (Microsoft only, uncorroborated):** Microsoft reads the rapid script iteration as consistent with agentic tooling, and says iterative scripts and naming patterns alone do not prove that a framework directed the operation.
- **How the channel was compromised:** only Microsoft describes a breach of the hosting service (uncorroborated). Field Effect had not determined the delivery route on 2026-12-04.
- **Disagreement or gap on `deutz-diagnose[.]de`:** Microsoft and Blackpoint treat it as a domain used by legitimate DEUTZ software. Field Effect had not determined who operates it and reported from public records that it appears to use DNS infrastructure separate from DEUTZ and Sontheim, with a first TLS certificate on 2026-10-29 (Field Effect only; uncorroborated).
- The absence of a remote-command function in the components Blackpoint recovered does not show that no remote code was fetched, given the download-and-execute variants that Microsoft alone reports (uncorroborated).
- How much data was actually taken is not established.
- Whether any financial entity was affected is unknown.
- **Grading:** Field Effect and Blackpoint are not in the source registry; C3 is provisional for both. CERT-FR is not in the registry either; A2 matches `scripts/feeds.yaml`.

## 2LoD implications

- **Operational vulnerability:** trusted software-update channels and credentials stored in browsers and Windows on specialised workstations; removing the malware leaves uploaded credentials valid until rotated [1][2].
- **Systemic or concentration risk:** one product's updater delivered the stealer to multiple organisations [1][4], so a single compromised update channel is a shared point of exposure.
- **Geopolitical or macro-financial threat:** no attribution.
- **Material financial and regulatory impact:** not assessed; no bank impact reported.

## Change log

- 2026-12-28 — created by forager (run 2026-12-28-forager-001)
- 2026-12-29 — corrected after guard and architect verdicts (run 2026-12-29-forager-002): added Field Effect and CERT-FR, separated single-source claims, fixed the framework assessment, removed cloud pivot and the ARTEX alias, described ATT&CK behaviour, set material
- 2026-12-30 — corrected after second verdicts (run 2026-12-30-forager-002): renamed from campaign--artex-agentic-supply-chain-deutz-serdia, added Blackpoint Cyber, restated which claims have two publishers, confidence moderate
- 2026-12-30 — corrected after third verdicts (run 2026-12-30-forager-004): neutral title, labelled single-publisher statements, set Microsoft's remote-download report beside Blackpoint's finding, named C4
- 2026-12-30 — corrected after architect verdict (run 2026-12-30-forager-005): replaced T1082 with T1033 and T1518 (hive mapping)
- 2026-12-30 — aligned with the single-publisher rule (run 2026-12-30-forager-007): rebuilt the reuse judgement on Microsoft and C4, moved single-publisher points from Inferences and 2LoD to Facts or Uncertainties, marked them uncorroborated
- 2027-01-02 — origin labelling (run 2027-01-02-forager-001): marked remaining single-origin statements, including the C4 context; removed the financial-services sector label, which no source supports
- 2027-01-02 — promoted to knowledge/ by architect (run 2027-01-02-architect-005) after guard APPROVE, architect APPROVE and arbiter ACCEPT
