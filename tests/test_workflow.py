"""Content checks for spec 005: skills and templates carry each workflow rule.

These prove the rules are written down, not that Claude follows them (see 005 plan, D23).
Since spec 010 they read the files an adopter copies at the `full` level, straight from this repo.
"""

import pytest

from conftest import REPO, level_files


@pytest.fixture(scope="module")
def project() -> dict:
    return level_files("full")


def read(project: dict, rel: str) -> str:
    return project[rel].read_text().lower()


def skill(project: dict, name: str) -> str:
    return read(project, f".claude/skills/{name}/SKILL.md")


def has_all(text: str, *phrases: str) -> None:
    missing = [p for p in phrases if p.lower() not in text]
    assert missing == []


# AC1
def test_grill_asks_in_rounds(project):
    has_all(skill(project, "grill"), "round", "number", "recommended answer", '"yes" accepts', "look up")


def test_spec_creates_first_then_grills(project):
    text = skill(project, "spec")
    has_all(text, "copy `specs/_template/`", "grill")
    assert text.index("copy `specs/_template/`") < text.index("grill")


# AC2
def test_grill_writes_decisions_at_once(project):
    has_all(skill(project, "grill"), "## decisions", "next `d` id", "at once")


# AC3
def test_grill_stop_rule(project):
    has_all(skill(project, "grill"), '"enough"', "open questions")


# AC4
def test_spec_template_ids_and_decisions(project):
    has_all(read(project, "specs/_template/spec.md"), "- [ ] ac1:", "## decisions", "d1:")


# AC5
def test_readme_freeze_rule(project):
    has_all(read(project, "specs/README.md"), "renumber", "frozen", "struck out", "never reused")


# AC6
def test_plan_grills_and_writes_draft(project):
    has_all(skill(project, "plan"), "grill", "continue", "status: draft")
    has_all(read(project, "specs/_template/plan.md"), "status: draft", "## decisions")


# AC7
def test_tasks_refuses_unapproved_plan(project):
    has_all(skill(project, "tasks"), "status: approved", "stop")


# AC8
def test_tasks_need_ac_ids(project):
    has_all(skill(project, "tasks"), "ac ids")
    has_all(read(project, "specs/_template/tasks.md"), "(ac1)")


# AC9
def test_commit_rules(project):
    has_all(read(project, "specs/README.md"), "## commits", "<spec id>: <task number> <summary>", "approved")
    for name in ("spec", "plan", "implement"):
        has_all(skill(project, name), "specs/readme.md", "commit")


# AC10
def test_implement_without_git(project):
    has_all(skill(project, "implement"), "not a git repo", "skip", "once", "git init")


# AC11
def test_grill_updates_glossary(project):
    has_all(skill(project, "grill"), "docs/glossary.md", "clash")


# AC12
def test_adr_three_part_test(project):
    for name in ("grill", "plan"):
        has_all(skill(project, name), "hard to reverse", "surprising", "trade-off")


# AC13
def test_grill_asks_before_creating(project):
    has_all(skill(project, "grill"), "ask", "before creating", "claude.md", "do not ask again")


# AC14
def test_glossary_and_adr_formats(project):
    has_all(read(project, "docs/glossary.md"), "_avoid_:")
    adr = read(project, "docs/decisions/README.md")
    has_all(adr, "status:", "date:", "1-3 sentences", "optional")
    assert "## context" not in adr


# AC15
def test_grill_credit_and_license(project):
    text = skill(project, "grill")
    assert "matt pocock" in text.strip().splitlines()[-1]
    has_all(read(project, ".claude/skills/grill/LICENSE-mattpocock-skills.md"), "mit license", "matt pocock")



# Spec 009: question marker. AC1, AC3
def test_grill_marks_each_question(project):
    has_all(skill(project, "grill"), "question marker `◈`", "`◈ 7.")


# Spec 009: AC2
def test_grill_marks_only_questions(project):
    has_all(skill(project, "grill"), "only questions get the marker")


