# Taskboard (the blackboard)

The queen creates tasks; bees claim, execute and close them. A task is one Markdown file whose front-matter is valid against `schemas/task.schema.json`.

| Folder | Allowed `status` |
| --- | --- |
| `open/` | `open`, `blocked` |
| `doing/` | `doing`, `blocked` |
| `done/` | `done`, `cancelled` |

**Naming:** `TASK-<YYYYMMDD>-<slug>.md`, identical to the task `id`.

**Lifecycle**
1. Queen writes the task in `open/` (pull request, human merge).
2. The assigned bee moves it to `doing/` on its branch `bee/<bee-id>/<task-id>`.
3. The bee moves it to `done/`, filling `outputs`, in the same pull request as its work.

The state on `main` changes when that pull request merges; the queen follows running threads in the project view.

Scheduled runs create their own task file at the start of the run (`kind: scheduled-weekly` or `scheduled-monthly`, `requested_by: schedule`), so every run leaves a trace on the board.
