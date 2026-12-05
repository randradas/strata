---
status: approved
---

# Plan: Drop the CLI

Spec: `spec.md` (must be `approved` before this is filled). Decision ids continue from the spec.

## Approach

Move every starter out of the Python package into a root `templates/` folder that mirrors the adopter's
paths. Files both levels share and this repo also uses (skills, spec workflow, spec templates) stay
at the repo root as the single copy (D1). A manifest in `templates/README.md` says, per level, what to
copy from where to where (D17). Placeholders become plain hints (D18). A root `VERSION` file holds the
version, and each starter root file names it (D19).

The CLI, its package and its CLI tests go. pytest stays as dev-only tooling that checks this repo's
markdown (D20, D21). The old templates are deleted only after a one-time text-loss audit (D22).

Then the docs catch up: `CLAUDE.md`, `README.md`, `docs/*`, `specs/README.md`, the license note, the
friction log, and ADR 0002's status. Sections of `docs/architecture.md` that change: all of them. It
stops describing modules and data flow and describes the file layout, levels and checks.

## Decisions

Settled while grilling the plan. Newest last.

- D16: Starters live in root `templates/`, paths mirroring the adopter's tree:
  `CLAUDE.minimal.md` and `CLAUDE.full.md` (each becomes `CLAUDE.md`), `docs/product.md` (both levels),
  `docs/README.md`, `architecture.md`, `conventions.md`, `glossary.md`, `decisions/README.md` (full only).
  `.claude/skills/`, `specs/README.md` and `specs/_template/` stay at the repo root as the single copy
  and adopters copy them as they are.
- D17: The table in `templates/README.md` is the single source for what each level includes. The checks
  parse it. The main README links to it instead of repeating it.
- D18: `{{...}}` placeholders become plain hints: in spec templates `id: NNN-slug`, `title: Feature title`,
  `created: YYYY-MM-DD`; in starters, `TODO:` lines (e.g. `TODO: project name`). The spec skill and
  `specs/README.md` say: copy `specs/_template/` to the next `specs/NNN-slug/`, fill id, title, date.
- D19: Root `VERSION` file, bumped to `0.5.0` (breaking). Each starter `CLAUDE.*.md` starts with
  `<!-- strata 0.5.0 -->`. A check makes them match `VERSION`.
- D20: Checks run with `uv run pytest`, dev-only. `pyproject.toml` shrinks to a non-package dev project
  (no build system, no entry point, no package metadata, dev group with pytest). `.python-version` and
  `uv.lock` stay. `.strata.toml` goes. The hard rule stays.
- D21: Checks cover: markdown links resolve in all docs, plus backticked paths in map files (`CLAUDE.md`,
  starter `CLAUDE.*.md`, `docs/README.md`, the manifest); each level's root file links only to files that
  level includes; no `{{` in starters or spec templates; no stale CLI text outside history (specs 001-009,
  ADRs 0001-0004, friction rows marked dropped); one copy of each skill; version lines match `VERSION`;
  carried-over checks on skill wording, license and logo.
- D22: The text-loss audit (AC5) runs once, as a task: diff each old template against its new home,
  record the result in `tasks.md`. Allowed changes: placeholder to hint, version line added. Old files
  are deleted only after the audit passes.
- D23: The checks are not shipped to adopters (spec D12, D14). The link checker is a candidate starting
  point for the later doc health check spec; that spec decides.

## Changes

