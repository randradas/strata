# Glossary

Project words only. One or two lines each. Use these words in code, specs, and talk.
Format: **Term**: what it is. `_Avoid_:` words that mean the same thing but should not be used.

## Workflow

**SDD**:
Spec driven development, the method: spec, then plan, then tasks, then code.
_Avoid_: ssd

**Spec**:
What a feature must do and why. No how.
_Avoid_: PRD, story, ticket

**Plan**:
How a spec will be built.
_Avoid_: design doc, RFC

**Task**:
A small, testable step of a plan.
_Avoid_: step, todo

**Grill**:
Round-based interview that settles every open decision of a spec or plan before writing it.
_Avoid_: interview, Q&A

**Question marker**:
The `◈` symbol that opens each grill question, so questions stand out from other text.
_Avoid_: bullet, icon, prompt symbol

**Decision**:
A settled choice in a spec or plan, with an id (`D1`...) unique within its spec folder.
_Avoid_: choice, answer

**Acceptance criterion**:
One testable Given/When/Then line of a spec, with an id (`AC1`...).
_Avoid_: requirement, check

**Reverse spec**:
Spec written after the fact to record existing behaviour (`status: done`).
_Avoid_: backfill spec, retro spec

## This tool

**strata**:
A methodology plus skills pack for SDD with layered docs. Adopted by copying files, not by running a tool.
_Avoid_: sdd (as the name), CLI, scaffolder

**Starter template**:
A file adopters copy into their repo and fill in; what users get.
_Avoid_: shipped template, scaffold file

**Repo process files**:
This repo's own `CLAUDE.md`, `docs/`, `specs/`, `.claude/`.

**Target project**:
A repo adopting strata.
_Avoid_: output dir

**Level**:
A named set of starter files adopters copy; today `minimal` and `full`.
_Avoid_: profile, tier

**Git rules**:
A project's own choices for branching, finishing a spec, and pushing. Filled in by the agent the first time it needs them.
_Avoid_: git strategy, git config

**Git start**:
What `/spec` does with git before writing any spec file: follow the Branch rule.
_Avoid_: start step

**Git finish**:
What `/implement` does with git after a spec is done: follow the Finish rule.
_Avoid_: finish step

**Bootstrap guide**:
Instructions a coding agent follows to adopt strata in a repo.
_Avoid_: installer, setup script

**Progressive disclosure**:
Root doc is a short map; detail sits one link away and loads on demand.
