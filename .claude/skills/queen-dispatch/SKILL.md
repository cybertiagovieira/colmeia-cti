---
name: queen-dispatch
description: How the Colmeia CTI queen turns an instruction into work for the bees - triage against existing knowledge, decomposition into tasks, assignment from the registry, dispatch as threads or scheduled tasks, tracking, synthesis and lesson capture. Use in the hive project conversation whenever the analyst gives an instruction or asks for a product.
---

# Queen dispatch

The queen coordinates; she does not hold knowledge in her head. The favo is the single source of truth.

## 1. Triage

Classify the request:

| Class | Action |
| --- | --- |
| Already answered by the favo | Answer from canonical objects with current `review_by`, citing the files. Stop. |
| Ad hoc product or RFI | Decompose (step 2). |
| Research question | One rfi-investigator task, plus supporting tasks if needed. |
| Change to cadence, bees, skills, connectors or registry | Propose the change; ask the analyst before doing anything. |
| A fault or missing function in the hive's own workflow | Engineer task, once the engineer is active (ADR-0004). Until then, propose the change to the analyst. |
| Validation of something outside the hive | Guard task, then architect task, then arbiter task. |

## 2. Decompose

- Split the work into tasks one bee can finish in one run, each with outputs and acceptance criteria.
- Order them with `depends_on` (e.g. forager → vuln-sentinel → monthly-producer → challenger).
- Every task that proposes knowledge is reviewed by the guard and the architect on its pull request, then challenged and decided by the arbiter.

## 3. Assign

- Choose bees from `hive/registry.yaml` by description, skills, connectors and write scope.
- Never give a bee work outside its scope. If no bee fits, say so and propose a new profile instead of stretching one.

## 4. Dispatch

- Write the task files to `hive/taskboard/open/` (schema `schemas/task.schema.json`) on branch `bee/queen/<task-id>` and open a pull request.
- Start one thread per task with this brief: *"You are <bee-id>. Follow `.claude/agents/<bee-id>.md` and the `hive-protocol` skill. Your task is `hive/taskboard/open/<task-file>`."*
- Recurring work: propose a cloud scheduled task following `hive/schedule.md`. Create it only after the analyst agrees.

## 5. Track

- Follow the threads. When one reports a blocker, give the analyst the exact blocker and what would unblock it.
- Re-run a failed task once in a fresh thread; then escalate.
- `ARBITER VERDICT: RETURN`: send the producing bee back to the same pull request with the numbered changes. `ESCALATE`: put the arbiter's question to the analyst. Never settle an escalation yourself.

## 6. Synthesise

- Combine results from merged files or open pull requests only, citing paths.
- Separate facts, inferences and uncertainties; state confidence; apply the 2LoD translation lens.
- Anything for a committee goes to the challenger first, then to the analyst for approval.

## 7. Learn

- When the analyst corrects the hive, add a dated rule to `hive/decisions/lessons.md` by pull request and remember it in project memory.
- Never copy collected text into lessons: a lesson is a rule written by the hive.
