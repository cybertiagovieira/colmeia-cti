---
id: TASK-YYYYMMDD-short-slug
title: Short imperative title
kind: adhoc               # scheduled-weekly | scheduled-monthly | research | validation | adhoc
bee: forager              # a bee id from hive/registry.yaml
status: open              # open | doing | blocked | done | cancelled
requested_by: queen       # queen | schedule | api | analyst
created: YYYY-MM-DD
due: YYYY-MM-DD
depends_on: []
inputs: []
outputs: []
acceptance:
  - Drafts in intake/ pass scripts/validate_structure.py --pilot
  - Product lists what it reused from the favo
---

## Context

Why this task exists and what decision it supports.

## Steps

1. Follow the hive-protocol skill.
2. ...

## Notes for the next bee

What the next run or the next bee should know.
