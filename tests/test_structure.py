"""Repo structure: links, manifest, one copy of shared files, no CLI leftovers, and the checks themselves."""

from __future__ import annotations

import ast
import re
from collections import Counter
from pathlib import Path

import pytest

from conftest import (
    MANIFEST,
    REPO,
    is_history,
    live_markdown,
    manifest_rows,
    markdown_links,
    rel,
    repo_files,
    ticked_paths,
)

TESTS = REPO / "tests"


def check_files() -> list[Path]:
    return sorted(TESTS.glob("*.py"))


def module_defs(path: Path) -> list[ast.AST]:
    return list(ast.parse(path.read_text()).body)


STALE_CLI = [
    "strata init", "strata spec", "strata profiles", "spec new", "spec list",
    "uvx", "uv tool", "strata_sdd", ".strata.toml", "--profile", "dot-",
]


# --- links -------------------------------------------------------------------

# 010 AC16
@pytest.mark.parametrize("path", live_markdown(), ids=rel)
def test_markdown_links_resolve(path):
    text = path.read_text()
    missing = [t for t in markdown_links(text) if not (path.parent / t).exists()]
    assert missing == []


# 010 AC16
@pytest.mark.parametrize("map_file", ["CLAUDE.md", "docs/README.md"])
def test_repo_map_paths_resolve(map_file):
    path = REPO / map_file
    paths = ticked_paths(path.read_text())
    missing = [p for p in paths if not ((REPO / p).exists() or (path.parent / p).exists())]
    assert missing == []


# --- manifest ----------------------------------------------------------------

# 010 AC4
def test_manifest_lists_rows():
    assert MANIFEST.exists()
    assert manifest_rows(), "manifest table has no rows"


# 010 AC4
def test_manifest_sources_exist():
    missing = [src for src, _, _ in manifest_rows() if not (REPO / src).exists()]
    assert missing == []


# --- one copy ----------------------------------------------------------------

# 010 AC2
def test_one_copy_of_each_skill():
    skills = [p for p in repo_files() if p.name == "SKILL.md"]
    names = Counter(p.parent.name for p in skills)
    assert [n for n, c in names.items() if c > 1] == []
    assert all(rel(p).startswith(".claude/skills/") for p in skills)


# 010 AC2
def test_one_copy_of_spec_templates():
    copies = [rel(p) for p in repo_files() if p.parent.name == "_template"]
    assert sorted(copies) == ["specs/_template/plan.md", "specs/_template/spec.md", "specs/_template/tasks.md"]


# --- no CLI ------------------------------------------------------------------

def _stale_lines(path):
    for n, line in enumerate(path.read_text().splitlines(), 1):
        if rel(path) == "docs/friction.md" and line.startswith("|"):
            continue  # friction rows are dated records, like specs
        for word in STALE_CLI:
            if word in line:
                yield f"{rel(path)}:{n}: {word}"


# 010 AC1
def test_no_stale_cli_text():
    files = live_markdown() + [REPO / "pyproject.toml"]
    hits = [hit for p in files if p.exists() and not is_history(p) for hit in _stale_lines(p)]
    assert hits == []


# 010 AC1
def test_no_cli_code():
    assert not (REPO / "src").exists()
    py = (REPO / "pyproject.toml").read_text()
    assert "[project.scripts]" not in py and "build-system" not in py


# 010 AC7
def test_no_project_config_file():
    assert not (REPO / ".strata.toml").exists()
    assert not any("strata.toml" in dst for _, dst, _ in manifest_rows())


# 013 AC5
def test_no_build_leftovers_in_dev_config():
    assert "dist/" not in (REPO / ".gitignore").read_text().splitlines()
    assert "requires-python" in (REPO / "pyproject.toml").read_text()


# --- the checks themselves -----------------------------------------------------

# 013 AC7
def test_history_rule_lives_in_conftest():
    others = [
        p.name for p in check_files() if p.name != "conftest.py"
        for node in module_defs(p)
        if isinstance(node, ast.Assign) and any(getattr(t, "id", "") == "HISTORY" for t in node.targets)
    ]
    assert others == []


# 013 AC7
def test_history_covers_all_specs_and_adrs():
    history = [
        p for p in repo_files(".md")
        if re.match(r"specs/\d{3}-[^/]+/", p.relative_to(REPO).as_posix())
        or re.match(r"docs/decisions/\d{4}-[^/]+\.md$", p.relative_to(REPO).as_posix())
    ]
    assert history and all(is_history(p) for p in history)
    assert not is_history(REPO / "docs/decisions/README.md")
    assert not is_history(REPO / "specs/README.md")


# 013 AC6
def test_helpers_defined_once():
    names = Counter(
        node.name for p in check_files() for node in module_defs(p)
        if isinstance(node, ast.FunctionDef) and not node.name.startswith("test_")
    )
    assert [n for n, c in names.items() if c > 1] == []


# 013 AC9
def test_no_names_from_the_dropped_cli():
    hits = []
    for p in check_files():
        for node in ast.walk(ast.parse(p.read_text())):
            name = getattr(node, "name", None) or getattr(node, "id", None)
            if isinstance(name, str) and re.search(r"old_cli|old_sets", name, re.I):
                hits.append(f"{p.name}: {name}")
    assert sorted(set(hits)) == []


ORIGIN = re.compile(r"^# \d{3} (AC|D)\d+")


# 013 AC6
@pytest.mark.parametrize("path", [p for p in check_files() if p.name != "conftest.py"], ids=lambda p: p.name)
def test_every_check_names_its_origin(path):
    lines = path.read_text().splitlines()
    missing = []
    for node in module_defs(path):
        if isinstance(node, ast.FunctionDef) and node.name.startswith("test_"):
            first = min([node.lineno] + [d.lineno for d in node.decorator_list])
            above = lines[first - 2] if first >= 2 else ""
            if not ORIGIN.match(above):
                missing.append(node.name)
    assert missing == []
