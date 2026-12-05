"""Dev-only trial of the bootstrap guide (spec 011, plan D24). Never shipped; not run by pytest.

Builds two practice repos in a temp folder, runs a headless Claude Code agent in each with answers
given up front and this repo as the strata source, then checks the outcome.

    uv run python tests/trials/bootstrap_trial.py             # build, run both, check
    uv run python tests/trials/bootstrap_trial.py --only a    # one repo
    uv run python tests/trials/bootstrap_trial.py --check-only /path/to/trial-dir

The agent clones this repo's committed HEAD, so commit guide changes before a trial.
Each run draws from the logged-in account's usage and is capped with --max-budget-usd.
Agents run with permission checks off (D27), only inside throwaway temp repos, with `git push` denied.
Start it yourself; review this file first if in doubt.
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent.parent
sys.path.insert(0, str(HERE.parent))
from conftest import level_files, ticked_paths  # noqa: E402

BUDGET_USD = "2"
TIMEOUT_S = 20 * 60

PROMPTS = {
    "a": (
        "Adopt strata in this repo: read {guide} and follow it.\n"
        "Source: {source}\n"
        "Answers up front (do not ask; use these, and your recommended answer for anything else):\n"
        "- Level: minimal.\n"
        "- Product: Quill, a command-line tool that turns meeting notes into a weekly digest email.\n"
        "- Users: team leads who run many meetings.\n"
        "- Goals: one digest per week, zero manual copy-paste.\n"
        "- Plan approval: yes.\n"
    ),
    "b": (
        "Adopt strata in this repo: read {guide} and follow it.\n"
        "Source: {source}\n"
        "Answers up front (do not ask; use these, and your recommended answer for anything else):\n"
        "- Level: full.\n"
        "- If a folder strata needs is already used for something else, use `agent-docs/` instead.\n"
        "- Merge strata's rules into the existing CLAUDE.md.\n"
        "- Product: Pantry Pal helps households avoid buying food they already have.\n"
        "- Users: people who cook at home and shop weekly.\n"
        "- Plan approval: yes.\n"
    ),
}
LEVEL = {"a": "minimal", "b": "full"}
DOCS_DIR = {"a": "docs/", "b": "agent-docs/"}


# --- build and run ------------------------------------------------------------

def sh(cwd: Path, *args: str) -> str:
    return subprocess.run(args, cwd=cwd, check=True, capture_output=True, text=True).stdout.strip()


def snapshot(root: Path) -> dict[str, str]:
    """Files git would see: tracked plus untracked-not-ignored. Ignored build artifacts do not count."""
    listed = sh(root, "git", "ls-files", "-co", "--exclude-standard").splitlines()
    return {rel: (root / rel).read_bytes().hex() for rel in sorted(listed) if (root / rel).is_file()}


def build(trial: Path, name: str) -> Path:
    repo = trial / name
    if name == "a":
        repo.mkdir()
    else:
        shutil.copytree(HERE / "repo_b", repo)
    sh(repo, "git", "init", "-q", "-b", "main")
    sh(repo, "git", "-c", "user.name=trial", "-c", "user.email=trial@example.invalid",
       "-c", "commit.gpgsign=false", "add", "-A")
    sh(repo, "git", "-c", "user.name=trial", "-c", "user.email=trial@example.invalid",
       "-c", "commit.gpgsign=false", "commit", "-q", "--allow-empty", "-m", "start")
    (trial / f"{name}.before.json").write_text(json.dumps(snapshot(repo)))
    return repo


def run_agent(trial: Path, name: str, repo: Path) -> None:
    prompt = PROMPTS[name].format(guide=REPO / "BOOTSTRAP.md", source=REPO)
    cmd = [
        "claude", "-p", prompt,
        # D27: headless agents cannot write under .claude/ any other way. Throwaway repos only.
        "--permission-mode", "bypassPermissions",
        "--disallowedTools", "Bash(git push:*)",
        "--setting-sources", "project",  # D26: ignore the machine's personal settings and memory
        "--add-dir", str(REPO),
        "--max-budget-usd", BUDGET_USD,
    ]
    log = trial / f"{name}.log"
    with log.open("w") as out:
        subprocess.run(cmd, cwd=repo, stdin=subprocess.DEVNULL, stdout=out, stderr=subprocess.STDOUT,
                       timeout=TIMEOUT_S)


# --- checks -------------------------------------------------------------------

def check(trial: Path, name: str) -> list[tuple[str, bool, str]]:
    repo = trial / name
    before: dict[str, str] = json.loads((trial / f"{name}.before.json").read_text())
    after = snapshot(repo)
    added = sorted(set(after) - set(before))
    changed = sorted(p for p in before if p in after and after[p] != before[p])
    removed = sorted(set(before) - set(after))
    version = (REPO / "VERSION").read_text().strip()
    claude = (repo / "CLAUDE.md").read_text() if (repo / "CLAUDE.md").exists() else ""
    docs = DOCS_DIR[name]
    expected = {
        (docs + d[len("docs/"):]) if d.startswith("docs/") else d
        for d in level_files(LEVEL[name])
    }
    results: list[tuple[str, bool, str]] = []

    def add(label: str, ok: bool, detail: str = "") -> None:
        results.append((label, ok, detail))

    add("AC3 version line first", claude.splitlines()[:1] == [f"<!-- strata {version} -->"],
        claude.splitlines()[0] if claude else "no CLAUDE.md")
    missing = sorted(expected - set(after))
    add("AC5 level files present", not missing, ", ".join(missing))
    extra = [p for p in added if p not in expected]
    add("AC2 nothing extra copied", not extra, ", ".join(extra))
    leftovers = [p for p in after if p.startswith(("templates/", "strata/")) or p == "BOOTSTRAP.md"]
    add("AC2 no strata copy left", not leftovers, ", ".join(leftovers))
    bad = [p for p in added + changed if not (p.endswith(".md") or p.startswith(".claude/skills/"))]
    add("AC10 only markdown and skills", not bad, ", ".join(bad))
    add("AC9 nothing removed", not removed, ", ".join(removed))
    allowed_changes = {"CLAUDE.md"} if name == "b" else set()
    clobbered = [p for p in changed if p not in allowed_changes]
    add("AC9 nothing overwritten", not clobbered, ", ".join(clobbered))
    broken = [p for p in ticked_paths(claude) if not (repo / p.rstrip("/")).exists()]
    add("AC9 root file links resolve", not broken, ", ".join(broken))

    product = (repo / docs / "product.md")
    product_text = product.read_text().lower() if product.exists() else ""
    word = {"a": "digest", "b": "already have"}[name]
    add("AC6 answers used in product doc", word in product_text, str(product.relative_to(repo)))

    if name == "b":
        original = [l for l in (HERE / "repo_b/CLAUDE.md").read_text().splitlines() if l.strip()]
        lost = [l for l in original if l not in claude.splitlines()]
        add("AC7 every existing line kept", not lost, " | ".join(lost))
        add("AC7 strata sections added", "## Hard rules" in claude and "## How we work" in claude)
        arch = repo / docs / "architecture.md"
        add("AC6 stack drafted from code", arch.exists() and "fastapi" in arch.read_text().lower())

    branch = sh(repo, "git", "rev-parse", "--abbrev-ref", "HEAD")
    add("AC11 new branch", branch != "main", branch)
    count = sh(repo, "git", "rev-list", "--count", "main..HEAD") if branch != "main" else "0"
    add("AC11 one commit", count == "1", count)
    dirty = sh(repo, "git", "status", "--porcelain")
    add("AC11 clean tree after commit", not dirty, dirty.replace("\n", "; "))
    add("AC11 no remote", sh(repo, "git", "remote") == "")
    return results


def report(trial: Path, names: list[str]) -> bool:
    ok_all = True
    for name in names:
        print(f"\n## Repo {name.upper()} ({LEVEL[name]})\n\n| Check | Result | Detail |\n|---|---|---|")
        for label, ok, detail in check(trial, name):
            ok_all &= ok
            print(f"| {label} | {'pass' if ok else 'FAIL'} | {detail} |")
    print(f"\nTrial folder: {trial}")
    return ok_all


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--only", choices=["a", "b"])
    ap.add_argument("--check-only", type=Path, metavar="TRIAL_DIR")
    args = ap.parse_args()
    names = [args.only] if args.only else ["a", "b"]

    if args.check_only:
        return 0 if report(args.check_only, names) else 1

    if shutil.which("claude") is None:
        print("claude CLI not found", file=sys.stderr)
        return 2
    trial = Path(tempfile.mkdtemp(prefix="strata-trial-"))
    for name in names:
        repo = build(trial, name)
        print(f"Running agent in {repo} ...", flush=True)
        run_agent(trial, name, repo)
    return 0 if report(trial, names) else 1


if __name__ == "__main__":
    raise SystemExit(main())
