---
status: approved
---

# Plan: Repo hygiene

Spec: `spec.md` (approved). Decision ids continue from the spec.

## Approach

Three moves, in this order, so the checks are steady before the docs change under them:

1. **Checks.** Regroup the checks by subject (D10), one history rule (D12), drop checks that pin
   living docs (D11), rename stale names, add an origin note to each check (D16). Same behaviour:
   every kept check still runs, only its home and name change.
2. **Docs and config.** Fix the doc cracks (trial rule D15, commit example, friction header,
   glossary term D9, `.gitignore`, `pyproject.toml` D13), each with a guard check where D7 allows.
3. **CI.** One GitHub Actions workflow and a README badge (D14).

Then update `docs/architecture.md` (Layout, Checks) to match. Repo only: nothing in `templates/`,
`.claude/skills/`, `specs/README.md` or `specs/_template/` changes, so no version bump, no trial.

## Decisions

Settled while grilling the plan. Newest last.

- D10: Check files by subject: `test_structure.py` (links, manifest, one copy, stale CLI text), `test_levels.py` (level sets, starters, version line, old name in starters), `test_workflow.py` (shared workflow rules), `test_bootstrap.py` (guide, README prompt), `test_repo_docs.py` (README, `CLAUDE.md`, ADRs, glossary, friction prose, this repo's git rules). `test_license.py` and `test_logo.py` stay (one subject each). `test_checks.py`, `test_content.py`, `test_name.py` are removed.
- D11: Drop the friction row checks and the "reverse specs wait for levels" check. Glossary wording regexes become one check that key terms are defined (presence only). ADR content checks stay: ADRs never change.
- D12: One history rule in `conftest.py`: `specs/NNN-*/` and `docs/decisions/NNNN-*.md`. The old-name check uses it too.
- D13: `pyproject.toml` gets a minimal `[project]` (name `strata-checks`, version `0.0.0`, `requires-python = ">=3.12"`) and `[tool.uv] package = false`; a comment says the strata version lives in `VERSION`.
- D14: CI is one GitHub Actions job (checkout, `astral-sh/setup-uv`, `uv run pytest`) on push and pull request to `main`, actions pinned to a major tag (amended 2026-12-06: `astral-sh/setup-uv` publishes no major tags, so it is pinned to an exact version). A check asserts the workflow runs `uv run pytest` and the README shows the badge.
- D15: Only `docs/conventions.md` (Checks) lists when to run the agent trial (bootstrap guide, manifest, a starter; skill or spec template edits need none). `CLAUDE.md` keeps one line that points there and names no trigger file.
- D16: Each check carries a comment naming its origin, e.g. `# 005 AC7`. Each check file's docstring names its subject only.

## Changes

| Area / file | Change |
|---|---|
| `tests/conftest.py` | One history rule (D12); shared `has_all`, `read`, `section` helpers moved here. |
| `tests/test_structure.py` | New: links, map paths, manifest, one copy, no CLI code, stale CLI text. |
| `tests/test_levels.py` | New: level sets (renamed from "old CLI"), root links, placeholders, version line, starters never name `sdd`. |
| `tests/test_workflow.py` | Kept; origin notes; helpers from `conftest.py`. |
| `tests/test_bootstrap.py` | Friction row checks removed (D11); origin notes. |
| `tests/test_repo_docs.py` | New: README, wording, ADRs, glossary terms present, license note, repo files never name `sdd` (friction prose included, rows exempt), trial rule (D15), CI badge and workflow (D14). |
| `tests/test_checks.py`, `test_content.py`, `test_name.py` | Removed; every kept check moved (D10). |
| `tests/test_license.py`, `test_logo.py` | Origin notes only. |
| `CLAUDE.md` | Trial line points to conventions (D15). |
| `docs/conventions.md` | Trial triggers plus "no trial" line (D15); commit example in the shared format. |
| `docs/friction.md` | Header: `strata`, not `sdd`. |
| `docs/glossary.md` | "Reverse spec" gets `_Avoid_: backfill spec, retro spec` (D9). |
| `docs/architecture.md` | Layout lists `.github/workflows/`; Checks lists files by subject and the history rule. |
| `README.md` | CI badge under the title; Develop says CI runs the fast checks. |
| `.github/workflows/checks.yml` | New CI workflow (D14). |
| `pyproject.toml`, `uv.lock` | Minimal `[project]` (D13). |
| `.gitignore` | Drop `dist/`. |

## Risks and mitigations

- A check gets lost in the move. Mitigation: before the move, list every test id; after, every id
  is either present under its new file or on the D11 drop list. Record both counts in the task.
- `[project]` makes uv try to build a package. Mitigation: `package = false`; check `uv run pytest`
  and `uv sync` give no warning and no build.
- CI cannot be proven from a local run. Mitigation: local check covers the workflow file; first
  push to `main` shows the real run, noted in the last task.
- New guard on friction prose blocks a real log entry. Mitigation: rows are exempt (D7).

## Test strategy

| AC | Check |
|---|---|
| AC1 | `test_repo_docs.py`: conventions Checks names bootstrap guide, manifest, starter and "no trial" for skills; `CLAUDE.md` trial line points to conventions and names no trigger file. |
| AC2 | `test_repo_docs.py`: conventions commit example matches `<spec id>: <task number> <summary>` shape. |
| AC3 | `test_repo_docs.py`: old-name check covers friction prose, rows exempt. |
| AC4 | Review: "Reverse spec" has its `_Avoid_:` line. No guard: a check on one term pins one sentence (D7). |
| AC5 | `test_structure.py`: `.gitignore` has no `dist/`; `pyproject.toml` sets `requires-python`; manual: `uv run pytest` prints no warning. |
| AC6 | Review: files match D10; no duplicate test names or helpers across files (a check asserts helpers are defined once); every test has an origin comment (a check). |
| AC7 | `test_structure.py`: history rule lives only in `conftest.py` (no other `HISTORY`), matches all spec folders and ADR files. |
| AC8 | Review against D11 drop list; no check reads friction table cells or glossary wording. |
| AC9 | `test_structure.py`: no test or helper name contains `old_cli` / `OLD_SETS`. |
| AC10 | `test_repo_docs.py`: workflow file runs `uv run pytest` on push and pull request to `main`; README has the badge. Manual: first CI run on GitHub. |
| AC11 | `git diff` vs `main` touches nothing in `templates/`, `.claude/skills/`, `specs/README.md`, `specs/_template/`; `VERSION` unchanged. |
