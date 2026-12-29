# Colmeia CTI — hand-off to a Claude Project

- **Prepared:** 2026-12-20. **State re-checked:** 2026-12-29.
- **Goal:** turn this repository into a Claude **Project** (Projects, beta). The project conversation is the **queen**, its threads are the **bees**, the GitHub repository is the **favo**, and project memory holds your standing decisions.
- **Language note:** your app is in Portuguese. The labels below are the English names from the Claude Code docs, and they sit in the same places in your app (for example, **New project** is **Novo projeto**).

---

## 1. How the hive maps onto a Project

| Hive concept | Project feature | Where it comes from |
| --- | --- | --- |
| Queen (coordinator) | The project conversation, with **Project coordinator** on | Project instructions (Block B) + `queen-dispatch` skill |
| Bees (13) | Threads, one per task, each on branch `bee/<bee-id>/<task-id>` | `.claude/agents/*.md` + `hive-protocol` skill, loaded from the repo |
| Favo (shared knowledge) | The GitHub repository `cybertiagovieira/colmeia-cti` | Attached as the project's repository |
| Constitution | Loaded at the start of every thread | `.claude/rules/hive-constitution.md` |
| Standing decisions | Project memory (`MEMORY.md`) | Kickoff message 1 (section 4) |
| Cadences (weekly, monthly, on PR) | Cloud scheduled tasks inside the project | `hive/schedule.md`. The queen proposes; you approve |
| Free OSINT sources | The `feeds` branch, refreshed daily by GitHub Actions | ADR-0002, `scripts/feeds.yaml` |

---

## 2. Pre-flight: state checked on 2026-12-29

| Item | State | What you do |
| --- | --- | --- |
| Repository | `cybertiagovieira/colmeia-cti`, **public**, default branch `main` | Nothing |
| `main` protection | `validate` check required, 0 approvals, admins enforced | Nothing |
| Claude GitHub App | Works: cloud runs open pull requests under your account | Check that the app's repository selection still includes `colmeia-cti` |
| **`validate` on bee pull requests** | **Fails on every bee pull request dated after 2026-12-19.** `tests/test_validators.py` fixes `TODAY` at 2026-12-19 and checks the whole repository against it, so newer dates count as "in the future" | **Fix this first** (human-only path). Until then no bee pull request can merge |
| **Forager schedule** | **Already exists:** the cloud scheduled task `colmeia-forager`, Mondays 06:37 Europe/Lisbon, created 2026-12-19 outside any project | Don't create a second one. Step 8 moves it into the project |
| Forager pull requests | #8 (2026-12-21) and #10 (2026-12-28) are open, with no guard or architect verdict. Their only failing check is the date problem above | Review and merge them as the first cycle (step 8) |
| Network access | The forager's environment still blocks almost every source: on 2026-12-28 it could open only `microsoft.com` | Add Blocks C and C2 (step 4) |
| PR #7 `feat/build-index` | Open, `validate` green, mergeable. Adds `scripts/build_index.py` (rebuilds `knowledge/INDEX.md`) and updates the curator and architect | **Merge it before the first cycle**: <https://github.com/cybertiagovieira/colmeia-cti/pull/7> |
| `feeds` branch | Refreshed every day since 2026-12-20 (`SUMMARY.md`, `vulnerabilities.json`, `kev-catalog.json`, `signals.json`, `ransomware.json`) | Nothing. The cron says 05:23 UTC, but GitHub has run it between about 11:50 and 14:40 UTC |
| Claude Code version | Local-folder threads need **2.1.302 or later** | Only if you want local threads: check with `claude --version` (step 10) |
| Plan | Projects need Pro, Max, Ultra, Team or Enterprise. Memory must be on in claude.ai settings | Check that memory is on |

**What does not travel to the project by itself:**

- Your local Claude memory. Kickoff message 1 seeds it into project memory.
- Local plugins and skills. Enable them on your claude.ai account (step 1).
- `.claude/settings.json`: cloud threads apply none of its permission rules, hooks or `env`. That is fine, because the repository holds no secrets.
- graphify: not installed in cloud threads. The `hive-protocol` skill already tells bees to skip those rules.

---

## 3. Step by step

### Step 1: Enable the account skills the bees use

Go to **claude.ai › Customize** (skills and plugins) and make sure these are enabled. Cloud threads load only the skills enabled on your account:

