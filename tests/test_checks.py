"""Structure checks on this repo's markdown (spec 010, D21)."""

from __future__ import annotations

import re
from collections import Counter

import pytest

from conftest import (
    LEVELS,
    MANIFEST,
    REPO,
    is_history,
    level_files,
    live_markdown,
    manifest_rows,
    markdown_links,
    rel,
    repo_files,
    ticked_paths,
)

# Old per-level file sets from the CLI (spec 004), minus the dropped config file (D19).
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
OLD_SETS = {
    "minimal": SHARED,
    "full": SHARED | {
        "docs/README.md",
        "docs/architecture.md",
        "docs/conventions.md",
        "docs/decisions/README.md",
        "docs/glossary.md",
    },
}

STALE_CLI = [
    "strata init", "strata spec", "strata profiles", "spec new", "spec list",
    "uvx", "uv tool", "strata_sdd", ".strata.toml", "--profile", "dot-",
]


def starter_files() -> list:
    return [p for p in repo_files() if rel(p).startswith(("templates/", "specs/_template/"))]


# --- manifest and levels (AC4, AC5) ------------------------------------------

def test_manifest_lists_rows():
    assert MANIFEST.exists()
    assert manifest_rows(), "manifest table has no rows"


def test_manifest_sources_exist():
    missing = [src for src, _, _ in manifest_rows() if not (REPO / src).exists()]
    assert missing == []


@pytest.mark.parametrize("level", LEVELS)
def test_one_root_file_per_level(level):
    roots = [src for src, dst, levels in manifest_rows() if dst == "CLAUDE.md" and level in levels]
    assert len(roots) == 1 and roots[0].startswith("templates/")


@pytest.mark.parametrize("level", LEVELS)
def test_level_file_sets_match_old_cli(level):
    assert set(level_files(level)) == OLD_SETS[level]


def test_starter_only_files_live_in_templates():
    # Files that exist only as starters come from templates/, not from this repo's own filled docs.
    for src, dst, _ in manifest_rows():
        if src.startswith("docs/") or src == "CLAUDE.md":
            pytest.fail(f"{src} is this repo's own doc, not a starter")


# --- links (AC16) ------------------------------------------------------------

@pytest.mark.parametrize("path", live_markdown(), ids=rel)
def test_markdown_links_resolve(path):
    text = path.read_text()
    missing = [t for t in markdown_links(text) if not (path.parent / t).exists()]
    assert missing == []


@pytest.mark.parametrize("map_file", ["CLAUDE.md", "docs/README.md"])
def test_repo_map_paths_resolve(map_file):
    path = REPO / map_file
    paths = ticked_paths(path.read_text())
    missing = [p for p in paths if not ((REPO / p).exists() or (path.parent / p).exists())]
    assert missing == []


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


# --- starters (AC6, AC7, AC8) ------------------------------------------------

def test_starters_have_no_tool_placeholders():
    holes = [rel(p) for p in starter_files() if "{{" in p.read_text()]
    assert holes == []


def test_version_file():
    text = (REPO / "VERSION").read_text().strip()
    assert re.fullmatch(r"\d+\.\d+\.\d+", text)


@pytest.mark.parametrize("level", LEVELS)
def test_root_file_names_version(level):
    version = (REPO / "VERSION").read_text().strip()
    first = level_files(level)["CLAUDE.md"].read_text().splitlines()[0]
    assert first == f"<!-- strata {version} -->"


def test_no_project_config_file():
    assert not (REPO / ".strata.toml").exists()
    assert not any("strata.toml" in dst for _, dst, _ in manifest_rows())


# --- one copy (AC2) ----------------------------------------------------------

def test_one_copy_of_each_skill():
    skills = [p for p in repo_files() if p.name == "SKILL.md"]
    names = Counter(p.parent.name for p in skills)
    assert [n for n, c in names.items() if c > 1] == []
    assert all(rel(p).startswith(".claude/skills/") for p in skills)


def test_one_copy_of_spec_templates():
    copies = [rel(p) for p in repo_files() if p.parent.name == "_template"]
    assert sorted(copies) == ["specs/_template/plan.md", "specs/_template/spec.md", "specs/_template/tasks.md"]


# --- skills stay generic (AC3) ----------------------------------------------

@pytest.mark.parametrize("path", sorted((REPO / ".claude/skills").glob("*/SKILL.md")), ids=lambda p: p.parent.name)
def test_skills_are_generic(path):
    text = path.read_text().lower()
    found = [w for w in ("strata ", "friction", "push", "branch") if w in text]
    assert found == []


# --- no stale CLI text (AC1) -------------------------------------------------

def _stale_lines(path):
    for n, line in enumerate(path.read_text().splitlines(), 1):
        if rel(path) == "docs/friction.md" and line.startswith("|"):
            continue  # friction rows are dated records, like specs
        for word in STALE_CLI:
            if word in line:
                yield f"{rel(path)}:{n}: {word}"


def test_no_stale_cli_text():
    files = live_markdown() + [REPO / "pyproject.toml"]
    hits = [hit for p in files if p.exists() and not is_history(p) for hit in _stale_lines(p)]
    assert hits == []


def test_no_cli_code():
    assert not (REPO / "src").exists()
    py = (REPO / "pyproject.toml").read_text()
    assert "[project.scripts]" not in py and "build-system" not in py
