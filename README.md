# Colmeia CTI — pilot starter kit

A kit for setting up the test version of the Cyber Threat Intelligence hive: a **favo** (shared knowledge in structured, versioned folders), a **queen** (coordination) and **14 specialised bees** that read before they produce and only write to canonical knowledge after validation.

Architecture document: [Colmeia CTI — Reference architecture and pilot](https://claude.ai/artifact/88hNV4tcnMfLHsHgERX7z5) (copy in `docs/colmeia-cti-architecture.md`). Context of the conversation that started this project: `docs/conversation-context.md`.

**In this folder (Hive):** the root `CLAUDE.md` holds the graphify rules and stays untouched. The hive constitution lives in `.claude/rules/hive-constitution.md`, which Claude Code loads at startup alongside `CLAUDE.md`.

## What is in the kit

| Path | Contents |
| --- | --- |
| `.claude/rules/hive-constitution.md` | Hive constitution: the laws every bee follows; Claude Code loads it automatically in every session |
| `hive/project-instructions.md` | The queen's instructions, to paste into the project (Projects, beta) |
| `hive/registry.yaml` | Registry of the 15 bees: role, cadence, skills, connectors and the folders they may write to |
| `hive/schedule.md` | Cadences, triggers (calendar, GitHub, API) and network domains |
| `hive/taskboard/` | Taskboard: `open/`, `doing/`, `done/` |
| `hive/messages/` | Each bee's inbox |
| `hive/decisions/` | Architecture decisions (ADRs) and lessons learned |
| `intake/` | Quarantine: everything collected comes in here as a draft |
| `knowledge/` | Validated canonical knowledge, by type |
| `products/` | Weekly, monthly and ad hoc products |
| `validation/` | Source reliability registry and periodic reports |
| `schemas/` | JSON schemas for objects, tasks, messages and products |
| `scripts/` | Structural validator, write-scope check, verdict gate (`verdict_gate.py`), knowledge index builder (`build_index.py`), shared safety screens (`hive_safety.py`) and the free OSINT feed collector (`collect_feeds.py`, feed list in `feeds.yaml`) |
| `tests/` | Validator and collector tests, with synthetic data (no network) |
| `SECURITY.md` | How to report a vulnerability, and the controls that protect the hive |
| `.claude/agents/` | Profiles of the 15 bees (the engineer is designed but not active: ADR-0004) |
| `.claude/skills/` | Base skills: common protocol, queen dispatch, factual validation, structural validation, adversarial review, hive improvement (`hive-improvement`) and review of hive changes (`hive-change-review`) |
| `.github/` | Pull request template, the `validate` check on every PR, the daily `collect-feeds` workflow, Dependabot, and CODEOWNERS for human-only paths |
| `docs/` | Architecture document, diagram, project reference and conversation context |

## Getting started in 7 steps

1. **Repository:** the `colmeia-cti` repository on GitHub is **public** (decision of 2026-12-19): everything committed is world-readable, so only `TLP:CLEAR` content goes in. Protect the `main` branch: require a pull request and the `validate` check, and don't let admins bypass them. While the project has one owner, require no approvals, because GitHub doesn't let a pull request's author approve it. Turn on code-owner review once a second reviewer joins.
2. **Claude GitHub App:** install it on the repository so cloud sessions can clone it and open pull requests.
3. **Queen:** in claude.ai/code → Projects, create the "Colmeia CTI" project with this repository and paste the contents of `hive/project-instructions.md` into *Project instructions*.
4. **Cloud environment:** *Limited* network access with the domains in `hive/schedule.md` (Network section). No API keys: the pilot uses free sources only. If a key is ever needed, keep it as an environment secret, never in the repository.
5. **Connectors:** connect none; the pilot uses free sources only (ADR-0002). Turn off the account connectors the hive doesn't need, because cloud threads receive all of them.
6. **First cycle:** follow step 8 of `docs/claude-project-handoff.md`, the full setup guide. A weekly forager task (`colmeia-forager`) already exists outside the project, so the queen proposes a replacement for it, not a second one, plus the guard, architect and arbiter tasks for every pull request. Approve each one before it is created.
7. **Check:** after the first run, confirm the forager's pull request, the guard, architect and arbiter verdicts and the green automatic check; then the promotion pull request into `knowledge/`.

## Skills: what exists and what is missing

- **In the kit:** `hive-protocol`, `queen-dispatch`, `guard-fact-validation`, `architect-structure-validation`, `arbiter-adversarial-review`.
- **Already on the claude.ai account:** monthly AI, Cloud and Digital Assets briefings, `cyber-sectorial-analysis`, the `cyber-sectorial-intelligence` plugin, `q01-q15-coverage-check`, `deep-research`. Cloud threads load the skills enabled on the account.
- **To build during the pilot:** `forager-intake`, `vuln-sentinel`, `actor-campaign-tracker`, `third-party-watch`, `reg-watch`, `challenger-2lod`, `curator`. Until they exist, the instructions in each bee's profile in `.claude/agents/` are enough for the pilot.

## Life cycle of a knowledge object

1. A bee proposes a draft in `intake/` in a pull request from the branch `bee/<bee>/<task>`.
2. The guard (facts) and the architect (structure) give their verdicts on the pull request; the automatic check runs the validator.
3. When both approve, the arbiter tries to refute the work and their verdicts, and decides: accept, return or escalate.
4. A human merges.
5. The architect opens a promotion pull request that moves the object to `knowledge/<type>/` with `status: validated`.
6. A human merges. Later runs read the object as canonical knowledge.

## Free OSINT feeds (no paid sources)

The cloud environment can block news and agency sites (the first forager run was blocked this way: see `hive/decisions/ADR-0002-free-osint-feeds-branch.md`). GitHub Actions can reach them, so `.github/workflows/collect-feeds.yml` runs `scripts/collect_feeds.py` every day at 05:23 UTC and publishes a snapshot to the **`feeds` branch**, which is never merged into `main`:

- **Vulnerabilities:** CISA KEV additions and NVD critical CVEs, with FIRST EPSS and a P1–P3 triage tier; the full KEV catalogue for lookups.
- **Signals:** CISA, UK NCSC and CERT-FR; ECB, ECB Banking Supervision, EBA, ESMA, FSB, BIS and the US Federal Register; Microsoft and Unit 42 research; The Record, BleepingComputer, SecurityWeek and Krebs on Security. Each item carries its Admiralty grade, a finance and cyber relevance tag and the bee it goes to.
- **Ransomware claims:** counts by group and country from ransomware.live (F6, unverified), without victim names.
- **Safety:** every string is cleaned and screened for prompt injection, and flagged items are listed under *Suspicious items*.

Bees read it without web access: `git fetch --depth=1 origin feeds && git show origin/feeds:SUMMARY.md`. To add a feed, add it to `scripts/feeds.yaml` in a pull request (human-only, or the engineer once active). Run the workflow by hand from the Actions tab (*collect-feeds → Run workflow*) once it is on `main`.

## Validate locally

```bash
pip install -r requirements.txt                           # hash-pinned
python scripts/validate_structure.py --pilot              # validates the whole favo (TLP:CLEAR only)
python scripts/check_write_scope.py forager intake/x.md   # confirms the bee writes where it may
python scripts/build_index.py --check                     # knowledge/INDEX.md matches the objects (drop --check to rebuild)
python -m unittest discover -s tests -v                   # validator, index and collector tests (offline)
python scripts/collect_feeds.py --out /tmp/feeds          # a live snapshot, as CI makes it
```

## Pilot data rules

- Public information only, marked `TLP:CLEAR`; with `--pilot`, the validator rejects other markings.
- The repository is public: tasks, lessons, products and the questions the hive asks are visible to anyone. Nothing that reveals the bank's interests goes in.
- No internal bank data: counterparty, supplier or intelligence-requirement lists reveal exposures and stay out of the pilot.
- Keys and secrets never go in the repository.
- Bees never change `CLAUDE.md`, `.claude/`, `schemas/`, `scripts/`, `tests/`, `.github/`, `docs/`, `hive/registry.yaml`, `hive/schedule.md`, any `README.md` or `TEMPLATE.md`: these are human-only paths (full list in `scripts/check_write_scope.py`), and the write-scope check fails if they try. One exception: the engineer may propose changes to the worker profiles, worker skills and collection code listed in that script (ADR-0004).
- The validator also refuses credentials, unexpected file types, future dates and knowledge objects without their body sections, and flags instruction-like text for the guard. See `SECURITY.md`.
