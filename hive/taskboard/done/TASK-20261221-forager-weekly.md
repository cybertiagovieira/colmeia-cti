---
id: TASK-20261221-forager-weekly
title: Weekly signals collection 2026-12-14 to 2026-12-21
kind: scheduled-weekly
bee: forager
status: done
requested_by: schedule
created: 2026-12-21
due: 2026-12-22
depends_on: []
inputs: []
outputs: [products/weekly/2026-12-21-signals.md, intake/dotnet-aspnet-cve-2026-142748.md, intake/iis-path-equivalence-cve-2026-105519.md]
acceptance:
  - Drafts in intake/ pass scripts/validate_structure.py --pilot
  - Product lists what it reused from the favo
---

## Context

Scheduled weekly collection. No earlier `products/weekly/*-signals.md` exists, so the window is the last 7 days (2026-12-14 to 2026-12-21). The favo `knowledge/` is empty, so all drafts are `proposal: new`. graphify is not installed; grep used.

## Steps

1. Follow the hive-protocol skill.
2. Read the feeds snapshot (2026-12-20), open original publisher pages, draft, write digest, hand off.

## Notes for the next bee

Partial: hosts unit42.paloaltonetworks.com, www.bleepingcomputer.com and www.esma.europa.eu did not resolve, so most digest items are unverified leads and no drafts exist for them. Allow these hosts, then re-run or hand the leads to the specialist bees.
