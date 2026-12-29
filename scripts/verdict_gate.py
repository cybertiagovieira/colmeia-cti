#!/usr/bin/env python3
"""Decide whether a bee pull request's verdict comments are genuine, current and favourable.

Usage:
  gh api "repos/<owner>/<repo>/issues/<n>/comments?per_page=100&page=1" \
    | python scripts/verdict_gate.py --head-sha <sha> --owner <login> --producer <bee-id> \
        [--base origin/main] [--final]

The repository is public, so anyone can post a comment that starts with
"GUARD VERDICT: APPROVE". A verdict counts only when it:

  * was written by the repository owner's account (every bee posts under it);
  * starts with the verdict line, spelled exactly;
  * names the pull request's current head commit on a "Commit:" line.

With --base, a verdict on an earlier commit also counts when both commits make exactly
the same changes to the base (same files, modes and contents). That is what GitHub's
"Update branch" button produces. Before the merge the base is origin/main; after it, use
"<merge commit>^1", main as it was just before the merge.

The latest verdict of each bee wins. The bee that produced the work is
never one of its validators (law 4). Without --final the guard and the architect are
required; with --final the arbiter is required too (used before promotion).

Everything that is not a clear approval fails closed. What this cannot prove: bees share
one GitHub account, so it does not show which bee wrote a comment, only that an outsider
did not.

Exit codes: 0 READY, 1 WAIT or RETURN or ESCALATE, 2 usage or input problem.
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from typing import Callable

PAGE_SIZE = 100
OUTCOMES = {
    "guard": {"APPROVE", "APPROVE WITH CHANGES", "REJECT"},
    "architect": {"APPROVE", "REQUEST CHANGES"},
    "arbiter": {"ACCEPT", "RETURN", "ESCALATE"},
}
PASSES = {"guard": "APPROVE", "architect": "APPROVE", "arbiter": "ACCEPT"}
FIRST_LINE = re.compile(r"^(GUARD|ARCHITECT|ARBITER) VERDICT: ([A-Z ]+)$")
COMMIT_LINE = re.compile(r"^Commit: ([0-9a-f]{40})$", re.MULTILINE)
SHA = re.compile(r"^[0-9a-f]{40}$")


def read_pages(text: str) -> list[dict]:
    """Comments from one or more JSON arrays. A full last page means some may be missing."""
    decoder = json.JSONDecoder()
    pages, at = [], 0
    text = text.strip()
    while at < len(text):
        page, at = decoder.raw_decode(text, at)
        if not isinstance(page, list):
            raise ValueError("expected a JSON array of comments")
        pages.append(page)
        while at < len(text) and text[at].isspace():
            at += 1
    if not pages:
        raise ValueError("no input: pipe the pull request's comments as JSON")
    if len(pages[-1]) >= PAGE_SIZE:
        raise ValueError(f"the last page is full ({PAGE_SIZE} comments): fetch the next page too")
    return [comment for page in pages for comment in page]


def parse_verdict(body: str) -> tuple[str, str, str | None] | None:
    """(bee, outcome, commit) of a verdict comment, or None when it is not one."""
    body = body.replace("\r\n", "\n").strip()
    match = FIRST_LINE.match(body.split("\n", 1)[0].strip())
    if not match:
        return None
    bee, outcome = match.group(1).lower(), match.group(2).strip()
    if outcome not in OUTCOMES[bee]:
        return None
    commits = set(COMMIT_LINE.findall(body))
    return bee, outcome, commits.pop() if len(commits) == 1 else None


def trusted(comment: dict, owner: str) -> bool:
    login = (comment.get("user") or {}).get("login", "")
    return login.lower() == owner.lower() and comment.get("author_association") == "OWNER"


def changes(commit: str, base: str) -> str | None:
    """What a commit changes on top of the base, by exact content, or None when git cannot tell."""
    try:
        fork = subprocess.run(["git", "merge-base", base, commit], capture_output=True, text=True, check=True)
        diff = subprocess.run(["git", "diff", "--raw", "--no-abbrev", "--no-renames", fork.stdout.strip(), commit],
                              capture_output=True, text=True, check=True)
    except (OSError, subprocess.CalledProcessError):
        return None
    return diff.stdout or None  # no changes at all proves nothing: fail closed


def same_changes(base: str, head_sha: str) -> Callable[[str], bool]:
    wanted = changes(head_sha, base)
    return lambda commit: commit == head_sha or (wanted is not None and changes(commit, base) == wanted)


def evaluate(comments: list[dict], head_sha: str, owner: str, producer: str, final: bool = False,
             covers_head: Callable[[str], bool] | None = None) -> dict:
    covers_head = covers_head or (lambda commit: commit == head_sha)
    required = [b for b in ("guard", "architect", "arbiter") if b != producer and (final or b != "arbiter")]
    current: dict[str, str] = {}
    stale: set[str] = set()
    ignored = 0
    for comment in sorted(comments, key=lambda c: (c.get("created_at") or "", c.get("id") or 0)):
        verdict = parse_verdict(comment.get("body") or "")
        if verdict is None:
            continue
        bee, outcome, commit = verdict
        if not trusted(comment, owner):
            ignored += 1
        elif commit is not None and covers_head(commit):
            current[bee] = outcome
        else:
            stale.add(bee)

    reasons = []
    if final and producer == "arbiter":
        status = "ESCALATE"
        reasons.append("the arbiter produced this work, so it cannot decide on it (law 4): a person decides")
    elif current.get("arbiter") == "ESCALATE" and "arbiter" in required:
        status = "ESCALATE"
        reasons.append("the arbiter asked for a person")
    elif any(b in current and current[b] != PASSES[b] for b in required):
        status = "RETURN"
        reasons += [f"{b}: {current[b]}" for b in required if b in current and current[b] != PASSES[b]]
    elif all(b in current for b in required):
        status = "READY"
    else:
        status = "WAIT"
        for bee in required:
            if bee not in current:
                why = "judges other content or names no commit" if bee in stale else "missing"
                reasons.append(f"{bee}: verdict {why}")
    if ignored:
        reasons.append(f"{ignored} verdict-like comment(s) from other accounts ignored")
    return {"status": status, "head_sha": head_sha, "required": required, "verdicts": current, "reasons": reasons}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Check the verdict comments of a bee pull request (JSON on stdin).")
    parser.add_argument("--head-sha", required=True, help="full sha of the pull request's head commit")
    parser.add_argument("--owner", required=True, help="GitHub login of the repository owner")
    parser.add_argument("--producer", required=True, help="bee id from the head branch bee/<bee-id>/...")
    parser.add_argument("--base", help="also count verdicts on earlier commits with identical changes to this base")
    parser.add_argument("--final", action="store_true", help="require the arbiter's ACCEPT as well")
    args = parser.parse_args(argv)
    if not SHA.match(args.head_sha):
        print("ERROR   --head-sha must be the full 40-character sha", file=sys.stderr)
        return 2
    try:
        comments = read_pages(sys.stdin.read())
    except ValueError as exc:  # includes json.JSONDecodeError
        print(f"ERROR   {exc}", file=sys.stderr)
        return 2
    if args.base and args.base.startswith("-"):
        print("ERROR   --base must be a git revision", file=sys.stderr)
        return 2
    covers_head = same_changes(args.base, args.head_sha) if args.base else None
    result = evaluate(comments, args.head_sha, args.owner, args.producer, args.final, covers_head)
    print(json.dumps(result, indent=2))
    return 0 if result["status"] == "READY" else 1


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):  # Windows consoles default to a legacy code page
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
