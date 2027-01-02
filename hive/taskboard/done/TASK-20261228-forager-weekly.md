---
id: TASK-20261228-forager-weekly
title: Forager weekly collection 2026-12-28
kind: scheduled-weekly
bee: forager
status: done
requested_by: schedule
created: 2026-12-28
due: 2026-12-28
depends_on: []
inputs: [origin/feeds SUMMARY.md snapshot 2026-12-27]
outputs: [products/weekly/2026-12-28-signals.md, intake/deutz-serdia-updater-credential-theft.md, intake/ivanti-itsm-integration-credential-exposure.md, hive/messages/actor-tracker/MSG-20261228-forager-agentic.md, hive/messages/reg-watch/MSG-20261228-forager-dora.md, hive/messages/third-party-watch/MSG-20261228-forager-providers.md, hive/messages/vuln-sentinel/MSG-20261228-forager-kev.md]
acceptance:
  - Drafts in intake/ pass scripts/validate_structure.py --pilot
  - Product lists what it reused from the favo
---

## Context

Scheduled weekly run. No earlier signals digest exists, so the window is the last 7 days (2026-12-21 to 2026-12-28).

## Blockers (law 9)

Original run, 2026-12-28 (since resolved except as noted below): only `www.microsoft.com` resolved from this environment. These hosts must be added to the cloud environment's allowed network domains for full collection: www.bleepingcomputer.com, www.securityweek.com, therecord.media, www.esma.europa.eu, www.cert.cyber.gouv.fr, unit42.paloaltonetworks.com (others untested: www.cisa.gov, www.eba.europa.eu, www.federalregister.gov). Items from those publishers are leads only and were not opened; no source was substituted.

Correction run 2026-12-29-forager-002: the digest's pages and Field Effect were opened. Correction run 2026-12-30-forager-002: Blackpoint Cyber and Ivanti's advisory (`hub.ivanti.com`) were opened. DEUTZ's hosts are refused by the network policy.

## Notes for the next bee

Favo is empty, so all drafts are `new`. After the guard and architect verdicts both drafts are `material` with more than one publisher. Still single-source: the DEUTZ start time, scale, revisions, framework assessment and description of a hosting-service breach (Microsoft), DEUTZ's statements (relayed by Blackpoint), Ivanti's own account of the exposure (Ivanti), and the Storm-3429 name and tenant-activity detail (Microsoft).
