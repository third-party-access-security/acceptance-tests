"""The validator must reject broken core selections, missing basis rows and
status statements that contradict each other.

Each check copies the suite to a temporary folder, breaks one thing and expects
tools/validate_definitions.py to fail. One check confirms the intact copy passes.
"""
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def run_with(edit=None):
    with tempfile.TemporaryDirectory() as tmp:
        copy = Path(tmp) / "suite"
        shutil.copytree(ROOT, copy, ignore=shutil.ignore_patterns(
            ".git", ".pytest_cache", "__pycache__", "evidence"))
        if edit:
            edit(copy)
        return subprocess.run(
            [sys.executable, "-I", str(copy / "tools/validate_definitions.py")],
            capture_output=True, text=True)


def replace(relative, old, new):
    def edit(copy):
        path = copy / relative
        text = path.read_text()
        assert old in text, old
        path.write_text(text.replace(old, new, 1))
    return edit


CORE = "profiles/top10-core.yaml"


class ValidatorRules(unittest.TestCase):
    def assertRejected(self, edit, message):
        result = run_with(edit)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn(message, result.stderr)

    def test_intact_suite_is_accepted(self):
        result = run_with()
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_interview_case_cannot_be_core(self):
        self.assertRejected(replace(CORE, '"TPA-001.02"', '"TPA-001.06"'),
                            "interview case cannot be core")

    def test_repeated_failure_mode_is_rejected(self):
        self.assertRejected(
            replace(CORE, "actions-not-attributable-under-shared-account",
                    "unverified-or-shared-identity-admitted"),
            "failure modes missing or repeated")

    def test_case_cannot_be_core_for_two_items(self):
        self.assertRejected(replace(CORE, '"TPA-002.03"', '"TPA-001.02"'),
                            "core for two items")

    def test_unknown_core_case_is_rejected(self):
        self.assertRejected(replace(CORE, '"TPA-009.04"', '"TPA-009.99"'),
                            "unknown core case")

    def test_agent_case_outside_agent_item_is_rejected(self):
        self.assertRejected(replace(CORE, '"TPA-003.02"', '"TPA-012.01"'),
                            "outside the item's profile")

    def test_parameter_without_basis_is_rejected(self):
        self.assertRejected(replace("BASIS.md", "| I_drill |", "| I_drilled |"),
                            "Parameter basis mismatch")

    def test_stale_top10_document_is_rejected(self):
        self.assertRejected(replace("TOP10.md", "Untraceable", "Traceable"),
                            "TOP10.md is out of date")

    def test_overlay_requirement_must_name_known_cases(self):
        self.assertRejected(replace("OT_OVERLAY.md", "TPA-007.05, TPA-007.07",
                                    "TPA-007.05, TPA-007.09"),
                            "Unknown case in overlay")

    def test_stale_version_label_is_rejected(self):
        self.assertRejected(replace("POLICY.md", "review.9", "review.8"),
                            "Version label mismatch in POLICY.md")

    def test_readme_calling_the_name_undecided_is_rejected(self):
        self.assertRejected(replace("README.md", "## Name and license status",
                                    "## Name and license status\n\nThe name is undecided."),
                            "README calls the name undecided")

    def test_license_file_without_a_recorded_decision_is_rejected(self):
        def edit(copy):
            (copy / "LICENSE").write_text("placeholder\n")
        self.assertRejected(edit, "LICENSE file and GOVERNANCE.md license status disagree")

    def test_recorded_license_decision_without_a_file_is_rejected(self):
        self.assertRejected(replace("GOVERNANCE.md", "license and maintainers not selected",
                                    "maintainers not selected"),
                            "LICENSE file and GOVERNANCE.md license status disagree")

    def test_readme_dropping_the_no_license_statement_is_rejected(self):
        self.assertRejected(replace("README.md", "No license has been selected.",
                                    "A license applies."),
                            "README license statement and GOVERNANCE.md disagree")


if __name__ == "__main__":
    unittest.main()
