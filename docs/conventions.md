# Conventions

## Writing

- Short lines, plain words. Starters use `TODO:` hints, never tool placeholders.
- Skills and shared spec files stay generic: no rules only this repo needs.

## Checks

- Every task in `tasks.md` ships with checks that prove its acceptance criteria.
- Checks read the repo's files directly. Shared helpers live in `tests/conftest.py`.
- Check code: Python 3.12+, type hints, `from __future__ import annotations`. Dev-only.
- Run: `uv run pytest`.

## Git

- One spec per branch: `spec/NNN-slug`.
- Commit message references the spec id, e.g. `004-profiles: add profile flag`.
