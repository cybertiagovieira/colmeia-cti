---
id: TASK-20261229-forager-weekly
title: Forager weekly collection 2026-12-29
kind: scheduled-weekly
bee: forager
status: open
requested_by: schedule
created: 2026-12-29
due: 2026-12-29
depends_on: []
inputs: [origin/feeds SUMMARY.md snapshot 2026-12-29]
outputs: [products/weekly/2026-12-29-signals.md, intake/bank-cyber-incidents-december-2026.md, intake/maybank-singapore-unauthorised-transfers.md, intake/bank-of-valletta-customer-data-breach.md, intake/china-erp-bank-payment-link-attacks.md, intake/nexi-card-data-breach.md, intake/citrix-endpoint-management-cloud-breach.md, intake/sonicwall-sma1000-cve-2026-152654.md, intake/ansible-galaxy-registry-breach.md, intake/japan-post-bank-remittance-breach.md]
acceptance:
  - Drafts in intake/ pass scripts/validate_structure.py --pilot
  - Product lists what it reused from the favo
---

## Context

Scheduled weekly collection, started by hand on 2026-12-29. No digest is merged on `main`, so the window is 2026-12-22 to 2026-12-29.

## Blockers (law 9)

Source pages could not be opened. Only `www.microsoft.com` was reachable; web search worked. The run was completed from the feed snapshot and search extracts, and every draft says so.

- **Refused by the session's network settings, to be allowed:** www.bleepingcomputer.com, www.securityweek.com, therecord.media, www.cisa.gov, nvd.nist.gov, www.cert.cyber.gouv.fr, www.ncsc.gov.uk, unit42.paloaltonetworks.com, krebsonsecurity.com, www.esma.europa.eu, www.eba.europa.eu, www.ecb.europa.eu, www.fsb.org, www.federalregister.gov, www.ivanti.com, www.reuters.com.
- **Not tested, also cited here:** support.citrix.com, www.nexigroup.com, www.thestar.com.my, www.independent.com.mt, newsbook.com.mt, labs.cloudsecurityalliance.org.

## Notes for the next bee

- Pull requests #8 and #10 are open with earlier digests and drafts. Merge or close them so that the next run has a baseline.
- Open two pages each for the six non-material drafts, then reconsider their materiality.
- Service status at Bank of Valletta and Maybank Singapore changes daily.
