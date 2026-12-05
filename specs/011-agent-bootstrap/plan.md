---
status: approved
---

# Plan: Agent bootstrap

Spec: `spec.md` (must be `approved` before this is filled). Decision ids continue from the spec.

## Approach

A new root file, `BOOTSTRAP.md`, is the bootstrap guide: short imperative steps an agent follows in the
adopter's repo (D15, D18). It fetches strata from the public repo or a source the prompt names (D16,
D17), drives everything off the manifest, interviews once (D19), shows one plan and waits for "yes",
then writes, merges the root file (D20) and commits on a new branch. Answers given up front in the
prompt replace the questions (D24).

The README's adopt section leads with the copy-paste prompt (spec D14). Version goes to `0.6.0` (D21).

Proof comes in two layers. `uv run pytest` gains text checks on the guide and README (D25). A dev-only
trial script builds two practice repos, runs a headless agent in each with answers up front and a local
source, then checks the outcome (D24). It runs on demand, not in `uv run pytest`.

`docs/architecture.md` sections touched: Layout (guide, trial script), Checks (guide checks, trials).

## Decisions

Settled while grilling the plan. Newest last.

- D15: The guide is `BOOTSTRAP.md` at the strata repo root; the prompt points at its raw GitHub URL on
  `main`. It is for the agent, not copied by adopters: not in the manifest (a check enforces it).
- D16: Fetch: shallow `git clone` of strata into a temporary folder outside the adopter's repo; without
  git, download the main-branch archive. Delete the folder at the end.
- D17: Source override: the prompt may name another strata source (local path, fork, branch); the guide
  uses it, otherwise the public repo. Trials before merge use a local path.
- D18: Step order with one approval gate: preflight (stop on version line; ask to commit or stash a
  dirty tree) -> inspect -> report and choose level -> fetch -> interview (one round) -> show the full
  plan (files to add, each merge with exact text, folder changes) and wait for one "yes" -> write ->
  commit on a new branch -> clean up and summarize. The root-file approval (spec D5) is part of the gate.
- D19: The guide carries its own interview rules: one round, `◈` markers, a recommended answer drafted
  from README and code, "yes" accepts. It does not rely on the copied grill skill (skills copied
  mid-session are not loaded). Questions come only from starter `TODO:` lines the code cannot answer.
- D20: Root-file merge: version line first; strata's sections ("How we work", "Where to look", "Hard
  rules") added after the existing content; a same-named section is merged, not duplicated. "Where to
  look" also gains rows for the repo's own useful existing docs.
- D21: Version `0.6.0`: `VERSION` and starter version lines.
- D22: Guide at most ~150 lines, no links to follow mid-task except the manifest; a check enforces the cap.
- D24: Practice runs are automated. The guide accepts answers given up front in the prompt (level,
  product answers, plan approval) and then does not ask. A dev-only script builds two practice repos
  (A: empty git repo; B: small app with README, its own `CLAUDE.md`, a `docs/` folder used by a docs
  site), runs a headless agent in each with answers up front and the local source, and checks outcomes.
  Run during 011 and whenever the guide changes; not part of `uv run pytest` (slow, costs tokens, varies).
- D25: `uv run pytest` gains text checks: guide steps in order, approval gate, never overwrite, never
  push, footprint sentence, "works best in Claude Code", source override, answers up front, stop rules,
  line cap, guide not in the manifest; README adopt section; glossary and friction rows.
- D26: (After the first trial.) Trial agents skip user-level settings and memory, so results do not
  depend on the machine's personal `CLAUDE.md` or settings. (`--setting-sources project`, verified.)
- D27: (After the first trial.) Headless Claude Code cannot write under `.claude/` with any allow rule,
  only with `bypassPermissions`. The trial runs its agents in that mode, inside the throwaway repos,
  with `git push` denied. The user starts the trial (the developing agent's own safety check blocks it
  from launching a no-permission agent). Changes the D24 premise that the developing agent runs it.
- D28: Guide: copy the skills folder with one shell command, so an interactive user approves the
  protected-folder prompt once, not once per file.
