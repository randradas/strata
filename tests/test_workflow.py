"""Shared workflow: skills, spec templates and the workflow README carry each rule.

These prove the rules are written down, not that Claude follows them. They read the files an
adopter copies at the `full` level, straight from this repo.
"""

from __future__ import annotations

import pytest

from conftest import REPO, flat, has_all, level_files, section


@pytest.fixture(scope="module")
def project() -> dict:
    return level_files("full")


def copied(project: dict, rel: str) -> str:
    return project[rel].read_text().lower()


def skill(project: dict, name: str) -> str:
    return copied(project, f".claude/skills/{name}/SKILL.md")


# 005 AC1
def test_grill_asks_in_rounds(project):
    has_all(skill(project, "grill"), "round", "number", "recommended answer", '"yes" accepts', "look up")


# 005 AC1
def test_spec_creates_first_then_grills(project):
    text = skill(project, "spec")
    has_all(text, "copy `specs/_template/`", "grill")
    assert text.index("copy `specs/_template/`") < text.index("grill")


# 005 AC2
def test_grill_writes_decisions_at_once(project):
    has_all(skill(project, "grill"), "## decisions", "next `d` id", "at once")


# 005 AC3
def test_grill_stop_rule(project):
    has_all(skill(project, "grill"), '"enough"', "open questions")


# 005 AC4
def test_spec_template_ids_and_decisions(project):
    has_all(copied(project, "specs/_template/spec.md"), "- [ ] ac1:", "## decisions", "d1:")


# 005 AC5
def test_readme_freeze_rule(project):
    has_all(copied(project, "specs/README.md"), "renumber", "frozen", "struck out", "never reused")


# 005 AC6
def test_plan_grills_and_writes_draft(project):
    has_all(skill(project, "plan"), "grill", "continue", "status: draft")
    has_all(copied(project, "specs/_template/plan.md"), "status: draft", "## decisions")


# 005 AC7
def test_tasks_refuses_unapproved_plan(project):
    has_all(skill(project, "tasks"), "status: approved", "stop")


# 005 AC8
def test_tasks_need_ac_ids(project):
    has_all(skill(project, "tasks"), "ac ids")
    has_all(copied(project, "specs/_template/tasks.md"), "(ac1)")


# 005 AC9
def test_commit_rules(project):
    has_all(copied(project, "specs/README.md"), "## commits", "<spec id>: <task number> <summary>", "approved")
    for name in ("spec", "plan", "implement"):
        has_all(skill(project, name), "specs/readme.md", "commit")


# 005 AC10
def test_implement_without_git(project):
    has_all(skill(project, "implement"), "not a git repo", "skip", "once", "git init")


# 005 AC11
def test_grill_updates_glossary(project):
    has_all(skill(project, "grill"), "docs/glossary.md", "clash")


# 005 AC12
def test_adr_three_part_test(project):
    for name in ("grill", "plan"):
        has_all(skill(project, name), "hard to reverse", "surprising", "trade-off")


# 005 AC13
def test_grill_asks_before_creating(project):
    has_all(skill(project, "grill"), "ask", "before creating", "claude.md", "do not ask again")


# 005 AC14
def test_glossary_and_adr_formats(project):
    has_all(copied(project, "docs/glossary.md"), "_avoid_:")
    adr = copied(project, "docs/decisions/README.md")
    has_all(adr, "status:", "date:", "1-3 sentences", "optional")
    assert "## context" not in adr


# 005 AC15
def test_grill_credit_and_license(project):
    text = skill(project, "grill")
    assert "matt pocock" in text.strip().splitlines()[-1]
    has_all(copied(project, ".claude/skills/grill/LICENSE-mattpocock-skills.md"), "mit license", "matt pocock")



# 009 AC1, AC3
def test_grill_marks_each_question(project):
    has_all(skill(project, "grill"), "question marker `◈`", "`◈ 7.")


# 009 AC2
def test_grill_marks_only_questions(project):
    has_all(skill(project, "grill"), "only questions get the marker")


# 010 AC3
@pytest.mark.parametrize("path", sorted((REPO / ".claude/skills").glob("*/SKILL.md")), ids=lambda p: p.parent.name)
def test_skills_are_generic(path):
    text = path.read_text().lower()
    found = [w for w in ("strata ", "friction", "push", "branch") if w in text]
    assert found == []


# 004 AC3 (skills work at the minimal level, where most docs are missing)
def test_skills_tolerate_missing_docs():
    minimal = level_files("minimal")
    for name in ("plan", "implement"):
        assert "if it exists" in minimal[f".claude/skills/{name}/SKILL.md"].read_text()


# --- git start and git finish ---------------------------------------

BLANK = "_filled by the agent when first needed_"
SHARED = ("specs/README.md", "specs/_template/spec.md", "specs/_template/plan.md", "specs/_template/tasks.md")


@pytest.fixture(scope="module")
def git(project) -> str:
    return section(copied(project, "specs/README.md"), "git")


# 012 AC1
def test_spec_runs_git_start_first(project):
    text = skill(project, "spec")
    has_all(text, "git start", "specs/readme.md`, git")
    assert text.index("git start") < text.index("copy `specs/_template/`")


# 012 AC2, AC10
def test_git_rules_keys_and_home(git):
    has_all(git, "branch", "finish", "push", "docs/conventions.md", "claude.md", "never create")


