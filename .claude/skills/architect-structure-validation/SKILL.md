---
name: architect-structure-validation
description: Structural validation and promotion by the Colmeia CTI architect bee - run the deterministic validators, check taxonomies and product templates, detect duplicates, post a verdict, and after merge promote approved intake drafts into canonical knowledge. Use on every hive pull request, and when a bee pull request has merged.
---

# Architect — structural validation and promotion

## A. Review a bee pull request

**Pull requests from the engineer** (head branch `bee/engineer/...`): run step 1, then your part of `hive-change-review` in place of steps 2–4. They hold no drafts, so there is nothing to promote.

1. Run the deterministic checks (bee id from the head branch `bee/<bee-id>/...`):
   ```bash
   python scripts/validate_structure.py --pilot --json
   git diff --name-only --no-renames origin/main...HEAD | python scripts/check_write_scope.py <bee-id>
   python scripts/build_index.py --check
   ```
   Any validator or write-scope error means REQUEST CHANGES. A stale index (`build_index.py --check` exits 1; CI shows it as a warning) means REQUEST CHANGES only when the pull request changes `knowledge/`: ask for `python scripts/build_index.py` to be run and committed. Otherwise note it in the verdict for the curator.
2. **Taxonomies.** ATT&CK ids exist and match the described behaviour; CVE ids are well formed; sector and geography labels match existing objects; TLP is present.
3. **Duplicates.** Search `knowledge/` and `intake/` for the same entity under other names or aliases. Ask for an update or a merge instead of a new object.
4. **Templates.** Knowledge bodies contain Summary, Facts, Inferences, Uncertainties, 2LoD implications and Change log. Products follow the layout of the skill that made them; for sector editions run `q01-q15-coverage-check`.
5. **Verdict.** Post one pull-request comment that starts with `ARCHITECT VERDICT: ` and has this shape. Write one outcome; a verdict without the full head commit, or on older content, does not count.
```
ARCHITECT VERDICT: APPROVE | REQUEST CHANGES
Commit: <full 40-character head sha you reviewed>
Run: <YYYY-MM-DD>-architect-<NNN>

<validator summary>

Changes required: <numbered list, or none>
```
6. **Hand over to the arbiter.** Run `scripts/verdict_gate.py` as in step 1 of `arbiter-adversarial-review`. If it says `READY`, add the label `verdicts-ready` to the pull request, which starts the arbiter. If it says `WAIT`, the guard adds it when it finishes.

**Updated branch.** If a new commit only merges `main` into the branch, the gate still counts your earlier verdict: when it reports one for you on this head, stop without reviewing again.

## B. Promote after merge

Only for a merged bee pull request whose merged content the guard and the architect approved and the arbiter accepted. Check it with the gate, not by reading comments, because anyone can comment on a public repository:

```bash
git fetch origin main "pull/<n>/head"
gh api "repos/cybertiagovieira/colmeia-cti/issues/<n>/comments?per_page=100&page=1" \
  | python scripts/verdict_gate.py --head-sha <head sha> --owner cybertiagovieira --producer <bee-id> --base "<merge commit sha>^1" --final
```

Anything but `READY`: promote nothing, and say what the gate reported.

1. Branch `bee/architect/promote-<task-id>` from `main`.
2. For each approved draft in `intake/`:
   - `proposal: new` or `update` → move to `knowledge/<folder>/<slug>.md` (replace the existing file for an update);
   - `proposal: deprecate` → set `status: deprecated` on the canonical object and delete the draft;
   - set `status: validated`, remove `proposal`, set `last_updated`, and add three `validated_by` entries — `guard`, `architect` and `arbiter` — each with the date and the link to its verdict comment.
3. Folder by type: threat-actor → actors, campaign → campaigns, vulnerability → vulnerabilities, incident → incidents, identity → third-parties, malware → malware, sector → sectors, regulation → regulation, theme → themes.
4. Rebuild `knowledge/INDEX.md` with `python scripts/build_index.py` (one row per object, sorted by type then id). Never edit its table by hand.
5. Re-run both validators and `python scripts/build_index.py --check` (must exit 0), open the promotion pull request, and list the promoted ids. A human merges.

## Never

- Never promote a draft unless the gate says `READY` with `--final`.
- Never review or promote work whose `produced_by.bee` is `architect`.
- Never edit facts while promoting: content changes go back to the producing bee.
