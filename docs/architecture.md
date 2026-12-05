# Architecture

strata ships no code. It is a set of files adopters copy (ADR 0004). This repo also uses those files
to build itself.

Repo tooling (dev-only): Python 3.12, uv, pytest. Never shipped, never needed by adopters.

## Layout

- `templates/` - starter files: `CLAUDE.minimal.md`, `CLAUDE.full.md` (each becomes `CLAUDE.md`) and
  `docs/` starters. They hold `TODO:` hints, no tool placeholders.
- `templates/README.md` - the manifest: one table row per file or folder, with source, destination
  and which levels include it. Single source for what each level gets.
- `.claude/skills/`, `specs/README.md`, `specs/_template/` - single copy, used by this repo and
  copied as-is by adopters at every level.
- `VERSION` - the one strata version number.
- `docs/`, `CLAUDE.md`, `specs/NNN-*/` - this repo's own filled-in process files. Not shipped.
- `assets/logo/` - logo, used by the README only. Not shipped.
- `tests/` - dev-only markdown checks.

## Levels

A level is a set of manifest rows. Today: `minimal` (root file, product doc, spec workflow, skills)
and `full` (adds docs index, architecture, conventions, glossary, ADRs). Each level has exactly one
root file, and that file links only to files its level includes.

## Version

`VERSION` holds the current version. Each starter root file starts with `<!-- strata X.Y.Z -->`,
which must match. Adopters keep that line, so they can tell later which version they copied.

## Checks

`uv run pytest` reads the repo's markdown directly. `tests/conftest.py` holds the shared helpers
(manifest parser, link finder, history exclusions). The checks cover:

- markdown links resolve, and backticked paths in map files (`CLAUDE.md`, `docs/README.md`, starter
  root files) point to real files;
- level file sets, one root file per level, no tool placeholders, version lines;
- one copy of each skill and spec template, skills stay generic;
- no stale CLI text outside history (specs 001-010, ADRs 0001-0004, friction rows marked dropped);
- workflow rules written in the skills, license and logo rules (specs 005-009).

## Boundaries and constraints

- No runtime code, no runtime dependencies, no project config file in adopters' repos.
- History (past specs and ADRs) is never rewritten; ADRs get superseded.
