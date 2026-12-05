---
id: 012-branch-and-finish
title: Branch and finish steps
status: in-progress
created: 2026-12-05
---

# Branch and finish steps

## Problem

The workflow says when to commit but not where. Nothing says to make a branch before a spec's first
commit, so spec 007's approval landed on the default branch and had to be moved. Nothing says what
happens when a spec is done either: merging, pushing and deleting the branch are all done by hand.

The obvious fix, baking one git strategy into the workflow, is wrong for strata: teams differ.
Some merge locally, some push the branch and open a pull request, some leave it to a human.
The shared workflow even ships one such choice today ("never push").

## User stories

- As a developer starting a spec, I want the agent to put the work on its own branch first, so nothing lands on the default branch by accident.
- As a developer finishing a spec, I want the agent to close the loop the way my team works, so I do not merge, push or clean up by hand.
- As an adopter, I want my team's git choices asked once and remembered, never typed in by hand and never imposed by strata.

## Acceptance criteria

- [ ] AC1: Given a git project, when a new spec starts, then the start step runs before any spec file is written. (D2)
- [ ] AC2: Given the project's git rules say how to branch, when a spec starts, then the agent follows them without asking. (D3)
- [ ] AC3: Given no git rule for branching (missing or blank), when a spec starts, then the agent asks whether to branch and the branch name. (D4, D10, D12)
- [ ] AC4: Given the project is already on the spec's branch, when the start step runs, then the branch is reused. (D6)
- [ ] AC5: Given the project is not a git repo, when a spec starts or finishes, then both steps are skipped. (D6)
- [ ] AC6: Given every task is done and criteria pass, when implementation ends, then the finish step runs as the last step, with no separate skill. (D2)
- [ ] AC7: Given no git rule for finishing, when the finish step runs, then the agent asks: merge locally, push and open a pull request, or leave it. (D4, D10, D12)
- [ ] AC8: Given no git rule for pushing, when the agent would push, then it asks first and does not push on its own. (D7)
- [ ] AC9: Given the agent asked a git question, when the user answers, then the answer is written into the project's git rules with a one-line notice, and the same question is not asked again. (D11)
- [ ] AC10: Given a project with a conventions doc, git rules live in its Git section; given one without, they live in a Git section of the root agent file, added on the first save; the conventions doc is never created for this. (D14, D15)
- [ ] AC11: The shared workflow files prescribe no branch name, finish strategy or push rule. (D3, D7)
- [ ] AC12: The full starter's Git section ships blanks for branch naming, finishing and pushing, worded as filled by the agent when first needed (not `TODO:`); the commit message rule stays. The minimal root starter ships no Git section. (D9, D13, D15)
- [ ] AC13: Adoption asks no git questions. (D12)
- [ ] AC14: This repo's git rules record: branch `spec/NNN-slug` off the default branch; dirty tree, stop and ask; finish with a merge commit `Merge NNN-slug: <title>`; safe-delete the branch; never push. (D8)

## Out of scope

- Cleaning up this repo's old spec branches (one-off, by hand).
- What belongs to each level, and whether agent activity may add full parts to a minimal project (levels redesign candidate).
- Pushing, opening pull requests or merging for the user beyond what the project's git rules say.

## Decisions

Settled while grilling. Newest last.

- D1: One spec covers both ends of a spec's life in git: start (branch) and finish (merge or hand off). Cleaning up old branches is out of scope.
- D2: The workflow owns *when*: the start step runs at the beginning of `/spec`, before any file is written; the finish step is the last step of `/implement`, once the spec is done. No new skill.
- D3: The project owns *how*: its git rules live in the Git section of its conventions doc. The shared workflow ships no branching or merging strategy.
- D4: No rule written down: at start, the agent asks whether to branch and what name; at finish, it asks how to finish (merge locally, push and open a pull request, or leave it). Never guesses.
- D5: ~~After asking, the agent offers to write the answer into the project's git rules so it asks only once. If the conventions doc is missing, it asks before creating it.~~ Replaced by D11 and D14.
- D6: Already on the spec's branch: reuse it. Not a git repo: skip both steps, as commits are skipped today.
- D7: "Never push" leaves the shared workflow and becomes a project rule. With no rule set, the default stays: do not push without asking.
- D8: This repo's own git rules: branch `spec/NNN-slug` off the default branch before the spec's first file; dirty working tree: stop and ask; finish with a merge commit (no fast-forward) into the default branch, message `Merge NNN-slug: <title>`; then delete the branch with the safe delete; never push.
- D9: The full starter's Git section stops prescribing a branch name. It holds blanks for branch naming, how to finish, and whether the agent may push. The commit message rule stays.
- D10: A blank git rule counts as no rule: the agent asks (D4).
- D11: Adopters never fill the git blanks by hand. The first time the agent asks a git question, it writes the answer straight into the project's git rules and says so in one line.
- D12: Git questions come lazily: branch questions at the first spec, finish questions at the first finish. Adoption does not ask them.
- D13: The git blanks say they are filled by the agent when first needed, not `TODO:`, so the "replace every TODO" adoption step does not send adopters to edit them.
- D14: Where git rules live: the Git section of the conventions doc if the project has one; else a Git section in the root agent file. The agent never creates the conventions doc for this.
- D15: The minimal root agent starter ships no Git section; the agent adds it the first time it saves a git answer.

## Open questions

- None.
