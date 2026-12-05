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
  table in the task.

## Git

- One spec per branch: `spec/NNN-slug`.
- Commit message references the spec id, e.g. `004-profiles: add profile flag`.
