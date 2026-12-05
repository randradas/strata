"""Levels and starters: what each level copies, its root file, version line and starter text."""

from __future__ import annotations

import re

import pytest

from conftest import LEVELS, REPO, level_files, manifest_rows, old_name_hits, rel, repo_files, ticked_paths

# What each level copies. Fixed when the CLI was dropped (010 AC5); change only with a spec.
SHARED = {
    "docs/product.md",
    ".claude/skills/grill/SKILL.md",
    ".claude/skills/grill/LICENSE-mattpocock-skills.md",
    ".claude/skills/implement/SKILL.md",
    ".claude/skills/plan/SKILL.md",
    ".claude/skills/spec/SKILL.md",
    ".claude/skills/tasks/SKILL.md",
    "specs/README.md",
    "specs/_template/plan.md",
    "specs/_template/spec.md",
    "specs/_template/tasks.md",
    "CLAUDE.md",
}
LEVEL_SETS = {
    "minimal": SHARED,
    "full": SHARED | {
        "docs/README.md",
        "docs/architecture.md",
        "docs/conventions.md",
        "docs/decisions/README.md",
        "docs/glossary.md",
    },
}


def starter_files() -> list:
    return [p for p in repo_files() if rel(p).startswith(("templates/", "specs/_template/"))]


# --- what each level copies ---------------------------------------------------

# 010 AC5
@pytest.mark.parametrize("level", LEVELS)
def test_level_file_sets(level):
    assert set(level_files(level)) == LEVEL_SETS[level]


# 010 AC4
@pytest.mark.parametrize("level", LEVELS)
def test_one_root_file_per_level(level):
    roots = [src for src, dst, levels in manifest_rows() if dst == "CLAUDE.md" and level in levels]
    assert len(roots) == 1 and roots[0].startswith("templates/")


# 010 AC4
def test_starter_only_files_live_in_templates():
    # Files that exist only as starters come from templates/, not from this repo's own filled docs.
    for src, dst, _ in manifest_rows():
        if src.startswith("docs/") or src == "CLAUDE.md":
            pytest.fail(f"{src} is this repo's own doc, not a starter")


# 010 AC16
@pytest.mark.parametrize("level", LEVELS)
def test_level_root_links_only_its_files(level):
    files = level_files(level)
    root = files["CLAUDE.md"].read_text()
    paths = ticked_paths(root)
    assert paths, "expected the root file to link some docs"

    def present(p: str) -> bool:
        p = p.rstrip("/")
        return p in files or any(f.startswith(p + "/") for f in files)

    assert [p for p in paths if not present(p)] == []


# --- starter text ---------------------------------------------------------------

# 010 AC6
def test_starters_have_no_tool_placeholders():
    holes = [rel(p) for p in starter_files() if "{{" in p.read_text()]
    assert holes == []


# 006 AC4
@pytest.mark.parametrize("level", LEVELS)
def test_starters_never_name_sdd(level):
    assert old_name_hits(list(level_files(level).values())) == []


# --- version ----------------------------------------------------------------------

# 010 AC8
def test_version_file():
    text = (REPO / "VERSION").read_text().strip()
    assert re.fullmatch(r"\d+\.\d+\.\d+", text)


# 010 AC7
@pytest.mark.parametrize("level", LEVELS)
def test_root_file_names_version(level):
    version = (REPO / "VERSION").read_text().strip()
    first = level_files(level)["CLAUDE.md"].read_text().splitlines()[0]
    assert first == f"<!-- strata {version} -->"
