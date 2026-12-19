# Graph Report - Hive  (2026-12-19)

## Corpus Check
- 11 files · ~19,354 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 19 file(s) not represented in the graph (top: (none) 19)

## Summary
- 110 nodes · 145 edges · 9 communities (7 shown, 2 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 6 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- validate_structure.py
- check_write_scope.py
- bees
- steps
- Report
- validate.yml
- sources
- ValidateStructureTests
- WriteScopeTests

## God Nodes (most connected - your core abstractions)
1. `bees` - 12 edges
2. `validate()` - 10 edges
3. `steps` - 8 edges
4. `Report` - 7 edges
5. `WriteScopeTests` - 7 edges
6. `ValidateStructureTests` - 6 edges
7. `with` - 6 edges
8. `sources` - 6 edges
9. `Finding` - 5 edges
10. `normalise()` - 5 edges

## Surprising Connections (you probably didn't know these)
- `validate()` --calls--> `Report`  [EXTRACTED]
  scripts/validate_structure.py → scripts/validate_structure.py  _Bridges community 4 → community 0_
- `main()` --calls--> `argparse`  [EXTRACTED]
  scripts/check_write_scope.py →   _Bridges community 1 → community 0_

## Import Cycles
- None detected.

## Communities (9 total, 2 thin omitted)

### Community 0 - "validate_structure.py"
Cohesion: 0.16
Nodes (7): collect(), load_registry(), load_schema(), main(), normalise(), read_front_matter(), validate()

### Community 1 - "check_write_scope.py"
Cohesion: 0.18
Nodes (3): check(), load_scopes(), main()

### Community 2 - "bees"
Cohesion: 0.13
Nodes (14): bees, audience, cadence, caste, connectors, description, id, name (+6 more)

### Community 3 - "steps"
Cohesion: 0.13
Nodes (15): BASE_REF, HEAD_REF, env, if, name, run, uses, with (+7 more)

### Community 4 - "Report"
Cohesion: 0.25
Nodes (6): check_knowledge(), check_product(), check_tlp(), Finding, publisher_domain(), Report

### Community 5 - "validate.yml"
Cohesion: 0.18
Nodes (10): jobs, validate, name, on, pull_request, permissions, contents, branches (+2 more)

### Community 6 - "sources"
Cohesion: 0.22
Nodes (8): sources, default_credibility, domains, name, notes, reliability, updated, version

## Knowledge Gaps
- **2 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `WriteScopeTests` connect `WriteScopeTests` to `check_write_scope.py`?**
  _High betweenness centrality (0.057) - this node is a cross-community bridge._
- **Should `bees` be split into smaller, more focused modules?**
  _Cohesion score 0.13333333333333333 - nodes in this community are weakly interconnected._
- **Why does `steps` connect `steps` to `validate.yml`?**
  _High betweenness centrality (0.039) - this node is a cross-community bridge._
- **Should `steps` be split into smaller, more focused modules?**
  _Cohesion score 0.13333333333333333 - nodes in this community are weakly interconnected._
- **Why does `ValidateStructureTests` connect `ValidateStructureTests` to `check_write_scope.py`?**
  _High betweenness centrality (0.028) - this node is a cross-community bridge._