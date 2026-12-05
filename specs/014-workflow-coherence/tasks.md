---
status: approved
---

# Tasks: Workflow coherence

Order matters. Each task: small, testable, names the acceptance criteria it covers.

- [x] T1: Write failing checks for the shared workflow: `/plan` and `/tasks` fill, copy only if missing (AC2); task list template `status: draft` (AC3); `/tasks` approval and commit, README Commits line (AC4); `/implement` gate as step 1 (AC5); criteria ticks and the `done` rule (AC6, AC7); Lifecycle guard for spec, plan and task list (AC8, AC9); "git start" / "git finish" in shared files, no "start step", "finish step" or "small steps" (AC11). Reword the 012 checks to the new terms. (AC2, AC3, AC4, AC5, AC6, AC7, AC8, AC9, AC11)
- [x] T2: Skills: `/spec` git start; `/plan` fills `plan.md`; `/tasks` fills `tasks.md`, small tasks, approval and commit; `/implement` gate step 1, criteria ticks, `done` rule, git finish. (AC1, AC2, AC4, AC5, AC6, AC7, AC11)
- [x] T3: `specs/README.md` Lifecycle (task list status, guard rule), Commits (`approve tasks`), Git (**Git start**, **Git finish**); `specs/_template/tasks.md` front matter; `docs/architecture.md` wording. T1 checks pass. (AC3, AC4, AC8, AC9, AC11)
- [x] T4: Write failing checks: both starter root files and this repo's `CLAUDE.md` carry the D10 and D11 hard rules and not the old ones. (AC10)
- [x] T5: Replace the two hard rules in both starters and this repo's `CLAUDE.md`; `VERSION` and both starter version lines to 0.8.0. T4 checks pass. (AC10)
- [x] T6: Commit, then run the agent trial; record the result table here. (AC10)
  - Run 1, 2026-12-06 (approved by the user): A 13/13 pass, B 16/16 pass, version line `0.8.0` in both.
    Both adopted root files carry the D10 and D11 hard rules; both task list templates start `status: draft`.
- [x] T7: `git diff main -- specs/0*/tasks.md` is empty; `uv run pytest` passes; every criterion ticked; spec `status: done`. (AC1, AC2, AC3, AC4, AC5, AC6, AC7, AC8, AC9, AC10, AC11, AC12)
  - 2026-12-06: `git diff main -- specs/0*/tasks.md` lists only 014's own task list; 001 to 013 unchanged.
    `uv run pytest` 202 passed.
