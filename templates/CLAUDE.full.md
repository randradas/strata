<!-- strata 0.8.0 -->
# TODO: project name

TODO: one-line description of the project.

Stack: TODO: languages, frameworks, key tools

## How we work

Spec driven. No code without an approved spec.
Flow: `/spec` -> `/plan` -> `/tasks` -> `/implement`. Details: `specs/README.md`.

## Where to look (read only what the task needs)

| Need | Read |
|---|---|
| Why the product exists, users, goals | `docs/product.md` |
| System shape, modules, data flow | `docs/architecture.md` |
| Code style, testing, commits | `docs/conventions.md` |
| Domain terms | `docs/glossary.md` |
| Past decisions | `docs/decisions/` |
| Current feature work | `specs/NNN-*/` |

Full doc index: `docs/README.md`.

## Hard rules

- Once approved, a spec, plan or task list changes only in its status and checkboxes. Anything else: ask first.
- Tick tasks as you finish them, and each acceptance criterion once all its tasks are done.
- Write an ADR in `docs/decisions/` only for decisions that are hard to reverse, surprising, and a real trade-off.
