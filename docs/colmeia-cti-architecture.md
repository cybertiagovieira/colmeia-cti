# Colmeia CTI — Reference architecture and pilot

Dec 19, 2026 · @Tiago Vieira

## Executive summary

**Recommendation: a hybrid architecture.** Shared knowledge lives in a "favo" (honeycomb) of structured folders versioned in Git. The bees are specialised agents that read from and write to that favo, never keeping knowledge to themselves. The queen is not an all-knowing agent: she is the constitution, the bee registry and a light coordinator.

- **The platform is ready (fact):** in December 2026 the Claude platform offers a native building block for every piece — a coordinator with parallel threads (Projects, beta), cloud scheduled tasks with calendar, API and GitHub triggers, skills, subagents and MCP connectors.
- **Strong starting point (fact):** 7 CTI skills and about 10 repositories with pipelines and a product archive already exist. They are embryonic workers and the favo's first honey; what is missing is the shared layer, the orchestration and the validation gates.
- **Pilot (proposal):** 6 weeks, public information only (TLP:CLEAR). It starts with 3 bees and grows to 8 workers and 4 control bees.
- **Scale (proposal):** the same folder structure moves to Claude Managed Agents memory stores, with immutable versions, auditing and the option of running on the bank's own infrastructure.
- **Dominant risk (inference):** the shared favo is both the strength and the weak point of the hive. An error or an injection written once contaminates every product; that is why no bee validates its own work.
- **Uncertainties:** access to Projects (beta) on the current plan; API use of the Silobreaker, Recorded Future and Bitsight licences from the cloud; the bank's internal framework for using third-party AI.

## Design principles

**Structured folders and agents are not alternatives: the folders are the hive's memory, the agents are the work.** Folders without agents are a library; agents without a shared favo are consultants with amnesia.

1. **Continuity lives in the favo, not in the queen.** An agent's context is short-lived, limited and hard to audit. If the coordinating session ends, the hive carries on, because the knowledge sits in versioned files.
2. **Coordination by stigmergy.** Real bees coordinate by changing the honeycomb, not by talking. Here they coordinate through the taskboard, the knowledge objects and handoff notes.
3. **Weekly and monthly bees are never alive at the same time.** Communication across cadences has to be asynchronous, through the favo. Direct messages between agents are only useful within the same task.
4. **Read before you produce.** Every run starts from the index, the related objects and the last product of the same kind, and records what it reused.
5. **Every product leaves the favo richer.** A run delivers the product to its audience and updates the knowledge objects: actors, vulnerabilities, third parties, regulation. This is what makes knowledge accumulate.
6. **Separation of duties.** No bee validates its own work. Factual validation, structural validation and 2LoD challenge are different bees with different instructions.
7. **Least privilege and portable formats.** Each bee writes only to the folders that belong to it. Markdown with YAML metadata, JSON schemas and identifiers compatible with STIX 2.1, MITRE ATT&CK and TLP 2.0 allow migration without rewriting.

## Hive architecture

**The hive has three columns — workers, favo and control — and a single write rule: nothing reaches canonical knowledge without passing the guards.**

![Nothing enters canonical knowledge without passing the guards](colmeia-architecture.svg)

The queen creates tasks on the board; the workers read canonical knowledge before producing and write only to intake and products. The guards validate and promote into canonical knowledge; the 2LoD challenger and human approval filter what goes on to committees.

## Mapping to the Claude platform

**Every piece of the hive has a native equivalent on the Claude platform; three are in beta, preview or experimental and constrain the pilot.**

