---
name: tasks
description: Break an approved plan into ordered, testable tasks. Use after a plan is approved, or when the user says /tasks.
---

# Write tasks

1. Read the spec's `spec.md` and `plan.md`. If `plan.md` is not `status: approved`, stop and ask the user to approve it first.
2. Fill `tasks.md`, keeping `status: draft`. If it is missing, copy it from `specs/_template/` first.
   Write small tasks (each under ~1 hour of work), format `- [ ] T1: <summary> (AC1, AC3)`.
3. Every task names the AC ids it covers, and every acceptance criterion is covered by at least one task.
4. Put tests first where you can.
5. Ask the user to approve. On approval set `status: approved` and commit (rules: `specs/README.md`, Commits).