# 012 AC3, AC10, AC9
def test_git_rules_blank_means_ask_then_save(git):
    has_all(git, BLANK, "no rule", "ask", "at once", "one line", "never ask again")


# 012 AC3, AC4
def test_git_start_rules(git):
    has_all(git, "**git start**", "whether to branch", "name", "reuse")


# 012 AC5
def test_git_start_and_finish_skip_without_git(git, project):
    has_all(git, "not a git repo", "skip git start and git finish")
    has_all(section(copied(project, "specs/README.md"), "commits"), "not a git repo")


# 012 AC6
def test_implement_ends_with_git_finish(project):
    text = skill(project, "implement")
    has_all(text, "git finish", "specs/readme.md`, git")
    assert text.index("status: done") < text.index("git finish")
    last = text.strip().splitlines()[-1]
    assert "git finish" in last


# 012 AC7
def test_git_finish_rules(git):
    has_all(git, "**git finish**", "merge locally", "push and open a pull request", "leave it")


# 012 AC8
def test_push_needs_rule_or_ask(git):
    has_all(git, "push only if", "ask first")


# 012 AC11
@pytest.mark.parametrize("rel", SHARED + tuple(f".claude/skills/{n}/SKILL.md" for n in ("spec", "plan", "tasks", "implement", "grill")))
def test_shared_files_ship_no_git_strategy(project, rel):
    text = copied(project, rel)
    assert "never push" not in text
    assert "spec/nnn-slug" not in text


# 012 AC12
def test_full_starter_git_blanks(project):
    git = section(copied(project, "docs/conventions.md"), "git")
    for key in ("branch", "finish", "push"):
        assert f"- {key}: {BLANK}" in git
    assert "todo:" not in git
    has_all(git, "commit message references the spec id")


# 012 AC12
def test_minimal_root_ships_no_git_section():
    text = level_files("minimal")["CLAUDE.md"].read_text().lower()
    assert "## git" not in text


# 012 AC13
def test_bootstrap_asks_no_git_rules():
    text = (REPO / "BOOTSTRAP.md").read_text().lower()
    assert "first needed" not in text
    assert "git finish" not in text


# --- workflow coherence (014) ----------------------------------------------

SKILLS = tuple(f".claude/skills/{n}/SKILL.md" for n in ("spec", "plan", "tasks", "implement", "grill"))


def steps(text: str) -> list[str]:
    """Numbered lines of a skill, in order."""
    return [line for line in text.splitlines() if line[:1].isdigit() and ". " in line[:4]]


# 014 AC2
@pytest.mark.parametrize("name,file", [("plan", "plan.md"), ("tasks", "tasks.md")])
def test_plan_and_tasks_fill_the_copied_file(project, name, file):
    text = flat(skill(project, name))
    has_all(text, f"fill `{file}`", "if it is missing, copy it from `specs/_template/` first")
    assert f"create `{file}`" not in text


# 014 AC3
def test_task_list_template_starts_draft(project):
    text = copied(project, "specs/_template/tasks.md")
    assert text.startswith("---\nstatus: draft\n---\n")


# 014 AC4
def test_tasks_asks_approval_and_commits(project):
    text = flat(skill(project, "tasks"))
    has_all(text, "ask the user to approve", "set `status: approved`", "commit", "specs/readme.md`, commits")
    has_all(section(copied(project, "specs/README.md"), "commits"), "<spec id>: approve tasks")


# 014 AC5
def test_implement_gate_comes_first(project):
    text = skill(project, "implement")
    gate = flat(steps(text)[0])
    has_all(gate, "stop and ask", "`approved` or `in-progress`", "`plan.md`", "`tasks.md`", "`status: approved`")
    assert text.index("stop and ask") < text.index("set spec `status: in-progress`")


# 014 AC6
def test_implement_ticks_criteria(project):
    has_all(flat(skill(project, "implement")), "every task that names", "checks pass", "tick that criterion")


# 014 AC7
def test_done_needs_every_criterion(project):
    text = flat(skill(project, "implement"))
    has_all(text, "every criterion not dropped is ticked")
    assert text.index("every criterion not dropped is ticked") < text.index("status: done")


# 014 AC3, AC8, AC9
def test_lifecycle_guard(project):
    text = flat(section(copied(project, "specs/README.md"), "lifecycle"))
    has_all(text, "`plan.md` and `tasks.md` front matter", "task list before building",
            "once approved, a spec, plan or task list changes only in its `status` and checkboxes",
            "adding a task", "user's ok")


# 014 AC11
@pytest.mark.parametrize("rel", SHARED + SKILLS)
def test_shared_files_use_git_start_and_finish(project, rel):
    text = flat(copied(project, rel))
    found = [w for w in ("start step", "finish step", "small steps", "git steps") if w in text]
    assert found == []


# 014 AC10 (both starter root files and this repo's own)
@pytest.mark.parametrize("path", [level_files(lvl)["CLAUDE.md"] for lvl in ("minimal", "full")] + [REPO / "CLAUDE.md"],
                         ids=["minimal", "full", "repo"])
def test_root_files_state_guard_and_ticks(path):
    rules = flat(section(path.read_text().lower(), "hard rules"))
    has_all(rules,
            "- once approved, a spec, plan or task list changes only in its status and checkboxes. anything else: ask first.",
            "- tick tasks as you finish them, and each acceptance criterion once all its tasks are done.")
    assert "do not change a spec marked" not in rules
    assert "tick tasks in `tasks.md` as you finish them" not in rules
