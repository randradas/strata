# Bootstrap strata

You are a coding agent. The user asked you to adopt strata in the repo you are working in.
Follow these steps in order. They are written for you; a person can read them too.
strata works best in Claude Code; other agents can follow this guide, but skills may not load.

strata is a method plus skills for spec driven development: a short root agent file, layered docs,
specs with templates, and skills for `/spec` -> `/plan` -> `/tasks` -> `/implement`.

## Rules for every step

- Never overwrite a file. If a file strata wants to add already exists, propose a merge and ask.
- Change only markdown files and skill folders. Touch no code, build, CI, ignore files or dependencies.
- Never invent intent. Fill what the code shows; ask the user the rest; leave a `TODO:` line otherwise.
- Never push. The user decides when and where to share the work.
- Do not write any file before step 6 has a "yes".
- Keep the user informed in short lines: what you found, what you will do, what you did.

Give the user this sentence to share with their team:

> For your team: strata adds only markdown files (docs, specs, agent rules and skills). It changes
> no code, build, CI or dependencies, and its rules bind AI agents, not people.

## Inputs from the prompt

- **Source.** If the user named a strata source (a local path, a fork, a branch), use the source the
  user gave. Otherwise use the public repo: `https://github.com/randradas/strata` (branch `main`).
- **Answers up front.** If the prompt already answers a question below (level, product, folders,
  plan approval), use that answer and do not ask it. For anything the prompt does not cover, use your
  recommended answer only if the prompt says so; otherwise ask.

## 1. Preflight

- If the root agent file (`CLAUDE.md`) starts with a `<!-- strata` version line, stop. Tell the user
  strata is already adopted and upgrades are not supported yet.
- If this is not a git repo, say so once and skip every git action below.
- If the working tree has uncommitted changes, ask the user to commit or stash them first, then stop.

## 2. Inspect

Read, do not write. Find out:

- New or existing: is there code, history, a README?
- Languages, frameworks, test and build commands, main modules.
- Agent files: `CLAUDE.md`, `AGENTS.md`, or others.
- Docs: a `docs/` folder or similar, and what it is used for (plain notes, or a docs site such as
  MkDocs, Docusaurus, Sphinx).
- Whether `specs/` or `.claude/skills/` already exist.

## 3. Report and choose a level

Tell the user what you found in a few lines. Then recommend a level and say why:

- `minimal`: root agent file, product doc, spec workflow and all skills. Good for small or new repos,
  or a first try in a shared repo.
- `full`: `minimal` plus architecture, conventions, glossary, docs index and decision records. Good for
  larger repos with several contributors.

The user picks. Use only that level's files.

## 4. Fetch

- Make a temporary folder outside the repo (for example with `mktemp -d`).
- Fetch strata into it: `git clone --depth 1 <source> <temporary folder>`. Without git, download the
  source's archive for the branch and unpack it there.
- Read the manifest in the fetched copy: `templates/README.md`. Its table lists, per level, each
  file or folder to copy, from where, and to where. Read `VERSION` too.
- Compare each destination with the repo: new, already exists (merge needed), or its folder is used
  for something else (for example `docs/` holds a docs site).

## 5. Interview

Ask everything in one round, in one message. Ask only what the code cannot answer:

- the level, if not chosen yet;
- for each folder used for something else: ask for another folder (recommend one, such as
  `agent-docs/`);
- if there is no `CLAUDE.md` but `AGENTS.md` (or another agent's file) exists: ask the user where
  strata's rules go;
- for each `TODO:` line in the level's starter docs that the code cannot answer (why the product
  exists, users, goals, non-goals): one question.

Format: start each question with `◈` and a number. Give your recommended answer, drafted from the
README and the code, and word it so "yes" accepts it. Example: `◈ 2. Users: backend developers on
the team. Yes?`

## 6. Show the plan

Before writing anything, show the user one plan and wait for "yes":

- every file you will add, with its destination path;
- every merge, with the exact text you will add (the root agent file always counts);
- every folder change and the links you will fix to match;
- the branch name and commit message.

Change the plan if the user asks. Write nothing until the user says "yes".

## 7. Write

- Copy each file from the temporary folder to its destination.
- Copy the skills folder with one shell command (for example `cp -R <temp>/.claude/skills/. .claude/skills/`),
  so the user approves the protected `.claude/` folder once. Copy skills and spec templates as they are,
  except: if the docs folder moved (step 5), update `docs/` paths inside them to the new folder.
- Fill starter docs: replace each `TODO:` line with what the code shows or the user answered. Leave
  the line as `TODO:` if neither covers it.
- Root agent file:
  - New: start from the level's starter (`templates/CLAUDE.<level>.md`) and fill it.
  - Existing: keep every existing line. Add strata's sections ("How we work", "Where to look",
    "Hard rules") after the existing content. If a section with the same name exists, merge into it.
  - Either way the version line is the first line: `<!-- strata X.Y.Z -->` with the fetched
    `VERSION`.
  - In "Where to look", add rows for the repo's own useful docs too.
- If a folder moved (step 5), fix the links in every file you wrote to match, so each path in the
  root agent file points to a real file.

## 8. Commit

- Create a new branch, for example `adopt-strata`.
- Make one commit with all added and merged files. Message: `Adopt strata <version> (<level>)`.
- Never push.

## 9. Clean up

- Delete the temporary folder.
- Check that no copy of strata is left in the repo: no `templates/` folder, no `BOOTSTRAP.md`.
- Summarize for the user: level, files added, files merged, open `TODO:` lines, the branch.
- Remind the user of the team sentence above, and that the flow starts with `/spec` in a new session.