# Spec 004 AC3: skills work at the minimal level, where most docs are missing
def test_skills_tolerate_missing_docs():
    minimal = level_files("minimal")
    for name in ("plan", "implement"):
        assert "if it exists" in minimal[f".claude/skills/{name}/SKILL.md"].read_text()


# Spec 009: AC5
def test_glossary_defines_question_marker():
    assert "**Question marker**:" in (REPO / "docs/glossary.md").read_text()


# --- Spec 012: git steps -------------------------------------------------------

BLANK = "_filled by the agent when first needed_"
SHARED = ("specs/README.md", "specs/_template/spec.md", "specs/_template/plan.md", "specs/_template/tasks.md")


def section(text: str, heading: str) -> str:
    """Body of one `## heading` section of lowercased markdown."""
    start = text.index(f"## {heading}\n")
    nxt = text.find("\n## ", start + 1)
    return text[start : nxt if nxt != -1 else len(text)]


@pytest.fixture(scope="module")
def git(project) -> str:
    return section(read(project, "specs/README.md"), "git")


# AC1
def test_spec_starts_with_start_step(project):
    text = skill(project, "spec")
    has_all(text, "start step", "specs/readme.md`, git")
    assert text.index("start step") < text.index("copy `specs/_template/`")


# AC2, AC10
def test_git_rules_keys_and_home(git):
    has_all(git, "branch", "finish", "push", "docs/conventions.md", "claude.md", "never create")


# AC3, AC10, AC9
def test_git_rules_blank_means_ask_then_save(git):
    has_all(git, BLANK, "no rule", "ask", "at once", "one line", "never ask again")


# AC3, AC4
def test_start_step_rules(git):
    has_all(git, "**start step**", "whether to branch", "name", "reuse")


# AC5
def test_git_steps_skip_without_git(git, project):
    has_all(git, "not a git repo", "skip both steps")
    has_all(section(read(project, "specs/README.md"), "commits"), "not a git repo")


# AC6
def test_implement_ends_with_finish_step(project):
    text = skill(project, "implement")
    has_all(text, "finish step", "specs/readme.md`, git")
    assert text.index("status: done") < text.index("finish step")
    last = text.strip().splitlines()[-1]
    assert "finish step" in last


# AC7
def test_finish_step_rules(git):
    has_all(git, "**finish step**", "merge locally", "push and open a pull request", "leave it")


# AC8
def test_push_needs_rule_or_ask(git):
    has_all(git, "push only if", "ask first")


# AC11
@pytest.mark.parametrize("rel", SHARED + tuple(f".claude/skills/{n}/SKILL.md" for n in ("spec", "plan", "tasks", "implement", "grill")))
def test_shared_files_ship_no_git_strategy(project, rel):
    text = read(project, rel)
    assert "never push" not in text
    assert "spec/nnn-slug" not in text


# AC12
def test_full_starter_git_blanks(project):
    git = section(read(project, "docs/conventions.md"), "git")
    for key in ("branch", "finish", "push"):
        assert f"- {key}: {BLANK}" in git
    assert "todo:" not in git
    has_all(git, "commit message references the spec id")


# AC12
def test_minimal_root_ships_no_git_section():
    text = level_files("minimal")["CLAUDE.md"].read_text().lower()
    assert "## git" not in text


# AC13
def test_bootstrap_asks_no_git_rules():
    text = (REPO / "BOOTSTRAP.md").read_text().lower()
    assert "first needed" not in text
    assert "finish step" not in text


# AC14
def test_this_repo_git_rules():
    git = section((REPO / "docs/conventions.md").read_text().lower(), "git")
    has_all(git, "- branch:", "spec/nnn-slug", "default branch", "dirty", "stop and ask",
            "- finish:", "merge commit", "merge nnn-slug: <title>", "safe delete",
            "- push:", "never", "commit message references the spec id")
    assert BLANK not in git
