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
outputs: [products/weekly/2026-12-28-signals.md, intake/artex-agentic-supply-chain-deutz-serdia.md, intake/ivanti-itsm-integration-credential-exposure.md]
acceptance:
  - Drafts in intake/ pass scripts/validate_structure.py --pilot
  - Product lists what it reused from the favo
---

## Context

Scheduled weekly run. No earlier signals digest exists, so the window is the last 7 days (2026-12-21 to 2026-12-28).

## Blockers (law 9)

Original run, 2026-12-28 (since resolved except as noted below): only `www.microsoft.com` resolved from this environment. These hosts must be added to the cloud environment's allowed network domains for full collection: www.bleepingcomputer.com, www.securityweek.com, therecord.media, www.esma.europa.eu, www.cert.cyber.gouv.fr, unit42.paloaltonetworks.com (others untested: www.cisa.gov, www.eba.europa.eu, www.federalregister.gov). Items from those publishers are leads only and were not opened; no source was substituted.

Correction run 2026-12-29-forager-002: the digest's pages and Field Effect were opened. `hub.ivanti.com` is still refused by the network policy, so Ivanti's advisory was not opened.

## Notes for the next bee

Favo is empty, so all drafts are `new`. After the guard and architect verdicts both drafts are `material` with more than one publisher. Still single-source: the DEUTZ update-channel breach, scale, revisions and framework assessment (Microsoft), and the Storm-3429 name (Microsoft).
