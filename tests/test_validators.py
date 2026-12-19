"""Tests for the Colmeia CTI structural validators (synthetic fixtures only)."""
from __future__ import annotations

import datetime as dt
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "scripts"))

import check_write_scope  # noqa: E402
import validate_structure  # noqa: E402

FIXTURES = HERE / "fixtures"
TODAY = dt.date(2026, 12, 19)


def messages(report, level="error"):
    return [f"{f.path}: {f.message}" for f in report.findings if f.level == level]


class ValidateStructureTests(unittest.TestCase):
    def test_valid_favo_has_no_errors(self):
        report = validate_structure.validate(FIXTURES / "ok", pilot=True, today=TODAY)
        self.assertEqual(messages(report), [])
        self.assertEqual(report.files_checked, 6)

    def test_each_hive_rule_is_enforced(self):
        report = validate_structure.validate(FIXTURES / "bad", pilot=True, today=TODAY)
        found = "\n".join(messages(report))
        expected = [
            "self-validation: 'forager' both produced and validated",
            "material claim needs at least 2 independent publishers",
            "pilot perimeter: TLP:AMBER is not allowed",
            "canonical knowledge must be validated by: architect, guard",
            "type 'threat-actor' belongs in knowledge/actors/",
            "intake/ holds drafts only",
            "intake drafts need 'proposal",
            "produced_by.bee 'drone' is not in hive/registry.yaml",
            "proposal 'new' collides with canonical",
            "approved_by 'guard' is a bee",
            "message must sit in the recipient's inbox hive/messages/architect/",
            "schema: id:",
        ]
        for fragment in expected:
            with self.subTest(rule=fragment):
                self.assertIn(fragment, found)

    def test_pilot_flag_controls_tlp(self):
        relaxed = validate_structure.validate(FIXTURES / "bad", pilot=False, today=TODAY)
        self.assertNotIn("pilot perimeter", "\n".join(messages(relaxed)))

    def test_empty_reuse_is_a_warning(self):
        report = validate_structure.validate(FIXTURES / "bad", pilot=True, today=TODAY)
        self.assertTrue(any("reused is empty" in m for m in messages(report, "warning")))

    def test_publisher_domain(self):
        self.assertEqual(validate_structure.publisher_domain("https://www.cisa.gov/kev"), "cisa.gov")
        self.assertEqual(validate_structure.publisher_domain("https://news.bbc.co.uk/x"), "bbc.co.uk")
        self.assertNotEqual(
            validate_structure.publisher_domain("https://a.example.org/1"),
            validate_structure.publisher_domain("https://b.example.net/2"),
        )


class WriteScopeTests(unittest.TestCase):
    def setUp(self):
        self.scopes = check_write_scope.load_scopes(HERE.parent / "hive" / "registry.yaml")

    def test_forager_may_write_intake(self):
        self.assertEqual(check_write_scope.check("forager", ["intake/new-item.md"], self.scopes), [])

    def test_forager_may_not_write_canonical_knowledge(self):
        violations = check_write_scope.check("forager", ["knowledge/actors/x.md"], self.scopes)
        self.assertEqual(violations[0][1], "outside the write scope of 'forager'")

    def test_rules_are_human_only(self):
        for path in ["CLAUDE.md", ".claude/agents/guard.md", "hive/registry.yaml", "scripts/validate_structure.py"]:
            with self.subTest(path=path):
                self.assertEqual(check_write_scope.check("queen", [path], self.scopes)[0][1], "human-only path")

    def test_architect_may_promote(self):
        files = ["intake/x.md", "knowledge/actors/x.md", "knowledge/INDEX.md"]
        self.assertEqual(check_write_scope.check("architect", files, self.scopes), [])

    def test_unknown_bee_is_a_usage_error(self):
        self.assertEqual(check_write_scope.main(["drone", "intake/x.md"]), 2)


if __name__ == "__main__":
    unittest.main()