| Area / file | Change |
|---|---|
| `templates/` | New. Starters moved from `src/strata_sdd/templates/{base,minimal,full}/` per D16, holes to hints (D18), version line (D19). |
| `templates/README.md` | New. Manifest table: level, source, destination (D17). Short note on filling hints. |
| `src/`, `.strata.toml` | Deleted, after the audit (D22). |
| `pyproject.toml` | Trimmed to a dev-only project (D20). `uv.lock` refreshed. |
| `VERSION` | New, `0.5.0` (D19). |
| `specs/_template/*.md` | `{{...}}` to hints (D18). |
| `.claude/skills/spec/SKILL.md` | Step 2: copy the template, fill id, title, date; no CLI (D18, AC3). |
| `specs/README.md` | "Create one" section: copy by hand or `/spec`; no CLI (D18). |
| `tests/` | CLI tests deleted. Content tests rewritten to read repo files. New checks per D21. Shared helpers (manifest parser, link finder) in `tests/conftest.py`. |
| `CLAUDE.md` | Stack line, drop the "two kinds of template" table, point at `templates/`; keep `uv run pytest` rule. |
| `README.md` | No CLI; what to copy per level via the manifest link; agent guide coming; logo and license kept (spec D7). |
| `LICENSE-GENERATED.md` | "Files you copy from strata's starter templates and skills" (spec D15). |
| `docs/product.md` | Methodology plus skills pack; goals and success measures without "one command" (spec D9, D11). |
| `docs/architecture.md` | Rewritten: file layout, levels, manifest, version, checks. |
| `docs/conventions.md` | Code section reduced to test code; tests section describes markdown checks. |
| `docs/README.md` | Friction line wording only, if needed. |
| `docs/decisions/0002-*.md` | Status line only: `superseded by 0004` (spec D5). |
| `docs/friction.md` | Mark rows per spec D6; add candidates per spec D10-D13. |

## Risks and mitigations

- Starter text lost in the move: the D22 audit runs before any deletion.
- Link checker too strict on history (old specs name `src/...` paths): history paths are excluded,
  and backticked paths are checked only in map files (D21).
- Mid-session skill cache (friction log): after the spec skill is edited, read the file by hand
  instead of trusting the loaded skill text.
- Hard rule `uv run pytest` breaks mid-change: CLI tests are deleted in the same task that removes the
  package, so the suite stays green at every commit.
- `uv` treats a project without a build system as a non-package project; verify `uv run pytest` works
  on a clean `.venv` after trimming.

## Test strategy

| AC | Check |
|---|---|
| AC1 | No `src/`, no entry point in `pyproject.toml`; stale-CLI-text check passes. |
| AC2 | One-copy check: each skill name and each spec template exists exactly once in the repo. |
| AC3 | Skills contain no `strata` command and no repo-only terms (friction log, push, branch). |
| AC4 | Manifest parses; every starter file it names exists under `templates/`; one `CLAUDE.*.md` per level. |
| AC5 | One-time audit task (D22), result recorded in `tasks.md`; manifest file sets match the old per-level file sets (hard-coded once in the test). |
| AC6 | No `{{` in `templates/` or `specs/_template/`. |
| AC7 | Each starter `CLAUDE.*.md` starts with the version line; no starter or manifest row names a project config file. |
| AC8 | `VERSION` exists with one semver line; version lines match it. |
| AC9 | README: no install/run commands, links to the manifest, names both levels, mentions the coming guide, keeps logo and license sections. |
| AC10 | Repo docs and `CLAUDE.md` contain "tuned for Claude Code" wording and never "Claude Code only". |
| AC11 | ADR 0004 exists with the "When code could return" section naming the doc health check; ADR 0002 status reads `superseded by 0004`. |
| AC12 | `git diff main -- specs/00[1-9]-* docs/decisions/000[1-3]*` shows only ADR 0002's status line (manual check in the last task). |
| AC13 | Friction log: CLI-only rows marked dropped by 010, two rows marked for 011, three new candidates with no spec number. |
| AC14 | Glossary entries for strata, starter template, target project match spec D9. |
| AC15 | License note names starter templates and skills, keeps the grill exception. |
| AC16 | `uv run pytest` passes with all D21 checks present. |
| AC17 | `LICENSE`, `assets/logo/` and the grill license unchanged vs `main` (carried-over checks plus a diff in the last task). |
