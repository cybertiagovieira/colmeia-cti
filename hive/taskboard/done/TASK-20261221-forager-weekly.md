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

First run was partial: several hosts did not resolve, so most digest items were left as unverified leads and no drafts exist for them. Correction run 2026-12-29-forager-001 (guard and architect verdicts on pull request 8) fixed the two drafts, the digest and the handoffs without new collection. The digest's limits paragraph lists what was opened. The SecurityWeek pages returned a bot challenge. Further corrections: runs 2026-12-29-forager-003 2026-12-30-forager-001, 2026-12-30-forager-003 and 2026-12-30-forager-006. ESET's post on the worm was not opened (taken from The Record). CVE-2026-145705 has no draft; it is flagged to vuln-sentinel.
