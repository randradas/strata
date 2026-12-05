---
status: approved
---

# Plan: Workflow coherence

Spec: `spec.md` (must be `approved` before this is filled). Decision ids continue from the spec.

## Approach

Text edits to the shared workflow (skills, `specs/README.md`, `specs/_template/`), the root agent
files (two starters and this repo's), and the checks that pin them. No new files.

- **Fill, not create (D2):** `/plan` and `/tasks` fill the file `/spec` copied; copy it from
  `specs/_template/` only if missing.
- **Task list approval (D3):** `specs/_template/tasks.md` gets `status: draft` front matter.
  `/tasks` asks for approval, sets `approved`, commits `<spec id>: approve tasks`.
  `specs/README.md` Lifecycle and Commits gain the matching lines.
- **Gate (D4, D12):** new step 1 of `/implement`: stop and ask unless the spec is `approved` or
  `in-progress` and the plan and task list are `approved`.
- **Ticks (D7):** `/implement` ticks a criterion when its last task is ticked and checks pass; sets
  `done` only when every criterion not dropped is ticked.
- **Guard (D5, D8, D10, D11):** one Lifecycle rule in `specs/README.md`; two hard rules in each root
  file replace today's two.
- **Words (D6):** "git start" / "git finish" in `specs/README.md`, `/spec`, `/implement`,
  `docs/architecture.md`; `/tasks` says "small tasks".
- **Version and trial (D13, D14):** `VERSION` and both starter version lines go to 0.8.0; one agent
  trial after all starter edits are committed.

Touches `docs/architecture.md` (Checks: `test_workflow.py` line wording only).

## Decisions

Settled while grilling the plan. Newest last.

- D10: The hard rule in all three root files becomes: "Once approved, a spec, plan or task list
  changes only in its status and checkboxes. Anything else: ask first." The full rule lives in
  `specs/README.md` Lifecycle; skills point there.
- D11: The tick rule in all three root files becomes: "Tick tasks as you finish them, and each
  acceptance criterion once all its tasks are done."
- D12: The gate is a new step 1 of `/implement`, before anything else, including setting
  `in-progress`.
- D13: Version bump to 0.8.0 (minor): adopters get new behaviour.
- D14: One agent trial run, after all starter edits are committed; the result table goes in that task.
- D15: AC12 is checked in its task with `git diff main -- specs/0*/tasks.md` (empty), not by a
  pytest check: checks pin shipped rules, not history.

## Changes

| Area / file | Change |
|---|---|
| `.claude/skills/spec/SKILL.md` | "start step" -> "git start". |
| `.claude/skills/plan/SKILL.md` | Step 3: fill `plan.md`, copy from template only if missing. |
| `.claude/skills/tasks/SKILL.md` | Fill `tasks.md` (copy if missing), keep `status: draft`, "small tasks"; ask to approve, set `approved`, commit. |
| `.claude/skills/implement/SKILL.md` | New step 1 gate; tick criteria as met; `done` only when all ticked; "git finish". |
| `specs/README.md` | Lifecycle: task list status, guard rule. Commits: `approve tasks`. Git: **Git start** / **Git finish**. |
| `specs/_template/tasks.md` | `status: draft` front matter. |
| `templates/CLAUDE.minimal.md`, `templates/CLAUDE.full.md` | Two hard rules replaced (D10, D11); version line 0.8.0. |
| `CLAUDE.md` (this repo) | Same two hard rules. |
| `VERSION` | 0.8.0. |
| `docs/architecture.md` | "git steps" -> "git start and finish". |
| `tests/test_workflow.py` | New `# 014 ACn` checks; 012 checks reworded to the new terms. |
| `tests/test_levels.py` or `tests/test_repo_docs.py` | Root file hard rules (starters and this repo). |

Product and process both change: the starters (product) and this repo's `CLAUDE.md` (process) get
the same two hard rules.

## Risks and mitigations

- Older adopters see the gate refuse a task list with no status. Mitigation: out of scope (spec);
  the gate asks, it does not fail hard, so the user can approve on the spot.
- Renaming terms leaves a stray "start step" somewhere. Mitigation: a check that no shared file or
  root file says "start step", "finish step" or "small steps".
- Checks pin wording, not behaviour. Mitigation: the agent trial covers the starters; skill
  behaviour stays as in earlier specs (rules written down, not proven followed).

## Test strategy

| AC | Check |
|---|---|
| AC1 | `/spec` still copies `specs/_template/` (existing 005 check) and the template folder holds all three files (existing structure check). |
| AC2 | `/plan` and `/tasks` say fill, and copy from `specs/_template/` only if missing; `/plan` no longer says "create". |
| AC3 | `specs/_template/tasks.md` front matter has `status: draft`. |
| AC4 | `/tasks` says approve, `status: approved`, commit; `specs/README.md` Commits has `<spec id>: approve tasks`. |
| AC5 | `/implement` step 1 names spec `approved`/`in-progress`, plan and task list `approved`, stop and ask; it comes before `in-progress`. |
| AC6 | `/implement` says tick a criterion when every task naming it is ticked and checks pass. |
| AC7 | `/implement` says every criterion not dropped is ticked before `status: done`. |
| AC8 | `specs/README.md` Lifecycle: past `draft`, only status and checkboxes change; else ask. |
| AC9 | Same Lifecycle rule names the plan and task list, and adding a task. |
| AC10 | Both starter root files and this repo's `CLAUDE.md` carry the D10 and D11 lines; agent trial passes. |
| AC11 | Shared files say "git start" / "git finish"; none say "start step", "finish step" or "small steps"; glossary has both terms. |
| AC12 | `git diff main -- specs/0*/tasks.md` is empty (recorded in the task). |
