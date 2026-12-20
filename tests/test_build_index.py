"""Tests for scripts/build_index.py (offline, synthetic favos in temporary folders)."""
from __future__ import annotations

import contextlib
import io
import json
import os
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "scripts"))

import build_index  # noqa: E402

HEADER = (
    "# Knowledge index\n"
    "\n"
    "Canonical, validated objects of the favo. Maintained by the architect on promotion and rebuilt weekly "
    "by the curator. Bees start every run here (hive law 1).\n"
    "\n"
)
TABLE_HEAD = (
    "| Id | Title | Type | Confidence | Last updated | Review by |\n"
    "| --- | --- | --- | --- | --- | --- |\n"
)


def run(*argv: str) -> tuple[int, str, str]:
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        code = build_index.main(list(argv))
    return code, out.getvalue(), err.getvalue()


class BuildIndexTests(unittest.TestCase):
    def setUp(self):
        self.root = Path(tempfile.mkdtemp(prefix="favo-"))
        self.addCleanup(shutil.rmtree, self.root, ignore_errors=True)
        (self.root / "knowledge").mkdir()
        self.index = self.root / "knowledge" / "INDEX.md"

    def write_object(self, folder, slug, obj_type, title, status="validated", confidence="moderate",
                     last_updated="2026-12-19", review_by="2027-03-19"):
        path = self.root / "knowledge" / folder / f"{slug}.md"
        path.parent.mkdir(parents=True, exist_ok=True)
        # JSON strings are valid YAML, so any title survives the round trip.
        path.write_text(
            "---\n"
            f"id: {obj_type}--{slug}\n"
            f"type: {obj_type}\n"
            f"title: {json.dumps(title)}\n"
            f"status: {status}\n"
            "tlp: CLEAR\n"
            f"confidence: {confidence}\n"
            f"last_updated: {last_updated}\n"
            f"review_by: {review_by}\n"
            "---\n\n## Summary\n\nSynthetic object for the index tests.\n",
            encoding="utf-8",
        )
        return path

    def rebuild(self):
        code, out, err = run("--root", str(self.root))
        self.assertEqual(code, 0, err)
        return self.index.read_text(encoding="utf-8")

    def test_rows_sorted_by_type_then_id_linked_and_deprecated_marked(self):
        self.write_object("vulnerabilities", "cve-2026-0002", "vulnerability", "Second CVE", confidence="high",
                          last_updated="2026-12-18", review_by="2027-01-18")
        self.write_object("actors", "zeta-group", "threat-actor", "Zeta Group")
        self.write_object("actors", "alpha-group", "threat-actor", "Alpha Group", status="deprecated", confidence="low")
        self.write_object("campaigns", "spring-wave", "campaign", "Spring Wave")
        self.index.write_text(HEADER + TABLE_HEAD, encoding="utf-8")

        self.assertEqual(self.rebuild(), HEADER + TABLE_HEAD + (
            "| [campaign--spring-wave](campaigns/spring-wave.md) | Spring Wave | campaign | moderate | 2026-12-19 | 2027-03-19 |\n"
            "| [threat-actor--alpha-group](actors/alpha-group.md) | Alpha Group *(deprecated)* | threat-actor | low | 2026-12-19 | 2027-03-19 |\n"
            "| [threat-actor--zeta-group](actors/zeta-group.md) | Zeta Group | threat-actor | moderate | 2026-12-19 | 2027-03-19 |\n"
            "| [vulnerability--cve-2026-0002](vulnerabilities/cve-2026-0002.md) | Second CVE | vulnerability | high | 2026-12-18 | 2027-01-18 |\n"
        ))

    def test_text_around_the_table_is_kept(self):
        self.write_object("actors", "alpha-group", "threat-actor", "Alpha Group")
        prelude = "# Knowledge index\n\nA header paragraph someone reworded.\n\n"
        footer = "\nFooter note kept as written.\n"
        stale = "| [threat-actor--gone](actors/gone.md) | Gone | threat-actor | low | 2026-01-01 | 2026-02-01 |\n"
        self.index.write_text(prelude + TABLE_HEAD + stale + footer, encoding="utf-8")

        text = self.rebuild()
        self.assertTrue(text.startswith(prelude + TABLE_HEAD + "| [threat-actor--alpha-group]"))
        self.assertTrue(text.endswith(footer))
        self.assertNotIn("threat-actor--gone", text)

    def test_missing_index_starts_from_the_default_header_and_is_idempotent(self):
        self.write_object("actors", "alpha-group", "threat-actor", "Alpha Group")
        first = self.rebuild()
        self.assertTrue(first.startswith(HEADER + TABLE_HEAD))
        self.assertEqual(self.rebuild(), first)
        code, out, _ = run("--root", str(self.root))
        self.assertEqual(code, 0)
        self.assertIn("up to date (1 objects)", out)

    def test_empty_favo_gives_the_header_and_an_empty_table(self):
        self.assertEqual(self.rebuild(), HEADER + TABLE_HEAD)

    def test_check_reports_drift_without_writing(self):
        self.write_object("actors", "alpha-group", "threat-actor", "Alpha Group")
        self.index.write_text(HEADER + TABLE_HEAD, encoding="utf-8")

        code, out, _ = run("--root", str(self.root), "--check")
        self.assertEqual(code, 1)
        self.assertIn("out of date", out)
        self.assertIn("+| [threat-actor--alpha-group](actors/alpha-group.md)", out)
        self.assertEqual(self.index.read_text(encoding="utf-8"), HEADER + TABLE_HEAD)

        self.rebuild()
        self.assertEqual(run("--root", str(self.root), "--check")[0], 0)

    def test_check_flags_a_missing_index(self):
        code, out, _ = run("--root", str(self.root), "--check")
        self.assertEqual(code, 1)
        self.assertIn("(missing)", out)
        self.assertFalse(self.index.exists())

    def test_crlf_line_endings_are_not_drift(self):
        self.write_object("actors", "alpha-group", "threat-actor", "Alpha Group")
        text = self.rebuild()
        self.index.write_bytes(text.replace("\n", "\r\n").encode("utf-8"))
        self.assertEqual(run("--root", str(self.root), "--check")[0], 0)

    def test_written_index_uses_lf(self):
        self.write_object("actors", "alpha-group", "threat-actor", "Alpha Group")
        self.rebuild()
        self.assertNotIn(b"\r\n", self.index.read_bytes())

    def test_table_syntax_in_titles_is_escaped(self):
        self.write_object("themes", "pipes", "theme", "Cloud | SaaS\nconcentration \\ risk")
        self.assertIn("| Cloud \\| SaaS concentration \\\\ risk |", self.rebuild())

    def test_only_canonical_objects_are_indexed(self):
        self.write_object("actors", "alpha-group", "threat-actor", "Alpha Group")
        (self.root / "knowledge" / "TEMPLATE.md").write_text("---\nid: threat-actor--example-slug\n---\n", encoding="utf-8")
        (self.root / "knowledge" / "README.md").write_text("# Read me\n", encoding="utf-8")
        intake = self.root / "intake" / "draft.md"
        intake.parent.mkdir()
        intake.write_text("---\nid: threat-actor--draft\ntype: threat-actor\ntitle: Draft\n---\n", encoding="utf-8")

        text = self.rebuild()
        self.assertEqual(text.count("| ["), 1)
        self.assertNotIn("example-slug", text)
        self.assertNotIn("threat-actor--draft", text)

    def test_unreadable_object_stops_the_build_and_leaves_the_index_alone(self):
        self.write_object("actors", "alpha-group", "threat-actor", "Alpha Group")
        broken = self.root / "knowledge" / "actors" / "broken.md"
        broken.write_text("no front-matter here\n", encoding="utf-8")
        lacking = self.root / "knowledge" / "themes" / "lacking.md"
        lacking.parent.mkdir()
        lacking.write_text("---\nid: theme--lacking\ntype: theme\n---\n", encoding="utf-8")
        self.index.write_text(HEADER + TABLE_HEAD, encoding="utf-8")

        for argv in (("--root", str(self.root)), ("--root", str(self.root), "--check")):
            with self.subTest(argv=argv):
                code, _, err = run(*argv)
                self.assertEqual(code, 2)
                self.assertIn("knowledge/actors/broken.md: missing YAML front-matter", err)
                self.assertIn("knowledge/themes/lacking.md: front-matter lacks title, confidence, last_updated, review_by", err)
                self.assertEqual(self.index.read_text(encoding="utf-8"), HEADER + TABLE_HEAD)

    def test_symbolic_links_are_not_followed(self):
        outside = self.root / "outside.md"
        outside.write_text("---\nid: threat-actor--outside\n---\n", encoding="utf-8")
        link = self.root / "knowledge" / "actors" / "outside.md"
        link.parent.mkdir()
        try:
            os.symlink(outside, link)
        except (OSError, NotImplementedError):
            self.skipTest("this platform or account cannot create symbolic links")
        code, _, err = run("--root", str(self.root))
        self.assertEqual(code, 2)
        self.assertIn("knowledge/actors/outside.md: symbolic links are not indexed", err)

    def test_wrong_root_is_a_usage_error(self):
        self.assertEqual(run("--root", str(self.root / "nowhere"))[0], 2)

    def test_repository_index_is_current(self):
        code, out, err = run("--root", str(HERE.parent), "--check")
        self.assertEqual(code, 0, out + err)


if __name__ == "__main__":
    unittest.main()
