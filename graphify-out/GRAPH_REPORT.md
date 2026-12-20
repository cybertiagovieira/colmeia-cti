# Graph Report - unruffled-hermann-d9704e  (2026-12-20)

## Corpus Check
- 20 files · ~29,975 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 20 file(s) not represented in the graph (top: (none) 20)
- WARNING: 20 of 95 files seen (21%) have no supported extractor and are missing from this graph entirely. It may look complete while representing only part of the codebase.

## Summary
- 546 nodes · 845 edges · 30 communities (23 shown, 7 thin omitted)
- Extraction: 91% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 71 edges (avg confidence: 0.88)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `f2711e5e`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Bee Profiles and Products
- Bee catalogue (queen, 8 workers, 4 control bees)
- check_write_scope.py
- Structure Validator
- CI Validation Workflow
- Architecture Diagram
- Platform Mapping and ADR
- Bee Registry Schema
- Valid Test Fixtures
- Source Registry
- Pull Request Template
- Knowledge Object Template
- Self-Validation Fixtures
- Misfiled Message Fixture
- Bad Task Id Fixture
- Wrong Status Fixture
- Misplaced Actor Fixture
- collect_feeds.py
- publish
- feeds
- updates
- Colmeia CTI pilot starter kit
- Colmeia CTI Reference architecture and pilot
- BuildIndexTests
- Coordination by stigmergy
- Validation gates in series
- Connectors needed
- settings.json
- payload.sh
- ParserTests

## God Nodes (most connected - your core abstractions)
1. `collect()` - 21 edges
2. `hive-protocol skill (six-step operating cycle)` - 20 edges
3. `BuildIndexTests` - 18 edges
4. `Bee catalogue (queen, 8 workers, 4 control bees)` - 15 edges
5. `Colmeia CTI Reference architecture and pilot` - 15 edges
6. `validate()` - 13 edges
7. `Workers (8)` - 13 edges
8. `run()` - 12 edges
9. `bees` - 12 edges
10. `feeds` - 11 edges

## Surprising Connections (you probably didn't know these)
- `Serial validation gates` --semantically_similar_to--> `Validation gates in series`  [INFERRED] [semantically similar]
  hive/decisions/ADR-0001-hive-architecture.md → docs/colmeia-cti-architecture.md
- `A thin queen` --semantically_similar_to--> `Queen (light coordinator)`  [INFERRED] [semantically similar]
  hive/decisions/ADR-0001-hive-architecture.md → docs/colmeia-cti-architecture.md
- `Cadence and triggers table (cron, GitHub, API)` --implements--> `Cloud scheduled tasks (preview)`  [INFERRED]
  hive/schedule.md → docs/colmeia-cti-architecture.md
- `GUARD / ARCHITECT / CHALLENGER VERDICT comments` --implements--> `Validation gates in series`  [INFERRED]
  .github/pull_request_template.md → docs/colmeia-cti-architecture.md
