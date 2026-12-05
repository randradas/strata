# Specs

Each feature lives in `specs/NNN-slug/` with three files:

1. `spec.md` - **what** and **why**. Decisions, acceptance criteria. No tech choices.
2. `plan.md` - **how**. Design, decisions, files touched, risks. Written after the spec is approved.
3. `tasks.md` - ordered checklist. Each task small, testable, and names the acceptance criteria it covers.

## Lifecycle

`spec.md` front matter `status:` moves through `draft` -> `approved` -> `in-progress` -> `done`.
`plan.md` and `tasks.md` front matter `status:` moves through `draft` -> `approved`.

- `/spec` and `/plan` grill the user (`grill` skill) until no decision is open.
- Human approves the spec before planning, the plan before tasks, and the task list before building.
- Once approved, a spec, plan or task list changes only in its `status` and checkboxes. Any other
  change, such as adding a task, needs the user's OK.
- Open questions go in `## Open questions`, never guessed.

## Ids

- Decisions: `D1`, `D2`... unique per spec folder; `plan.md` continues from the spec's last id.
- Acceptance criteria: `AC1`, `AC2`... Tasks: `T1`, `T2`...
- While `draft`, renumber freely. Once `approved`, ids are frozen: a dropped item stays, struck out
  (`~~AC3: ...~~ dropped`), and its id is never reused.

## Commits

- Approving a spec, plan or task list: commit `<spec id>: approve spec` / `<spec id>: approve plan` /
  `<spec id>: approve tasks`.
- Each finished task, after tests pass: commit `<spec id>: <task number> <summary>`.
- Not a git repo: skip commits (and git start and git finish below).

## Git

Each project picks its own git rules; the workflow ships none. Three keys:

- Branch: whether each spec gets its own branch, and its name.
- Finish: what happens when a spec is done.
- Push: whether the agent may push.

Where they live: the `## Git` section of `docs/conventions.md` if that file exists, else a `## Git`
section of `CLAUDE.md` (add it on first save). Never create `docs/conventions.md` just for this.

- A key that is missing or says `_filled by the agent when first needed_` is no rule: ask, never guess.
- Write the answer into the git rules at once and say so in one line. Never ask again for that key.
- **Git start** (start of `/spec`, before any spec file): follow Branch.
  No rule: ask whether to branch and the branch name. Already on that branch: reuse it.
- **Git finish** (end of `/implement`, after `status: done`): follow Finish. No rule: ask whether to
  merge locally, push and open a pull request, or leave it.
- Push only if Push allows it. No rule: ask first.
- Not a git repo: skip git start and git finish.

## Create one

In Claude Code: `/spec Feature title`.

By hand: copy `specs/_template/` to `specs/NNN-slug/` (next number, slug from the title) and replace
`NNN-slug`, `Feature title` and `YYYY-MM-DD` in the three files.
Templates live in `specs/_template/`. Edit them to fit your team.
