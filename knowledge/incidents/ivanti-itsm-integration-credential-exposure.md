---
id: incident--ivanti-itsm-integration-credential-exposure
type: incident
title: Ivanti ITSM integration-credential exposure and Entra ID tenant abuse
aliases: []
status: validated
tlp: CLEAR
confidence: moderate
materiality: material
sources:
  - url: https://www.microsoft.com/en-us/security/blog/2026/12/22/storm-3429-aofs-targets-ivanti-integration-credentials-microsoft-graph-reconnaissance-mailbox-access/
    title: Storm-3429 uses AOFs and targets Ivanti integration credentials for Microsoft Graph reconnaissance and mailbox access
    publisher: Microsoft
    published: 2026-12-22
    accessed: 2026-12-30
    reliability: B
    credibility: 2
  - url: https://www.securityweek.com/ivanti-halts-itsm-cloud-in-response-to-ai-assisted-cyberattack/
    title: Ivanti Halts ITSM Cloud in Response to AI-Assisted Cyberattack
    publisher: SecurityWeek
    published: 2026-12-22
    accessed: 2026-12-29
    reliability: B
    credibility: 3
  - url: https://www.bleepingcomputer.com/news/security/ivanti-suspends-itsm-cloud-environments-after-ai-powered-cyberattack/
    title: Ivanti shuts down ITSM cloud services after AI-driven cyberattack
    publisher: BleepingComputer
    published: 2026-12-22
    accessed: 2026-12-30
    reliability: B
    credibility: 3
  - url: https://hub.ivanti.com/s/article/Ivanti-IT-Service-Management-Security-Incident?language=en_US
    title: Ivanti IT Service Management Security Incident
    publisher: Ivanti
    published: 2026-12-21
    accessed: 2026-12-30
    reliability: A
    credibility: 2
  - url: https://www.bleepingcomputer.com/news/security/ivanti-warns-of-max-severity-itsm-remote-code-execution-flaw/
    title: Ivanti warns of max-severity ITSM remote code execution flaw
    publisher: BleepingComputer
    published: 2026-12-09
    accessed: 2026-12-30
    reliability: B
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
attack_ids: [T1199, T1078.004, T1098.001, T1555.006, T1087.004, T1069.003, T1580, T1114.002, T1119]
cve_ids: []
sectors: [financial-services]
geographies: []
related: []
raf_link: []
---

## Summary

Ivanti reports that a database holding credentials that customers shared with Ivanti IT Service Management (ITSM) was accessed, and it suspended its commercial ITSM cloud environments (Ivanti alone; uncorroborated). Ivanti tells all commercial ITSM customers to consider shared credentials compromised and reports that hundreds of customers have seen attempted exploitation (Ivanti alone; uncorroborated). Microsoft reports that an actor it tracks as Storm-3429 used such secrets against customers' Entra ID app registrations to read directory, Intune and, in some tenants, mailbox data (the actor name and this account of what was read are Microsoft's alone; uncorroborated).

## Facts

