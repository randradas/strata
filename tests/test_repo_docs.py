"""This repo's own docs: README, root agent file, ADRs, glossary, friction log prose, git rules."""

from __future__ import annotations

import re
from pathlib import Path

import pytest

from conftest import OLD_NAME, REPO, flat, has_all, is_history, live_markdown, old_name_hits, read, rel, section

TAGLINE = "strata: layered specs and context for AI coding agents."
BLANK = "_filled by the agent when first needed_"


# --- README and wording -------------------------------------------------------------

# 006 AC2
def test_readme_tagline():
    assert TAGLINE in read("README.md")


# 010 AC9
def test_readme_adoption():
    text = read("README.md")
    low = text.lower()
    assert "](templates/README.md)" in text
    assert "minimal" in low and "full" in low
    assert "no cli" in low
    assert "bootstrap.md" in low  # spec 011 replaced "guide coming" with the guide itself
    assert "assets/logo/strata-lockup-on-light.svg" in text
    assert "## License" in text


# 010 AC10
@pytest.mark.parametrize("path", ["README.md", "CLAUDE.md", "docs/product.md"])
def test_methodology_tuned_for_claude_code(path):
    low = read(path).lower()
    assert "skills pack" in low
    assert "tuned for claude code" in low


# 010 AC10
def test_never_claude_code_only():
    hits = [rel(p) for p in live_markdown() if "claude code only" in p.read_text().lower()]
    assert hits == []


# --- old name ----------------------------------------------------------------------

def repo_process_files() -> list[Path]:
    files = [REPO / "CLAUDE.md", REPO / "README.md", REPO / "pyproject.toml"]
    files += sorted((REPO / "docs").rglob("*.md"))
    files += sorted((REPO / ".claude").rglob("*.md"))
    files += sorted((REPO / "specs/_template").glob("*.md")) + [REPO / "specs/README.md"]
    files += sorted((REPO / "templates").rglob("*.md"))
    return [f for f in files if not is_history(f) and f.name != "friction.md"]


# 006 AC6
def test_repo_process_files_never_name_sdd():
    assert old_name_hits(repo_process_files()) == []


# --- ADRs (history: safe to pin) -----------------------------------------------------

# 010 AC11
def test_adr_0004_records_drop():
    text = read("docs/decisions/0004-drop-cli.md")
    assert "Status: accepted" in text
    assert "## When code could return" in text
    tail = text.split("## When code could return", 1)[1].lower()
    assert "doc health check" in tail.splitlines()[2]


# 010 AC12
def test_adr_0002_superseded():
    assert "Status: superseded by 0004" in read("docs/decisions/0002-layered-templates-for-profiles.md")


# --- glossary (presence only, 013 D11) -------------------------------------------------

# 006 AC6, 009 AC5, 010 AC14, 011 AC16, 014 AC11
@pytest.mark.parametrize("term", [
    "SDD", "strata", "Starter template", "Target project", "Repo process files",
    "Question marker", "Level", "Bootstrap guide", "Git start", "Git finish",
])
def test_glossary_defines_term(term):
    assert f"\n**{term}**:\n" in read("docs/glossary.md")


# --- license note -----------------------------------------------------------------------

# 010 AC15
def test_license_note_covers_copied_files():
    low = read("LICENSE-GENERATED.md").lower()
    assert "starter templates" in low and "skills" in low
    assert "strata writes" not in low
    assert "license-mattpocock-skills.md" in low and "grill" in low


# --- this repo's git rules ------------------------------------------------------------------

# 012 AC14
def test_this_repo_git_rules():
    git = section(read("docs/conventions.md").lower(), "git")
    has_all(git, "- branch:", "spec/nnn-slug", "default branch", "dirty", "stop and ask",
            "- finish:", "merge commit", "merge nnn-slug: <title>", "safe delete",
            "- push:", "never", "commit message references the spec id")
    assert BLANK not in git


# --- agent trial rule: one home (013 D15) -----------------------------------------------------

# 013 AC1
def test_trial_triggers_live_in_conventions():
    checks = flat(section(read("docs/conventions.md").lower(), "checks"))
    has_all(checks, "agent trial", "bootstrap.md", "manifest", "starter", "skill or spec template edits need no trial")


# 013 AC1
def test_root_file_points_to_trial_rule():
    lines = [ln for ln in read("CLAUDE.md").splitlines() if "agent trial" in ln.lower()]
    assert len(lines) == 1
    assert "docs/conventions.md" in lines[0]
    assert "BOOTSTRAP" not in lines[0] and "manifest" not in lines[0].lower() and "starter" not in lines[0].lower()


# --- commit example (013 D1) ---------------------------------------------------------------

# 013 AC2
def test_commit_examples_match_shared_format():
    examples = re.findall(r"`(\d{3}-[\w-]+: [^`]+)`", read("docs/conventions.md"))
    assert examples
    bad = [e for e in examples if not re.fullmatch(r"\d{3}-[\w-]+: (T\d+ .+|approve (spec|plan))", e)]
    assert bad == []


# --- friction log prose (013 D7) -----------------------------------------------------------------

# 013 AC3
def test_friction_prose_never_names_sdd():
    text = read("docs/friction.md")
    prose = [ln for ln in text.splitlines() if not ln.startswith("|")]
    assert [ln for ln in prose if OLD_NAME.search(ln)] == []


# --- CI (013 D14) -----------------------------------------------------------------------------------

# 013 AC10
def test_ci_runs_fast_checks():
    ci = read(".github/workflows/checks.yml")
    has_all(ci.lower(), "push", "pull_request", "main", "astral-sh/setup-uv", "uv run pytest")
    assert "bootstrap_trial" not in ci


# 013 AC10
def test_readme_shows_ci_badge():
    head = read("README.md").split("\n## ", 1)[0]
    assert "actions/workflows/checks.yml/badge.svg" in head
