# Security policy

Colmeia CTI is a public, `TLP:CLEAR` pilot: everything in this repository is world-readable, and nothing internal to any bank belongs here.

## Reporting a vulnerability

Use **Security → Report a vulnerability** on the repository page (GitHub private vulnerability reporting). Please do not open a public issue for a weakness in the hive's gates, workflows or collector. Expect an answer within a week; this is a side project with one maintainer.

## What protects the hive

| Threat | Control |
| --- | --- |
| A bee (or a forged `bee/…` branch) rewrites the rules it runs under | Human-only paths in `scripts/check_write_scope.py`, mirrored in `.github/CODEOWNERS`; the check runs in CI from `main`, with `--no-renames` so a moved file cannot hide its deletion |
| A pull request weakens the validators that judge it | CI runs the validator, the write-scope check and their dependencies from the base branch, **before** any code from the pull request, each in its own virtual environment |
| The bee that improves the hive weakens its controls | The engineer may change only the exact files in `MACHINERY_EXCEPTIONS`, none of which judges a pull request; CI refuses deletions, links, extra front-matter keys (hooks, tools, permission modes) and load-time commands in them, and three bees it cannot edit review every change (ADR-0004) |
| Unreviewed changes reach `main` | Branch protection: pull request and the `validate` check required, no admin bypass, a human merges |
| A stranger posts a forged verdict comment, or work changes after it was approved | `scripts/verdict_gate.py`: a verdict counts only from the owner's account and on the current content; the arbiter and promotion both depend on it |
| The validators share a blind spot | The arbiter re-verifies material claims before it reads the guard's reasoning, on a different model, and tries to refute both |
| Credentials in the repository | GitHub secret scanning with push protection; the validator refuses credential patterns in every hive area (`scripts/hive_safety.py`) |
| Prompt injection through collected content (law 3) | The collector strips markup and hidden characters and flags instruction-like text; the validator flags it in drafts and products for the guard; bees treat all collected text as data |
| Supply-chain compromise of CI | Actions pinned by commit SHA; Python dependencies pinned with hashes and installed as wheels only; Dependabot with a 7-day cooldown; workflows audited with [zizmor](https://docs.zizmor.sh) |
| Over-privileged automation | Workflow tokens are read-only by default; only the `publish` job of `collect-feeds` can write, and only to the `feeds` branch, without running any repository or collected code |
| Hostile feed content | HTTPS-only fetches and redirects, size and time limits, `defusedxml` against entity attacks, links reduced to `http(s)` without tracking parameters, Markdown escaped, ransomware victim names never republished |

## Known limits

- For `pull_request` events GitHub runs the workflow file from the pull request itself, so a change to `.github/workflows/` must be reviewed by a person before merging. Code-owner review is off while the project has one owner; turn it on when a second reviewer joins.
- The `feeds` branch is not protected. Restrict pushes to it (a repository ruleset allowing only GitHub Actions) if more people get write access.
- Every bee posts under the owner's account, so the gate proves that no outsider wrote a verdict, not which bee did.
- The write-scope check runs on `bee/…` branches. A bee that pushed machinery changes from another branch name would skip it, so a person checks the branch name and the file list before merging any machinery change.
- `scripts/collect_feeds.py` applies the injection screen to collected text and the engineer may change it. The screen itself (`scripts/hive_safety.py`) stays human-only, and reviewers must refuse a change that calls it less.
- The guard and the arbiter are both Claude models: different models and a blind first pass reduce shared errors but do not remove them.
- Regex screens miss things. The guard still reviews every pull request, and a human still merges.
