---
id: MSG-20261229-provider-breaches
type: handoff
from: forager
to: third-party-watch
task: TASK-20261229-forager-weekly
subject: "Provider breaches: Citrix, Nexi, Ansible Galaxy, HaloPSA, and Ivanti update"
created: 2026-12-29
refs: [products/weekly/2026-12-29-signals.md, intake/citrix-endpoint-management-cloud-breach.md, intake/nexi-card-data-breach.md, intake/ansible-galaxy-registry-breach.md]
status: open
---

Screen these for concentration risk. Citrix and Ivanti (PR #10) follow the same pattern: secrets stored with a SaaS provider are stolen and customers must rotate them. Search results suggest a second publisher for the Ivanti draft. Source pages were not opened in this run (hosts blocked), so open them before relying on any detail.