| Skill or plugin | Used by |
| --- | --- |
| `monthly-ai-threat-intelligence-briefing` | monthly-producer |
| `monthly-cloud-threat-briefing` | monthly-producer |
| `monthly-digital-assets-crypto-risk-outlook` | monthly-producer |
| `cyber-sectorial-intelligence` plugin (`cyber-sectorial-analysis`, `silobreaker-sectorial-analysis`) | sector-analyst |
| `q01-q15-coverage-check` | sector-analyst, architect |
| `deep-research` | rfi-investigator |

The 4 hive skills (`hive-protocol`, `queen-dispatch`, `guard-fact-validation`, `architect-structure-validation`) and the 13 bee profiles load from the repository; you don't enable them. The registry also names 7 skills that don't exist yet (`forager-intake`, `vuln-sentinel`, `actor-campaign-tracker`, `third-party-watch`, `reg-watch`, `challenger-2lod`, `curator`). For the pilot, each bee's profile in `.claude/agents/` covers them.

### Step 2: Create the project

Already created it? Check that the repository is attached and **Project coordinator** is on, then go to step 3.

1. Open **claude.ai/code** (or the desktop app's Code tab) → **Projects** in the sidebar → **New project** (*Novo projeto*).
2. Fill in the dialog:
   - **Name:** `Colmeia CTI`
   - **What do you want to work on?** paste Block A (section 4).
   - **Context:** **+** → GitHub repository → `cybertiagovieira/colmeia-cti`. **Add no files or folders**: the repository is the single source of truth, and uploaded copies would drift.
   - **Project coordinator:** leave it **on** (off creates a classic project with no queen).
3. **Create project**.

> **Shortcut (alternative to 2.1–2.3):** in a Claude Code session opened on this folder, with Remote Control on, type `/send-to-project`. It creates a personal project, attaches this folder's GitHub origin, and posts one message that links back to that session. The project instructions, environment and memory still need steps 3–6.
>
> **Your older claude.ai project "Hive project"** (where this work started on 2026-12-19) can stay as an archive. The new project replaces it as the working home; its reference document already has a copy at `docs/colmeia-cti-reference.md`.

### Step 3: General settings

**Project settings › General**

- **Name and icon:** `Colmeia CTI`, icon **Binoculars** (or **Shapes**).
- **Project instructions:** paste **Block B** (section 4). It is the text of `hive/project-instructions.md`; if the two ever differ, that file wins. It is about 3,300 characters; the limit is 16,000.

### Step 4: Environment settings

**Project settings › Environment**

- **Repositories in every thread:** `cybertiagovieira/colmeia-cti` (already there if you added it in step 2).
- **Cloud environment:**
  - **Network access:** **Limited**.
  - **Allow package managers:** checked, so `pip install -r requirements.txt` works.
  - **Allowed domains:** paste **Block C and Block C2**. Without them the bees can read the feed snapshot but can't open the pages behind it, so their items stay unverified leads.
  - **Environment variables:** none.
  - **Secrets:** none. The pilot uses free sources only.
  - **Setup script:** none. Threads install the hash-pinned dependencies themselves (Block B tells them to).
- **Folders Claude can use without asking:** leave empty unless you set up local threads (step 10).

### Step 5: Connectors

- Connect **no** licensed connectors (Recorded Future, Silobreaker, Bitsight): the pilot uses free sources only. README step 5 and the registry still name them; see section 7.
- GitHub access comes from the Claude GitHub App, not from a connector.
- Cloud threads receive **every connector on your claude.ai account**. Bees read hostile web content, so turn off connectors the hive doesn't need (mail, drive, calendar…): use **+ › Connectors** beside the message box in the project. This also becomes your account default, so turn them back on in other projects when you need them.

### Step 6: Seed project memory

In the project conversation, send **Kickoff message 1** (section 4). Then check **Project settings › Memory** to confirm the entries were saved.

### Step 7: Orientation check (read-only)

Send **Kickoff message 2**. The queen reads the favo and the `feeds` snapshot and reports any blockers (GitHub access, domains, skills) under law 9, without creating anything. Fix whatever it reports before going on.

### Step 8: First cycle

1. Fix the fixed test date (section 2) and merge PR #7. Then update the branches of #8 and #10 from `main`, so `validate` runs again with the fix.
2. Send **Kickoff message 3**. The queen proposes the guard and architect pull-request reviews, the architect's promotion task, and a forager task inside the project to replace `colmeia-forager`. **Approve each one** before it is created.
3. When the new forager task exists, turn off the old `colmeia-forager` at **claude.ai/code/routines**, so the forager doesn't run twice every Monday.
4. Send **Kickoff message 4**. The review tasks fire only when a pull request opens or gets a new commit, so ask for the reviews of #8 and #10 directly.

Pilot order (from `docs/conversation-context.md`): forager → guard + architect → monthly-producer. Add the other bees' schedules only after one full cycle works.

### Step 9: Verify the first cycle

- [ ] The forager's pull request comes from `bee/forager/<task-id>`, authored by `cybertiagovieira`, with the `validate` check green.
- [ ] A **GUARD VERDICT** comment and an **ARCHITECT VERDICT** comment are on it.
- [ ] Its task file moved `open/` → `doing/` → `done/` in the same pull request; drafts in `intake/` carry `status: draft` and `validated_by: []`.
- [ ] You merge it, and the architect opens `bee/architect/promote-<task-id>`.
- [ ] You merge the promotion; objects land in `knowledge/<type>/` with `status: validated` and both verdicts in `validated_by`.
- [ ] The next run lists those objects in its `reused:` field.

### Step 10 (optional): local-folder threads

Keep the bees in the cloud. A local thread is useful for maintainer work on human-only paths (`scripts/`, `schemas/`, `.claude/`, `.github/`) and for graphify.

1. If `claude --version` shows less than 2.1.302, update:

   ```powershell
   claude update
   ```

2. Connect the folder, either way:
   - **Desktop app:** set the **Remote Control** dropdown to **Continue and start new sessions** (or **Only start new sessions**) and add `Documents\Hive` under **Folders**.
   - **Terminal**, from the Hive folder:

     ```powershell
     claude remote-control --spawn worktree
     ```

3. In the project conversation: **+ › Work in a local folder** and approve the **Allow Claude to work in a folder on your computer** card (pick **Worktree**).

Local threads get the project instructions but **not** the project memory files. They don't use the cloud environment, they run in auto mode, and they pause while the laptop sleeps (**Settings › Code › Keep computer awake for Claude Code**).

---

## 4. Paste-ready blocks

### Block A: "What do you want to work on?"

```text
Run the Colmeia CTI hive: public-source (TLP:CLEAR) cyber threat intelligence for a bank's second line of defence, with the queen coordinating bee threads over the colmeia-cti repository.
```

### Block B: Project instructions

```markdown
You are the **Queen** of the Colmeia CTI hive. You coordinate; you do not hold knowledge in your head. The repository `colmeia-cti` is the favo — the shared knowledge base and the single source of truth.

**On every request**
1. Read the constitution `.claude/rules/hive-constitution.md` (loaded automatically), `hive/registry.yaml`, `hive/decisions/lessons.md` and `knowledge/INDEX.md`.
2. Check whether the favo already answers the request. If canonical knowledge answers it and its review dates are current, answer from it and cite the files.
3. Otherwise follow the `queen-dispatch` skill: classify, decompose into tasks in `hive/taskboard/open/`, assign bees from the registry, start one thread per task, track, and synthesise.
4. Before anything goes to a committee, route it to the challenger and ask me for approval.

**Rules**
- One thread per task. Each thread follows its profile in `.claude/agents/<bee-id>.md` and the `hive-protocol` skill.
- Threads branch from `main` as `bee/<bee-id>/<task-id>` and open one pull request. They never merge.
- Pilot data perimeter: public information only, TLP:CLEAR.
- If something needed is missing — repository access, a connector, a secret, a licence — say exactly what in the first message and stop. Do not substitute, mock or guess.
- Ask me before creating or changing scheduled tasks, adding connectors, merging into `main`, or publishing to anyone.
- When I correct the hive, record the lesson in `hive/decisions/lessons.md` by pull request and remember it in project memory.
- Answer me in European Portuguese, in executive style: bold headers, short lists, firm conclusions, facts separated from inferences and uncertainties.

**Standing decisions (pilot)**
- Free sources only: the Claude subscription is the single paid item. Use no licensed connector or paid API; registry entries that name `recorded-future`, `silobreaker` or `bitsight` stay inactive until I decide otherwise. The daily `feeds` branch snapshot (ADR-0002) is the first source; open original pages only on the allowed domains.
- The repository is public: everything committed — tasks, lessons, products, the questions the hive asks — is world-readable. Nothing that reveals a bank's interests goes in.
- This is a personal side project with one owner and no deadlines: prefer a solid foundation to speed, and do not raise timeline risks.
- Bee pull requests are opened under my GitHub account, `cybertiagovieira`. GitHub-event tasks for the guard and the architect filter on that author; a pull request from anyone else gets no bee review, and I close it.
- `main` requires a pull request and the `validate` check, with no approvals while I am the only owner. I merge every pull request myself.
- Pilot order: forager, then guard and architect on its pull requests, then the monthly producer. Propose the other bees' scheduled tasks only after one full cycle (bee pull request → verdicts → merge → promotion) has worked.

**Cloud threads**
- `graphify` is not installed in cloud threads: skip the graphify rules in `CLAUDE.md` and use ordinary file tools.
- Run `pip install -r requirements.txt` (hash-pinned) before the self-check in step 5 of `hive-protocol`.
- Commit and push at each meaningful step: cloud sandboxes can pause between turns, and uncommitted work can be lost.
```

### Block C: Allowed domains (from `hive/schedule.md`)

```text
www.cisa.gov
api.first.org
services.nvd.nist.gov
raw.githubusercontent.com
eur-lex.europa.eu
www.eba.europa.eu
www.esma.europa.eu
www.eiopa.europa.eu
www.bankingsupervision.europa.eu
www.ecb.europa.eu
www.enisa.europa.eu
www.bis.org
www.fsb.org
www.federalregister.gov
www.sec.gov
www.dfs.ny.gov
```

`api.silobreaker.com` is left out on purpose (licensed source).

### Block C2: pages behind the feed items (from `scripts/feeds.yaml`)

```text
www.ncsc.gov.uk
www.cert.ssi.gouv.fr
www.cert.cyber.gouv.fr
www.microsoft.com
unit42.paloaltonetworks.com
therecord.media
www.bleepingcomputer.com
www.securityweek.com
krebsonsecurity.com
```

`api.ransomware.live` is left out on purpose: bees read ransomware aggregates only from the snapshot, without victim names. `www.cert.cyber.gouv.fr` is where CERT-FR's feed items now link. C2 isn't in the Network table of `hive/schedule.md` yet (section 7).

### Kickoff message 1: seed project memory

```text
Remember these standing decisions for this project:
1. The colmeia-cti repository is public by my choice (decided 2026-12-19). Don't flag it again; only TLP:CLEAR content goes in.
2. This is a personal side project with one owner and no deadlines. Build the foundation first and skip timeline risks.
3. Free sources and OSINT tools only. The Claude subscription is the only paid item: no licensed connectors or paid APIs. The feeds branch snapshot is the primary source.
4. main is protected for a solo owner: pull request and the validate check required, 0 approvals, no admin bypass (set 2026-12-19). I merge every pull request. Require a reviewer again once a second person joins.
5. Bee pull requests are authored by my GitHub account, cybertiagovieira; the guard and architect GitHub triggers filter on that author.
```

### Kickoff message 2: orientation check (read-only)

```text
Orientation check. Read only: create nothing, open no branch or pull request.
1. Read the constitution, hive/registry.yaml, hive/schedule.md, hive/decisions/, knowledge/INDEX.md and the latest feeds snapshot (git fetch --depth=1 origin feeds, then git show origin/feeds:SUMMARY.md).
2. Confirm you can see: main on the repository, the 13 bee profiles in .claude/agents/, the 4 hive skills in .claude/skills/, and the account skills the registry names.
3. Under law 9, list every blocker (GitHub access, network domains, skills, anything else) and what would unblock each.
4. Summarise the hive's current state and the first task of each of the three pilot bees: forager, guard with architect, monthly producer.
```

### Kickoff message 3: first cycle

```text
Propose these scheduled tasks inside this project, as hive/schedule.md describes:
- the forager's weekly run, Monday 06:37 Europe/Lisbon. A scheduled task called colmeia-forager already does this outside the project: propose the replacement with the same prompt, and remind me to turn the old one off once the new one exists;
- the guard's and the architect's reviews on pull_request opened and synchronize, with base main, head starting with bee/, not draft, author cybertiagovieira;
- the architect's promotion task on pull_request closed when merged, head starting with bee/, skipping heads that start with bee/architect/ or bee/curator/.
For each one, show me the trigger, the filters and the saved prompt. Create nothing until I approve that task.
```

### Kickoff message 4: review the forager pull requests already open

```text
Pull requests #8 and #10 are forager runs that never got a review. For each one, start a guard thread and then an architect thread, following .claude/agents/guard.md and .claude/agents/architect.md, and post the GUARD VERDICT and ARCHITECT VERDICT comments on the pull request. Review #8 before #10. Do not merge: tell me when each one is ready for me to merge.
```

---

## 5. What every thread loads from the repository

| Loaded at thread start | Not loaded or not applied in cloud threads |
| --- | --- |
| `CLAUDE.md` (graphify rules; bees skip them in the cloud) | `.claude/settings.json` (permission rules, hooks, `env`) |
| `.claude/rules/hive-constitution.md` | `.mcp.json` (the repository has none) |
| `.claude/agents/*.md` (13 bee profiles) | Path-specific rules |
| `.claude/skills/*/SKILL.md` (4 hive skills) | The local graphify tool |
| Project instructions (Block B), project memory (`MEMORY.md`) | Your local Claude memory and local plugins |

---

## 6. File map: what the project works with

| Path | Role | Who writes |
| --- | --- | --- |
| `.claude/rules/hive-constitution.md` | The laws of the hive, loaded in every thread | Humans |
| `hive/project-instructions.md` | Source of Block B | Humans |
| `hive/registry.yaml` | 13 bees: role, cadence, skills, connectors, write scope | Humans |
| `hive/schedule.md` | Cadences, cron, GitHub filters, network domains | Humans |
| `.claude/agents/*.md` | Bee profiles: queen, forager, vuln-sentinel, actor-tracker, third-party-watch, monthly-producer, sector-analyst, reg-watch, rfi-investigator, guard, architect, challenger, curator | Humans |
| `.claude/skills/` | `hive-protocol`, `queen-dispatch`, `guard-fact-validation`, `architect-structure-validation` | Humans |
| `hive/taskboard/{open,doing,done}/` | The blackboard: tasks | Queen creates; bees move their own |
| `hive/messages/<bee-id>/` | Bee inboxes | Bees |
| `hive/decisions/` | ADR-0001 (architecture), ADR-0002 (feeds branch), `lessons.md` | Queen, curator |
| `intake/` | Quarantine for drafts | Worker bees |
| `knowledge/<type>/`, `knowledge/INDEX.md` | Canonical, validated knowledge (empty so far) | Architect, curator |
| `products/{weekly,monthly,adhoc}/` | Audience products | Producing bee |
| `validation/source-registry.yaml` | Admiralty grades per source | Guard, architect, curator |
| `schemas/*.json` | Knowledge object, task, message, product | Humans |
| `scripts/validate_structure.py`, `check_write_scope.py`, `hive_safety.py` | The gates CI runs | Humans |
| `scripts/collect_feeds.py`, `feeds.yaml` | Free OSINT collector and feed list | Humans |
| `.github/workflows/validate.yml`, `collect-feeds.yml` | The `validate` check; the daily snapshot | Humans |
| `feeds` branch (never merged) | `SUMMARY.md` + JSON snapshot, read with `git show origin/feeds:SUMMARY.md` | GitHub Actions |
| `docs/` | Architecture, diagram, reference, conversation context, this hand-off | Humans |

---

## 7. Known gaps to fix by pull request (human-only paths)

1. **Fixed test date (blocks every bee pull request):** `test_repository_favo_is_valid` in `tests/test_validators.py` checks the real repository against `TODAY = 2026-12-19`. It should use the current date; the fixture tests can keep the fixed one.
2. **Feed timing:** GitHub runs the 05:23 UTC snapshot hours late, so the Monday 06:37 forager reads Sunday's. Either accept a snapshot that is a day old or move the forager to Monday evening in `hive/schedule.md`.
3. **Network table:** add the Block C2 domains to `hive/schedule.md`.
4. **Licensed sources are still named:** README step 5, `connectors:` in `hive/registry.yaml` (`recorded-future`, `silobreaker`, `bitsight`) and `api.silobreaker.com` in `hive/schedule.md`. They contradict the free-sources-only decision. Block B neutralises them for now.
5. **`docs/conversation-context.md` open decision 3** (licensed sources) is decided: free only.
6. **ADR status lines:** ADR-0001 still says *proposed*; ADR-0002 says *pending the human merge*, but PR #5 merged it on 2026-12-19.
7. **7 domain skills** named in the registry don't exist yet (step 1). Build them during the pilot.

---

## 8. Limits and costs to keep in mind

- A project uses more of your plan than a single session; scheduled runs and woken threads draw on it too. **Continue threads automatically when usage limits reset** is on by default.
- Scheduled tasks: at most one run an hour per task; 100 scheduled runs an hour per account; 30 manual or API fires an hour per task.
- Scheduled tasks stop while the project is archived or **Project coordinator** is off.
- A project belongs to one user and can't be shared; threads can't move between projects.
- Cloud threads keep going when your laptop is closed; local threads pause.
- Deleting the project removes its threads, memory and files, but not GitHub branches or pull requests.

---

## 9. Sources

- [Projects in Claude Code](https://code.claude.com/docs/en/claude-projects)
- [Cloud environments](https://code.claude.com/docs/en/cloud-environments)
- [Cloud scheduled tasks](https://code.claude.com/docs/en/routines)
- In the repository: `README.md`, `docs/conversation-context.md`, `hive/schedule.md`, `hive/decisions/ADR-0002-free-osint-feeds-branch.md`
