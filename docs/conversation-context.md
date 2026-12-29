# Conversation context — origin of the Hive project (Colmeia CTI)

- **Date:** 2026-12-19
- **Origin:** a Claude conversation (a cloud session linked to the claude.ai project "Hive project"), moved into this folder at Tiago's request.
- **Main document:** [Colmeia CTI — Reference architecture and pilot](https://claude.ai/artifact/88hNV4tcnMfLHsHgERX7z5) · local copy in `docs/colmeia-cti-architecture.md`

## Initial request (summary)

- Create a Cyber Threat Intelligence project organised as a hive: shared knowledge linked to a database, which every worker bee (agent) can access, as if going to the queen bee.
- More than 7 or 8 workers with weekly, monthly, research, data-validation and ad hoc on-request tasks.
- The analyst gives instructions to the queen; the queen distributes them among the workers. The workers talk to each other, exchange data and validate each other's information, with dedicated agents validating the information and its structure.
- Before every task or new function, the bees fetch what has already been done and reuse it.
- Open to discussing agents versus structured folders.
- Immediate goal: a test version in the cloud, and an understanding of which connectors, agents and skills are needed. Then scale beyond this environment.

## Proposed decisions

| Topic | Decision |
| --- | --- |
| Architecture | Hybrid: the favo (structured folders versioned in Git) is the memory; the agents are the work; the queen only coordinates |
| Communication | Stigmergy: taskboard and inboxes in the favo; synchronous debate (agent teams) only within a task |
| Bees | 13: queen, 8 workers, 4 control bees (guard, architect, 2LoD challenger, curator) |
| Validation | `intake/` → guard → architect and CI → human merge → promotion into `knowledge/`; committee products go through the challenger and human approval |
| Security | Least privilege by folder, rules only humans can change, collected content treated as data |
| Pilot | 6 weeks, TLP:CLEAR only, starting with the forager, the guard with the architect, and the monthly producer |
| Scale | Claude Managed Agents, preferably self-hosted; the favo becomes memory stores (read-only for workers) |

## What was produced

| Artefact | Where |
| --- | --- |
| Architecture document (editable, with a comment to confirm personal or corporate account) | [Claude Docs](https://claude.ai/artifact/88hNV4tcnMfLHsHgERX7z5); copy in `docs/colmeia-cti-architecture.md` |
| Architecture diagram | `docs/colmeia-architecture.svg` |
| Pilot starter kit | Root of this folder: `hive/`, `intake/`, `knowledge/`, `products/`, `validation/`, `schemas/`, `scripts/`, `tests/`, `.claude/`, `.github/` |
| Hive constitution | `.claude/rules/hive-constitution.md` |
| Project reference | claude.ai project "Hive project": `claude/colmeia-cti-referencia.md`; copy in `docs/colmeia-cti-reference.md` |

**Verification done in the conversation:** the validator's 10 tests pass; a simulated forager pull request passed the checks, and an improper change (a write to canonical knowledge and to the constitution) was blocked.

## Platform facts verified (December 2026)

- **Projects (beta) in Claude Code:** a coordinating conversation that opens parallel threads; project instructions up to 16,000 characters; project memory in `MEMORY.md`; each project belongs to a single user. Cloud threads load `CLAUDE.md`, `.claude/rules/`, skills and agents from the repository, but not the hooks in `.claude/settings.json`.
- **Cloud scheduled tasks (preview):** calendar triggers (hourly minimum), API (text sent arrives marked as untrusted data) and GitHub events with filters; 100 scheduled runs per hour per account and 30 manual or API fires per hour per task.
- **Agent teams:** experimental, interactive sessions only, one team per session.
- **Claude Managed Agents (beta):** agents, environments, sessions, memory stores mounted at `/mnt/memory/` with `read_only` or `read_write` access, immutable versions kept for 30 days, scheduled runs; a self-hosted variant with PostgreSQL 16+ and inference via the Claude API, Bedrock, Google Cloud, Foundry or your own gateway; not eligible for ZDR, except self-hosted.
- **CTI connectors:** Recorded Future's official MCP server available since 2026-09-28; CrowdStrike's `falcon-mcp`; community MCP servers for OpenCTI; Bitsight in the Claude connector directory. At the time of the conversation no CTI connectors were connected to the account.
- **DORA:** Art. 13 (capability to gather and analyse information on vulnerabilities and cyber threats) and Art. 45 (information sharing between financial entities).

## Open decisions

1. Account and data perimeter: a personal account with public information only, or a corporate Team or Enterprise account.
2. Where the favo lives: private GitHub was recommended. **Decided 2026-12-19: public GitHub repository, `TLP:CLEAR` only.**
3. Licensed sources in the pilot: Silobreaker, Recorded Future, Bitsight — only those with API or MCP use. **Decided 2026-12-19: none; free sources only (ADR-0002).**
4. First 3 bees: recommended forager; guard with architect; monthly producer (Cloud or AI).
5. Scaling path: self-hosted Managed Agents recommended, subject to the DORA ICT third-party assessment.

## Next steps

1. Run `graphify update .` in this folder to index the new files.
2. `pip install -r requirements.txt` and `python -m unittest discover -s tests -v`.
3. First commit and a GitHub repository (public, by decision of 2026-12-19); install the Claude GitHub App; protect `main`.
4. Create the project (Projects, beta) with the repository and paste `hive/project-instructions.md` into its instructions.
5. First cycle as in `hive/schedule.md`: weekly forager, with the guard and architect on every pull request.

## Notes on this folder

- The root `CLAUDE.md` (graphify rules), `.claude/settings.json` (graphify hooks), `.gitattributes` and `graphify-out/` were left unchanged.
- The hive constitution is in `.claude/rules/`, which Claude Code loads at startup, in local sessions and in cloud threads.
- The graphify hooks only run locally; they are not executed in cloud threads.

## Sources

- [Projects in Claude Code](https://code.claude.com/docs/en/claude-projects)
- [Cloud scheduled tasks](https://code.claude.com/docs/en/routines)
- [Agent teams](https://code.claude.com/docs/en/agent-teams)
- [Subagents](https://code.claude.com/docs/en/sub-agents)
- [Claude Code memory and rules](https://code.claude.com/docs/en/memory)
- [Claude Managed Agents](https://platform.claude.com/docs/en/managed-agents/overview)
- [Managed Agents memory](https://platform.claude.com/docs/en/managed-agents/memory)
- [Self-hosted Managed Agents](https://platform.claude.com/docs/en/managed-agents/self-hosted)
- [Recorded Future: MCP server](https://www.recordedfuture.com/blog/mcp-intelligence-layer)
- [CrowdStrike falcon-mcp](https://pypi.org/project/falcon-mcp)
- [OpenCTI MCP Server (community)](https://mcpservers.org/servers/Spathodea-Network/opencti-mcp)
- [DORA, Art. 13](https://advisera.com/dora-regulation/learning-and-evolving/) and [Art. 45](https://advisera.com/dora-regulation/information-sharing-arrangements-on-cyber-threat-information-and-intelligence/)