| Hive piece | Claude feature | Status | Role in the pilot |
| --- | --- | --- | --- |
| Queen (coordination) | Projects in Claude Code: a coordinating conversation that opens and follows parallel threads | Beta | Receives instructions, creates tasks, launches and follows bees |
| Queen's shared context | Project instructions (up to 16,000 characters) and project memory (`MEMORY.md`) | Beta | Condensed constitution, decisions and pitfalls learned |
| Favo | GitHub repository; every thread loads `CLAUDE.md`, skills and agents from `.claude/` | Available | Single source of truth, versioned and auditable |
| Workers on a cadence | Cloud scheduled tasks: calendar (hourly minimum), API and GitHub events | Preview | Weekly and monthly runs, validation on every pull request, ad hoc requests by API |
| Specialisation | Skills (`SKILL.md`) and subagent definitions (`.claude/agents`) with their own tools, model and memory | Available | One profile and one skill per bee |
| Synchronous debate | Agent teams: a lead, teammates, a shared task list and a mailbox | Experimental | Interactive crisis room for major incidents, outside the automated loop |
| Data access | claude.ai account MCP connectors, plus the cloud environment's network and secrets | Available | CTI sources, storage and distribution |
| Packaging | A plugin with skills, agents, commands, hooks and MCP servers | Available | Portability to other teams and to scale |

**Implications for the pilot.** A project belongs to a single user and cannot be shared: in the pilot the queen is personal, but the Git favo can be shared from day one. Each account has up to 100 scheduled runs per hour and each task up to 30 manual or API fires per hour. Usage counts against the plan, and a project uses it faster than a single session.

