"""Spec 006: the name is `strata`; `sdd` survives only as history and as the method "SDD"."""

from pathlib import Path

import pytest

from conftest import OLD_NAME, REPO, old_name_hits

TAGLINE = "strata: layered specs and context for AI coding agents."

# AC2: tagline (spec 010: README instead of package metadata)
def test_readme_tagline():
    assert TAGLINE in (REPO / "README.md").read_text()


# AC6: repo process files, skipping history (D10, D11)
HISTORY = {
    "docs/decisions/0001-self-host-with-sdd.md",
    "docs/decisions/0002-layered-templates-for-profiles.md",
}


def repo_process_files() -> list[Path]:
    files = [REPO / "CLAUDE.md", REPO / "README.md", REPO / "pyproject.toml"]
    files += sorted((REPO / "docs").rglob("*.md"))
    files += sorted((REPO / ".claude").rglob("*.md"))
    files += sorted((REPO / "specs/_template").glob("*.md")) + [REPO / "specs/README.md"]
    files += sorted((REPO / "templates").rglob("*.md"))
    return [
        f for f in files
        if f.relative_to(REPO).as_posix() not in HISTORY and f.name != "friction.md"
    ]


def test_repo_process_files_never_name_sdd():
    assert old_name_hits(repo_process_files()) == []


def test_friction_candidates_use_new_name():
    text = (REPO / "docs/friction.md").read_text()
    candidates = text[text.index("## Spec candidates"):]
    assert not OLD_NAME.search(candidates)


def test_glossary_defines_method_and_tool():
    text = (REPO / "docs/glossary.md").read_text()
    assert "**SDD**:" in text and "**strata**:" in text
