#!/usr/bin/env python3
"""Fail when a bee changes files outside its write scope in hive/registry.yaml.

Usage:
  python scripts/check_write_scope.py <bee-id> [files ...]
  git diff --name-only --no-renames origin/main...HEAD | python scripts/check_write_scope.py <bee-id>

Always pass --no-renames: with rename detection git lists only the new path of a
moved file, so moving a human-only file into a bee folder would hide the deletion.

Patterns use case-sensitive fnmatch, where "*" also matches "/". Human-only paths
(the hive machinery and its rules) are refused for every bee, whatever the registry
says, so that no bee can rewrite the rules it runs under. Paths that are absolute,
contain backslashes or climb out with ".." are refused outright.

Exit codes: 0 all inside scope, 1 violations, 2 usage or configuration problem.
"""
from __future__ import annotations

import argparse
import fnmatch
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

    violations = check(args.bee, files, scopes)
    for path, reason in violations:
        print(f"ERROR   {path}: {reason}")
    print(f"{len(files)} files checked for '{args.bee}' · {len(violations)} violations")
    return 1 if violations else 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):  # Windows consoles default to a legacy code page
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
