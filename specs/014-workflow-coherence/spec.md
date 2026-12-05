---
id: 014-workflow-coherence
title: Workflow coherence
status: in-progress
created: 2026-12-06
---

# Workflow coherence

## Problem

The workflow's skills, the spec workflow guide and the root agent file have drifted apart. An agent
that follows them to the letter gets mixed signals:

- `/spec` copies the plan file, then `/plan` says to create it.
- The spec and plan each get an approval and a commit, but the task list gets neither, so it lands
  with the first task's commit by habit.
- `/implement` starts building without checking that the spec, plan and task list are approved.
- Nothing says to tick acceptance criteria; every finished spec has them ticked by hand.
- "Do not change an approved spec" clashes with `/implement` changing the status and the checkboxes,
  and once a spec is in progress or done nothing protects it at all.
- The glossary bans "step" for a task, but the workflow speaks of a start step, a finish step and
  small steps.

Each of these is small, but together they make the agent guess, which is what the workflow exists
to prevent. 013 cleaned up the repo; this is next in the backlog.

## User stories

- As a developer, I want each workflow command to find and fill its own file the same way, so the agent never wonders whether to create or edit it.
- As a developer, I want to approve the task list like the spec and plan, so building starts only from a list I agreed to.
- As a developer, I want `/implement` to refuse to build from anything I have not approved, so unapproved work never turns into code.
- As a developer, I want acceptance criteria ticked as they are met, so the spec shows progress and a done spec proves every criterion passed.
- As a developer, I want specs, plans and task lists protected once approved, with only bookkeeping changes allowed, so nothing I agreed to changes behind my back.
- As a reader, I want the workflow to use one word per idea, matching the glossary.

## Acceptance criteria

- [ ] AC1: Given a new spec, when `/spec` creates it, then the plan and task list files come from the template alongside it. (D2)
- [x] AC2: Given the plan or task list file exists, when `/plan` or `/tasks` runs, then it fills that file; given it is missing, then it copies it from the template first. (D2)
- [x] AC3: Given a new task list, when it is created, then it carries `status: draft`. (D3)
- [x] AC4: Given the task list is drafted, when the user approves it, then its status becomes `approved` and it is committed as `<spec id>: approve tasks`. (D3)
- [x] AC5: Given the spec is not `approved` or `in-progress`, or the plan is not `approved`, or the task list is not `approved`, when `/implement` starts, then it stops and asks before building. (D4)
- [x] AC6: Given every task that names a criterion is ticked and its checks pass, when that last task is finished, then `/implement` ticks the criterion. (D7)
- [x] AC7: Given a criterion that is not dropped is still unticked, when implementation would end, then the spec is not set to `done`. (D7)
- [x] AC8: Given a spec past `draft` (approved, in-progress or done), when the workflow changes it, then it changes only the status and the criteria checkboxes; any other change needs the user's OK. (D5)
- [x] AC9: Given an approved plan or task list, when the workflow changes it, then it changes only the status and the task checkboxes; any other change, including adding a task, needs the user's OK. (D8)
- [ ] AC10: Given the guard rules of AC8 and AC9, when an adopter copies either level, or an agent reads this repo, then the root agent file states them. (D5, D8)
- [x] AC11: The workflow files say "git start" and "git finish" for the git work at the start and end of a spec, and never call a task a "step"; the glossary defines both terms. (D6)
- [ ] AC12: The task lists of specs 001 to 013 are unchanged. (D9)

## Out of scope

- Other friction entries: the slow agent trial for any starter edit, stale skill text after an edit mid-session, a friction-log skill.
- Backfilling a status into the task lists of finished specs.
- Upgrading projects that adopted an older strata version.

## Decisions

Settled while grilling. Newest last.

- D1: Scope is six fixes: the plan file clash between `/spec` and `/plan`, a gate before building,
  ticking acceptance criteria, the guard on approved specs, the "step" wording, and an approval
  step plus commit for tasks. Other friction entries (trial cost, skill cache, a friction-log
  skill) stay out.
- D2: `/spec` keeps copying the whole template folder. `/plan` and `/tasks` fill the file already
  there, and copy it from the template only if it is missing. Matches the by-hand path.
- D3: The task list gets a status, `draft` -> `approved`, like the plan. `/tasks` asks the user to
  approve, then commits `<spec id>: approve tasks`. Approval is recorded in the file, not only in chat.
- D4: `/implement` stops and asks if the spec is not `approved` or `in-progress`, the plan is not
  `approved`, or the task list is not `approved`.
- D5: The guard covers every spec past `draft` (approved, in-progress, done). The workflow may
  change only the status and the acceptance criteria checkboxes; any other change needs the user's OK.
- D6: "start step" becomes **git start** and "finish step" becomes **git finish**, both in the
  glossary. `/tasks` says "small tasks", not "steps". Task keeps "step" on its avoid list.
- D7: `/implement` ticks an acceptance criterion as soon as every task that names it is ticked and
  its checks pass. Every criterion (except dropped ones) is ticked before the spec is set to `done`.
- D8: The same guard covers an approved plan and task list: the workflow may change only the status
  and the task checkboxes. Any other change, such as adding a task halfway through, needs the
  user's OK.
- D9: The task lists of finished specs 001 to 013 stay as they are; no status is backfilled.

## Open questions

None.
