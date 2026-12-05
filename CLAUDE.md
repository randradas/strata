# strata

strata: layered specs and context for AI coding agents.
A methodology plus skills pack for SDD (spec driven development) with progressive disclosure docs,
tuned for Claude Code. Adopters copy files; there is no CLI (ADR 0004).

Repo tooling (dev-only, never shipped): Python 3.12, uv, pytest. Runs the markdown checks.

This repo is built with its own method: specs here drive changes to `strata`.

## How we work

Spec driven. No code without an approved spec.
Flow: `/spec` -> `/plan` -> `/tasks` -> `/implement`. Details: `specs/README.md`.

## Product vs process (do not mix them up)

| Path | What it is | Change it when |
|---|---|---|
| `templates/` | **Product only.** Starter files adopters copy and fill. Manifest: `templates/README.md`. | A spec changes what users get. |
| `.claude/skills/`, `specs/README.md`, `specs/_template/` | **Both.** This repo's process and the single copy adopters take. | Either; keep them generic (no rules only this repo needs). |
| `CLAUDE.md`, `docs/`, `specs/NNN-*/` | **This repo's own process.** | We change how we build `strata`. |

A fix to a starter in `templates/` is NOT a fix to this repo's filled-in docs, and the reverse.
If both should change, say so in the plan.

## Where to look (read only what the task needs)

| Need | Read |
|---|---|
| Why strata exists, users, goals | `docs/product.md` |
| Repo layout, levels, version, checks | `docs/architecture.md` |
| Writing style, checks, commits | `docs/conventions.md` |
| Domain terms | `docs/glossary.md` |
| Past decisions | `docs/decisions/` |
| Known pain points, backlog ideas | `docs/friction.md` |
| Feature work, past and current | `specs/NNN-*/` |

Full doc index: `docs/README.md`.

## Hard rules

- Once approved, a spec, plan or task list changes only in its status and checkboxes. Anything else: ask first.
- Tick tasks as you finish them, and each acceptance criterion once all its tasks are done.
- Write an ADR in `docs/decisions/` only for decisions that are hard to reverse, surprising, and a real trade-off.
- strata ships no code. Tooling in this repo is dev-only, unless an ADR says otherwise.
- Run `uv run pytest` before calling a task done.
- Some changes also need the agent trial: when, and how to record it, in `docs/conventions.md` (Checks).
- Hit friction using strata or its skills? Add a line to `docs/friction.md`, keep going.
- Changing what adopters get? Bump `VERSION` and the version line in `templates/CLAUDE.*.md`.
