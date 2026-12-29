"""Tests for the verdict gate (synthetic comments, offline)."""
from __future__ import annotations

import contextlib
import io
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "scripts"))

import verdict_gate  # noqa: E402

HEAD, OLD = "a" * 40, "b" * 40
OWNER = "hive-owner"


def comment(line, commit=HEAD, login=OWNER, association="OWNER", at=1):
    body = line + (f"\nCommit: {commit}\nRun: 2026-12-29-x-001\n" if commit else "\n")
    return {"id": at, "created_at": f"2026-12-29T10:00:{at:02d}Z", "body": body,
            "user": {"login": login}, "author_association": association}


GUARD_OK = comment("GUARD VERDICT: APPROVE")
ARCHITECT_OK = comment("ARCHITECT VERDICT: APPROVE", at=2)
ARBITER_OK = comment("ARBITER VERDICT: ACCEPT", at=3)


def status(comments, producer="forager", final=False):
    return verdict_gate.evaluate(comments, HEAD, OWNER, producer, final)["status"]


class VerdictGateTests(unittest.TestCase):
    def test_both_approvals_on_the_head_commit_are_ready(self):
        self.assertEqual(status([GUARD_OK, ARCHITECT_OK]), "READY")

    def test_missing_verdict_waits(self):
        self.assertEqual(status([]), "WAIT")
        self.assertEqual(status([GUARD_OK]), "WAIT")

    def test_forged_approval_from_another_account_is_ignored(self):
        for login, association in [("stranger", "NONE"), ("stranger", "OWNER"), (OWNER, "NONE")]:
            with self.subTest(login=login, association=association):
                forged = comment("GUARD VERDICT: APPROVE", login=login, association=association)
                self.assertEqual(status([forged, ARCHITECT_OK]), "WAIT")

    def test_forged_rejection_cannot_block(self):
        forged = comment("GUARD VERDICT: REJECT", login="stranger", association="NONE", at=9)
        self.assertEqual(status([GUARD_OK, ARCHITECT_OK, forged]), "READY")

    def test_approval_of_an_older_commit_or_of_none_does_not_count(self):
        for commit in (OLD, None):
            with self.subTest(commit=commit):
                self.assertEqual(status([comment("GUARD VERDICT: APPROVE", commit=commit), ARCHITECT_OK]), "WAIT")

    def test_two_different_commits_in_one_verdict_do_not_count(self):
        both = dict(GUARD_OK, body=GUARD_OK["body"] + f"Commit: {OLD}\n")
        self.assertEqual(status([both, ARCHITECT_OK]), "WAIT")

    def test_anything_but_a_plain_approval_returns(self):
        for line in ("GUARD VERDICT: REJECT", "GUARD VERDICT: APPROVE WITH CHANGES"):
            with self.subTest(line=line):
                self.assertEqual(status([comment(line), ARCHITECT_OK]), "RETURN")
        self.assertEqual(status([GUARD_OK, comment("ARCHITECT VERDICT: REQUEST CHANGES")]), "RETURN")

    def test_unedited_template_or_unknown_outcome_is_not_a_verdict(self):
        for line in ("GUARD VERDICT: APPROVE | APPROVE WITH CHANGES | REJECT", "GUARD VERDICT: LGTM",
                     "> GUARD VERDICT: APPROVE", "The GUARD VERDICT: APPROVE"):
            with self.subTest(line=line):
                self.assertEqual(status([comment(line), ARCHITECT_OK]), "WAIT")

    def test_latest_verdict_wins_whatever_the_input_order(self):
        later = comment("GUARD VERDICT: REJECT", at=5)
        self.assertEqual(status([later, ARCHITECT_OK, GUARD_OK]), "RETURN")

    def test_final_needs_the_arbiter(self):
        self.assertEqual(status([GUARD_OK, ARCHITECT_OK], final=True), "WAIT")
        self.assertEqual(status([GUARD_OK, ARCHITECT_OK, ARBITER_OK], final=True), "READY")
        for outcome, expected in (("RETURN", "RETURN"), ("ESCALATE", "ESCALATE")):
            with self.subTest(outcome=outcome):
                arbiter = comment(f"ARBITER VERDICT: {outcome}", at=3)
                self.assertEqual(status([GUARD_OK, ARCHITECT_OK, arbiter], final=True), expected)

    def test_producer_never_validates_its_own_work(self):
        self.assertEqual(status([GUARD_OK], producer="architect"), "READY")
        self.assertEqual(status([ARCHITECT_OK], producer="architect"), "WAIT")
        self.assertEqual(status([GUARD_OK, ARCHITECT_OK, ARBITER_OK], producer="arbiter", final=True), "ESCALATE")

    def test_pages_are_joined_and_a_full_last_page_is_refused(self):
        full, rest = [GUARD_OK] * 100, [ARCHITECT_OK]
        self.assertEqual(len(verdict_gate.read_pages(json.dumps(full) + "\n" + json.dumps(rest))), 101)
        for text in (json.dumps(full), "", '{"message": "Not Found"}', "[broken"):
            with self.subTest(text=text[:20]), self.assertRaises(ValueError):
                verdict_gate.read_pages(text)

    def test_exit_codes(self):
        def run(text, sha=HEAD):
            with mock.patch("sys.stdin", io.StringIO(text)), contextlib.redirect_stdout(io.StringIO()), \
                    contextlib.redirect_stderr(io.StringIO()):
                return verdict_gate.main(["--head-sha", sha, "--owner", OWNER, "--producer", "forager"])
        self.assertEqual(run(json.dumps([GUARD_OK, ARCHITECT_OK])), 0)
        self.assertEqual(run("[]"), 1)
        self.assertEqual(run("not json"), 2)
        self.assertEqual(run("[]", sha="abc123"), 2)


