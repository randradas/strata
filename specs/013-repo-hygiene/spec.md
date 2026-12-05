---
id: 013-repo-hygiene
title: Repo hygiene
status: in-progress
created: 2026-12-05
---

# Repo hygiene

## Problem

Twelve specs in, this repo's own docs disagree with each other in small ways, and its checks are
brittle. Checks are grouped by the spec that added them, repeat each other, keep two history lists
that disagree, and pin living docs (backlog cells, exact wording), so a harmless edit turns them red.
Checks run only by hand. Before adding features or growing the workflow, the base must be steady.

## User stories

- As the maintainer, I want this repo's docs to agree with each other so that agents get one answer.
- As the maintainer, I want checks that fail on real breaks, not on harmless edits, so that I trust red.
- As the maintainer, I want checks to run on every push so that a break never sits unnoticed.

## Acceptance criteria

- [ ] AC1: Given the agent trial rule, when a reader looks for it, then it lives in one place (conventions), names the bootstrap guide, the manifest and the starters as triggers, says skill and spec template edits need no trial, and the root agent file only points to it. (D8)
- [ ] AC2: Given the commit message example in conventions, when compared with the commit format in the shared workflow, then it matches that format. (D1)
- [ ] AC3: Given the friction log, when its prose (not its dated rows) is checked, then it never uses the old name, and a check keeps it so. (D1, D7)
- [ ] AC4: Given the glossary term "Reverse spec", when read, then it has an `_Avoid_:` line like every other term. (D9)
- [ ] AC5: Given the repo's dev config, when checks run, then no leftover CLI build entries remain and the tool raises no missing-Python-version warning. (D1)
- [ ] AC6: Given the checks, when a reader opens them, then they are grouped by subject (links and structure, levels and starters, shared workflow, bootstrap guide, repo docs), with no repeated check or helper, and each check notes the spec and AC it came from. (D5)
- [ ] AC7: Given history, when any check needs it, then one list defines it: every spec folder and every ADR file. (D6)
- [ ] AC8: Given the friction log, backlog rows or this repo's exact glossary wording, when they change, then no check fails. (D4)
- [ ] AC9: Given a check name or helper, when read, then it carries no stale name from the dropped CLI. (D1)
- [ ] AC10: Given a push or pull request to the default branch on GitHub, when it lands, then the fast checks run and the README shows their status badge; the agent trial stays manual. (D3)
- [ ] AC11: Given the shipped files, when this spec is done, then adopters get nothing new: no version bump, no agent trial needed. (D1)

## Out of scope

- Fixes to the shipped workflow (skills, spec templates, starters): next spec, "workflow coherence".
- New features or new workflow steps.
- Rewriting history (past spec folders, ADRs).
- Running the agent trial in CI.

## Decisions

Settled while grilling. Newest last.

- D1: Scope is this repo only: doc cracks (trial rule, commit example, old name in friction log, glossary term, dev config leftovers) and checks (layout, repeats, history, brittleness, stale names, CI). Shipped workflow fixes wait for the next spec. No version bump, no agent trial.
- D2: Old merged spec branches are git housekeeping, not files: safe-deleted outside this spec (done 2026-12-05).
- D3: CI is in: fast checks on push and pull request to the default branch, plus a README badge. Dev-only tooling. Agent trial stays manual.
- D4: Checks cover shipped rules and repo structure. They never pin living docs: friction log cells, backlog rows, this repo's exact glossary wording. Such checks are dropped.
- D5: Checks are grouped by subject (links and structure, levels and starters, shared workflow, bootstrap guide, repo docs), share one helper set, and keep a short note of the spec and AC each came from.
- D6: One history definition in one place: all spec folders plus every ADR file. ADRs are never edited, only superseded, so no hand list of ADR numbers.
- D7: A fixed crack gets a guard check only when the check is general and cheap (e.g. old name banned in friction log prose, rows exempt). No check that pins one sentence.
- D8: The trial rule has one home, conventions: run the trial when the bootstrap guide, the manifest or a starter changes; skill and spec template edits need none. The root agent file points there. The friction row "any starter edit forces the trial" stays open; this answers it only in part.
- D9: Keep the glossary term "Reverse spec" (specs 001-003 are reverse specs); add `_Avoid_: backfill spec, retro spec`.

## Open questions

- None.
