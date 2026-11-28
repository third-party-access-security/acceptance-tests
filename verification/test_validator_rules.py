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

    def test_unknown_further_reading_source_is_rejected(self):
        self.assertRejected(replace("profiles/top10-core.yaml", 'further_reading: ["S08", "S09"]',
                                    'further_reading: ["S08", "S99"]'),
                            "Unknown source in further_reading")

    def test_public_case_without_source_is_rejected(self):
        self.assertRejected(replace("profiles/top10-core.yaml", 'url: "https://www.cisa.gov/news-events/cybersecurity-advisories/aa23-335a"',
                                    'url: "see advisory"'),
                            "Top 10 public case needs")

    def test_self_assessment_record_must_list_core_cases(self):
        self.assertRejected(replace("results/core-self-assessment.md", "| TPA-6 | TPA-002.02 |", "| TPA-6 | TPA-002.09 |"),
                            "Core self-assessment record does not list")

    def test_stale_site_page_is_rejected(self):
        self.assertRejected(replace("site/index.html", "Untraceable", "Traceable"),
                            "site/ is out of date")

    def test_stale_item_page_is_rejected(self):
        self.assertRejected(replace("site/tpa-4.html", "Access that outlives", "Access that ends with"),
                            "site/ is out of date")

    def test_unexpected_site_file_is_rejected(self):
        self.assertRejected(lambda copy: (copy / "site/extra.html").write_text("x"),
                            "site/ is out of date")

    def test_overlay_requirement_must_name_known_cases(self):
        self.assertRejected(replace("OT_OVERLAY.md", "TPA-007.05, TPA-007.07",
                                    "TPA-007.05, TPA-007.09"),
                            "Unknown case in overlay")

    def test_stale_version_label_is_rejected(self):
        self.assertRejected(replace("POLICY.md", "v0.1-review.", "v9.9-review."),
                            "Version label mismatch in POLICY.md")

    def test_readme_calling_the_name_undecided_is_rejected(self):
        self.assertRejected(replace("README.md", "## Name and license",
                                    "## Name and license\n\nThe name is undecided."),
                            "README calls the name undecided")

    def test_recorded_license_decision_without_a_file_is_rejected(self):
        self.assertRejected(lambda copy: (copy / "LICENSE").unlink(),
                            "LICENSE file and GOVERNANCE.md license status disagree")

    def test_license_file_without_a_recorded_decision_is_rejected(self):
        self.assertRejected(replace("GOVERNANCE.md", "license selected (",
                                    "license not selected ("),
                            "LICENSE file and GOVERNANCE.md license status disagree")

    def test_wrong_text_in_a_license_file_is_rejected(self):
        self.assertRejected(lambda copy: (copy / "LICENSE-CODE").write_text("MIT License\n"),
                            "LICENSE-CODE is missing or is not the selected license")

    def test_readme_not_naming_the_licenses_is_rejected(self):
        def edit(copy):
            path = copy / "README.md"
            path.write_text(path.read_text().replace("CC BY 4.0", "an open license"))
        self.assertRejected(edit, "README does not name the selected licenses")

    def test_missing_attack_notice_is_rejected(self):
        self.assertRejected(lambda copy: (copy / "NOTICE").unlink(),
                            "NOTICE lacks the MITRE ATT&CK copyright designation")

    def test_unnamed_copyright_holder_is_rejected(self):
        self.assertRejected(replace("NOTICE", "Copyright 2026 ",
                                    "Copyright 2026 COPYRIGHT HOLDER TO BE CONFIRMED "),
                            "Copyright holder is not named")

    def test_missing_unreviewed_notice_is_rejected(self):
        self.assertRejected(replace("README.md", "**Unreviewed draft.**", "**Draft.**"),
                            "README lacks the unreviewed-draft notice")

    def test_missing_maintainers_file_is_rejected(self):
        self.assertRejected(lambda copy: (copy / "MAINTAINERS.md").unlink(),
                            "MAINTAINERS.md is missing")

    def test_review_sheet_with_other_cases_is_rejected(self):
        self.assertRejected(replace("review/REVIEW_SHEET.md", "| TPA-005.02 |", "| TPA-005.04 |"),
                            "Review sheet does not list the current core cases")


if __name__ == "__main__":
    unittest.main()