- `PR Self-checks (validator, write scope, 2 sources, TLP:CLEAR)` --semantically_similar_to--> `Validate locally (validate_structure, check_write_scope, unittest)`  [INFERRED] [semantically similar]
  .github/pull_request_template.md → README.md

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **Committee-bound products routed to the challenger** — _claude_agents_challenger_challenger, _claude_agents_monthly_producer_monthly_producer, _claude_agents_rfi_investigator_rfi_investigator, _claude_agents_sector_analyst_sector_analyst, _claude_agents_actor_tracker_alert_run [EXTRACTED 1.00]
- **Product challenge and human approval to committees** — docs_colmeia_architecture_products, docs_colmeia_architecture_challenger_2lod, docs_colmeia_architecture_human_approval, docs_colmeia_architecture_committees_senior_management [EXTRACTED 1.00]
- **Intake validation and promotion to canonical knowledge** — docs_colmeia_architecture_intake_quarantine, docs_colmeia_architecture_guard, docs_colmeia_architecture_architect, docs_colmeia_architecture_canonical_knowledge [EXTRACTED 1.00]
- **Worker collection, read-first and write loop** — docs_colmeia_architecture_sources_connectors, docs_colmeia_architecture_workers, docs_colmeia_architecture_canonical_knowledge, docs_colmeia_architecture_intake_quarantine, docs_colmeia_architecture_products [EXTRACTED 1.00]
- **Forager weekly handoff network to specialist worker bees** — _claude_agents_forager_forager, _claude_agents_vuln_sentinel_vuln_sentinel, _claude_agents_actor_tracker_actor_tracker, _claude_agents_third_party_watch_third_party_watch, _claude_agents_reg_watch_reg_watch [EXTRACTED 1.00]
- **OK fixture flow: task -> intake drafts -> canonical object -> weekly product -> handoff message** — tests_fixtures_ok_hive_taskboard_open_task_20261219_example_task_20261219_example, tests_fixtures_ok_intake_example_actor_threat_actor_example_actor, tests_fixtures_ok_intake_example_vulnerability_vulnerability_example_vulnerability, tests_fixtures_ok_knowledge_actors_example_actor_threat_actor_example_actor, tests_fixtures_ok_products_weekly_2026_12_19_signals_prd_20261219_signals, tests_fixtures_ok_hive_messages_actor_tracker_msg_20261219_example_msg_20261219_example [EXTRACTED 1.00]
- **PR validation gate: guard verdict, architect verdict, promotion** — _claude_rules_hive_constitution_git_workflow_validation_gates, _claude_skills_guard_fact_validation_skill_guard_verdict, _claude_skills_architect_structure_validation_skill_architect_verdict, _claude_skills_architect_structure_validation_skill_promotion [EXTRACTED 1.00]
- **Committee product approval flow (product, challenger, human approval)** — products_readme_product_status_flow, docs_colmeia_cti_architecture_challenger, hive_project_instructions_queen_instructions, _github_pull_request_template_verdict_comments [INFERRED 0.75]
- **Bad fixtures exercising hive validator rule violations** — tests_fixtures_bad_hive_messages_curator_msg_20261219_misfiled_msg_20261219_misfiled, tests_fixtures_bad_hive_taskboard_done_task_bad_id_task_bad_id, tests_fixtures_bad_intake_self_validated_threat_actor_self_validated, tests_fixtures_bad_intake_wrong_status_incident_wrong_status, tests_fixtures_bad_knowledge_actors_self_validated_threat_actor_self_validated, tests_fixtures_bad_knowledge_themes_misplaced_actor_threat_actor_misplaced_actor, tests_fixtures_bad_products_monthly_2026_11_briefing_prd_20261203_briefing [INFERRED 0.85]
- **Knowledge promotion pipeline: intake quarantine, guard, architect, human merge, canonical index** — intake_readme_intake_quarantine, docs_colmeia_cti_architecture_guard, docs_colmeia_cti_architecture_architect, knowledge_index_knowledge_index, docs_colmeia_cti_architecture_validation_gates [INFERRED 0.85]
- **Stigmergic coordination via favo artifacts (taskboard, inboxes, lessons)** — hive_taskboard_readme_taskboard, hive_messages_readme_messages_between_bees, hive_decisions_lessons_lessons_learned, docs_colmeia_cti_architecture_stigmergy [INFERRED 0.85]

## Communities (30 total, 7 thin omitted)

### Community 0 - "Bee Profiles and Products"
Cohesion: 0.05
Nodes (56): Actor Tracker (bee), Weekly Actor Watch product, Ad hoc Actor Alert, Architect (control bee), Challenger (control bee), CHALLENGER VERDICT comment, Risk Appetite Framework (RAF), Curator (control bee) (+48 more)

### Community 1 - "Bee catalogue (queen, 8 workers, 4 control bees)"
Cohesion: 0.18
Nodes (14): Actor tracker bee, Architect bee (structural validation), Bee catalogue (queen, 8 workers, 4 control bees), Curator bee, Forager bee, Guard bee (factual validation), Monthly producer bee, Regulatory watch bee (+6 more)

### Community 2 - "check_write_scope.py"
Cohesion: 0.05
Nodes (9): check(), load_scopes(), main(), unsafe(), CollectTests, fake_fetch(), messages(), ValidateStructureTests (+1 more)

### Community 3 - "Structure Validator"
Cohesion: 0.07
Nodes (26): build(), cell(), Entry, load_entries(), main(), render(), render_table(), UnreadableObjects (+18 more)

### Community 4 - "CI Validation Workflow"
Cohesion: 0.06
Nodes (30): concurrency, cancel-in-progress, group, BASE_REF, HEAD_REF, jobs, validate, name (+22 more)

### Community 5 - "Architecture Diagram"
Cohesion: 0.11
Nodes (25): Actor tracker (actors), 2LoD analyst, Architect (structure), Canonical knowledge, 2LoD challenger, Committees and senior management, Control (4), Curator (hygiene) (+17 more)

### Community 6 - "Platform Mapping and ADR"
Cohesion: 0.15
Nodes (10): Agent teams (experimental), Projects in Claude Code (beta), Cloud scheduled tasks (preview), Claude Managed Agents (scaling path), Managed Agents memory stores, Mapping to the Claude platform, Queen (light coordinator), Self-hosted Managed Agents (+2 more)

### Community 7 - "Bee Registry Schema"
Cohesion: 0.13
Nodes (14): bees, audience, cadence, caste, connectors, description, id, name (+6 more)

### Community 8 - "Valid Test Fixtures"
Cohesion: 0.21
Nodes (12): MSG-20261219-example (ok fixture: handoff forager to actor-tracker), TASK-20261219-example (ok fixture: weekly collection task), threat-actor--example-actor intake draft (ok fixture: proposed update), CVE-2026-12345 (synthetic), vulnerability--example-vulnerability intake draft (ok fixture), ATT&CK T1078, ATT&CK T1566.004, threat-actor--example-actor canonical object (ok fixture) (+4 more)

### Community 9 - "Source Registry"
Cohesion: 0.22
Nodes (8): sources, default_credibility, domains, name, notes, reliability, updated, version

