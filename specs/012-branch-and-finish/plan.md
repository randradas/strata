---
status: approved
---

# Plan: Branch and finish steps

Spec: `spec.md` (must be `approved` before this is filled). Decision ids continue from the spec.

## Approach

All rules for the two git steps live in one place: a new `## Git` section in the shared
`specs/README.md`, next to `## Commits`. Skills only say when to run a step and point there, so they
stay generic (`docs/architecture.md`, Checks: skills stay generic) and keep passing the ban on
"push" and "branch" in skill text.

The `## Git` section says:

- **Git rules** (glossary) are three keys: Branch, Finish, Push. They live in the Git section of
  `docs/conventions.md` if it exists, else in a `## Git` section of `CLAUDE.md`, added on first save.
  Never create `docs/conventions.md` for this.
- A key that is missing or still says "filled by the agent when first needed" is no rule: ask.
- After an answer, write it into the git rules at once and say so in one line. Never ask again.
- **Start step** (start of `/spec`): follow Branch; with no rule, ask whether to branch and the name.
  Already on that branch: reuse it.
- **Finish step** (end of `/implement`): follow Finish; with no rule, ask: merge locally, push and
  open a pull request, or leave it.
- Push only if Push allows it; with no rule, ask first.
- Not a git repo: skip both steps.

`## Commits` loses "Never push" (now a Push rule) and its "Not a git repo" line points at both
sections.

Starters: the full `conventions.md` Git section gets the three keys as blanks. The minimal root file
ships no Git section. `BOOTSTRAP.md` is unchanged: it fills only `TODO:` lines, and the blanks are
not `TODO:` (D13).

This repo's `docs/conventions.md` gets the three keys filled with D8.

## Decisions

Settled while grilling the plan. Newest last.

- D16: Step rules live in a new `## Git` section of `specs/README.md`. Skills point to it by step
  name and never say "push" or "branch"; the generic-skill check stays as is.
- D17: `/spec` runs the start step as a new step 2, before copying the template. `/implement` runs
  the finish step right after setting `status: done` and committing.
- D18: Git rules have three keys, Branch, Finish, Push. Starter blanks read
  `- Branch: _filled by the agent when first needed_` (same for Finish, Push); the commit message
  line stays. The `CLAUDE.md` fallback section uses the same keys.
- D19: This repo's `docs/conventions.md` Git section uses the same three keys, filled with D8.
- D20: New content checks in `tests/test_workflow.py`, spec 005 style (rules written, not obeyed);
  `test_commit_rules` drops "never push".
- D21: Bump `0.6.0` to `0.7.0`. A starter changes, so run the agent trial and record it.
- D22: No ADR; D3 is easy to reverse.

## Changes

| Area / file | Change |
|---|---|
| `specs/README.md` | New `## Git` section (rules above); `## Commits` drops "Never push", "not a git repo" covers both. |
| `.claude/skills/spec/SKILL.md` | New step 2: start step, pointing to `specs/README.md`, Git. Renumber. |
| `.claude/skills/implement/SKILL.md` | New last step: finish step, pointing to `specs/README.md`, Git. |
| `templates/docs/conventions.md` | Git section: three blank keys plus the commit message line. |
| `docs/conventions.md` | Git section: three keys filled with D8 plus the commit message line. |
| `VERSION`, `templates/CLAUDE.*.md` | `0.7.0`. |
| `tests/test_workflow.py` | New checks per AC; update `test_commit_rules`. |
| `docs/architecture.md` | Checks list: add git step rules (spec 012). |

## Risks and mitigations

- Agent skips the README section and guesses. Mitigation: the skill step names the section; the
  "never guess" rule is in the section itself.
- Root `CLAUDE.md` grows. Mitigation: three short lines at most.
- Checks prove the text, not the behavior. Mitigation: dogfood on this repo's next spec; the trial
  covers adoption only (AC13).

## Test strategy

| AC | Check |
|---|---|
| AC1 | `/spec` skill: start step comes before copying the template. |
| AC2 | README Git: follow the Branch rule. |
| AC3 | README Git: no rule or blank means ask whether to branch and the name. |
| AC4 | README Git: already on the branch, reuse it. |
| AC5 | README: not a git repo, skip both steps. |
| AC6 | `/implement` skill: finish step is the last step, after `status: done`. |
| AC7 | README Git: no Finish rule means ask, with the three options. |
| AC8 | README Git: no Push rule means ask first. |
| AC9 | README Git: write the answer at once, one-line notice, never ask again. |
| AC10 | README Git: conventions Git section, else `CLAUDE.md` Git section; never create the conventions doc. |
| AC11 | Shared files (`specs/README.md`, skills, `_template/`) hold no "never push" and no `spec/NNN-slug`. |
| AC12 | Full starter conventions: three blank keys, no `TODO:` in them, commit line kept. Minimal root: no `## Git`. |
| AC13 | `BOOTSTRAP.md` has no git rules questions; agent trial passes. |
| AC14 | This repo's `docs/conventions.md` Git section holds the D8 rules. |
