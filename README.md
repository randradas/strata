<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/logo/strata-lockup-on-dark.svg">
  <img src="assets/logo/strata-lockup-on-light.svg" alt="strata" width="234">
</picture>

# strata

> strata: layered specs and context for AI coding agents.

A methodology plus skills pack for **spec driven development** with **progressive disclosure** docs,
tuned for Claude Code.

- Root `CLAUDE.md` stays short: a map, not a manual.
- Detail lives in `docs/` and `specs/`, read only when a task needs it.
- Claude Code skills drive the flow: `/spec` -> `/plan` -> `/tasks` -> `/implement`.

## Adopt

There is no CLI any more and nothing to install: you adopt strata by copying files into your repo
(see [ADR 0004](docs/decisions/0004-drop-cli.md)).

1. Pick a level:
   - `minimal`: `CLAUDE.md`, `docs/product.md`, the spec workflow and all skills.
   - `full`: everything in `minimal`, plus architecture, conventions, glossary, docs index and ADRs.
2. Copy the files for that level, as listed in the [starter templates manifest](templates/README.md).
3. Replace each `TODO:` line with real content.

A guide your coding agent can follow to adopt strata for you, in a new or an existing repo, is coming.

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
uv run pytest
```

Starter files live in [`templates/`](templates/README.md). Skills and spec templates have a single
copy in `.claude/skills/` and `specs/`, used by this repo and copied by adopters.

## License

strata is MIT licensed, see [`LICENSE`](LICENSE).

Files you copy from strata's starter templates and skills are yours: no strata notice to keep
([`LICENSE-GENERATED.md`](LICENSE-GENERATED.md)). Exception: the `grill` skill adapts text from
Matt Pocock's skills and ships with its own MIT license file; keep it with the skill.
