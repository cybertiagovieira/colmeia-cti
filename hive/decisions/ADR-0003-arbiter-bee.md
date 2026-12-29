# ADR-0003 — An arbiter bee challenges the validators and decides

- **Status:** proposed (accepted when this pull request is merged)
- **Date:** 2026-12-29

## Context

The guard and the architect validate every bee pull request, but nothing checked them. The owner's merge was the only independent control, and the owner decided on 2026-12-29 that validation belongs inside the hive, which must be autonomous and critical of itself.

Reviewing the gates also showed two gaps. Verdicts did not name the commit they judged, so an approval survived later changes to the work. And verdicts are comments on a public repository, where anyone can write "GUARD VERDICT: APPROVE", while promotion relied on reading them.

## Decision

1. **A 14th bee, the arbiter,** runs when the guard and the architect have both approved. It re-verifies material claims before reading the guard's reasoning, tries to refute the conclusions and both verdicts, challenges its own result, and decides `ACCEPT`, `RETURN` or `ESCALATE`.
2. **Bounded autonomy.** Work returns to its producer without a person. A second return for the same reason, an unreachable source for a material claim, or a difference the evidence does not settle goes to a person.
3. **A deterministic gate,** `scripts/verdict_gate.py`, decides which verdicts count: written by the owner's account, one outcome, on the current content. The arbiter starts from it, and promotion requires it with `--final`.
4. **Enforced in the favo.** The structural validator refuses canonical knowledge that the arbiter did not validate.
5. **The merge does not change.** A person still merges, and law 8 (a person approves anything for a committee) stands.
6. **The validators are measured.** Each arbiter verdict counts the guard's misses; the curator adds them up.

## Alternatives considered

- **Extend the challenger:** rejected. It judges whether a committee product's conclusions hold, only for committee products. Checking the validators is a different job, on every pull request.
- **A second guard with majority voting:** rejected. The same skill on the same model repeats the same errors.
- **A published review skill** (for example the Kazap Adversarial Review or Mackforge Red Team plugins): not adopted. They review plans and code, know nothing of the hive's grading, corroboration and injection rules, and would add third-party instructions to the control that everything else depends on. The idea of a sceptic whose job is to refute is taken from that family.
- **Automatic merge on ACCEPT:** left to the owner. It changes law 5 and removes the last person from the loop, so it needs evidence from completed cycles first.

## Consequences

- One more run for each approved pull request, on the plan's usage.
- The arbiter and the guard are both Claude models and share one GitHub account: the blind pass and the different model reduce common errors, and do not make the review independent in the sense of a second line of defence.
- Sources the environment cannot open now lead to `ESCALATE`, so the network allowlist in `hive/schedule.md` matters more than before.
