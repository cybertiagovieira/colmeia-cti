# Graph Report - Hive  (2026-12-19)

## Corpus Check
- 63 files · ~19,354 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 310 nodes · 446 edges · 17 communities (13 shown, 4 thin omitted)
- Extraction: 85% EXTRACTED · 15% INFERRED · 0% AMBIGUOUS · INFERRED: 65 edges (avg confidence: 0.89)
- Token cost: 449,698 input · 0 output

## Community Hubs (Navigation)
- Bee Profiles and Products
- Architecture Doc Concepts
- Write-Scope Checker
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

## God Nodes (most connected - your core abstractions)
1. `hive-protocol skill (six-step operating cycle)` - 20 edges
2. `Colmeia CTI Reference architecture and pilot` - 15 edges
3. `Bee catalogue (queen, 8 workers, 4 control bees)` - 15 edges
4. `Workers (8)` - 13 edges
5. `bees` - 12 edges
6. `Colmeia CTI pilot starter kit` - 11 edges
7. `validate()` - 10 edges
8. `Colmeia CTI Hive Constitution` - 10 edges
9. `Challenger (control bee)` - 9 edges
10. `Validation gates in series` - 9 edges

## Surprising Connections (you probably didn't know these)
- `Serial validation gates` --semantically_similar_to--> `Validation gates in series`  [INFERRED] [semantically similar]
  hive/decisions/ADR-0001-hive-architecture.md → docs/colmeia-cti-architecture.md
- `A thin queen` --semantically_similar_to--> `Queen (light coordinator)`  [INFERRED] [semantically similar]
  hive/decisions/ADR-0001-hive-architecture.md → docs/colmeia-cti-architecture.md
- `PR Self-checks (validator, write scope, 2 sources, TLP:CLEAR)` --semantically_similar_to--> `Validate locally (validate_structure, check_write_scope, unittest)`  [INFERRED] [semantically similar]
  .github/pull_request_template.md → README.md
- `GUARD / ARCHITECT / CHALLENGER VERDICT comments` --implements--> `Validation gates in series`  [INFERRED]
  .github/pull_request_template.md → docs/colmeia-cti-architecture.md
- `Life cycle of a knowledge object` --semantically_similar_to--> `Validation gates in series`  [INFERRED] [semantically similar]
  README.md → docs/colmeia-cti-architecture.md

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **Forager weekly handoff network to specialist worker bees** — _claude_agents_forager_forager, _claude_agents_vuln_sentinel_vuln_sentinel, _claude_agents_actor_tracker_actor_tracker, _claude_agents_third_party_watch_third_party_watch, _claude_agents_reg_watch_reg_watch [EXTRACTED 1.00]
- **PR validation gate: guard verdict, architect verdict, promotion** — _claude_rules_hive_constitution_git_workflow_validation_gates, _claude_skills_guard_fact_validation_skill_guard_verdict, _claude_skills_architect_structure_validation_skill_architect_verdict, _claude_skills_architect_structure_validation_skill_promotion [EXTRACTED 1.00]
- **Committee-bound products routed to the challenger** — _claude_agents_challenger_challenger, _claude_agents_monthly_producer_monthly_producer, _claude_agents_rfi_investigator_rfi_investigator, _claude_agents_sector_analyst_sector_analyst, _claude_agents_actor_tracker_alert_run [EXTRACTED 1.00]
- **Knowledge promotion pipeline: intake quarantine, guard, architect, human merge, canonical index** — intake_readme_intake_quarantine, docs_colmeia_cti_architecture_guard, docs_colmeia_cti_architecture_architect, knowledge_index_knowledge_index, docs_colmeia_cti_architecture_validation_gates [INFERRED 0.85]
- **Stigmergic coordination via favo artifacts (taskboard, inboxes, lessons)** — hive_taskboard_readme_taskboard, hive_messages_readme_messages_between_bees, hive_decisions_lessons_lessons_learned, docs_colmeia_cti_architecture_stigmergy [INFERRED 0.85]
- **Committee product approval flow (product, challenger, human approval)** — products_readme_product_status_flow, docs_colmeia_cti_architecture_challenger, hive_project_instructions_queen_instructions, _github_pull_request_template_verdict_comments [INFERRED 0.75]
- **OK fixture flow: task -> intake drafts -> canonical object -> weekly product -> handoff message** — tests_fixtures_ok_hive_taskboard_open_task_20261219_example_task_20261219_example, tests_fixtures_ok_intake_example_actor_threat_actor_example_actor, tests_fixtures_ok_intake_example_vulnerability_vulnerability_example_vulnerability, tests_fixtures_ok_knowledge_actors_example_actor_threat_actor_example_actor, tests_fixtures_ok_products_weekly_2026_12_19_signals_prd_20261219_signals, tests_fixtures_ok_hive_messages_actor_tracker_msg_20261219_example_msg_20261219_example [EXTRACTED 1.00]
- **Bad fixtures exercising hive validator rule violations** — tests_fixtures_bad_hive_messages_curator_msg_20261219_misfiled_msg_20261219_misfiled, tests_fixtures_bad_hive_taskboard_done_task_bad_id_task_bad_id, tests_fixtures_bad_intake_self_validated_threat_actor_self_validated, tests_fixtures_bad_intake_wrong_status_incident_wrong_status, tests_fixtures_bad_knowledge_actors_self_validated_threat_actor_self_validated, tests_fixtures_bad_knowledge_themes_misplaced_actor_threat_actor_misplaced_actor, tests_fixtures_bad_products_monthly_2026_11_briefing_prd_20261203_briefing [INFERRED 0.85]
- **Intake validation and promotion to canonical knowledge** — docs_colmeia_architecture_intake_quarantine, docs_colmeia_architecture_guard, docs_colmeia_architecture_architect, docs_colmeia_architecture_canonical_knowledge [EXTRACTED 1.00]
- **Product challenge and human approval to committees** — docs_colmeia_architecture_products, docs_colmeia_architecture_challenger_2lod, docs_colmeia_architecture_human_approval, docs_colmeia_architecture_committees_senior_management [EXTRACTED 1.00]
- **Worker collection, read-first and write loop** — docs_colmeia_architecture_sources_connectors, docs_colmeia_architecture_workers, docs_colmeia_architecture_canonical_knowledge, docs_colmeia_architecture_intake_quarantine, docs_colmeia_architecture_products [EXTRACTED 1.00]

