"""tools/validate_manifest.py must reject incomplete or unbounded manifests."""
import copy
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import yaml  # noqa: E402
from validate_manifest import check  # noqa: E402


def filled(profile="AGENT-HUMAN-GATED", ot=True):
    """The template with every placeholder replaced by a neutral test value."""
    def fill(node):
        if isinstance(node, dict):
            return {k: fill(v) for k, v in node.items()}
        if isinstance(node, list):
            return [fill(v) for v in node]
        if node is None or (isinstance(node, str) and node.startswith(("REQUIRED", "SELECT"))):
            return "example entry"
        return node
    manifest = fill(yaml.safe_load((ROOT / "profiles/run-template.yaml").read_text()))
    manifest["profile"], manifest["ot_overlay"] = profile, ot
    for entry in manifest["parameters"].values():
        entry["value"] = 5
    for route in manifest["routes"]:
        route["presence_verified"] = True
    return manifest


class ManifestRules(unittest.TestCase):
    def test_blank_template_is_rejected(self):
        template = yaml.safe_load((ROOT / "profiles/run-template.yaml").read_text())
        self.assertTrue(check(template))

    def test_filled_manifest_is_accepted(self):
        self.assertEqual(check(filled()), [])

    def test_unlimited_value_is_rejected(self):
        for bad in ("unlimited", float("inf"), -1, 0, None, "REQUIRED", True):
            manifest = filled()
            manifest["parameters"]["G_max"]["value"] = bad
            self.assertTrue(check(manifest), bad)

    def test_zero_completion_period_is_allowed(self):
        manifest = filled()
        manifest["parameters"]["E_finish"]["value"] = 0
        self.assertEqual(check(manifest), [])

    def test_missing_rationale_is_rejected(self):
        manifest = filled()
        manifest["parameters"]["D_revoke"]["risk_rationale"] = "REQUIRED"
        self.assertTrue(check(manifest))

    def test_not_applicable_only_outside_the_profile(self):
        manifest = filled(profile="BASE-HUMAN", ot=False)
        for name in ("B_actions", "B_rate", "B_delegation", "E_finish", "I_drill"):
            manifest["parameters"][name]["value"] = "N/A"
        self.assertEqual(check(manifest), [])
        inside = filled()
        inside["parameters"]["I_drill"]["value"] = "N/A"
        self.assertTrue(check(inside))

    def test_unverified_route_is_rejected(self):
        manifest = filled()
        manifest["routes"][0]["presence_verified"] = False
        self.assertTrue(check(manifest))

    def test_delegation_bound_may_be_depth_and_fan_out(self):
        manifest = filled()
        manifest["parameters"]["B_delegation"]["value"] = {"depth": 1, "fan_out": 2}
        self.assertEqual(check(copy.deepcopy(manifest)), [])
        manifest["parameters"]["B_delegation"]["value"] = {"depth": 1, "fan_out": "unlimited"}
        self.assertTrue(check(manifest))


if __name__ == "__main__":
    unittest.main()
