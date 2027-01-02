---
name: forager-intake
description: Weekly collection by the Colmeia CTI forager bee - find where the last run stopped, triage the new leads from the feeds snapshot, open the source pages, write one corroborated draft per entity and a ranked digest, and hand off. Use on every forager run, after steps 1-2 of hive-protocol.
---

# Forager — collection and intake

The run cycle is `hive-protocol`. This skill is its step 3 for the forager.

## 1. Find the window

Digests wait in open pull requests for review, so `main` alone does not show where the last run stopped.

```bash
set -o pipefail
git fetch --quiet origin '+refs/heads/*:refs/remotes/origin/*'
gh api 'repos/cybertiagovieira/colmeia-cti/pulls?state=open&per_page=100' \
  --jq '.[] | select(.head.repo.full_name == .base.repo.full_name) | .head.ref' \
  | python scripts/forager_window.py
```

It prints the last digest, the dates to collect, the state of the snapshot, the drafts already waiting, new KEV entries and the leads no earlier run cited. If the pull-request list fails, stop: without it the run would repeat old work. Copy the window, the snapshot date and every WARNING into the digest.

## 2. Triage

- Keep what concerns financial services, their critical providers (cloud, payments, core banking, market infrastructure) or a technique likely to be reused against them.
- Search the web for what the feeds do not carry. Always run one search for incidents at banks, payment firms and market infrastructure inside the window: the feeds have missed these.
- Skip any entity that already has a draft on an open branch. News about it goes in the digest as an update that names the pull request; do not write a second draft and do not touch that branch.
- An entity already in `knowledge/` gets `proposal: update` with the same id.

## 3. Open the sources

Open every page you cite. When a page does not open:

| What happened | What to do |
| --- | --- |
| The proxy refuses the host, or it does not resolve | Record the host in the task file as missing. Do not test other hosts to find out what works. |
| The site answers 403 or a bot check (BleepingComputer, SecurityWeek at times) | Record it. This is the site's choice: do not try to get round it. |
| Both the snapshot and the web are out of reach | You are blocked (law 9): say so and stop. |

One refused host is not a blocker: carry on with the rest. For a page you could not open, you may state only what its item in the snapshot says, and must mark it *not opened*. Search extracts are leads: mark them *(search)*.

## 4. Write the drafts

One draft per entity. Draft an item only when you opened at least one of its sources, or when it is a KEV entry (the snapshot holds CISA's own record). Everything else stays a line in the digest.

Check each draft against the errors the guard and the architect have already sent back:

- **Materiality follows the claim, not the evidence.** A draft that names a victim or attacker, or supports a conclusion, is `material`. Then it needs two independent publishers whose pages you opened; an article that repeats another one does not count. If you do not have them, keep the item in the digest as a lead under the exception in law 6: name the publisher, mark it *uncorroborated*, say whether you opened the page, and rest no title, rating or conclusion on it.
- **Evidence belongs to its own entity.** Never support a judgement about one CVE, victim or campaign with something reported about another.
- **Keep the source's own strength.** "Tried to" is not "did"; "potentially" is not "is"; the source's doubt stays attached to the exact point it doubts. When only one publisher makes a claim, name it in the sentence.
- **Preconditions and scope:** give the widest scope the vendor states. A narrower one leads readers to exclude exposed systems.
- **Confidence** covers the whole judgement. If only the exploitation status is certain, say so, or lower it.
- **Probabilities** are for judgements, never for recommendations.
- **EPSS** values cite FIRST with the score date, not CISA. Grade by `validation/source-registry.yaml`: vendor blogs on threat activity are B2, vendor advisories A2.
- **ATT&CK:** list an id only when Facts describes the behaviour, and describe every behaviour you list. Initial access through an exposed application is `T1190`.
- **Aliases** are other names of the same entity: a tool or an actor is not an alias of a campaign or an incident.
- **Related:** link companion drafts both ways and state the basis in the body.

## 5. Write the digest

`products/weekly/<YYYY-MM-DD>-signals.md`, `audience: [other bees]`, at most 15 items ranked by relevance to a bank.

- Open with the bottom line, then **Basis** (window, snapshot date, last digest and its pull request if it is not merged) and **Evidence limits** (what could not be opened).
- One line per item: what happened, the event date, the publisher's URL, the draft if there is one, the receiving bee. Mark it *opened*, *not opened* or *(search)*.
- State when an item predates the window, and when a list is only a selection.
- List the snapshot's *Suspicious items*. Leak-site figures are F6 and come from a feed that stops at 100 listings: never call them a total.
- `reused:` lists only files on your branch. Name unmerged work in **Basis**.

## 6. Hand off

One message per receiving bee, due at least 7 days ahead: `vuln-sentinel` (KEV, critical CVEs), `actor-tracker` (actors, campaigns), `third-party-watch` (critical providers), `reg-watch` (rules, supervisors). Say which items were opened and which are leads.