class UpdatedBranchTests(unittest.TestCase):
    """Merging main into the branch keeps a verdict; changing the work does not."""

    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.addCleanup(os.chdir, os.getcwd())
        os.chdir(folder.name)
        self.git("init", "-q", "-b", "main")
        self.commit("base.md", "base")
        self.git("switch", "-q", "-c", "bee")
        self.reviewed = self.commit("draft.md", "a: 1\n")
        self.git("switch", "-q", "main")
        self.commit("other.md", "other")
        self.git("switch", "-q", "bee")
        self.git("merge", "-q", "--no-edit", "main")
        self.updated = self.git("rev-parse", "HEAD")

    def git(self, *args):
        identity = ["-c", "user.name=t", "-c", "user.email=t@example.org", "-c", "commit.gpgsign=false"]
        return subprocess.run(["git", *identity, *args], capture_output=True, text=True, check=True).stdout.strip()

    def commit(self, name, text):
        Path(name).write_text(text, encoding="utf-8")
        self.git("add", name)
        self.git("commit", "-q", "-m", name)
        return self.git("rev-parse", "HEAD")

    def covers(self, head, base="main"):
        return verdict_gate.same_changes(base, head)(self.reviewed)

    def test_update_branch_keeps_the_verdict(self):
        self.assertTrue(self.covers(self.updated))

    def test_any_change_to_the_work_drops_it(self):
        self.assertFalse(self.covers(self.commit("draft.md", "a:  1\n")))  # whitespace only
        self.assertFalse(self.covers(self.commit("extra.md", "new")))

    def test_after_the_merge_the_base_is_main_before_it(self):
        self.git("switch", "-q", "main")
        self.git("merge", "-q", "--no-ff", "--no-edit", "bee")
        self.assertTrue(self.covers(self.updated, base="main^1"))
        self.assertFalse(self.covers(self.updated, base="main"))  # nothing left to compare: fails closed

    def test_unknown_commit_or_base_fails_closed(self):
        self.assertFalse(verdict_gate.same_changes("main", self.updated)(OLD))
        self.assertFalse(self.covers(self.updated, base="no-such-branch"))


class ControlBeeTests(unittest.TestCase):
    """The control bees' instructions and the gate must agree on the verdict format."""

    def test_skills_ask_for_the_lines_the_gate_reads(self):
        skills = {"guard": "guard-fact-validation", "architect": "architect-structure-validation",
                  "arbiter": "arbiter-adversarial-review"}
        for bee, skill in skills.items():
            text = (HERE.parent / ".claude" / "skills" / skill / "SKILL.md").read_text(encoding="utf-8")
            with self.subTest(bee=bee):
                self.assertIn(f"{bee.upper()} VERDICT: ", text)
                self.assertIn("\nCommit: <full 40-character head sha", text)

    def test_arbiter_and_guard_run_on_different_models(self):
        models = {}
        for bee in ("guard", "arbiter"):
            text = (HERE.parent / ".claude" / "agents" / f"{bee}.md").read_text(encoding="utf-8")
            models[bee] = next(line for line in text.splitlines() if line.startswith("model:"))
        self.assertNotEqual(models["guard"], models["arbiter"])


if __name__ == "__main__":
    unittest.main()
