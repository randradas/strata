# Friction log

Pain points found while building `strata` with `strata`. Log them when hit; do not fix on the spot.
Newest first. When an entry becomes a spec, fill the Spec column.

| Date | Friction | Spec |
|---|---|---|
| 2026-12-06 | First CI run of 013 failed: picked `setup-uv@v10` from the latest release name, but that action publishes no major tags. Local checks cannot catch a bad action ref; check the tag exists before pinning. | 013 |
| 2026-12-05 | `/tasks` has no approval step and no commit; spec and plan get both. `tasks.md` lands with the first task's commit by habit only. | 014 |
| 2026-12-05 | Any starter edit, even one `BOOTSTRAP.md` never reads, forces the slow agent trial. | - |
| 2026-11-11 | After editing skills mid-session, re-invoking `/spec` loaded the old cached text; had to read the skill file by hand. Skill edits need a new session (or a manual read) to take effect. | - |
| 2026-11-11 | Headless smoke run of `/spec` proves only round 1; later rounds, decision writing and approval commits need a human in the loop. | - |
| 2026-11-11 | No skill covers the friction log; entries are written by hand outside the workflow. | - |
| 2026-11-11 | No skill covers ADRs; they are written by hand outside the workflow. | 005 |
| 2026-11-11 | `/plan` asks for approval but has nowhere to record it (see plan-status entry); skill and template should agree. | 005 |
| 2026-11-11 | `/implement` never says to commit; per-task commits in 004 were ad hoc, not part of the skill. | 005 |
| 2026-11-11 | Spec acceptance criteria have no ids, so `tasks.md` for 004 had to restate them as AC1-AC10 to map tasks and tests. | 005 |
| 2026-11-11 | Workflow says "human approves the plan" but `plan.md` has no status field; approval of 004 plan lives only in chat. | 005 |
| 2026-11-11 | Spec template has no home for answered open questions. Drafting 004 needed a hand-added "Decisions" section. | 005 |
| 2026-11-11 | `spec new` assumes a new feature. Recording already-built features (reverse specs 001-003) needed hand-written `plan.md`/`tasks.md` and manual `status: done`. Same wall for anyone adopting SDD on existing code. | 011 (adoption only) |
| 2026-11-11 | `/spec` says commit on approval but never says to branch first; 007 approval landed on `main` and had to be moved to `spec/007-license`. Conventions want one branch per spec. | 012 |

## Spec candidates

Ideas for the next specs. Each one links to the friction it answers, if any.

| Idea | Answers | Spec |
|---|---|---|
| Reverse specs / `strata init --existing`: adopt SDD on a repo that already has code, record built features without hand edits. Adoption on an existing repo is done by 011; reverse specs wait for the levels redesign (011 D23): specs can drift from code teammates edit by hand. | `spec new` assumes a new feature | - |
| Friction-log skill: log a pain point in one step, from any session. | No skill covers the friction log | - |
| `strata check`: lint a project for leftover TODOs, a growing root agent file, specs stuck in draft, ACs no task covers. Good for CI. | (none yet; idea) | dropped by 010 |
| Publish to PyPI as `strata-sdd`, so install is `uv tool install strata-sdd` instead of a git URL. | (none yet; idea) | dropped by 010 |
| Doc health check: adopters check their docs for broken links, orphan pages, stale references (e.g. an LLM-maintained wiki). Skill, script or both; may absorb the dropped `strata check` idea. This repo's link checker (`tests/conftest.py`) can seed it. | (none yet; idea, spec 010 D12, D23) | - |
| Levels redesign: rethink which levels exist and what each includes. May add reverse specs in a deeper level. Open: what belongs to each level? Should agent activity add full parts to a minimal project (grill offers to create the glossary and ADR folder)? 012 D14 avoids the question for git rules. | (none yet; idea, spec 010 D10) | - |
| Other agents: make strata work beyond Claude Code (Copilot, `AGENTS.md`). | (none yet; idea, spec 010 D11) | - |
| Upgrade strata: bring an adopted repo to a newer strata version (bootstrap stops on a version line today). | (none yet; idea, spec 011 D9) | - |
| Record existing decisions: during adoption, offer to write ADRs for key choices already in the code. | (none yet; idea, spec 011 D13) | - |
| Workflow coherence (next after 013): `/spec` copies `plan.md` but `/plan` says create it; `/implement` checks no gate (plan approved, tasks filled); no skill ticks spec AC boxes; "do not change an approved spec" clashes with `/implement` editing status and boxes; starter glossary bans "step" but shared files say start step and finish step. | `/tasks` has no approval step and no commit | 014 |
| CI on GitHub: run `uv run pytest` on every push and pull request to `main` (GitHub Actions with `setup-uv`), plus a README badge. Fast checks only; the agent trial stays manual (needs login, costs usage, runs without permission checks). Could seed the adopter doc health check as an Action later. | (none yet; idea) | 013 |
