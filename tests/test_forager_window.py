"""Tests for scripts/forager_window.py, on a small local git repository (no network)."""
from __future__ import annotations

import datetime as dt
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "scripts"))

import forager_window as fw  # noqa: E402

OPEN = "bee/forager/TASK-20261228-forager-weekly"
TODAY = dt.date(2027, 1, 4)
DRAFT = "---\nid: incident--example\ncve_ids: [CVE-2026-0001]\n---\n\nSource: https://news.example.com/drafted.\n"


def lead(name, published, first_seen=None, finance=False):
    return {"url": f"https://news.example.com/{name}", "title": name, "published": published, "first_seen": first_seen,
            "publisher": "Press", "lane": "press", "finance": finance, "cyber": False, "suspicious": []}


class ForagerWindowTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.git("init", "--quiet")
        self.commit("main", {"README.md": "x"})
        self.snapshot("2027-01-03")

    def git(self, *args):
        subprocess.run(["git", "-C", str(self.root), "-c", "user.name=t", "-c", "user.email=t@example.com",
                        "-c", "commit.gpgsign=false", *args], check=True, capture_output=True)

    def commit(self, branch, files):
        """One commit holding exactly these files, published as origin/<branch>."""
        self.git("read-tree", "--empty")
        for path, text in files.items():
            target = self.root / path
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(text, encoding="utf-8")
            self.git("add", "--force", path)
        self.git("commit", "--quiet", "--allow-empty", "-m", branch)
        self.git("update-ref", f"refs/remotes/origin/{branch}", "HEAD")

    def snapshot(self, date, signals=(), since="2026-12-20", failed=False):
        self.commit("feeds", {
            "signals.json": json.dumps({"snapshot_date": date, "window": {"since": since}, "signals": list(signals)}),
            "vulnerabilities.json": json.dumps({"vulnerabilities": [
                {"cve": "CVE-2026-0001", "kev_added": "2026-12-29", "tier": "P1"},
                {"cve": "CVE-2026-0002", "kev_added": "2026-12-29", "tier": "P2"},
                {"cve": "CVE-2026-0003", "kev_added": "2026-12-01", "tier": "P2"},
                {"cve": "CVE-2026-0004", "kev_added": None, "tier": "P3"}]}),
            "manifest.json": json.dumps({"feeds": [{"id": "press", "status": "error" if failed else "ok"}]})})

    def open_pull_request(self):
        self.commit(OPEN, {"products/weekly/2026-12-28-signals.md": "See https://news.example.com/cited.\n",
                           "intake/example.md": DRAFT})

    def test_first_run_covers_seven_days(self):
        r = fw.report(self.root, [], TODAY)
        self.assertIsNone(r["last_digest"])
        self.assertEqual(r["window"]["since"], "2026-12-28")

    def test_unmerged_digest_is_the_baseline(self):
        self.open_pull_request()
        r = fw.report(self.root, [OPEN], TODAY)
        self.assertEqual(r["last_digest"]["branch"], OPEN)
        self.assertEqual(r["window"]["since"], "2026-12-26")
        self.assertEqual([d["id"] for d in r["open_drafts"]], ["incident--example"])
        self.assertIsNone(fw.report(self.root, [], TODAY)["last_digest"])  # closed: it no longer counts

    def test_leads_skip_what_was_cited_and_keep_what_came_late(self):
        self.open_pull_request()
        self.snapshot("2027-01-03", [
            lead("cited", "2026-12-28"), lead("drafted", "2026-12-28"), lead("old", "2026-12-22", "2026-12-22"),
            lead("same-day", "2026-12-28"), lead("late", "2026-12-22", "2026-12-30"), lead("bank", "2027-01-02", finance=True)])
        r = fw.report(self.root, [OPEN], TODAY)
        self.assertEqual([s["title"] for s in r["leads"]], ["bank", "late", "same-day"])
        self.assertEqual([v["cve"] for v in r["kev"]], ["CVE-2026-0002"])

    def test_problems_are_reported(self):
        self.snapshot("2027-01-01", since="2026-12-31", failed=True)
        text = fw.render(fw.report(self.root, ["bee/forager/TASK-gone"], TODAY))
        self.assertEqual(text.count("WARNING"), 4)
        self.assertIn("press", text)
        self.assertIn("bee/forager/TASK-gone", text)

    def test_collected_titles_are_escaped(self):
        self.snapshot("2027-01-03", [{**lead("x", "2027-01-02"), "title": "a](https://evil.example) <b>"}])
        self.assertIn("a\\](https://evil.example) \\<b\\>", fw.render(fw.report(self.root, [], TODAY)))

    def test_missing_snapshot_is_an_error(self):
        self.git("update-ref", "-d", "refs/remotes/origin/feeds")
        with self.assertRaises(fw.WindowError):
            fw.report(self.root, [], TODAY)


if __name__ == "__main__":
    unittest.main()
