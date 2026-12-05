"""Shared helpers for this repo's markdown checks (spec 010, D21). Dev-only; adopters never run these."""

from __future__ import annotations

import re
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent

# Trial harness and its practice-repo fixture are not pytest tests (spec 011, D24).
collect_ignore_glob = ["trials/*"]
MANIFEST = REPO / "templates/README.md"
LEVELS = ("minimal", "full")

SKIP_DIRS = {".git", ".venv", ".pytest_cache", "__pycache__", "tests"}

# History: records of the past, never rewritten (spec D5). Excluded from link and stale-text checks.
HISTORY = [
    re.compile(r"specs/\d{3}-[^/]+/"),  # spec folders are records; they quote old and banned words
    re.compile(r"docs/decisions/000[1-4]-[^/]+\.md$"),
]


def rel(path: Path) -> str:
    return path.relative_to(REPO).as_posix()


def repo_files(suffix: str | None = None) -> list[Path]:
    out = []
    for p in sorted(REPO.rglob("*")):
        parts = p.relative_to(REPO).parts
        if not p.is_file() or any(part in SKIP_DIRS for part in parts):
            continue
        if suffix is None or p.suffix == suffix:
            out.append(p)
    return out


def is_history(path: Path) -> bool:
    r = rel(path)
    return any(h.search(r) for h in HISTORY)


def live_markdown() -> list[Path]:
    return [p for p in repo_files(".md") if not is_history(p)]


# --- manifest ---------------------------------------------------------------

_ROW = re.compile(r"^\|\s*`([^`]+)`\s*\|\s*`([^`]+)`\s*\|([^|]*)\|([^|]*)\|\s*$")


def manifest_rows() -> list[tuple[str, str, set[str]]]:
    """Rows of the manifest table: (source, destination, levels). Paths are repo-relative."""
    rows = []
    for line in MANIFEST.read_text().splitlines():
        m = _ROW.match(line)
        if m:
            src, dst, minimal, full = (g.strip() for g in m.groups())
            levels = {lvl for lvl, cell in zip(LEVELS, (minimal, full)) if cell.lower() == "yes"}
            rows.append((src, dst, levels))
    return rows


def level_files(level: str) -> dict[str, Path]:
    """Destination path in the adopter's repo -> source file in this repo, for one level."""
    out: dict[str, Path] = {}
    for src, dst, levels in manifest_rows():
        if level not in levels:
            continue
        source = REPO / src
        if source.is_dir():
            for f in sorted(source.rglob("*")):
                if f.is_file() and "__pycache__" not in f.parts:
                    out[(Path(dst) / f.relative_to(source)).as_posix()] = f
        else:
            out[dst] = source
    return out


# --- links ------------------------------------------------------------------

_MD_LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
_TICK = re.compile(r"`([^`\s]+)`")


def markdown_links(text: str) -> list[str]:
    out = []
    for target in _MD_LINK.findall(text):
        if re.match(r"^[a-z]+:", target) or target.startswith("#"):
            continue
        out.append(target.split("#", 1)[0])
    return [t for t in out if t]


def ticked_paths(text: str) -> list[str]:
    """Backticked repo-style paths in a map file: contain '/', not absolute, no placeholders."""
    return [
        t for t in _TICK.findall(text)
        if "/" in t and not t.startswith("/") and not re.search(r"NNN|[<>*{]", t)
    ]


# --- tables -----------------------------------------------------------------

def table_row(text: str, needle: str) -> str:
    """First table row containing needle (case-insensitive)."""
    for line in text.splitlines():
        if line.startswith("|") and needle.lower() in line.lower():
            return line
    raise AssertionError(f"no row with {needle!r}")


def row_spec(text: str, needle: str) -> str:
    """Last cell of the first table row containing needle."""
    return table_row(text, needle).rstrip().rstrip("|").rsplit("|", 1)[1].strip()
