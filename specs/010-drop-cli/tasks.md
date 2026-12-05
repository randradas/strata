# Tasks: Drop the CLI

Order matters. Each task: small, testable, names the acceptance criteria it covers.

- [x] T1: Failing structure checks (D21): `tests/conftest.py` helpers (manifest parser, link finder, history exclusions); `tests/test_checks.py` for links resolve, level root files link only to their level's files, no `{{` in starters or spec templates, no stale CLI text outside history, one copy of each skill and spec template, version lines match `VERSION`, every manifest file exists, manifest file sets match the old per-level sets (hard-coded). (AC2, AC4, AC5, AC6, AC7, AC8, AC16)
- [x] T2: Failing content checks: README (no install/run, manifest link, both levels, guide coming, logo and license kept), "tuned for Claude Code" and never "Claude Code only", ADR 0004 sections and ADR 0002 status, friction log rows and candidates, glossary terms per spec D9, license note wording. (AC9, AC10, AC11, AC13, AC14, AC15)
- [x] T3: Build `templates/` per D16 from `src/strata_sdd/templates/`: holes to hints (D18), version line on each `CLAUDE.*.md` (D19), `templates/README.md` manifest (D17), root `VERSION` = `0.5.0`. Old templates untouched. (AC4, AC6, AC7, AC8)
- [x] T4: Text-loss audit (D22): diff every old template against its new home; record the result below this task. Allowed: hole to hint, version line added. (AC5)
  - Result 2026-12-05: pass. 19 old files under `src/strata_sdd/templates/`:
    - identical: `full/docs/{README,conventions,glossary}.md`, `full/docs/decisions/README.md`,
      `base/specs/README.md`, 3 spec templates, 6 skill files (incl. grill license).
    - holes to hints only: `base/docs/product.md`, `full/docs/architecture.md`.
    - holes to hints plus version line: `minimal/CLAUDE.md`, `full/CLAUDE.md`.
    - dropped by design (D19): `base/dot-strata.toml`.
    - Spec templates and `specs/README.md` still carry `{{...}}` and the CLI line; T5 changes them in place.
- [x] T5: Spec templates to hints (D18); spec skill step 2 and `specs/README.md` "Create one" without the CLI. Read the edited skill file by hand afterwards (skill cache). (AC2, AC3, AC6)
- [x] T6: Drop the CLI: delete `src/`, `.strata.toml`, CLI tests; rewrite carried-over tests (workflow, license, logo, name, profiles) to read repo files; trim `pyproject.toml` (D20); refresh `uv.lock`; `uv run pytest` on a clean `.venv`. T1 checks except content ones go green. (AC1, AC2, AC16, AC17)
  - Note: `uv` refuses a `[project]` table without a version, so `pyproject.toml` keeps only
    `[dependency-groups]` (no second version number, AC8). Two structure checks (CLAUDE.md map paths,
    stale CLI text) stay red until the docs tasks T7-T11, since they read those docs.
- [ ] T7: `CLAUDE.md`, `docs/architecture.md`, `docs/conventions.md`, `docs/README.md` for the file-only layout; keep the `uv run pytest` rule. (AC1, AC10)
- [ ] T8: `docs/product.md`: methodology plus skills pack, tuned for Claude Code, goals and success measures without "one command". (AC10)
- [ ] T9: Interim `README.md` (spec D7) and `LICENSE-GENERATED.md` wording (spec D15). (AC9, AC15, AC17)
- [ ] T10: ADR 0002 status line to `superseded by 0004`. (AC11, AC12)
- [ ] T11: Friction log: CLI-only rows marked dropped by 010, two rows marked for 011, candidates for doc health check (D23 note), levels redesign, multi-agent support, no numbers. (AC13)
- [ ] T12: Done check: `uv run pytest` green; diff vs `main` shows specs 001-009 and ADRs 0001-0003 unchanged except ADR 0002 status, and `LICENSE`, `assets/logo/`, grill license unchanged; tick ACs; spec `status: done`. (AC1-AC17)
