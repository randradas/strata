# Product: strata

strata: layered specs and context for AI coding agents.
A methodology plus skills pack for SDD (spec driven development) with progressive disclosure docs,
tuned for Claude Code. Adopters copy files into their repo; there is no tool to install (ADR 0004).
The name: strata are layers; strata gives agents context in layers, read only as deep as a task needs.

## Problem

AI coding agents work best with clear intent and focused context. Most repos give them neither:
one giant instructions file (wastes context, goes stale) or nothing at all (agent guesses intent).
Setting up a spec workflow and a layered doc structure by hand takes time, and every project does it differently.

## Users

- Developers starting a new project with Claude Code who want a repeatable spec -> plan -> tasks -> code loop.
- Developers adding that loop to an existing repo, often shared with teammates who do not use AI.
- Teams that want one shared, predictable layout across repos.

## Goals

- Copying a few files gives a working SDD setup: short `CLAUDE.md`, layered `docs/`, `specs/` with templates, Claude Code skills.
- Two levels (`minimal`, `full`) so adopters take only as much structure as they need.
- Progressive disclosure by default: root file is a map; detail loads only when a task needs it.
- Nothing to install: no CLI, no runtime, no project config file.

## Non-goals

- Not a project generator for code (no app frameworks, no language boilerplate).
- Not a task tracker or a replacement for issues/PRs.
- Not an agent runtime; it is files that agents read.

## Success measures

- Copying one level into an empty or existing repo gives a setup Claude Code can follow with no extra tools.
- This repo is developed using strata itself without workarounds.
