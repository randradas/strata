# Conventions

## Writing

- Short lines, plain words. Starters use `TODO:` hints, never tool placeholders.
- Skills and shared spec files stay generic: no rules only this repo needs.

## Checks

- Every task in `tasks.md` ships with checks that prove its acceptance criteria.
- Checks read the repo's files directly. Shared helpers live in `tests/conftest.py`.
- Check code: Python 3.12+, type hints, `from __future__ import annotations`. Dev-only.
- Run: `uv run pytest`.
- Changed `BOOTSTRAP.md`, the manifest or a starter? Also run the agent trial:
  `uv run python tests/trials/bootstrap_trial.py`. It is slow and uses plan usage; record the result
  table in the task. Skill or spec template edits need no trial.

## Git

- Branch: one per spec, `spec/NNN-slug`, off the default branch. Dirty working tree: stop and ask.
- Finish: merge commit (no fast-forward) into the default branch, message `Merge NNN-slug: <title>`;
  then delete the spec branch with the safe delete (`git branch -d`).
- Push: never. The user pushes.
- Commit message references the spec id, e.g. `004-profiles: T2 add profile flag`.
