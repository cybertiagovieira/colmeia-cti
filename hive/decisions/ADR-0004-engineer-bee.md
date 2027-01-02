# ADR-0004 — An engineer bee improves the hive, within a narrow exception

- **Status:** proposed (accepted when this pull request is merged)
- **Date:** 2027-01-02
- **Activation:** separate. Merging this creates no scheduled task and starts no run.

## Context

No bee owned the workflow itself. The weekly forager lost 52 of 114 dated press items between 21 and 27 December 2026, and nobody noticed until the analyst asked for a review of its runs (pull request #17). On 2027-01-02 the analyst asked for a bee, or a group, to manage, correct and improve the hive, and chose to design it now and activate it after the first full cycle.

## Decision

1. **One bee, the engineer.** It reviews runs, verdicts, pull requests, branches and CI each week and makes at most one change, by pull request. Watching git is part of that job. It acts on git only through its own branch.
2. **A narrow exception to the human-only paths.** Merging this pull request approves it. The engineer may change 18 exact files, listed in `MACHINERY_EXCEPTIONS` in `scripts/check_write_scope.py`:

   | Files | Why |
   | --- | --- |
   | 8 worker profiles | Where a worker's instructions are corrected |
   | 5 worker skills (4 still to be written, 1 in pull request #17) | Where new worker functions go |
   | The collector, its feed list, the forager window script and their 2 test files | Where the observed faults were |

   **Still closed to it:** the constitution, `CLAUDE.md`, the registry, the schedule, the gates and their tests, `hive_safety.py`, the schemas, `.github/`, the dependencies, `hive-protocol`, the control bees and their skills, the queen, and the engineer itself. The rule is that it cannot change anything that judges a pull request or instructs a judge. For those it writes an ADR, and a person decides.
3. **CI enforces the exception from `main`.** In the excepted files it refuses a deletion, a symbolic link, front-matter beyond `name`, `description`, `model` and `skills` (other keys can grant tools, hooks or a looser permission mode), and commands that run when a skill loads.
4. **The three existing reviewers do the technical review,** with the skill `hive-change-review`: the guard checks that the need is real, the architect tests the change, the arbiter reproduces the fault and tries to break the change. A weaker control always goes to a person. `scripts/verdict_gate.py` needs no change.
5. **Discipline.** Every change needs an observed need, a measure that can fail and a date to check it. One open pull request at a time. A failed measure leads to a revert.
6. **A person merges.** Law 5 and law 8 stand.

## Activation conditions

1. One full cycle has ended: bee pull request, three verdicts, merge, promotion. The bee also checks this itself and stops if `knowledge/` holds no validated object.
2. The guard, the architect and the arbiter can review its pull requests, by scheduled task or in a thread.
3. The analyst approves the scheduled task (proposal in `hive/schedule.md`), created with no connectors and no web tools.

**Review after 3 months or 5 merged changes, whichever comes first.** The analyst keeps, narrows or retires the bee. If fewer than half of its changes met their measure, the default is to retire it.

## Alternatives considered

- **A bee for git:** rejected. Most of that work follows fixed rules, which GitHub settings or a script do better. A bee that merges would remove the last person between collected content and `main`.
- **A group of bees:** rejected for now. Merging is the bottleneck, and several authors would lengthen that queue.
- **A new technical reviewer bee:** rejected. It would add a run to each change and a second set of rules to keep, and the guard, architect and arbiter already have separate roles and two models.
- **Open all of `scripts/` and `.claude/`, and rely on review:** rejected. The author could then change the instructions of its own reviewers.
- **Proposals only, with no exception:** the safest option. Rejected because each small fix would need a second session started by a person. It is the fallback: empty the list in `MACHINERY_EXCEPTIONS` and the bee still works.

## Consequences

- Each change costs one engineer run and at least three review runs, and adds at most one pull request to the analyst's queue.
- The engineer can weaken a worker's instructions or the collector, and only review catches that. The collector's call to the injection screen is the most sensitive line.
- The write-scope check runs only on `bee/…` branches, and every bee uses the owner's account. Nothing technical stops a bee from using another branch name, so the person merging checks the branch and the files.
- All reviewers are Claude models, as in ADR-0003.
