#!/usr/bin/env python3
"""Rebuild knowledge/INDEX.md from the front-matter of the canonical objects.

Hive law 1 sends every bee to knowledge/INDEX.md first, so the index must not
drift from the objects it lists. The table is generated, never edited by hand:

  * one row per object under knowledge/ (README.md, INDEX.md and TEMPLATE.md
    excluded), with the columns Id, Title, Type, Confidence, Last updated and
    Review by;
  * rows sorted by type, then id; each id links to its file;
  * deprecated objects are marked in the Title column;
  * the text above the table (heading and header paragraph) and any text below
    it are kept as they are; a missing index starts from the default header.

Usage:
  python scripts/build_index.py            # rewrite knowledge/INDEX.md if it changed
  python scripts/build_index.py --check    # exit 1 if knowledge/INDEX.md is out of date

Exit codes: 0 index up to date (or rewritten), 1 --check found a stale index,
2 an object could not be read or the favo root is wrong (nothing is written).
"""
from __future__ import annotations

import argparse
import difflib
import re
import sys
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import quote

sys.path.insert(0, str(Path(__file__).resolve().parent))
from validate_structure import REPO, collect, read_front_matter, yaml  # noqa: E402

INDEX = "knowledge/INDEX.md"
DEFAULT_HEADER = [
    "# Knowledge index",
    "",
    "Canonical, validated objects of the favo. Maintained by the architect on promotion and rebuilt weekly "
    "by the curator. Bees start every run here (hive law 1).",
    "",
]
COLUMNS = ["Id", "Title", "Type", "Confidence", "Last updated", "Review by"]
FIELDS = ["id", "title", "type", "confidence", "last_updated", "review_by"]  # front-matter keys, column order
TABLE_HEAD = re.compile(r"^\s*\|\s*Id\s*\|")
DEPRECATED_MARK = " *(deprecated)*"


class UnreadableObjects(Exception):
    """One or more canonical objects could not be read; the index is not written."""

    def __init__(self, problems: list[str]):
        super().__init__(f"{len(problems)} object(s) could not be indexed")
        self.problems = problems


@dataclass(frozen=True)
class Entry:
    id: str
    title: str
    type: str
    confidence: str
    last_updated: str
    review_by: str
    deprecated: bool
    link: str  # path relative to knowledge/, as POSIX


def cell(value) -> str:
    """One table cell: whitespace collapsed to single spaces, Markdown table syntax escaped."""
    text = " ".join(str(value).split())
    return text.replace("\\", "\\\\").replace("|", "\\|")


def load_entries(root: Path) -> list[Entry]:
    """Read every canonical object under <root>/knowledge/, sorted by type, then id."""
    root = root.resolve()
    base = root / "knowledge"
    if not base.is_dir():
        raise FileNotFoundError(f"{base} not found: is --root the favo root?")
    entries, problems = [], []
    for path, _schema, kind in collect(root):
        if kind != "knowledge":
            continue
        rel = path.relative_to(root).as_posix()
        if path.is_symlink() or not path.resolve().is_relative_to(base):
            problems.append(f"{rel}: symbolic links are not indexed")
            continue
        try:
            data = read_front_matter(path)
        except UnicodeDecodeError:
            problems.append(f"{rel}: file is not valid UTF-8 text")
            continue
        except (ValueError, yaml.YAMLError) as exc:
            problems.append(f"{rel}: {str(exc).splitlines()[0]}")  # first line only: no file content
            continue
        missing = [f for f in FIELDS if data.get(f) in (None, "")]
        if missing:
            problems.append(f"{rel}: front-matter lacks {', '.join(missing)}")
            continue
        entries.append(Entry(
            *(str(data[f]) for f in FIELDS),
            deprecated=data.get("status") == "deprecated",
            link=path.relative_to(base).as_posix(),
        ))
    if problems:
        raise UnreadableObjects(problems)
    return sorted(entries, key=lambda e: (e.type, e.id, e.link))


def render_table(entries: list[Entry]) -> list[str]:
    lines = ["| " + " | ".join(COLUMNS) + " |", "| " + " | ".join("---" for _ in COLUMNS) + " |"]
    for e in entries:
        title = cell(e.title) + (DEPRECATED_MARK if e.deprecated else "")
        row = [f"[{cell(e.id)}]({quote(e.link)})", title, cell(e.type), cell(e.confidence),
               cell(e.last_updated), cell(e.review_by)]
        lines.append("| " + " | ".join(row) + " |")
    return lines


def render(entries: list[Entry], current: str | None) -> str:
    """The index text: the current text around the table is kept, the table is regenerated."""
    lines = current.splitlines() if current is not None else []
    start = next((i for i, line in enumerate(lines) if TABLE_HEAD.match(line)), None)
    if start is None:
        before = lines or list(DEFAULT_HEADER)
        while before and not before[-1].strip():
            before.pop()
        before, after = before + [""], []
    else:
        end = start
        while end < len(lines) and lines[end].lstrip().startswith("|"):
            end += 1
        before, after = lines[:start], lines[end:]
    return "\n".join(before + render_table(entries) + after).rstrip("\n") + "\n"


def build(root: Path) -> tuple[str, str | None, int]:
    """Return (generated index, current index or None when the file does not exist, object count)."""
    entries = load_entries(root)
    index = root / INDEX
    current = index.read_text(encoding="utf-8-sig") if index.is_file() else None  # universal newlines
    return render(entries, current), current, len(entries)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Rebuild knowledge/INDEX.md from the canonical objects.")
    parser.add_argument("--root", default=str(REPO), help="favo root (default: repository root)")
    parser.add_argument("--check", action="store_true",
                        help="do not write; exit 1 if knowledge/INDEX.md differs from the generated index")
    args = parser.parse_args(argv)

    root = Path(args.root).resolve()
    try:
        generated, current, rows = build(root)
    except FileNotFoundError as exc:
        print(f"ERROR   {exc}", file=sys.stderr)
        return 2
    except UnreadableObjects as exc:
        for problem in exc.problems:
            print(f"ERROR   {problem}", file=sys.stderr)
        print(f"{exc}: {INDEX} left unchanged", file=sys.stderr)
        return 2

    if generated == current:
        print(f"{INDEX} is up to date ({rows} objects)")
        return 0
    if args.check:
        print(f"{INDEX} is out of date: run python scripts/build_index.py and commit the result")
        label = f"{INDEX} (committed)" if current is not None else f"{INDEX} (missing)"
        diff = difflib.unified_diff((current or "").splitlines(), generated.splitlines(),
                                    label, f"{INDEX} (generated)", lineterm="")
        for line in diff:
            print(line)
        return 1
    with open(root / INDEX, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(generated)
    print(f"{INDEX} rewritten ({rows} objects)")
    return 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):  # Windows consoles default to a legacy code page
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