### Community 10 - "Pull Request Template"
Cohesion: 0.33
Nodes (5): Bee Pull Request Template, GUARD / ARCHITECT / CHALLENGER VERDICT comments, Validate locally (validate_structure, check_write_scope, unittest), jsonschema>=4.18, PyYAML>=6.0

### Community 11 - "Knowledge Object Template"
Cohesion: 0.22
Nodes (6): Risks and controls: a 2LoD reading, Admiralty scale (reliability A-F, credibility 1-6), DORA (Art. 13, Art. 45), Mandatory metadata for every object, 2LoD implications section (four-lens translation), Knowledge object template

### Community 12 - "Self-Validation Fixtures"
Cohesion: 0.67
Nodes (3): threat-actor--self-validated intake draft (bad fixture: id collision), threat-actor--self-validated canonical object (bad fixture), PRD-20261203-briefing (bad fixture: bee-approved product)

### Community 17 - "collect_feeds.py"
Cohesion: 0.07
Nodes (29): clean_text(), clean_url(), collect(), dedupe(), federal_register_url(), FeedError, finance_matcher(), HttpsOnlyRedirect (+21 more)

### Community 18 - "publish"
Cohesion: 0.05
Nodes (41): name, permissions, runs-on, steps, timeout-minutes, concurrency, cancel-in-progress, group (+33 more)

### Community 19 - "feeds"
Cohesion: 0.09
Nodes (22): cyber_terms, defaults, max_bytes, max_items_per_feed, timeout_seconds, window_days, feeds, credibility (+14 more)

### Community 20 - "updates"
Cohesion: 0.12
Nodes (16): patterns, prefix, default-days, actions, python, patterns, day, interval (+8 more)

### Community 21 - "Colmeia CTI pilot starter kit"
Cohesion: 0.21
Nodes (12): graphify rules (root CLAUDE.md), graphify update . (keep graph current), Existing skills and skills to build, Next steps, Lessons learned log, queen-dispatch skill, Queen project instructions, Network allowlist (CISA, FIRST, NVD, EU/US regulators) (+4 more)

### Community 22 - "Colmeia CTI Reference architecture and pilot"
Cohesion: 0.24
Nodes (8): Decisions required, Colmeia CTI Reference architecture and pilot, 6-week pilot, Pilot success KPIs, Colmeia CTI project reference, Initial request (CTI hive), Open decisions, Conversation context: origin of the Hive project

### Community 24 - "Coordination by stigmergy"
Cohesion: 0.29
Nodes (6): Message types (request, finding, handoff, challenge, validation, decision), Messages between bees (inboxes), Message template, Task lifecycle (open, doing, done), Taskboard (the blackboard), Task template

### Community 25 - "Validation gates in series"
Cohesion: 0.47
Nodes (4): 2LoD challenger bee, Intake quarantine, Product status flow (draft, challenged, approved, published), Products (weekly, monthly, adhoc)

### Community 26 - "Connectors needed"
Cohesion: 0.40
Nodes (5): Bitsight, Connectors needed, Recorded Future MCP, Silobreaker API, Third-party watch bee

### Community 27 - "settings.json"
Cohesion: 0.50
Nodes (3): permissions, deny, $schema

## Ambiguous Edges - Review These
- `Guard (facts)` → `Intake (quarantine)`  [AMBIGUOUS]
  docs/colmeia-architecture.svg · relation: shares_data_with

## Knowledge Gaps
- **49 isolated node(s):** `Weekly Actor Watch product`, `Risk Appetite Framework (RAF)`, `Monthly validation summary report`, `Weekly Signals Digest`, `What changed since the last edition section` (+44 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 222 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **7 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Favo (shared knowledge base)` connect `Bee Profiles and Products` to `Platform Mapping and ADR`?**
  _High betweenness centrality (0.039) - this node is a cross-community bridge._
- **What connects `Weekly Actor Watch product`, `Risk Appetite Framework (RAF)`, `Monthly validation summary report` to the rest of the system?**
  _49 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Bee Profiles and Products` be split into smaller, more focused modules?**
  _Cohesion score 0.0506558118498417 - nodes in this community are weakly interconnected._
- **Why does `Colmeia CTI Reference architecture and pilot` connect `Colmeia CTI Reference architecture and pilot` to `Bee catalogue (queen, 8 workers, 4 control bees)`, `Platform Mapping and ADR`, `Knowledge Object Template`, `Colmeia CTI pilot starter kit`, `Validation gates in series`, `Connectors needed`?**
  _High betweenness centrality (0.034) - this node is a cross-community bridge._
- **Should `check_write_scope.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05254901960784314 - nodes in this community are weakly interconnected._
- **Should `Structure Validator` be split into smaller, more focused modules?**
  _Cohesion score 0.06545879602571596 - nodes in this community are weakly interconnected._

### Low-confidence Hints
_AMBIGUOUS edges — the extractor was unsure. Verify before acting on these._

- **What is the exact relationship between `Guard (facts)` and `Intake (quarantine)`?**
  _Edge tagged AMBIGUOUS (relation: shares_data_with) - confidence is low._