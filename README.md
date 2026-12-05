<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/logo/strata-lockup-on-dark.svg">
  <img src="assets/logo/strata-lockup-on-light.svg" alt="strata" width="234">
</picture>

# strata

[![checks](https://github.com/randradas/strata/actions/workflows/checks.yml/badge.svg)](https://github.com/randradas/strata/actions/workflows/checks.yml)

> strata: layered specs and context for AI coding agents.

A methodology plus skills pack for **spec driven development** with **progressive disclosure** docs,
tuned for Claude Code.

- Root `CLAUDE.md` stays short: a map, not a manual.
- Detail lives in `docs/` and `specs/`, read only when a task needs it.
- Claude Code skills drive the flow: `/spec` -> `/plan` -> `/tasks` -> `/implement`.

## Adopt

There is no CLI and nothing to install (see [ADR 0004](docs/decisions/0004-drop-cli.md)).
Paste this into your coding agent, in the repo you want to adopt strata in:

```
Adopt strata in this repo: read https://raw.githubusercontent.com/randradas/strata/main/BOOTSTRAP.md and follow it.
```

The agent inspects your repo, recommends a level, drafts your docs from the code and asks you only
what the code can't tell it. It shows you the full plan before writing, keeps your existing files,
commits on a new branch and never pushes. Works best in Claude Code.

Prefer by hand? Pick a level (`minimal` or `full`), copy the files listed in the
[starter templates manifest](templates/README.md), then replace each `TODO:` line.

## Layout after adopting (`full` level)

```
CLAUDE.md                 # short map, hard rules; first line names the strata version
docs/                     # product, architecture, conventions, glossary, ADRs
specs/README.md           # workflow and lifecycle
specs/_template/          # spec/plan/tasks templates (edit freely)
.claude/skills/           # spec, plan, tasks, implement, grill
```

## Develop

This repo builds strata with strata. Dev-only checks on the markdown:

```sh
uv run pytest                                     # fast text and structure checks
uv run python tests/trials/bootstrap_trial.py     # agent trial of BOOTSTRAP.md; slow, uses plan usage
```

CI runs the fast checks on every push and pull request to `main`; the agent trial stays manual.

Starter files live in [`templates/`](templates/README.md). Skills and spec templates have a single
copy in `.claude/skills/` and `specs/`, used by this repo and copied by adopters.

## License

strata is MIT licensed, see [`LICENSE`](LICENSE).

Files you copy from strata's starter templates and skills are yours: no strata notice to keep
([`LICENSE-GENERATED.md`](LICENSE-GENERATED.md)). Exception: the `grill` skill adapts text from
Matt Pocock's skills and ships with its own MIT license file; keep it with the skill.