- D29: Guide: skills are copied as they are, except `docs/` paths inside them are updated if the docs
  folder moved (otherwise skills point at missing files).

## Changes

| Area / file | Change |
|---|---|
| `BOOTSTRAP.md` | New. The guide (D15-D20, D22, D24); spec D1-D9, D11. |
| `README.md` | Adopt section: prompt, what the agent does, manual fallback (spec D14). Develop section mentions the trial script. |
| `VERSION`, `templates/CLAUDE.*.md` | `0.6.0` (D21). |
| `tests/test_bootstrap.py` | New. Text checks per D25. |
| `tests/trials/bootstrap_trial.py` | New, dev-only. Builds practice repos A and B in a temp folder, runs `claude -p` in each, checks outcomes, prints a pass/fail table. Not collected by pytest. |
| `tests/trials/repo_b/` | New. Fixture for practice repo B (README, `CLAUDE.md`, `docs/` site files, a little code). |
| `tests/conftest.py` | Skip `tests/trials/` in link and stale checks if needed. |
| `docs/architecture.md` | Layout and Checks sections: guide, trial script. |
| `docs/conventions.md` | When to run the trial script (guide changes). |
| `docs/friction.md` | Rows per spec AC17 (spec D9, D13, D23). |
| `CLAUDE.md` | Hard rule: changing `BOOTSTRAP.md` means running the trial script. |
| `specs/README.md` | No change (reverse specs dropped, spec D23). |

## Risks and mitigations

- Headless agent needs permissions to write files and run git: the trial passes a narrow tool list and
  runs only inside the temp folder; never in this repo.
- The fixture's own `CLAUDE.md` could be read as instructions by the trial agent: keep it plain project
  rules, nothing that conflicts with the guide.
- Results vary run to run: the trial checks outcomes, not wording; a failure is rerun once before
  changing the guide, and both results are recorded.
- Answers up front skip the interactive path: covered by the text checks only (accepted trade-off, D24).
- Usage: each headless run draws from the account's plan usage (no per-run charge on a claude.ai login;
  API-key billing would charge). Cap each run's estimated cost with `--max-budget-usd` so a confused run
  stops early; two runs per trial.
- Guide fetched from `main` but changed on a spec branch: trials always use the local source (D17).

## Test strategy

| AC | Check |
|---|---|
| AC1 | `test_bootstrap`: README adopt section has the prompt block before the manifest link, and a line on what the agent does. |
| AC2 | Text: guide says temp folder, manifest, delete at end. Trial: no strata files or folders left beyond the manifest's. |
| AC3 | Trial: root file's first line is `<!-- strata 0.6.0 -->` (local source `VERSION`). |
| AC4 | Text: inspect and report come before any write step. |
| AC5 | Trial: A uses `minimal`, B uses `full`; added files match each level's manifest set (minus clashes). |
| AC6 | Text: fill from code, ask, else `TODO:`. Trial: B's drafted docs name its real stack; product doc uses the given answers. |
| AC7 | Trial: every line of B's original `CLAUDE.md` is still present; strata sections added. Text: approval gate. |
| AC8 | Text: only-other-agent-file rule (asks where). |
| AC9 | Trial: B's docs-site files are byte-identical; strata docs land in the answered folder and links match. Text: never overwrite. |
| AC10 | Trial: `git diff` touches only `.md` files and skill folders. Text: footprint sentence. |
| AC11 | Trial: new branch, one commit, no remote push (fixtures have no remote). Text: never push, no-git rule. |
| AC12 | Text: stop rule on an existing version line. |
| ~~AC13~~ | dropped (spec D23). |
| ~~AC14~~ | dropped (spec D23). |
| AC15 | Text: imperative steps, "works best in Claude Code", no "Claude Code only", line cap. |
| AC16 | `test_content`-style glossary check for Level and Bootstrap guide. |
| AC17 | Friction rows checked by `test_bootstrap`. |
| AC18 | Trial script passes for A and B; results table recorded in `tasks.md`. |
