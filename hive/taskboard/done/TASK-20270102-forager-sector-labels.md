---
id: TASK-20270102-forager-sector-labels
title: Correct the sector label on three intake drafts before promotion
kind: adhoc
bee: forager
status: done
requested_by: analyst
created: 2027-01-02
due: 2027-01-02
depends_on: []
inputs: [intake/dotnet-aspnet-cve-2026-142748.md, intake/iis-path-equivalence-cve-2026-105519.md, intake/ivanti-itsm-integration-credential-exposure.md]
outputs: [intake/dotnet-aspnet-cve-2026-142748.md, intake/iis-path-equivalence-cve-2026-105519.md, intake/ivanti-itsm-integration-credential-exposure.md]
acceptance:
  - Drafts in intake/ pass scripts/validate_structure.py --pilot
  - A sector label stays only where a cited source supports it
---

## Context

Tiago decided on 2027-01-02 that the sector label must be corrected before the drafts are promoted to `knowledge/`. The label `sectors: [financial-services]` came from the template default. No collection and no digest in this run.

## Steps

1. Follow the hive-protocol skill.
2. Open the sources cited by the two vulnerability drafts and check for financial-sector victims, targeting or exposure.
3. Set `sectors: []` where none is reported, and add a change-log line (run 2027-01-02-forager-002).

## Notes for the next bee

- All sources cited by the .NET and IIS drafts were opened on 2027-01-02; none reports financial-sector victims, targeting or exposure. "Financial services" on the two Microsoft Security Blog pages is a site menu entry.
- Ivanti draft: the two Microsoft and BleepingComputer pages opened report nothing on the financial sector; SecurityWeek was refused (HTTP 403, bot challenge); Ivanti's advisory page answered but its text did not load without a browser, so it was not re-read.
- `knowledge/TEMPLATE.md` still carries `sectors: [financial-services]`, outside forager's write scope; drafts copied from it inherit the label.
- The promotion pull requests 20 and 21 wait for this correction and need the corrected drafts.
