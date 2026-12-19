# ADR-0001 — Hive architecture for the CTI pilot

- **Status:** proposed
- **Date:** 2026-12-19

## Context

The CTI function needs 8+ specialised agents (weekly, monthly, research, validation and ad hoc work) that share one body of knowledge, reuse prior work and validate each other, under 2LoD standards of traceability and challenge. Agents' context windows are short-lived and not auditable; weekly and monthly agents never run at the same time.

## Decision

1. **Knowledge lives in a versioned favo, not in agents.** A Git repository with structured folders, Markdown with YAML front-matter and JSON Schemas. For the pilot it is a public GitHub repository (decision of 2026-12-19), so it holds `TLP:CLEAR` content only.
2. **Coordination by stigmergy.** Bees coordinate through the taskboard, knowledge objects and inbox messages in the favo. Direct agent-to-agent messaging is limited to synchronous work inside one task.
3. **A thin queen.** A Claude project (Projects, beta) coordinates: triage, decomposition, dispatch, synthesis. Its standing context is the constitution and the registry.
4. **Bees as profiles plus skills.** Each bee is a subagent profile in `.claude/agents/` that wraps a domain skill with the common `hive-protocol`.
5. **Serial validation gates.** Quarantine (`intake/`) → guard (facts) → architect (structure, plus deterministic CI) → human merge → promotion to `knowledge/`. Committee products add challenger review and human approval.
6. **Least privilege by path.** Write scopes per bee in the registry, enforced in CI; hive machinery is human-only.
7. **Portable formats.** STIX-compatible types, ATT&CK ids, TLP 2.0, Admiralty grades, so the favo can move to a TIP or to Managed Agents memory stores without rewriting.

## Alternatives considered

- **Agents only, with conversational memory:** rejected — knowledge disappears with sessions and cannot be audited.
- **Folders only, without agents:** rejected — a library, not a workforce.
- **Database first:** deferred to the scale phase — slower to start, weaker human review than pull requests.
- **Agent teams as the backbone:** rejected for the pilot — experimental, interactive sessions only, one team per session; kept for incident war rooms.

## Consequences

- Every change is reviewable and reversible; the audit trail comes from Git.
- Task claims become visible on `main` only when pull requests merge; acceptable at pilot concurrency.
- The queen is personal (a project belongs to one user); the favo is shareable from day one.
- The favo is public in the pilot: every task, lesson and product is world-readable, and anyone can open a pull request, so the triggers that start bee reviews also filter on the pull request's author.
- Scaling path: the same folder structure mounts as Managed Agents memory stores, with read-only access for workers.
