"""Text checks for spec 011: the bootstrap guide says each rule (plan D25).

These prove the rules are written down. The trial script (tests/trials/) proves an agent follows them.
"""

from __future__ import annotations

import re

import pytest

from conftest import REPO, manifest_rows, row_spec, table_row

GUIDE = REPO / "BOOTSTRAP.md"
PROMPT_URL = "https://raw.githubusercontent.com/randradas/strata/main/BOOTSTRAP.md"
STEPS = [
    "preflight", "inspect", "report and choose a level", "fetch", "interview",
    "show the plan", "write", "commit", "clean up",
]


def guide() -> str:
    return GUIDE.read_text()


def low() -> str:
    return " ".join(guide().lower().split())


def has_all(text: str, *phrases: str) -> None:
    assert [p for p in phrases if p.lower() not in text] == []


# --- shape (AC4, AC15, D18, D22) --------------------------------------------

def test_guide_exists_and_is_short():
    assert len(guide().splitlines()) <= 150


def test_steps_in_order():
    headings = [h.lower() for h in re.findall(r"^## \d+\. (.+)$", guide(), flags=re.M)]
    assert headings == STEPS


def test_inspect_and_report_before_any_write():
    text = low()
    assert "do not write any file before step 6" in text
    assert text.index("## 2. inspect") < text.index("## 7. write")


def test_works_best_in_claude_code():
    text = low()
    assert "works best in claude code" in text
    assert "claude code only" not in text


def test_guide_not_shipped():
    assert not any("BOOTSTRAP" in src or "BOOTSTRAP" in dst for src, dst, _ in manifest_rows())


def test_only_link_is_the_manifest():
    links = re.findall(r"\]\(([^)]+)\)", guide())
    assert links == [] or all("templates/README.md" in t for t in links)


# --- inputs (AC2, D16, D17, D24) ---------------------------------------------

def test_source_override_and_default():
    has_all(low(), "source", "https://github.com/randradas/strata", "use the source the user gave")


def test_fetch_to_temp_and_clean_up():
    has_all(low(), "temporary folder outside the repo", "git clone --depth 1", "archive", "delete the temporary folder")


def test_answers_up_front():
    has_all(low(), "answers up front", "do not ask")


def test_manifest_drives_the_copy():
    has_all(low(), "templates/readme.md", "manifest")


# --- rules (AC6-AC12) ---------------------------------------------------------

def test_never_overwrite_and_merge():
    has_all(low(), "never overwrite", "propose a merge", "every existing line")


def test_folder_taken():
    has_all(low(), "used for something else", "ask for another folder", "fix the links")


def test_only_other_agent_file():
    has_all(low(), "agents.md", "ask the user where strata's rules go")


def test_drafting_never_invents():
    has_all(low(), "what the code shows", "todo:", "never invent")


def test_interview_rules():
    has_all(low(), "one round", "◈", "recommended answer", '"yes" accepts')


def test_plan_gate():
    has_all(low(), "wait for", '"yes"', "exact text")


def test_footprint_sentence():
    has_all(low(), "for your team:", "only markdown", "no code, build, ci", "bind ai agents, not people")


def test_git_rules():
    has_all(low(), "new branch", "one commit", "never push", "not a git repo", "say so once", "commit or stash")


def test_stop_on_existing_version_line():
    has_all(low(), "<!-- strata", "upgrades are not supported yet", "stop")


def test_version_line_first():
    has_all(low(), "version line", "first line")


# --- README (AC1, spec D14) ---------------------------------------------------

def test_readme_prompt_first():
    text = (REPO / "README.md").read_text()
    adopt = text.split("## Adopt", 1)[1].split("\n## ", 1)[0]
    assert PROMPT_URL in adopt
    assert adopt.index(PROMPT_URL) < adopt.index("](templates/README.md)")
    assert "asks you" in adopt.lower()


# --- glossary (AC16) ----------------------------------------------------------

def test_glossary_terms():
    text = (REPO / "docs/glossary.md").read_text()
    assert "**Level**:" in text and "**Bootstrap guide**:" in text


# --- friction log (AC17) ------------------------------------------------------

@pytest.mark.parametrize("needle,spec", [
    ("`spec new` assumes a new feature", "011 (adoption only)"),
    ("Reverse specs / ", "-"),
    ("Upgrade strata", "-"),
    ("Record existing decisions", "-"),
])
def test_friction_rows(needle, spec):
    assert row_spec((REPO / "docs/friction.md").read_text(), needle) == spec


def test_reverse_specs_wait_for_levels():
    text = (REPO / "docs/friction.md").read_text()
    assert "levels redesign" in table_row(text, "Reverse specs / ").lower()
    assert "reverse specs" in table_row(text, "Levels redesign").lower()


# --- after the first trial (plan D28, D29) ------------------------------------

def test_skills_copied_in_one_command():
    has_all(low(), "skills folder with one shell command", "approves the protected `.claude/` folder once")


def test_skills_follow_moved_docs_folder():
    has_all(low(), "if the docs folder moved", "update `docs/` paths inside them")