## Communities (17 total, 4 thin omitted)

### Community 0 - "Bee Profiles and Products"
Cohesion: 0.05
Nodes (55): Actor Tracker (bee), Weekly Actor Watch product, Ad hoc Actor Alert, Architect (control bee), Challenger (control bee), CHALLENGER VERDICT comment, Risk Appetite Framework (RAF), Curator (control bee) (+47 more)

### Community 1 - "Architecture Doc Concepts"
Cohesion: 0.05
Nodes (49): graphify rules (root CLAUDE.md), graphify update . (keep graph current), Actor tracker bee, Architect bee (structural validation), Bee catalogue (queen, 8 workers, 4 control bees), Bitsight, 2LoD challenger bee, Connectors needed (+41 more)

### Community 2 - "Write-Scope Checker"
Cohesion: 0.09
Nodes (6): check(), load_scopes(), main(), messages(), ValidateStructureTests, WriteScopeTests

### Community 3 - "Structure Validator"
Cohesion: 0.12
Nodes (13): check_knowledge(), check_product(), check_tlp(), collect(), Finding, load_registry(), load_schema(), main() (+5 more)

### Community 4 - "CI Validation Workflow"
Cohesion: 0.08
Nodes (25): BASE_REF, HEAD_REF, jobs, validate, name, on, pull_request, permissions (+17 more)

### Community 5 - "Architecture Diagram"
Cohesion: 0.11
Nodes (25): Actor tracker (actors), 2LoD analyst, Architect (structure), Canonical knowledge, 2LoD challenger, Committees and senior management, Control (4), Curator (hygiene) (+17 more)

### Community 6 - "Platform Mapping and ADR"
Cohesion: 0.16
Nodes (11): Favo (shared knowledge base), Agent teams (experimental), Projects in Claude Code (beta), Cloud scheduled tasks (preview), Claude Managed Agents (scaling path), Managed Agents memory stores, Mapping to the Claude platform, Queen (light coordinator) (+3 more)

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
Cohesion: 0.40
Nodes (6): Risks and controls: a 2LoD reading, Admiralty scale (reliability A-F, credibility 1-6), DORA (Art. 13, Art. 45), Mandatory metadata for every object, 2LoD implications section (four-lens translation), Knowledge object template

### Community 12 - "Self-Validation Fixtures"
Cohesion: 0.67
Nodes (3): threat-actor--self-validated intake draft (bad fixture: id collision), threat-actor--self-validated canonical object (bad fixture), PRD-20261203-briefing (bad fixture: bee-approved product)

## Ambiguous Edges - Review These
- `Intake (quarantine)` → `Guard (facts)`  [AMBIGUOUS]
  docs/colmeia-architecture.svg · relation: shares_data_with

## Knowledge Gaps
- **49 isolated node(s):** `Weekly Actor Watch product`, `Risk Appetite Framework (RAF)`, `Monthly validation summary report`, `Weekly Signals Digest`, `What changed since the last edition section` (+44 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 112 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **4 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Favo (shared knowledge base)` connect `Platform Mapping and ADR` to `Bee Profiles and Products`?**
  _High betweenness centrality (0.122) - this node is a cross-community bridge._
- **What connects `Weekly Actor Watch product`, `Risk Appetite Framework (RAF)`, `Monthly validation summary report` to the rest of the system?**
  _49 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Bee Profiles and Products` be split into smaller, more focused modules?**
  _Cohesion score 0.05034965034965035 - nodes in this community are weakly interconnected._
- **Why does `Colmeia CTI Reference architecture and pilot` connect `Architecture Doc Concepts` to `Platform Mapping and ADR`, `Knowledge Object Template`?**
  _High betweenness centrality (0.105) - this node is a cross-community bridge._
- **Should `Architecture Doc Concepts` be split into smaller, more focused modules?**
  _Cohesion score 0.05141242937853107 - nodes in this community are weakly interconnected._
- **Why does `Hybrid architecture (favo + agents)` connect `Platform Mapping and ADR` to `Architecture Doc Concepts`?**
  _High betweenness centrality (0.087) - this node is a cross-community bridge._

### Low-confidence Hints
_AMBIGUOUS edges — the extractor was unsure. Verify before acting on these._

- **What is the exact relationship between `Intake (quarantine)` and `Guard (facts)`?**
  _Edge tagged AMBIGUOUS (relation: shares_data_with) - confidence is low._