**The exposure (Ivanti's advisory [4], created 2026-12-21, last modified 2026-12-29, read 2026-12-30)**

Everything in this section has one origin, Ivanti, and is uncorroborated. Where Microsoft [1], SecurityWeek [2] or BleepingComputer [3] is cited, it relays Ivanti and adds no second origin.

- The page says "all" Ivanti ITSM cloud environments are suspended, and separately that the FedRAMP environment was not taken offline. Ivanti identified an accessed database storing credentials that customers shared with ITSM, which "may have been impacted". [4] Microsoft relays the database access and BleepingComputer the suspension. [1][3]
- First activity was recorded on 2026-12-17, initially contained to the WAZ environment; from 2026-12-20 Ivanti observed activity in other environments, with suspicious logins initially from Hong Kong, China and Singapore. [4]
- Update of 2026-12-22: the shared credentials "should be considered compromised and should be rotated", for all ITSM commercial customers; Ivanti has "received reports from hundreds of customers who have seen attempted exploitation". The same update says inbound traffic that appears to be from ITSM, particularly service-principal traffic, should be considered malicious and prohibited. [4]
- Elsewhere the same page says harvested credentials have been used on "a limited number of customers' environments". [4] SecurityWeek, relaying Ivanti on 2026-12-22, said at least one customer environment was compromised [2] (relayed by SecurityWeek; not re-verified, page refused on 2026-12-30).
- Customer data: as SecurityWeek and BleepingComputer quoted Ivanti on 2026-12-22, it was "only aware of a handful of customers whose data may have been impacted" [2][3]; the advisory as read on 2026-12-30 says one customer whose tenant data may have been impacted [4].
- The advisory calls it an automated attack originating from AI tooling, "including at least ARTEX", that abused legitimate functionality. Ivanti does not believe at this time that a zero-day was used, and says its investigation is ongoing. [4] No CVE is named for this incident.
- ITAM, on the same platform, is also suspended, and credentials shared with it should be treated as compromised. The FedRAMP environment was not taken offline; Ivanti had "currently" seen no impact on it and was still monitoring. [4]
- The advisory's rotation list includes Entra ID, mail, directory, SAML, business-application and file-transfer credentials. [4]

**Activity in customer tenants**

- Nomios says it observed failed and successful authentication with application credentials, followed by Microsoft Graph requests for directory information and resources reachable through the integrations. [2] (One origin, Nomios, relayed by SecurityWeek; uncorroborated, not re-verified, and not used for the confidence rating.)

**Microsoft only [1]** (uncorroborated)

- Microsoft's earliest observed successful service-principal sign-in was on 2026-12-18 at 08:13 UTC, using client secrets of single-tenant app registrations. [1]
- Microsoft observed a sign-in wave from 2026-12-19 22:16 UTC from 23 IP addresses, each used against 13 to 24 tenants. Most of the actor's sign-in attempts succeeded, which Microsoft says strongly suggests that it held valid client secrets before the campaign started. [1]
- Microsoft tracks the actor as Storm-3429 and assesses that it used an agentic offensive framework. [1] SecurityWeek and BleepingComputer repeat this from Microsoft and add no second origin. [2][3]
- These app-only sign-ins involve no user sign-in and no multifactor prompt.
- After signing in, in many cases the actor mapped tenant details, users, groups, directory roles and applications through Microsoft Graph and, where permitted, Intune-managed devices.
- In some tenants it searched mailboxes for terms such as "password", "secret" and "api key" and retrieved selected messages.
- It tried to add client secrets and certificates to other applications; most requests failed, but additions succeeded in multiple tenants and were later used to sign in. Verified new secrets expire in December 2028 and certificates in January 2027.
- In a subset of tenants where the applications had Azure access, it retrieved storage account keys and Azure Kubernetes Service cluster-admin credentials, and tried to list Key Vault secrets, keys and certificates. Azure accepted a run-command request on a virtual machine; execution is not confirmed.

**Behaviour behind the ATT&CK ids** (mapping and descriptions from Microsoft only [1]; uncorroborated)

- T1199: credentials shared with Ivanti turn a trusted vendor integration into a way into the tenant.
- T1078.004: sign-in as the integrations' service principals with valid client secrets.
- T1098.001: client secrets and certificates added to other applications.
- T1555.006: attempted listing of Azure Key Vault secrets, keys and certificates.
- T1087.004: users and their properties listed through Microsoft Graph.
- T1069.003: groups, group members, directory roles and role assignments listed.
- T1580: Azure Resource Manager used to discover infrastructure and inspect configuration.
- T1114.002: mailboxes searched and messages retrieved through the applications' mail permissions.
- T1119: the same keyword searches and message retrieval run across many tenants.
- Microsoft also maps the mailbox search to T1552.008 (Chat Messages).

## Inferences

- Confidence is moderate that shared credentials were exposed and used against customer tenants: Ivanti's advisory (customer reports) and Microsoft's telemetry agree. It does not extend to the actor name or the framework assessment.

## Uncertainties

- The Storm-3429 attribution is Microsoft's alone and uncorroborated; other publications repeat it.
- The number of customers whose environments were actually compromised is not established. Ivanti's "hundreds" counts attempted exploitation; its "limited number" counts use of credentials; Microsoft alone reports successful additions of credentials in multiple tenants (uncorroborated) [1].
- Why the customer-data figure moved from "a handful" to one is not explained in the advisory.
- The SecurityWeek page, source of the Nomios observation and of the compromised-environment sentence, was read on 2026-12-29 and refused on 2026-12-30; Nomios' own advisory was not opened.
- Microsoft's sign-in figures give no total of tenants affected, and a successful sign-in does not by itself show what data was accessed (forager's caution).
- BleepingComputer reported on 2026-12-09 a maximum-severity ITSM flaw, CVE-2026-126124, patched in Ivanti's cloud as of 2026-11-08, and exploitation attempts against ITSM of unclear target (one publisher; uncorroborated) [5]. No source opened links it to this incident.
- A shared tool does not link this incident to other ARTEX-related activity; no source opened makes such a link.
- The suspension is read here as covering the commercial environments, since the advisory says both "all" and that FedRAMP was not taken offline.
- T1552.008 is not carried: no chat messages are reported (forager's mapping decision).
- No financial institution is reported as affected.

## 2LoD implications

- **Recommendation:** any bank that stored Entra ID client secrets in Ivanti ITSM should treat them as exposed, replace them without waiting for service restoration, and review service-principal sign-in and Microsoft Graph logs for those applications [1][4]. Challenge a first-line assumption that Ivanti's suspension closes the exposure: the app registrations sit in the customer's own tenant, where the customer has to replace the secrets [1][4].
- **Precautions advised by one source (attributed, uncorroborated):**
  - **Inbound ITSM traffic (Ivanti only):** Ivanti's update of 2026-12-22 says inbound traffic that appears to be from ITSM, particularly service-principal traffic, "should be considered malicious and should be prohibited"; its FAQ on suspicious sign-ins says to treat such traffic as potentially malicious and investigate it. [4]
  - **Other credential types and ITAM (Ivanti only):** Ivanti says the credentials on its list that customers shared should be considered compromised and rotated, and that any of them shared with ITAM should be treated the same way and rotated immediately. The list goes by category (including mail, directory, SAML, business-application and file-transfer credentials), and Ivanti says to rotate only those relevant to the customer's environment. [4]
  - **Credentials added to other applications (Microsoft only):** Microsoft observed the actor add client secrets and certificates to other applications and service principals and later sign in with them, access that does not depend on the original credentials. It advises reviewing Microsoft Entra audit logs from 2026-12-17 onward for credentials, owners, app role assignments or consent grants added to any application or service principal, and removing any the organisation did not authorize. [1]
- **Operational vulnerability:** credentials held by a SaaS provider; client secrets on workload identities whose application permissions can reach mailbox, directory and device data [1][4].
- **Systemic or concentration risk:** one SaaS credential store exposes many customer tenants [1][4].
- **Geopolitical or macro-financial threat:** none attributed.
- **Material financial and regulatory impact:** third-party incident-notification duties may apply if a bank is a customer; not assessed.

## Change log

- 2026-12-28 — created by forager (run 2026-12-28-forager-001)
- 2026-12-29 — corrected after guard and architect verdicts (run 2026-12-29-forager-002): added SecurityWeek and BleepingComputer, fixed Key Vault wording and dates, removed the Storm-3429 alias, the campaign link and T1552.008, described ATT&CK behaviour, set material, confidence moderate
- 2026-12-30 — corrected after second verdicts (run 2026-12-30-forager-002): added Ivanti's advisory (hundreds of customers with attempted exploitation, all commercial customers to rotate), dated the customer-data figure, added Microsoft's wider reach and an unlinked ITSM flaw, neutral title
- 2026-12-30 — corrected after third verdicts (run 2026-12-30-forager-004): confidence rests on Ivanti and Microsoft only, SecurityWeek-relayed statements marked not re-verified, added Microsoft's sign-in success finding, labelled single-publisher statements
- 2026-12-30 — aligned with the single-publisher rule (run 2026-12-30-forager-007): recommendation and 2LoD lines rest on what both Ivanti and Microsoft support; Ivanti-only and Microsoft-only points moved to Facts and Uncertainties and marked uncorroborated
- 2026-12-30 — single-source precautions (run 2026-12-30-forager-008): listed Ivanti's and Microsoft's advice, attributed, under the recommendation and removed the duplicate entries from Uncertainties
- 2027-01-02 — origin labelling (run 2027-01-02-forager-001): the exposure section and Summary marked as Ivanti only, relays no longer read as second sources, single-origin activity bullets moved under Microsoft only or marked
- 2027-01-02 — promoted to knowledge/ by architect (run 2027-01-02-architect-005) after guard APPROVE, architect APPROVE and arbiter ACCEPT
