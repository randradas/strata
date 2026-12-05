"""Content checks on this repo's docs for spec 010 (README, wording, ADRs, friction log, glossary, license)."""

from __future__ import annotations

import re

import pytest

from conftest import REPO, live_markdown, rel


def read(path: str) -> str:
    return (REPO / path).read_text()


def row_spec(text: str, needle: str) -> str:
    """Last cell of the first table row containing needle."""
    for line in text.splitlines():
        if line.startswith("|") and needle.lower() in line.lower():
            return line.rstrip().rstrip("|").rsplit("|", 1)[1].strip()
    raise AssertionError(f"no row with {needle!r}")


# --- README (AC9) ------------------------------------------------------------

def test_readme_interim_adoption():
    text = read("README.md")
    low = text.lower()
    assert "](templates/README.md)" in text
    assert "minimal" in low and "full" in low
    assert "no cli" in low
    assert "coming" in low and "agent" in low
    assert "assets/logo/strata-lockup-on-light.svg" in text
    assert "## License" in text


# --- wording (AC10) ----------------------------------------------------------

@pytest.mark.parametrize("path", ["README.md", "CLAUDE.md", "docs/product.md"])
def test_methodology_tuned_for_claude_code(path):
    low = read(path).lower()
    assert "skills pack" in low
    assert "tuned for claude code" in low


def test_never_claude_code_only():
    hits = [rel(p) for p in live_markdown() if "claude code only" in p.read_text().lower()]
    assert hits == []


# --- ADRs (AC11) -------------------------------------------------------------

def test_adr_0004_records_drop():
    text = read("docs/decisions/0004-drop-cli.md")
    assert "Status: accepted" in text
    assert "## When code could return" in text
    tail = text.split("## When code could return", 1)[1].lower()
    assert "doc health check" in tail.splitlines()[2]


def test_adr_0002_superseded():
    assert "Status: superseded by 0004" in read("docs/decisions/0002-layered-templates-for-profiles.md")


# --- friction log (AC13) -----------------------------------------------------

@pytest.mark.parametrize("needle,spec", [
    ("Publish to PyPI", "dropped by 010"),
    ("`strata check`", "dropped by 010"),
    ("Reverse specs", "011"),
    ("`spec new` assumes a new feature", "011"),
    ("Doc health check", "-"),
    ("Levels redesign", "-"),
    ("Other agents", "-"),
])
def test_friction_rows(needle, spec):
    assert row_spec(read("docs/friction.md"), needle) == spec


# --- glossary (AC14) ---------------------------------------------------------

def test_glossary_terms():
    text = read("docs/glossary.md")
    assert re.search(r"\*\*strata\*\*:\n.*methodology plus skills pack", text)
    assert "**Starter template**:" in text
    assert "**Shipped template**" not in text
    assert re.search(r"\*\*Target project\*\*:\nA repo adopting strata\.", text)
    assert "**Repo process files**:" in text


# --- license note (AC15) -----------------------------------------------------

def test_license_note_covers_copied_files():
    low = read("LICENSE-GENERATED.md").lower()
    assert "starter templates" in low and "skills" in low
    assert "strata writes" not in low
    assert "license-mattpocock-skills.md" in low and "grill" in low
