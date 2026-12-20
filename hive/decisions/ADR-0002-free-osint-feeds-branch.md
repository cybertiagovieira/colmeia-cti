# ADR-0002 — Free OSINT collection in CI, published to a `feeds` branch

- **Status:** accepted (pending the human merge of the pull request that introduces it)
- **Date:** 2026-12-19
- **Decided by:** the repository owner

## Context

The first scheduled forager run (pull request #4, 2026-12-19) was blocked: the cloud environment's network proxy refused `www.cisa.gov` and other sources, and web search returns snippets, which are not opened sources. Law 9 made the forager stop, correctly. The project uses free sources only; the Claude subscription is its single paid item.

GitHub-hosted runners reach these public feeds, and they are free for a public repository.

## Decision

1. `scripts/collect_feeds.py`, run daily by `.github/workflows/collect-feeds.yml`, fetches free feeds listed in `scripts/feeds.yaml`: CISA KEV, NVD critical CVEs, FIRST EPSS, CISA and national CERT advisories, ECB, ECB Banking Supervision, EBA, ESMA, FSB, BIS, the US Federal Register, vendor research and specialised press, plus ransomware leak-site aggregates.
2. The snapshot (`SUMMARY.md` and JSON files) is published to the `feeds` branch, never merged into `main`. Bees read it with `git show origin/feeds:SUMMARY.md`.
3. The feed list and collector are human-only (`scripts/*`), so no bee can change what CI fetches.
4. Collected text stays data: it is cleaned, bounded and screened for injection; ransomware victim names are not republished.

## Consequences

- Routine weekly runs no longer depend on the cloud environment's network allowlist; opening an original page for detail still does.
- Snapshot items are leads. A bee cites the original publisher, with `accessed:` set to the snapshot date, only for what the item states.
- The `feeds` branch grows by one small commit a day; its history doubles as a dated archive.
- The deterministic vulnerability tiers (P1–P3) are a triage aid; the vuln-sentinel's judgement prevails.
