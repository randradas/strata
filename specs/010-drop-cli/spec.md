---
id: 010-drop-cli
title: Drop the CLI
status: in-progress
created: 2026-12-05
---

# Drop the CLI

## Problem

strata ships as a CLI whose only job is to copy template files and leave `TODO:` stubs.
That adds a toolchain step for every adopter, fits poorly into existing repos with teammates who
do not use AI, and forces two copies of every skill and template (the repo's own and the shipped one)
that must be kept in sync by hand. A coding agent can copy files and fill real content better than
a scaffolder can. Before building agent-driven adoption (spec 011), strata needs to stop being a CLI
and keep one copy of everything it gives users.

## User stories

- As a strata maintainer, I want one copy of each skill and template so that I change it once and nothing drifts.
- As an adopter, I want to take strata by copying files so that I need no extra tools on my machine or my team's.
- As an adopter, I want each starter root file to name the strata version it came from so that I can tell later what to upgrade.
- As a strata maintainer, I want automated checks on this repo's markdown so that a big move like this one cannot silently break links or leave stale text.
- As a future reader, I want the reason the CLI was dropped recorded so that I know when bringing code back makes sense.

## Acceptance criteria

- [ ] AC1: Given this repo, when I look for the CLI, its code, its tests or its packaging, then none remain, and no doc tells anyone to install or run it. (D7, D14)
- [ ] AC2: Given any skill or spec template, when I look for copies of it, then exactly one exists, and adopters take that same copy. (D1, D2)
- [ ] AC3: Given any skill, when I read it, then it never runs the strata CLI and names nothing specific to this repo (branch rules, push rules, friction log); those rules live in this repo's own root agent file or docs. (D1)
- [ ] AC4: Given the starter templates, when I look for them, then they sit together in one place, apart from this repo's own docs, with one root agent file per level. (D2)
- [ ] AC5: Given levels `minimal` and `full`, when I compare which files each includes to the CLI before this spec, then they match, and no starter text that existed before is lost (only moved, or reworded per AC6). (D10)
- [ ] AC6: Given any starter template, when I read it, then it has no fill-in placeholders for a tool, only plain-language hints a person or agent replaces. (D3)
- [ ] AC7: Given each starter root file, when I read it, then it names the strata version it came from; and no starter or adopter needs a project config file. (D4)
- [ ] AC8: Given strata's version, when I look for it, then the repo states one current version number. (D4)
- [ ] AC9: Given the README, when an adopter reads it, then it says there is no CLI, lists what to copy for each level, says an agent-driven setup guide is coming, and keeps the logo and license sections. (D7)
- [ ] AC10: Given this repo's docs and root agent file, when I read them, then they describe strata as a methodology plus skills pack, "tuned for Claude Code" and never "Claude Code only". (D9, D11)
- [ ] AC11: Given the decision records, when I read them, then a new ADR records why the CLI was dropped, what is lost, and when code could return (naming the adopter doc health check as most likely), and the layered-templates ADR is marked superseded by it. (D5, D8, D12)
- [ ] AC12: Given specs 001-009 and earlier ADRs, when I diff them against before this spec, then only the layered-templates ADR's status line changed. (D5)
- [ ] AC13: Given the friction log, when I read it, then CLI-only ideas are marked dropped by 010; adoption on existing repos and recording already-built features are marked for 011; and doc health check, levels redesign and multi-agent support are listed as candidates without spec numbers. (D6, D10, D11, D12, D13)
- [ ] AC14: Given the glossary, when I look up strata, starter template and target project, then they match D9. (D9)
- [ ] AC15: Given the adopter license note, when I read it, then it covers files copied from strata's starter templates and skills, with the same freedoms and the grill skill exception. (D15)
- [ ] AC16: Given this repo, when I run its checks in one command, then they pass and cover: links resolve, each level's root file links only to files that level includes, no stale CLI text, one copy of each skill. (D14)
- [ ] AC17: Given the logo, the MIT license and the grill skill's own license, when this spec is done, then they are unchanged. (D15)

## Out of scope

- Agent-driven setup guide and README copy-paste prompt (spec 011).
- Redesigning levels (later spec).
- Support for agents other than Claude Code (later spec).
- A doc health check adopters can run (later spec).
- Rewriting past specs or ADRs.

## Decisions

Settled while grilling. Newest last.

- D1: One copy of the skills. The repo's own skills are the copy adopters take. Skills stay generic;
  rules specific to this repo (branching, pushing, friction log) live in this repo's root agent file or docs.
- D2: Starter files (root agent file per level, starter docs) live in one dedicated location, apart from
  this repo's own filled-in docs. Spec templates keep a single copy where they are now.
- D3: Starters carry no fill-in placeholders for a tool to substitute. They use plain-language hints
  ("TODO: describe the users") that a person or agent fills. How an agent fills them is spec 011.
- D4: strata keeps a version number. Each starter root file names the strata version it came from.
  The project config file the CLI wrote and read goes away.
- D5: Past specs (001-009) and past ADRs are history and are not rewritten. The layered-templates ADR
  only gets its status changed to superseded by the new ADR.
- D6: Friction log: CLI-only ideas (package publishing, a CLI check command) stay, marked dropped by 010.
  Ideas that still apply without a CLI (adopting on an existing repo, recording already-built features)
  are marked for spec 011.
- D7: Until spec 011 lands, the README says there is no CLI, lists which folders to copy by hand for
  each level, and says an agent-driven setup guide is coming. Logo and license sections stay.
- D8: Write an ADR for dropping the CLI: why, what is lost, and when a CLI or script could return.
- D9: Glossary: "strata" is a methodology plus skills pack, not a CLI. "Shipped template" becomes
  "Starter template". "Target project" means a repo adopting strata. "Repo process files" stays.
- D10: Levels carry over unchanged: `minimal` and `full` keep the same files they have today, only moved
  to the starter location. Redesigning levels is a later spec, logged as a spec candidate.
- D11: Wording is neutral about agents: "tuned for Claude Code", never "Claude Code only". Today's
  Claude Code setup stays. Support for other agents (Copilot and others) is a later spec, logged as a
  spec candidate.
- D12: A doc health check for adopters (broken links, orphan pages, stale references; motivating case:
  an LLM-maintained wiki) is a later spec, logged as a spec candidate. Skill, script or both is decided
  there. The ADR names it as the most likely reason code returns to strata. 010 ships no adopter check.
- D13: After 010 the queue is: 011 agent bootstrap first; then doc health check, levels redesign and
  multi-agent support in an order chosen later. 010 logs them as candidates without numbers.
- D14: This repo keeps automated checks on its own markdown while strata is developed: links resolve,
  each level's starter files are consistent, no stale CLI text remains, each skill has one copy.
  Adopters never see or run them. The "run the checks before a task is done" hard rule stays.
  Which tool runs them is a plan decision.
- D15: The license note for adopters changes from "files strata writes" to "files you copy from
  strata's starter templates and skills". Same freedoms, same exception for the grill skill.

## Open questions

- None.
