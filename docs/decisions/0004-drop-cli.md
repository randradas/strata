# 0004. Drop the CLI; strata is files you copy

Status: accepted
Date: 2026-12-05

strata was a Python CLI that copied template files and left `TODO:` stubs (specs 001-004). We drop it
(spec 010): strata becomes a methodology plus skills pack that adopters copy, and, from spec 011, that
their coding agent sets up. Reasons: a toolchain step for every adopter, a poor fit for existing repos
with teammates who do not use AI, and two copies of every skill and template kept in sync by hand.
An agent can copy files and draft real content; a scaffolder can only leave stubs.

## Considered options

- Keep the CLI and add `init --existing` for brownfield repos: keeps the toolchain step and the double copies.
- Keep the CLI only as an optional helper: still two copies of everything, and a second path to maintain.

## Consequences

- Supersedes 0002: no renderer, no layer dirs in a package. Levels (`minimal`, `full`) stay as plain file sets.
- One copy of each skill: this repo's own skills are what adopters take, so skills must stay generic.
- Lost: deterministic setup, spec numbering by a tool, `spec list`. Skills and agents do these now.
- No project config file; each starter root file names the strata version it came from.
- This repo keeps dev-only checks on its own markdown. Adopters get no code.

## When code could return

- A doc health check adopters run (broken links, orphan pages, stale references), most likely first:
  agent-maintained docs and wikis rot without a deterministic check, and CI needs one.
- Upgrading strata's skills across many repos at once.