Sources: [Projects](https://code.claude.com/docs/en/claude-projects), [scheduled tasks](https://code.claude.com/docs/en/routines), [agent teams](https://code.claude.com/docs/en/agent-teams), [subagents](https://code.claude.com/docs/en/sub-agents).

## Bee catalogue

**The hive has a queen, 8 workers and 6 control bees; six of them start from skills or code that already exist.** Each bee is a profile in `.claude/agents/` that wraps a domain skill in the common protocol.

| Bee | Description | Value proposition | Audience | Frequency | Existing base |
| --- | --- | --- | --- | --- | --- |
| **Queen** · `queen` | Receives instructions, breaks them into tasks, dispatches and synthesises | A single entry point; nothing gets lost between bees | 2LoD analyst | Continuous | Projects (beta); kit skill `queen-dispatch` |
| **Forager** · `forager` | Collects and normalises OSINT and vendor signals into quarantine | Coverage and de-duplication before analysis | Other bees | Weekly; daily at scale | `news-tracker`; `cyber_fraud_intelligence` ingestion |
| **Vulnerability sentinel** · `vuln-sentinel` | Tracks CVE, KEV, EPSS and critical vendor advisories | Prioritises by real exploitation, not by CVSS | CISO, 1LoD operations, 2LoD | Weekly | CVE notes already produced |
| **Actor tracker** · `actor-tracker` | Maintains profiles of actors and campaigns targeting the financial sector; issues geopolitical alerts | Links the threat to scenarios and to the RAF | CRO, SOC, Risk Committee | Weekly and on event | CTI alerts already produced |
| **Third-party watch** · `third-party-watch` | Adverse cyber news about critical suppliers, cloud and counterparties | Early detection of concentration risk and cyber-driven credit risk | TPRM, Senior Credit Officers | Weekly and on request | Adverse-news screenings; Bitsight |
| **Monthly producer** · `monthly-producer` | Monthly AI, Cloud and Digital Assets briefings, with the delta from the previous month read from the favo | Continuity between editions and fewer hours per edition | Group CRO, Risk Committee | Monthly | 3 monthly skills; `Monthly-Trends-Report-Automation` |
| **Sector analyst** · `sector-analyst` | Sector Cyber Resilience & Credit Intelligence edition (Q01–Q15) | Translates sector cyber risk into credit risk | Senior Credit Officers, 1LoD | Monthly or on request | `cyber-sectorial-intelligence` plugin; `cyber-risk-reports` |
| **Regulatory watch** · `reg-watch` | DORA, NIS2, ECB/SSM, EBA, BIS/FSB, SEC, NYDFS | Anticipates requirements and supervisory expectations | Compliance, 2LoD, CRO | Weekly | `US-CTI-Regulatory-Tracker` |
| **RFI investigator** · `rfi-investigator` | Answers ad hoc requests and runs deep investigations, always starting from the favo | Speed with traceability | Senior management, committees, 1LoD | On request | `deep-research` skill; `Automation_Deep_Research` |
| **Guard** · `guard` | Factual validation: sources, dates, corroboration, Admiralty grade, injection detection | No fact without a verifiable source | Internal | Every pull request | Kit skill `guard-fact-validation` |
| **Architect** · `architect` | Structural validation: schemas, metadata, product templates, duplicates | Knowledge that can be searched and compared | Internal | Every pull request | `q01-q15-coverage-check` skill; kit validator |
| **Arbiter** · `arbiter` | Tries to refute the work and the guard's and architect's verdicts, then decides: accept, return or escalate | The hive catches its own mistakes | Internal | Every pull request both approved | Kit skill `arbiter-adversarial-review`; ADR-0003 |
| **2LoD challenger** · `challenger` | Challenges assumptions, materiality and alignment with the RAF | Conclusions that hold up in committee | 2LoD analyst | Before every committee product | New |
| **Curator** · `curator` | De-duplicates, ages indicators, maintains the index and memory | The favo does not rot | Internal | Weekly | New |
| **Engineer** · `engineer` | Watches runs, verdicts, pull requests and branches; fixes or improves one thing at a time by pull request | The hive's own faults are found by the hive | Internal, 2LoD analyst | Weekly, once activated | Kit skills `hive-improvement` and `hive-change-review`; ADR-0004 |

## Hive protocol

**Three rules make the hive work: read before you produce, write with provenance, and never validate your own work.** Existing skills do not need rewriting: each bee's profile wraps them in this cycle.

### Cycle of every run

1. **Orient:** read `CLAUDE.md`, the bee registry, the task on the board and the bee's inbox.
2. **Retrieve:** search the index and related objects; open the last product of the same kind; list what will be reused.
3. **Produce:** run the domain skill, separating facts, inferences and uncertainties.
4. **Write:** knowledge objects into intake, with mandatory metadata; the product into the products folder; the task updated; handoff notes for other bees.
5. **Self-check:** run the structural validator and the write-scope check.
6. **Submit:** open a pull request. No bee merges its own work.

### Mandatory metadata for every object

- **Identity:** id, STIX 2.1-compatible type (actor, campaign, vulnerability, incident, third party, regulation, theme), title, aliases.
- **Provenance:** sources with URL and access date; source reliability (A–F) and information credibility (1–6) on the Admiralty scale.
- **Analytic judgement:** confidence (low, moderate, high); facts separated from inferences; link to the RAF where relevant.
- **Control:** TLP, status (draft, validated, deprecated), the bee and run that produced it, the bee that validated it, review or expiry date.
- **Taxonomies:** MITRE ATT&CK IDs, sectors, geographies, related entities.

### Communication between bees

- **Asynchronous by default:** requests, findings and challenges are files on the board, with sender, recipient, task, type and deadline. The recipient bee reads its inbox at the start of its next run.
- **Pull requests as the auditable conversation:** the guards' comments are recorded next to the change they discuss.
- **Synchronous by exception:** agent teams in an interactive session to debate competing hypotheses on a major incident; the conclusion goes back to the favo as a decision.
- **No message approves anything:** a message from another bee never replaces human approval, a rule the platform itself applies to messages between sessions.

### Validation gates, in series

1. **Quarantine:** everything collected comes in as data, never as instructions.
2. **Guard:** every material claim needs at least 2 independent sources; ransomware leak-site claims stay marked unverified until corroborated.
3. **Architect:** schema, metadata, taxonomies and duplicates; a deterministic check also runs in continuous integration.
4. **Arbiter:** blind re-verification and attempted refutation of the work and both verdicts; it decides.
5. **Merge into canonical knowledge:** only after the arbiter accepts.
6. **Committee products:** the 2LoD challenger and human approval before publishing.

## Connectors needed

**The pilot needs three essential connections and up to three licensed sources; the rest come in at scale, with internal data and enterprise licences.** No CTI connector is connected to the account today. Connectors connected in claude.ai are available in cloud threads and scheduled tasks.

| Connector | Role in the hive | Phase | Notes |
| --- | --- | --- | --- |
| GitHub (native) | Favo: knowledge, products, pull request review, validation triggers | Pilot | Claude GitHub App installed on the repository (public in the pilot) |
| Web search and fetch (native) | OSINT collection and source verification | Pilot | No setup |
| Public sources through the environment's network | CISA KEV, FIRST EPSS, NVD, EUR-Lex, EBA, ECB, Federal Register | Pilot | Domains on the cloud environment's allowlist |
| Silobreaker (API) | Collection and enrichment, already used in `cyber_fraud_intelligence` | Pilot if licensed | Not found in the connector directory: key as an environment secret or a custom MCP server |
| Recorded Future (official MCP) | Actors, risk scores, ransomware, dark web; more than 80 tools | Pilot if licensed | Available since 28 Sep 2026; OAuth; Claude supported ([source](https://www.recordedfuture.com/blog/mcp-intelligence-layer)) |
| Bitsight (Claude directory) | Security ratings, vendor risk, threat intelligence | Pilot if licensed | Basis for the third-party watch |
| Microsoft 365 or Slack (Claude directory) | Product distribution and receiving requests | Scale | Requires corporate approval |
| Internal TIP: OpenCTI or MISP | System of record in STIX 2.1 | Scale | Community MCP servers ([example](https://mcpservers.org/servers/Spathodea-Network/opencti-mcp)); review the code before use |
| CrowdStrike Falcon (official MCP) | Endpoint telemetry and intelligence | Scale | `falcon-mcp` package ([source](https://pypi.org/project/falcon-mcp)) |
| Postgres with pgvector: Supabase or Neon (Claude directory) | Structured store and semantic search | Scale | Alternative: a database managed by the bank |
| ITSM: ServiceNow or Jira | Ad hoc requests and tasks | Scale | Connected through the scheduled tasks' API trigger |

## Existing skills and skills to build

**The production skills already exist; what is missing is 4 base skills, which come in the kit, and 7 worker skills to build during the pilot.** The `skill-creator` skill is used to build the new ones and test them with evaluations.

| Skill | Status | Bee |
| --- | --- | --- |
| `monthly-ai-threat-intelligence-briefing` | Existing | Monthly producer |
| `monthly-cloud-threat-briefing` | Existing | Monthly producer |
| `monthly-digital-assets-crypto-risk-outlook` | Existing | Monthly producer |
| `cyber-sectorial-analysis` and the `cyber-sectorial-intelligence` plugin (includes `silobreaker-sectorial-analysis`) | Existing | Sector analyst |
| `q01-q15-coverage-check` | Existing | Architect |
| `deep-research` | Existing | RFI investigator |
| `hive-protocol`: the common read, produce, write, check cycle | In the kit | All |
| `queen-dispatch`: triage, decomposition, dispatch and synthesis | In the kit | Queen |
| `guard-fact-validation`: sources, corroboration, Admiralty, injection | In the kit | Guard |
| `architect-structure-validation`: schemas, templates, duplicates | In the kit | Architect |
| `forager-intake`: collection, normalisation, de-duplication | To build | Forager |
| `vuln-sentinel`: KEV, EPSS, vendor advisories | To build | Vulnerability sentinel |
| `actor-campaign-tracker`: profiles, ATT&CK, alerts | To build | Actor tracker |
| `third-party-watch`: adverse news and ratings | To build | Third-party watch |
| `reg-watch`: starting from `US-CTI-Regulatory-Tracker` | To build | Regulatory watch |
| `challenger-2lod`: assumptions, materiality, RAF | To build | 2LoD challenger |
| `curator`: duplicates, expiry, index | To build | Curator |

Once the set stabilises, the skills and profiles are packaged into a `colmeia-cti` plugin, portable to Claude Code, the cloud and Managed Agents.

## Test version: a 6-week pilot

**The pilot proves the full cycle with 3 bees before growing to 12, and uses public information only.** The starter kit delivered with this document already contains the favo, the constitution, the profiles of all 13 bees, the 4 base skills and the structural validator.

### Prerequisites

- **Account:** a plan with Claude Code and access to Projects (beta). A corporate Team or Enterprise account is preferred; on a personal account, TLP:CLEAR only.
- **Approvals:** Information Security and Data Protection, on the use of third-party AI and the data perimeter.
- **Repository:** a `colmeia-cti` repository created from the kit, with the Claude GitHub App installed and the main branch protected. In the pilot it is public (decision of 2026-12-19), so it holds `TLP:CLEAR` content only.
- **Cloud environment:** public-source domains on the allowlist; licensed API keys as environment secrets, never in the repository.
- **Outside the pilot:** the bank's counterparty, supplier and intelligence-requirement lists. They reveal exposures and are confidential; use synthetic lists.

### Week-by-week plan

1. **Week 1 — favo and queen:** create the project, load the constitution and seed the favo with existing products (latest monthly editions, sector analyses, regulatory baseline).
2. **Week 2 — first cycle:** weekly forager, with the guard and architect on every pull request. Success criterion: collection, validation, merge and reuse in the next run.
3. **Week 3 — watch:** vulnerability sentinel and regulatory watch, weekly.
4. **Week 4 — production:** monthly producer with the existing skills, reading the previous edition from the favo and publishing the delta.
5. **Week 5 — requests and challenge:** ad hoc RFI investigator through the queen and the API trigger; 2LoD challenger; curator.
6. **Week 6 — decision:** assessment against the KPIs and a scale decision in a risk and technology forum.

### Success KPIs (proposed targets, to calibrate)

| KPI | Target |
| --- | --- |
| Products that cite prior knowledge from the favo | ≥ 70% |
| Material claims with at least 2 independent sources | 100% |
| Claims with source, date and Admiralty grade | 100% |
| Material errors found in sampled human review | < 5% |
| Guard rejections confirmed as correct | ≥ 80% |
| Analyst hours saved per monthly product | ≥ 50% |
| Plan usage per run | Measured and within the budget set in week 1 |

### Limits to respect

- Minimum interval of one hour between scheduled runs; 100 scheduled runs per hour per account.
- Agent teams use significantly more tokens than a single session: keep them for debate, not routine.
- Scheduled tasks in Claude Code are in preview: behaviour and limits may change.

## Scaling path beyond this environment

**Recommendation: scale to Claude Managed Agents, preferably the self-hosted variant, keeping the pilot's folder structure as memory stores.** The final decision depends on the DORA ICT third-party assessment and on data residency.

| Option | What it is | Advantages | Limitations | When to choose |
| --- | --- | --- | --- | --- |
| A. Claude Enterprise | Projects, scheduled tasks and self-hosted environments, with SSO, auditing and retention | Least effort; the same pieces as the pilot | Projects is personal and in beta; Claude Code scheduled tasks in preview | Small team, internal products |
| B. [Managed Agents](https://platform.claude.com/docs/en/managed-agents/overview) | Agents, environments, sessions, memory stores and scheduled runs by API | Auditable shared memory; managed or own sandboxes; also via Amazon Bedrock, Claude Platform on AWS and Google Cloud | Beta; not eligible for ZDR, except self-hosted | Production service for several teams |
| C. [Self-hosted Managed Agents](https://platform.claude.com/docs/en/managed-agents/self-hosted) | Service, a PostgreSQL 16+ database and sandboxes inside the bank; model via the Claude API, Bedrock, Google Cloud, Foundry or the bank's own gateway | Data and history stay in the bank; choice of inference provider; supports an exit strategy | Access on request to Anthropic; operation and security are the bank's job | Data residency and DORA requirements |
| D. Own Agent SDK build | An agent loop built with the SDK and an internal orchestrator | Full control | Highest engineering and maintenance cost | Deep integration with existing platforms |

### Continuity built into the design

- **The favo moves as it is:** each memory store mounts as a directory under `/mnt/memory/` and is read with file tools.
- **Least privilege enforced by the platform:** `read_only` access for workers and `read_write` only for the guards and curator, applied at file-system level.
- **Native auditing:** every write creates an immutable version attributed to the session; versions are kept for 30 days, so export them to meet retention periods.
- **The vendor's own warning:** a successful injection can write malicious content into shared memory, and later sessions will read it as trusted ([memory](https://platform.claude.com/docs/en/managed-agents/memory)).
- **No rewriting:** skills, bee profiles and MCP servers carry over from the pilot.

## Risks and controls: a 2LoD reading

**The dominant risk is not the model getting something wrong once; it is the error staying in the favo and spreading to every product.** The controls act at the entrance to the favo, not only at the exit of products.

| Dimension | Risk | Control |
| --- | --- | --- |
| **Operational vulnerability** (technical vector: prompt injection and knowledge poisoning) | CTI is, by nature, text written by adversaries; collected content can instruct a bee or enter canonical knowledge | Quarantine treated as data; writes only through pull requests; independent guard and architect; main branch protection; `read_only` access at scale |
| **Systemic or concentration risk** (exploitation vector: shared memory and a single provider) | A validated error contaminates every product; dependence on one AI provider and one code host | Per-claim provenance; source diversity; validation with different instructions; portable formats; multi-cloud inference and an exit plan; DORA register of information if it supports a critical or important function |
| **Geopolitical or macro-financial threat** (actor intent: disinformation and reconnaissance) | State actors and ransomware groups seed false claims; the hive's questions reveal the bank's suppliers and counterparties | Admiralty scale and corroboration rule; leak claims marked unverified; intelligence requirements and counterparty lists kept out of the pilot |
| **Material financial and regulatory impact** (immediate impact: a wrong product in committee) | Credit, TPRM or operational-risk capital decisions based on unsupported intelligence; supervisory criticism for lack of traceability or AI governance | Mandatory human approval; 2LoD challenger; Git audit trail; fit within the bank's model risk framework; AI literacy (AI Act, Art. 4); GDPR impact assessment if personal data is involved |

**Regulatory benefit.** DORA requires capabilities and staff to gather information on vulnerabilities and cyber threats and analyse their impact ([Art. 13](https://advisera.com/dora-regulation/learning-and-evolving/)). The hive's validated products can also feed intelligence-sharing arrangements between financial entities ([Art. 45](https://advisera.com/dora-regulation/information-sharing-arrangements-on-cyber-threat-information-and-intelligence/)). Using AI for CTI does not, in principle, fall into the AI Act's high-risk categories.

## Decisions required

**Five decisions unblock the pilot; the first two are preconditions.**

| Decision | Options | Recommendation |
| --- | --- | --- |
| Account and data perimeter | Personal account, public information only; or a corporate Team or Enterprise account | Corporate account; until then, TLP:CLEAR only |
| Where the favo lives | GitHub (public or private), SharePoint or Notion | **Decided 2026-12-19:** public GitHub repository, `TLP:CLEAR` only. Move to a private repository before any non-public data enters the favo |
| Licensed sources in the pilot | Silobreaker, Recorded Future, Bitsight | Only those already licensed for API or MCP use |
| First 3 bees | Any combination from the catalogue | Forager; guard with architect; monthly producer (Cloud or AI) |
| Target scaling path | Enterprise, Managed Agents, self-hosted Managed Agents or own SDK | Self-hosted Managed Agents, subject to the DORA ICT third-party assessment |

## Sources

- [Projects in Claude Code](https://code.claude.com/docs/en/claude-projects) — coordinator, threads, project instructions and memory
- [Cloud scheduled tasks](https://code.claude.com/docs/en/routines) — triggers, connectors, environments and limits
- [Agent teams](https://code.claude.com/docs/en/agent-teams) — agent teams with shared tasks and messages
- [Subagents](https://code.claude.com/docs/en/sub-agents) — profiles, tools and persistent memory
- [Cross-session messaging](https://code.claude.com/docs/en/cross-session-messaging) — trust rules between sessions
- [Claude Managed Agents](https://platform.claude.com/docs/en/managed-agents/overview) — overview, beta status and data handling
- [Managed Agents memory](https://platform.claude.com/docs/en/managed-agents/memory) — memory stores, access, versions and auditing
- [Self-hosted Managed Agents](https://platform.claude.com/docs/en/managed-agents/self-hosted) — service and sandboxes on your own infrastructure
- [Recorded Future: MCP server](https://www.recordedfuture.com/blog/mcp-intelligence-layer)
- [CrowdStrike falcon-mcp](https://pypi.org/project/falcon-mcp)
- [OpenCTI MCP Server (community)](https://mcpservers.org/servers/Spathodea-Network/opencti-mcp)
- [DORA, Art. 13](https://advisera.com/dora-regulation/learning-and-evolving/) and [Art. 45](https://advisera.com/dora-regulation/information-sharing-arrangements-on-cyber-threat-information-and-intelligence/)
