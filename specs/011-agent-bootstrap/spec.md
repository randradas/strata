---
id: 011-agent-bootstrap
title: Agent bootstrap
status: in-progress
created: 2026-12-05
---

# Agent bootstrap

## Problem

Since spec 010, adopting strata means copying files by hand and replacing every `TODO:` line. That
leaves stub docs nobody fills, and it is worst in existing repos: they already have an agent file,
docs and teammates who do not use AI, and a blind copy can clash with all three. A coding agent can inspect the
repo, ask the user only what the code cannot show, and set strata up with real content and no clashes.

## User stories

- As an adopter, I want to paste one prompt into my coding agent so that strata is set up without copying files by hand.
- As an adopter, I want to choose the level after the agent shows what it found so that I take only the structure I need.
- As an adopter with an existing repo, I want my agent file and docs kept and merged so that nothing I wrote is lost.
- As an adopter, I want docs drafted from my code, with questions only for what code cannot show, so that I get real content and no invented intent.
- As a teammate who does not use AI, I want adoption to touch no code, build or tooling so that my work is unaffected.

## Acceptance criteria

- [ ] AC1: Given the README, when an adopter reads the adopt section, then it shows a copy-paste prompt first, says what the agent will do, and offers the manual route as a fallback. (D1, D14)
- [ ] AC2: Given the bootstrap guide, when an agent follows it, then strata is fetched into a temporary place, files are copied as the manifest says, and no copy of strata remains in the repo. (D1)
- [ ] AC3: Given an adoption, when it finishes, then the root agent file's version line names the strata version that was fetched. (D2)
- [ ] AC4: Given the guide, when the agent starts, then it inspects the repo and reports new or existing, existing agent files and docs, and a recommended level with a reason, before writing any file. (D3)
- [ ] AC5: Given the agent's level recommendation, when the user picks a level, then only that level's files are added. (D3)
- [ ] AC6: Given drafted docs, when I read them, then facts the code shows are filled, answers the user gave are used, and anything unanswered is a `TODO:` line, never invented. (D4)
- [ ] AC7: Given an existing root agent file, when adopting, then every existing line remains, strata's sections are added, and the user approved the result before it was saved. (D5)
- [ ] AC8: Given only another agent's file exists, when adopting, then the agent asks the user where strata's rules go before writing them. (D5)
- [ ] AC9: Given a strata file or folder that already exists or is used for something else, when adopting, then nothing is overwritten: the agent proposes a merge or asks for another folder, and links match the outcome. (D6)
- [ ] AC10: Given an adoption, when I compare the repo before and after, then only markdown and skill files were added or changed, and the guide gives one plain sentence the user can show their team. (D7)
- [ ] AC11: Given a git repo, when adopting, then the work is on a new branch in one commit, not pushed; given no git repo, then git is skipped and the agent says so once. (D8)
- [ ] AC12: Given a repo that already has a strata version line, when the guide runs, then the agent stops and says upgrades are not supported yet. (D9)
- ~~AC13: Given the spec workflow, when a user records an already-built feature, then a reverse spec is written from the code with status done, marked as reverse, with a short plan and tasks, and without the new-feature grill. (D10)~~ dropped (D23)
- ~~AC14: Given an adoption of an existing repo, when the guide ends, then the agent offers once to record existing features as reverse specs, and writes none unless asked. (D10)~~ dropped (D23)
- [ ] AC15: Given the guide, when a person reads it, then it is short imperative steps, says it works best in Claude Code, and never says "Claude Code only". (D11)
- [ ] AC16: Given the glossary, when I look up Level and Bootstrap guide, then both are defined. (D12)
- [ ] AC17: Given the friction log, when I read it, then adopting on an existing repo points to this spec as done; the reverse-spec rows are candidates again, linked to the levels redesign; and upgrading strata and recording existing decisions during adoption are listed as candidates without numbers. (D9, D13, D23)
- [ ] AC18: Given a trial on a new empty repo and on an existing repo with code, an agent file and docs, when a fresh agent follows the guide, then AC2-AC12 hold in both. (D1-D9)

## Out of scope

- Upgrading an already-adopted repo (later spec candidate).
- Recording existing decisions as ADRs during adoption (later spec candidate), and a standalone ADR skill.
- Redesigning levels, support for other agents, a doc health check for adopters (later specs).
- Pinned or tagged strata releases.
- Reverse specs: recording already-built features as specs (later, with the levels redesign).

## Decisions

Settled while grilling. Newest last.

- D1: Entry point: the user pastes a short prompt into their agent that points it at the bootstrap guide
  online. The agent fetches strata into a temporary place, copies files as the manifest says, then cleans
  up. No copy, clone or submodule of strata stays in the adopter's repo.
- D2: The agent takes strata's main line as it is; the version line records what it got. Pinned
  releases are later.
- D3: The agent inspects the repo before writing anything (new or existing, size, languages, existing
  agent files and docs), reports what it found, and recommends a level with a reason. The user chooses
  the level.
- D4: The agent fills what the code proves (stack, modules, conventions, test command) and asks the user
  short questions for what code cannot show (why, users, goals). Anything unanswered stays a `TODO:`
  line. The agent never invents intent.
- D5: An existing root agent file is merged, not replaced: every existing line stays, strata's sections
  are added, the user sees the result and approves before it is saved. If only another agent's file
  exists (e.g. `AGENTS.md`), the agent asks where strata's rules go. Full multi-agent support stays a
  later spec.
- D6: Nothing is overwritten. If a strata file already exists, the agent proposes a merge and asks. If a
  folder strata uses is already taken for something else, the agent asks for another and fixes links.
- D7: Adoption only adds markdown and skill files: no code, build, CI, ignore-file or dependency changes.
  strata's rules bind agents, not teammates. The guide says so in one plain sentence the user can show
  their team.
- D8: In a git repo the agent works on a new branch, makes one commit, never pushes. Not a git repo:
  skip git, say so once.
- D9: If the repo already has a strata version line, the agent stops and says upgrades are not supported
  yet. Upgrading is logged as a spec candidate.
- ~~D10: The spec skill gets a reverse-spec path: record an already-built feature from the code (`status: done`, marked reverse spec, short plan and tasks), without the new-feature grill. Bootstrap offers it once at the end, never by default.~~ dropped (D23)
- D11: The guide is written for an agent to follow: short imperative steps, readable by a person. It says
  it works best in Claude Code, never "Claude Code only".
- D12: Glossary gains **Level** and **Bootstrap guide**.
- D13: No ADR step in bootstrap beyond copying what the level includes. "Record existing decisions during
  adoption" is logged as a spec candidate. No standalone ADR skill. ADRs stay part of the spec and plan
  grills.
- D14: The README's adopt section leads with the copy-paste prompt, then a short note on what the agent
  does, then the manual route (manifest) as a fallback. The rest of the README stays.
- D23: (Amended after approval, while planning.) No reverse specs in 011: specs can drift from code that
  teammates edit by hand, so recording existing features belongs with the levels redesign, maybe in a
  deeper level. Logged as a candidate there. D10, AC13, AC14 dropped. Ids D15-D22 are in `plan.md`.

## Open questions

- None.
