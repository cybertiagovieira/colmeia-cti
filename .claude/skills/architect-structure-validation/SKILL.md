---
name: architect-structure-validation
description: Structural validation and promotion by the Colmeia CTI architect bee - run the deterministic validators, check taxonomies and product templates, detect duplicates, post a verdict, and after merge promote approved intake drafts into canonical knowledge. Use on every hive pull request, and when a bee pull request has merged.
---

# Architect — structural validation and promotion

## A. Review a bee pull request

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
5. **Verdict.** Post one pull-request comment that starts with `ARCHITECT VERDICT: APPROVE | REQUEST CHANGES`, with the validator summary and numbered changes.

## B. Promote after merge

Only for drafts the guard approved (`GUARD VERDICT: APPROVE` or approved changes made) in a merged bee pull request.

1. Branch `bee/architect/promote-<task-id>` from `main`.
2. For each approved draft in `intake/`:
   - `proposal: new` or `update` → move to `knowledge/<folder>/<slug>.md` (replace the existing file for an update);
   - `proposal: deprecate` → set `status: deprecated` on the canonical object and delete the draft;
   - set `status: validated`, remove `proposal`, set `last_updated`, and add two `validated_by` entries — `guard` and `architect` — each with the date and the link to its verdict comment.
3. Folder by type: threat-actor → actors, campaign → campaigns, vulnerability → vulnerabilities, incident → incidents, identity → third-parties, malware → malware, sector → sectors, regulation → regulation, theme → themes.
4. Rebuild `knowledge/INDEX.md` with `python scripts/build_index.py` (one row per object, sorted by type then id). Never edit its table by hand.
5. Re-run both validators and `python scripts/build_index.py --check` (must exit 0), open the promotion pull request, and list the promoted ids. A human merges.

## Never

- Never promote a draft without an approving guard verdict.
- Never review or promote work whose `produced_by.bee` is `architect`.
- Never edit facts while promoting: content changes go back to the producing bee.
