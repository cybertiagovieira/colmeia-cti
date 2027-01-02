#!/usr/bin/env python3
"""Fail when a bee changes files outside its write scope in hive/registry.yaml.

Usage:
  python scripts/check_write_scope.py <bee-id> [files ...]
  git diff --name-only --no-renames origin/main...HEAD | python scripts/check_write_scope.py <bee-id>

Always pass --no-renames: with rename detection git lists only the new path of a
moved file, so moving a human-only file into a bee folder would hide the deletion.

Patterns use case-sensitive fnmatch, where "*" also matches "/". Human-only paths
(the hive machinery and its rules) are refused for every bee, whatever the registry
says, so that no bee can rewrite the rules it runs under. The one exception is
MACHINERY_EXCEPTIONS (ADR-0004): exact files the engineer bee may change, never delete.
For those files the content is checked too, in the folder given by --root.
Paths that are absolute, contain backslashes or climb out with ".." are refused outright.

Exit codes: 0 all inside scope, 1 violations, 2 usage or configuration problem.
"""
from __future__ import annotations

import argparse
import fnmatch
import re
import sys
from pathlib import Path

try:
    import yaml
except ImportError:  # pragma: no cover
    sys.stderr.write("Missing dependency: pip install -r requirements.txt\n")
    sys.exit(2)

REPO = Path(__file__).resolve().parent.parent
# Keep in step with .github/CODEOWNERS (tests/test_validators.py checks both lists).
HUMAN_ONLY = [
    "CLAUDE.md",
    "README.md",
    "SECURITY.md",
    "requirements.txt",
    ".gitignore",
    ".gitattributes",
    "hive/registry.yaml",
    "hive/schedule.md",
    "hive/project-instructions.md",
    ".claude/*",
    ".github/*",
    "docs/*",
    "graphify-out/*",
    "schemas/*",
    "scripts/*",
    "tests/*",
    "*README.md",
    "*TEMPLATE.md",
]
# ADR-0004: the only human-only files a bee may change. Exact paths, no patterns. The list
# lives here, not in the registry, so that editing the registry alone cannot widen it.
# Never add anything that judges, limits or instructs a judge of a pull request: the
# constitution, the registry, the gates, CI, a control bee, the queen or the engineer itself.
MACHINERY_EXCEPTIONS = {
    "engineer": [
        ".claude/agents/actor-tracker.md",
        ".claude/agents/forager.md",
        ".claude/agents/monthly-producer.md",
        ".claude/agents/reg-watch.md",
        ".claude/agents/rfi-investigator.md",
        ".claude/agents/sector-analyst.md",
        ".claude/agents/third-party-watch.md",
        ".claude/agents/vuln-sentinel.md",
        ".claude/skills/actor-campaign-tracker/SKILL.md",
        ".claude/skills/forager-intake/SKILL.md",
        ".claude/skills/reg-watch/SKILL.md",
        ".claude/skills/third-party-watch/SKILL.md",
        ".claude/skills/vuln-sentinel/SKILL.md",
        "scripts/collect_feeds.py",
        "scripts/feeds.yaml",
        "scripts/forager_window.py",
        "tests/test_collect_feeds.py",
        "tests/test_forager_window.py",
    ],
}
# Other front-matter keys can grant tools, hooks, servers or a looser permission mode.
INSTRUCTION_KEYS = {"name", "description", "model", "skills"}
# Claude Code runs these commands when it loads a skill, before anyone reads the text.
LOAD_TIME_COMMAND = re.compile(r"!`|```+!")


def unsafe(path: str) -> str | None:
    """Why a path cannot be judged safely, or None."""
    if "\\" in path:
        return "backslash in path"
    if path.startswith("/") or (len(path) > 1 and path[1] == ":"):
        return "absolute path"
    if ".." in path.split("/"):
        return "path climbs out with '..'"
    return None


def load_scopes(registry: Path) -> dict[str, list[str]]:
    data = yaml.safe_load(registry.read_text(encoding="utf-8")) or {}
    return {b["id"]: list(b.get("writes", [])) for b in data.get("bees", []) if "id" in b}


def instruction_problem(text: str) -> str | None:
    """Why a bee profile or skill does more than instruct, or None."""
    match = re.match(r"---\n(.*?)\n---\n", text.replace("\r\n", "\n"), re.DOTALL)
    try:
        keys = yaml.safe_load(match.group(1)) if match else None
    except yaml.YAMLError:
        keys = None
    if not isinstance(keys, dict):
        return "front-matter is missing or unreadable"
    extra = sorted(str(k) for k in set(keys) - INSTRUCTION_KEYS)
    if extra:
        return f"front-matter may not set: {', '.join(extra)}"
    if LOAD_TIME_COMMAND.search(text):
        return "runs a command when it is loaded"
    return None


def check_exceptions(bee: str, files: list[str], root: Path) -> list[tuple[str, str]]:
    """Return (file, reason) for excepted files whose content or removal goes beyond ADR-0004."""
    violations = []
    for path in sorted({f.strip().removeprefix("./") for f in files} & set(MACHINERY_EXCEPTIONS.get(bee, []))):
        target = root / path
        if target.is_symlink() or not target.is_file():
            violations.append((path, "may be changed, but not deleted or replaced by a link"))
        elif path.startswith(".claude/"):
            reason = instruction_problem(target.read_text(encoding="utf-8", errors="replace"))
            if reason:
                violations.append((path, reason))
    return violations


def check(bee: str, files: list[str], scopes: dict[str, list[str]]) -> list[tuple[str, str]]:
    """Return (file, reason) for every file the bee may not change."""
    violations = []
    for raw in files:
        path = raw.strip()
        if not path:
            continue
        if path.startswith("./"):
            path = path[2:]
        reason = unsafe(path)
        if reason:
            violations.append((path, reason))
        elif path in MACHINERY_EXCEPTIONS.get(bee, []):
            continue  # content: check_exceptions
        elif any(fnmatch.fnmatchcase(path, pattern) for pattern in HUMAN_ONLY):
            violations.append((path, "human-only path"))
        elif not any(fnmatch.fnmatchcase(path, pattern) for pattern in scopes.get(bee, [])):
            violations.append((path, f"outside the write scope of '{bee}'"))
    return violations


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Check a bee's changed files against its write scope.")
    parser.add_argument("bee", help="bee id from hive/registry.yaml")
    parser.add_argument("files", nargs="*", help="changed files; read from stdin when omitted")
    parser.add_argument("--registry", default=str(REPO / "hive" / "registry.yaml"))
    parser.add_argument("--root", default=".", help="checkout that holds the changed files (default: current folder)")
    args = parser.parse_args(argv)

    scopes = load_scopes(Path(args.registry))
    if args.bee not in scopes:
        print(f"ERROR   unknown bee '{args.bee}' (not in hive/registry.yaml)")
        return 2

    files = list(args.files)
    if not files and not sys.stdin.isatty():
        files = sys.stdin.read().splitlines()
    files = [f for f in files if f.strip()]
    if not files:
        print("No changed files.")
        return 0

    violations = check(args.bee, files, scopes) + check_exceptions(args.bee, files, Path(args.root))
    for path, reason in violations:
        print(f"ERROR   {path}: {reason}")
    print(f"{len(files)} files checked for '{args.bee}' · {len(violations)} violations")
    return 1 if violations else 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):  # Windows consoles default to a legacy code page
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
