---
id: threat-actor--example-actor
type: threat-actor
title: Example Actor (synthetic test fixture)
aliases: [EXA-1]
status: validated
tlp: CLEAR
confidence: moderate
materiality: material
sources:
  - url: https://www.example.org/report-1
    title: Synthetic report one
    publisher: Example Org
    published: 2026-12-01
    accessed: 2026-12-19
    reliability: B
    credibility: 2
  - url: https://research.example.net/analysis-2
    title: Synthetic analysis two
    publisher: Example Net
    published: 2026-12-02
    accessed: 2026-12-19
    reliability: B
    credibility: 2
produced_by:
  bee: forager
  run: 2026-12-19-forager-001
  task: TASK-20261219-example
validated_by:
  - bee: guard
    date: 2026-12-19
    report: https://github.com/example/colmeia-cti/pull/1#guard
  - bee: architect
    date: 2026-12-19
    report: https://github.com/example/colmeia-cti/pull/1#architect
  - bee: arbiter
    date: 2026-12-19
    report: https://github.com/example/colmeia-cti/pull/1#arbiter
created: 2026-12-19
last_updated: 2026-12-19
review_by: 2027-03-19
attack_ids: [T1566.004, T1078]
sectors: [financial-services]
---

## Summary

Synthetic object used only by the validator tests.

## Facts

- Synthetic fact. [1]

## Inferences

- Synthetic inference.

## Uncertainties

- Synthetic uncertainty.

## 2LoD implications

- **Operational vulnerability:** synthetic.

## Change log

- 2026-12-19: created for the validator tests.
