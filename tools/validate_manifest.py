"""Reject a run manifest that is incomplete or sets unbounded parameter values.

Usage: python tools/validate_manifest.py path/to/run.yaml
This checks completeness and form only. It cannot judge whether a value is
acceptable for the deployment; the reviewer still reviews every risk rationale.
"""
import math
import re
import sys
from pathlib import Path

PLACEHOLDER = re.compile(r"^\s*(REQUIRED|SELECT)\b")
UNBOUNDED = re.compile(r"unlimited|unbounded|infinite|\binf\b|none|never|no limit", re.I)
AGENT_ONLY = {"B_actions", "B_rate", "B_delegation"}
OT_ONLY = {"E_finish", "I_drill"}
ZERO_ALLOWED = {"E_finish"}
OT_FIELDS = {"safe_stop_contract", "ot_overlay_manifest"}


def bounded(value):
    if isinstance(value, bool):
        return False
    if isinstance(value, (int, float)):
        return math.isfinite(value) and value >= 0
    if isinstance(value, dict):
        return bool(value) and all(bounded(v) for v in value.values())
    return False


def positive(value):
    if isinstance(value, dict):
        return all(positive(v) for v in value.values())
    return value > 0


def placeholders(node, path=""):
    if isinstance(node, dict):
        for key, value in node.items():
            yield from placeholders(value, path + "/" + str(key))
    elif isinstance(node, list):
        for index, value in enumerate(node):
            yield from placeholders(value, path + "/" + str(index))
    elif node is None or (isinstance(node, str) and PLACEHOLDER.match(node)):
        yield path


def check(manifest):
    problems = []
    profile = manifest.get("profile")
    if profile not in {"BASE-HUMAN", "AGENT-HUMAN-GATED"}:
        problems.append("profile must be BASE-HUMAN or AGENT-HUMAN-GATED")
    ot = manifest.get("ot_overlay")
    if not isinstance(ot, bool):
        problems.append("ot_overlay must be true or false")
    not_applicable = set()
    if profile == "BASE-HUMAN":
        not_applicable |= AGENT_ONLY
    if ot is False:
        not_applicable |= OT_ONLY
    for name, entry in (manifest.get("parameters") or {}).items():
        value = entry.get("value") if isinstance(entry, dict) else None
        if name in not_applicable and value == "N/A":
            continue
        if isinstance(value, str) and UNBOUNDED.search(value):
            problems.append("%s: unbounded value %r" % (name, value))
        elif not bounded(value):
            problems.append("%s: value must be a finite number, got %r" % (name, value))
        elif name not in ZERO_ALLOWED and not positive(value):
            problems.append("%s: value must be greater than zero" % name)
        for field in ("unit", "risk_rationale", "approved_by"):
            text = entry.get(field) if isinstance(entry, dict) else None
            if not isinstance(text, str) or not text.strip() or PLACEHOLDER.match(text):
                problems.append("%s: %s is missing" % (name, field))
    rest = {k: v for k, v in manifest.items() if k != "parameters"}
    if ot is False:
        rest = {k: v for k, v in rest.items()
                if not (k in OT_FIELDS and v == "N/A")}
    for path in placeholders(rest):
        if path != "/ot_overlay":
            problems.append("unfilled field: " + path)
    for route in manifest.get("routes") or []:
        if isinstance(route, dict) and route.get("presence_verified") is not True:
            problems.append("route %r: presence_verified is not true" % route.get("id"))
    return problems


def main():
    import yaml
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    problems = check(yaml.safe_load(Path(sys.argv[1]).read_text()))
    for problem in problems:
        print("MANIFEST_INCOMPLETE:", problem)
    if problems:
        raise SystemExit(1)
    print("MANIFEST_FORM_VALID (values and rationales still need review)")


if __name__ == "__main__":
    main()
