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
- `BOOTSTRAP.md` - the bootstrap guide: steps a coding agent follows to adopt strata in a repo
  (spec 011). Read by agents from GitHub; never copied into adopters' repos.
- `tests/trials/` - dev-only agent trial of the guide: a script and a practice-repo fixture.
- `docs/`, `CLAUDE.md`, `specs/NNN-*/` - this repo's own filled-in process files. Not shipped.
- `assets/logo/` - logo, used by the README only. Not shipped.
- `tests/` - dev-only markdown checks.
- `.github/workflows/` - dev-only CI: runs the fast checks on push and pull request to `main`.

## Levels

A level is a set of manifest rows. Today: `minimal` (root file, product doc, spec workflow, skills)
and `full` (adds docs index, architecture, conventions, glossary, ADRs). Each level has exactly one
root file, and that file links only to files its level includes.

## Version

`VERSION` holds the current version. Each starter root file starts with `<!-- strata X.Y.Z -->`,
which must match. Adopters keep that line, so they can tell later which version they copied.

## Checks

`uv run pytest` reads the repo's markdown directly; CI runs it on every push and pull request to
`main`. `tests/conftest.py` holds the shared helpers (manifest parser, link finder, text helpers) and
the one history rule: every spec folder and every ADR file is history, skipped by link, stale-text and
old-name checks. Check files, one subject each:

- `test_structure.py` - links resolve, map paths, manifest, one copy of skills and spec templates, no
  CLI leftovers, dev config; and guards on the checks themselves (one history rule, helpers defined
  once, an origin note such as `# 005 AC7` above every check).
- `test_levels.py` - each level's file set, one root file per level, root links, starter text,
  version lines.
- `test_workflow.py` - shared workflow rules written in the skills, spec templates and workflow
  README, git start and git finish included.
- `test_bootstrap.py` - every rule of the bootstrap guide, the README prompt, guide line cap.
- `test_repo_docs.py` - this repo's README, root agent file, ADRs, glossary terms, friction log prose,
  git rules, trial rule and CI badge.
- `test_license.py`, `test_logo.py` - license and logo rules.

Checks pin shipped rules and repo structure, never living docs (friction log rows, exact glossary
wording).

`tests/trials/bootstrap_trial.py` is the second layer (not run by pytest): it builds two practice
repos, runs a headless Claude Code agent through the guide with answers up front and this repo as
the source, and checks outcomes (files per level, nothing overwritten, version line, one commit on a
new branch). It clones the committed HEAD, so commit before running.

## Boundaries and constraints

- No runtime code, no runtime dependencies, no project config file in adopters' repos.
- History (past specs and ADRs) is never rewritten; ADRs get superseded.
