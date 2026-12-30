# ADR-0002 — Free OSINT collection in CI, published to a `feeds` branch

- **Status:** accepted (merged in pull request #5)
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
- The `feeds` branch grows by one small commit a day (two since 2026-12-30); its history doubles as a dated archive.
- **Amended 2026-12-30:** each snapshot carries the previous one's signals forward for the 14-day window. Press feeds list only two or three days, so the weekly forager had been missing most press items: 52 of the 114 dated items published from 21 to 27 December were gone from the snapshot it read on the 28th.
- The deterministic vulnerability tiers (P1–P3) are a triage aid; the vuln-sentinel's judgement prevails.
