"""Repo structure: links, manifest, one copy of shared files, no CLI leftovers, and the checks themselves."""

from __future__ import annotations

import ast
import re
from collections import Counter
from pathlib import Path

import pytest

from conftest import REPO, is_history, repo_files

TESTS = REPO / "tests"


def check_files() -> list[Path]:
    return sorted(TESTS.glob("*.py"))


def module_defs(path: Path) -> list[ast.AST]:
    return list(ast.parse(path.read_text()).body)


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
def test_no_names_from_the_old_cli():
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
