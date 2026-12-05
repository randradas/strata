---
name: implement
description: Build a spec task by task from tasks.md. Use when tasks are ready and the user wants code written, or says /implement.
---

# Implement

1. Gate: stop and ask the user unless the spec is `approved` or `in-progress`, and `plan.md` and `tasks.md` are both `status: approved`.
2. Read `tasks.md`, then only the plan and docs the next task needs. Read a doc only if it exists; small projects skip some.
3. Set spec `status: in-progress`.
4. One task at a time: write test, write code, run tests, tick the box, commit (rules: `specs/README.md`, Commits).
5. Once every task that names an acceptance criterion is ticked and its checks pass, tick that criterion in `spec.md`.
6. If the project is not a git repo, skip commits, say so once, and never run `git init`.
7. If reality breaks the plan or the task list, stop and update them with the user.
8. When every criterion not dropped is ticked, set `status: done`.
9. Commit, then run git finish (`specs/README.md`, Git).
