# Starter templates

What to copy into your repo to adopt strata, per level. Paths in "Copy from" are relative to the
root of the strata repo; paths in "To" are relative to the root of your repo.

- `minimal`: root agent file, product doc, spec workflow, skills.
- `full`: everything in `minimal`, plus architecture, conventions, glossary, docs index and ADRs.

| Copy from | To | minimal | full |
|---|---|---|---|
| `templates/CLAUDE.minimal.md` | `CLAUDE.md` | yes | |
| `templates/CLAUDE.full.md` | `CLAUDE.md` | | yes |
| `templates/docs/product.md` | `docs/product.md` | yes | yes |
| `templates/docs/README.md` | `docs/README.md` | | yes |
| `templates/docs/architecture.md` | `docs/architecture.md` | | yes |
| `templates/docs/conventions.md` | `docs/conventions.md` | | yes |
| `templates/docs/glossary.md` | `docs/glossary.md` | | yes |
| `templates/docs/decisions/README.md` | `docs/decisions/README.md` | | yes |
| `specs/README.md` | `specs/README.md` | yes | yes |
| `specs/_template/` | `specs/_template/` | yes | yes |
| `.claude/skills/` | `.claude/skills/` | yes | yes |

## After copying

- Replace every `TODO:` line with real content, or delete the section if it does not apply.
- Keep the first line of `CLAUDE.md` (`<!-- strata X.Y.Z -->`): it names the strata version you
  copied, so you can tell later what to upgrade.
- Keep `.claude/skills/grill/LICENSE-mattpocock-skills.md` next to the grill skill.
