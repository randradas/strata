# Tasks: Repo hygiene

Order matters. Each task: small, testable, names the acceptance criteria it covers.

- [x] T1: Record the baseline: every test id today (171) and the D11 drop list, kept in this task's note. (AC6, AC8)
  - Baseline 2026-12-05: 171 test ids in 103 test functions (list kept outside the repo for the T5 compare).
  - Drop (D11): `test_bootstrap::test_friction_rows` (4), `test_bootstrap::test_reverse_specs_wait_for_levels`,
    `test_content::test_friction_rows` (7), `test_name::test_friction_candidates_use_new_name` (rows; replaced
    by the friction prose check, D7).
  - Merge into one glossary presence check: `test_bootstrap::test_glossary_terms`, `test_content::test_glossary_terms`,
    `test_name::test_glossary_defines_method_and_tool`, `test_workflow::test_glossary_defines_question_marker`.
- [x] T2: Write failing guard checks: history rule defined only in `conftest.py` and matching all spec folders and ADR files; shared helpers defined once; no test or helper named after the old CLI; every test has an origin comment. (AC6, AC7, AC9)
- [x] T3: `conftest.py` gets the one history rule and the shared helpers. Build `test_structure.py` and `test_levels.py` from `test_checks.py` and the starter part of `test_name.py`; rename the old-CLI level set check; remove `test_checks.py`. (AC6, AC7, AC9)
- [x] T4: Build `test_repo_docs.py` from `test_content.py`, the repo part of `test_name.py` and this repo's git rules check; glossary wording checks become one presence check; drop the D11 checks; remove `test_content.py` and `test_name.py`. (AC6, AC8)
- [x] T5: `test_workflow.py`, `test_bootstrap.py`, `test_license.py`, `test_logo.py`: shared helpers, origin notes, subject docstrings, friction row checks dropped. Compare test ids with the T1 baseline and record both counts. T2 guards pass. (AC6, AC8)
  - Compare 2026-12-05: before 171 test ids, after 173. Gone: 13 dropped by D11 (friction rows 11,
    reverse specs wait for levels, friction candidates), 4 glossary checks merged into one presence
    check (8 ids), 3 renamed (level sets x2, README adoption). New: 11 guard ids (T2) and the 8
    glossary ids. The compare caught `test_skills_are_generic` (5 ids) lost in T3; restored.
- [x] T6: Write failing checks for the doc fixes: trial rule home (AC1), commit example shape (AC2), old name in friction prose with rows exempt (AC3), `.gitignore` and `pyproject.toml` (AC5), CI workflow and README badge (AC10). (AC1, AC2, AC3, AC5, AC10)
- [x] T7: Fix the docs: `CLAUDE.md` trial line, conventions trial triggers and commit example, friction log header, glossary "Reverse spec" `_Avoid_:` line. (AC1, AC2, AC3, AC4)
  - Also: three check files lacked `from __future__ import annotations`, which conventions require; added.
- [x] T8: `pyproject.toml` minimal `[project]`, `uv.lock` refreshed, `.gitignore` drops `dist/`; `uv run pytest` prints no warning. (AC5)
- [x] T9: CI workflow file, README badge and Develop line. T6 checks pass. (AC10)
- [x] T10: `docs/architecture.md`: Layout lists the CI folder; Checks lists files by subject and the history rule. (AC6, AC7, AC10)
- [x] T11: `uv run pytest` passes; diff against `main` touches no shipped file and `VERSION` is unchanged; every AC ticked; spec `status: done`. First CI run on GitHub is checked after the user pushes `main`. (AC1, AC2, AC3, AC4, AC5, AC6, AC7, AC8, AC9, AC10, AC11)
  - 2026-12-06: `uv run pytest` 180 passed, no uv warning; no file in `templates/`, `.claude/skills/`,
    `specs/README.md`, `specs/_template/`, `BOOTSTRAP.md` or `VERSION` changed. First CI run on GitHub
    failed (no `setup-uv@v10` tag); fixed in `75f7f4c`, run 47580386028 green, 180 passed.
