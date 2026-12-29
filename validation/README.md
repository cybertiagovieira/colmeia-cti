# Validation

- `source-registry.yaml` — starting grades for recurring sources (Admiralty reliability A–F, default credibility 1–6). Maintained by the guard by pull request. A grade in a knowledge object may differ from the registry when justified in the guard's verdict.
- `reports/` — periodic validation summaries: verdict counts, rejection reasons, guard misses found by the arbiter, sources downgraded, time from collection to promotion. Written by the curator monthly and by the architect for promotion batches.

Per-pull-request verdicts from the guard, the architect, the arbiter and the challenger live as pull-request comments, next to the change they judge. Promotion pull requests reference them in `validated_by[].report`.

## Admiralty scale

| Reliability | Meaning | Credibility | Meaning |
| --- | --- | --- | --- |
| A | Completely reliable | 1 | Confirmed by other sources |
| B | Usually reliable | 2 | Probably true |
| C | Fairly reliable | 3 | Possibly true |
| D | Not usually reliable | 4 | Doubtful |
| E | Unreliable | 5 | Improbable |
| F | Reliability cannot be judged | 6 | Truth cannot be judged |
