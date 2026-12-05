# Tasks: Agent bootstrap

Order matters. Each task: small, testable, names the acceptance criteria it covers.
AC13 and AC14 are dropped (spec D23); no task covers them.

- [x] T1: Failing text checks in `tests/test_bootstrap.py` (D25): guide steps in order (preflight, inspect and report before any write, fetch, interview, plan gate, write, commit, clean up), never overwrite, never push, no-git rule, version-line stop rule, only-other-agent-file rule, footprint sentence, source override, answers up front, temp folder deleted, "works best in Claude Code", no "Claude Code only", line cap, guide not in the manifest; README adopt section; glossary Level and Bootstrap guide; friction rows per AC17. (AC1, AC2, AC4, AC6, AC7, AC8, AC9, AC10, AC11, AC12, AC15, AC16, AC17)
- [x] T2: Trial harness (D24): `tests/trials/bootstrap_trial.py` and fixture `tests/trials/repo_b/`. Builds repos A and B in a temp folder, runs `claude -p` with answers up front, local source, narrow tools and `--max-budget-usd`, checks outcomes per the test strategy, prints a pass/fail table. `--check-only <dir>` mode to rerun checks on an existing result. Make sure pytest does not collect it and repo checks skip the fixture. (AC18)
  - Harness self-test 2026-12-05: a simulated perfect adoption passes all 29 checks; a clobbered docs
    page, a dropped root-file line and an uncommitted change each FAIL with the right detail.
- [x] T3: Write `BOOTSTRAP.md` (D15-D20, D22, D24; spec D1-D9, D11). T1 guide checks go green. (AC2, AC3, AC4, AC5, AC6, AC7, AC8, AC9, AC10, AC11, AC12, AC15)
- [x] T4: README adopt section: prompt first, what the agent does, manual fallback; Develop mentions the trial script (spec D14). (AC1)
- [x] T5: Version `0.6.0` in `VERSION` and both starter version lines (D21). (AC3)
- [x] T6: Run the trial for A and B; on a failure rerun once, then fix the guide and rerun. Record the results table below this task. (AC2, AC3, AC5, AC6, AC7, AC9, AC10, AC11, AC18)
  - Run 1, 2026-12-05: FAIL on setup, guide behaviour sound. Both agents filled content correctly
    (version line, answers, FastAPI stack, `CLAUDE.md` merged with all lines kept, docs site untouched,
    docs moved to `agent-docs/`, links resolve, only markdown) but could not write `.claude/skills/`
    (headless permission protection), so they stopped before committing and said why. Agent A answered
    in the developer's personal style (user settings leaked). Fixes: plan D26-D29.
  - Run 2, 2026-12-05 (started by the user, D27): A 13/13 pass. B 13/16: the commit held exactly the 17
    `full` files (markdown and skills, docs in `agent-docs/`), every check on content, merge, links and
    git passed; the 3 failures were untracked pytest caches. Cause: the fixture's own `CLAUDE.md` says to
    run pytest, and the fixture had no `.gitignore`. Fix: fixture `.gitignore`; the harness counts only
    files git sees (tracked plus untracked-not-ignored). Harness self-test still catches stray,
    clobbered and uncommitted files.
  - Run 3, 2026-12-05 (B only, started by the user): B 16/16 pass. With run 2's A 13/13, AC18 holds.
- [x] T7: `docs/architecture.md` (Layout, Checks), `docs/conventions.md` (when to run the trial), `CLAUDE.md` hard rule: changing `BOOTSTRAP.md` means running the trial. (AC15)
- [x] T8: Friction log per AC17: existing-repo adoption done by 011; reverse-spec rows back to candidates linked to the levels redesign; candidates for upgrading strata and recording existing decisions. (AC17)
- [x] T9: Done check: `uv run pytest` green; trial results recorded; tick ACs (AC13, AC14 stay struck out); spec `status: done`. (AC1-AC12, AC15-AC18)
