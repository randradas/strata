# Tasks: Branch and finish steps

Order matters. Each task: small, testable, names the acceptance criteria it covers.

- [x] T1: Write failing checks for the shared workflow: README `## Git` rules (keys, where rules live, ask on blank, save once, start, finish, push, no git repo), skill step order, no "never push" or `spec/NNN-slug` in shared files; update `test_commit_rules`. (AC1, AC2, AC3, AC4, AC5, AC6, AC7, AC8, AC9, AC10, AC11)
- [x] T2: Add `## Git` to `specs/README.md`; drop "Never push" from `## Commits` and make its "not a git repo" line cover both sections. (AC2, AC3, AC4, AC5, AC7, AC8, AC9, AC10, AC11)
- [x] T3: `/spec` gets the start step as step 2; `/implement` gets the finish step after `status: done`. T1 checks pass. (AC1, AC5, AC6)
- [x] T4: Write failing checks for starters and this repo: full conventions has three blank keys and the commit line, no `TODO:` in them; minimal root has no `## Git`; this repo's conventions holds the D8 rules; `BOOTSTRAP.md` asks no git rules questions. (AC12, AC13, AC14)
- [x] T5: Starter `templates/docs/conventions.md` Git section gets the three blank keys. (AC12)
- [x] T6: This repo's `docs/conventions.md` Git section gets the three keys filled with D8. T4 checks pass. (AC14)
- [x] T7: Bump `VERSION` and starter version lines to `0.7.0`; add git step rules to the Checks list in `docs/architecture.md`. (AC11, AC12)
- [x] T8: Commit, run the agent trial, record its result table here. (AC13)
  - Run 1, 2026-12-05 (started by the user): A 13/13 pass, B 16/16 pass, version line `0.7.0` in both.
    AC13: B's conventions kept the three git blanks untouched; A's root file got no Git section;
    no git rules questions asked during adoption.
- [x] T9: `uv run pytest` passes, every AC ticked in `spec.md`, spec `status: done`. (AC1, AC2, AC3, AC4, AC5, AC6, AC7, AC8, AC9, AC10, AC11, AC12, AC13, AC14)
