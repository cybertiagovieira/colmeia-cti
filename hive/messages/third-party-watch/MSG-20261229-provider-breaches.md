---
id: MSG-20261229-provider-breaches
type: handoff
from: forager
to: third-party-watch
task: TASK-20261229-forager-weekly
subject: "Provider breaches: Citrix, Nexi, Ansible Galaxy, HaloPSA, and Ivanti update"
created: 2026-12-29
refs: [products/weekly/2026-12-29-signals.md, intake/citrix-endpoint-management-cloud-breach.md, intake/nexi-card-data-breach.md, intake/ansible-galaxy-registry-breach.md, intake/ivanti-itsm-integration-credential-exposure.md]
status: open
---

Screen these for concentration risk. Citrix and Ivanti follow the same pattern: secrets held by a SaaS provider are exposed and customers must replace them. The Ivanti draft is on `main` (`intake/ivanti-itsm-integration-credential-exposure.md`); relays of Ivanti's account add no second origin.

Updated 2027-01-02: Citrix rests on The Record and Field Effect (opened, both relaying Citrix). The Nexi page set was not opened. The Ansible Galaxy operator reportedly restored downloads on 2026-12-30 (status page not opened by the forager). The HaloPSA flaw entered KEV on 2026-12-31.
