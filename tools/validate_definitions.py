"""Check structure, traceability, core selection (C1-C3) and basis coverage.

This does not check security correctness.

Normally uses PyYAML. --json accepts a JSON array parsed by another YAML parser,
so schema/traceability checks can also run without third-party Python packages.
The core-selection and basis checks read YAML and Markdown and need PyYAML.
"""
import argparse
import json
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))
REQUIRED = {"id", "title", "lifecycle_stage", "objective", "preconditions",
            "steps", "expected_result", "evidence_to_collect", "pass_criteria",
            "fail_examples", "references", "policy_requirements", "threats"}


def validate(definitions):
    policy_text = (ROOT / "POLICY.md").read_text()
    policy_ids = set(re.findall(r"^\| (P\d{2}) \|", policy_text, re.M))
    source_text = (ROOT / "SOURCES.md").read_text()
    source_ids = set(re.findall(r"^\| (S\d{2}) \|", source_text, re.M))
    expected_ids = {"TPA-%03d" % i for i in range(1, 16)}
    ids, cases, covered_policies, covered_threats, stages = set(), set(), set(), set(), set()
    for definition in definitions:
        missing = REQUIRED - definition.keys()
        if missing:
            raise ValueError("Missing fields: " + repr(missing))
        test_id = definition["id"]
        if test_id in ids or test_id not in expected_ids:
            raise ValueError("Duplicate or unknown definition: " + test_id)
        ids.add(test_id)
        stages.add(definition["lifecycle_stage"])
        if not set(definition["policy_requirements"]) <= policy_ids:
            raise ValueError("Unknown policy: " + test_id)
        covered_policies.update(definition["policy_requirements"])
        covered_threats.update(definition["threats"])
        for field in ("preconditions", "steps", "pass_criteria",
                      "evidence_to_collect", "references"):
            if not definition[field]:
                raise ValueError("Empty " + field + ": " + test_id)
        case_policies = set()
        for index, case in enumerate(definition["steps"], 1):
            case_id = test_id + ".%02d" % index
            if case.get("id") != case_id or case_id in cases:
                raise ValueError("Invalid case ID: " + repr(case.get("id")))
            cases.add(case_id)
            if not case.get("requirements") or not set(case["requirements"]) <= set(definition["policy_requirements"]):
                raise ValueError("Invalid case policy mapping: " + case_id)
            case_policies.update(case["requirements"])
            if case.get("method") not in {"examine", "interview", "test"}:
                raise ValueError("Invalid method: " + case_id)
            for key in ("action", "expected", "evidence"):
                if not isinstance(case.get(key), str) or not case[key].strip():
                    raise ValueError("Missing case content: " + case_id)
        if case_policies != set(definition["policy_requirements"]):
            raise ValueError("Policy without an identified case: " + test_id)
        for reference in definition["references"]:
            if reference.get("source_id") not in source_ids:
                raise ValueError("Unknown source: " + test_id)
            if not reference.get("sections") or not reference.get("relationship"):
                raise ValueError("Missing source relationship: " + test_id)
            if not reference.get("url", "").startswith("https://"):
                raise ValueError("Invalid source URL: " + test_id)
    if ids != expected_ids or stages != set(range(1, 10)):
        raise ValueError("Definition/lifecycle coverage mismatch")
    if sum(d["lifecycle_stage"] == 9 for d in definitions) != 4:
        raise ValueError("Expected four agent definitions")
    if covered_policies != policy_ids:
        raise ValueError("Policy mapping mismatch: " + repr(policy_ids - covered_policies))
    trace = (ROOT / "TRACEABILITY.md").read_text()
    mapped_rows = re.findall(r"^\| (P\d{2}) \| ([^|]+) \| ([^|]+) \|", trace, re.M)
    if {row[0] for row in mapped_rows} != policy_ids:
        raise ValueError("Traceability register missing a policy")
    for policy_id, _, test_column in mapped_rows:
        expected = set(re.findall(r"TPA-\d{3}", test_column))
        actual = {d["id"] for d in definitions if policy_id in d["policy_requirements"]}
        if expected != actual:
            raise ValueError("Reverse mapping mismatch: " + policy_id)
    if covered_threats != {"R%02d" % i for i in range(1, 17)}:
        raise ValueError("Threat mapping mismatch")
    ledger = (ROOT / "results/cases-template.md").read_text()
    ledger_ids = re.findall(r"^\| (TPA-\d{3}\.\d{2}) \|", ledger, re.M)
    if set(ledger_ids) != cases or len(ledger_ids) != len(cases):
        raise ValueError("Case ledger mismatch")
    core = validate_core(definitions)
    basis = validate_basis()
    status = validate_status()
    return {"definitions": len(ids), "cases": len(cases),
            "mapped_policies": len(policy_ids), "mapped_threats": len(covered_threats),
            "top10_items": core["items"], "core_cases": core["core"],
            "ot_overlay_core_cases": core["overlay"],
            "parameters_with_basis": basis["parameters"],
            "ot_overlay_requirements": basis["ot_requirements"],
            "suite_version": status["version"],
            "license_selected": status["license_selected"],
            "status": "STRUCTURE_AND_LINKS_VALID",
            "security_completeness": "NOT_PROVEN"}


def load_yaml(path):
    import yaml
    return yaml.safe_load(path.read_text())


def validate_core(definitions):
    """Core-selection rules C1-C3 in BASIS.md. C4-C6 need human review."""
    data = load_yaml(ROOT / "profiles/top10-core.yaml")
    methods = {c["id"]: c["method"] for d in definitions for c in d["steps"]}
    owner = {c["id"]: d for d in definitions for c in d["steps"]}
    items = data["items"]
    if [i["id"] for i in items] != ["TPA-%d" % n for n in range(1, 11)]:
        raise ValueError("Top 10 must list TPA-1 to TPA-10 in order")
    used, core_count, overlay_count = set(), 0, 0
    for item in items:
        name = item["id"]
        for key in ("title", "ask", "why", "good", "in_ot", "example"):
            if not isinstance(item.get(key), str) or not item[key].strip():
                raise ValueError("Top 10 text missing: %s.%s" % (name, key))
        if not item.get("further_reading"):
            raise ValueError("Top 10 further_reading missing: " + name)
        known_sources = set(re.findall(r"^\| (S\d\d) \|", (ROOT / "SOURCES.md").read_text(), re.M))
        for sid in item["further_reading"]:
            if sid not in known_sources:
                raise ValueError("Unknown source in further_reading: %s %s" % (name, sid))
        if not isinstance(item.get("public_cases"), list):
            raise ValueError("Top 10 public_cases missing (use [] if none): " + name)
        for report in item["public_cases"]:
            if (not re.fullmatch(r"\d{4}", str(report.get("when", "")))
                    or not str(report.get("url", "")).startswith("https://")
                    or not str(report.get("who", "")).strip() or not str(report.get("what", "")).strip()):
                raise ValueError("Top 10 public case needs when (year), who, https url and what: " + name)
        if item.get("profile") not in {"BASE-HUMAN", "AGENT-HUMAN-GATED"}:
            raise ValueError("Unknown profile: " + name)
        if not item.get("controls"):
            raise ValueError("C2: no cited control: " + name)
        core, overlay = item.get("core", []), item.get("ot_overlay", [])
        if len(core) != 2 or len(overlay) > 1:
            raise ValueError("C1: wrong number of core cases: " + name)
        modes = [c.get("failure_mode") for c in core + overlay]
        if not all(modes) or len(set(modes)) != len(modes):
            raise ValueError("C3: failure modes missing or repeated: " + name)
        for entry in core + overlay:
            case = entry["case"]
            if case not in methods:
                raise ValueError("C2: unknown core case: " + case)
            if methods[case] == "interview":
                raise ValueError("C2: interview case cannot be core: " + case)
            if case in used:
                raise ValueError("C3: case is core for two items: " + case)
            used.add(case)
            agent_case = owner[case]["lifecycle_stage"] == 9
            if agent_case != (item["profile"] == "AGENT-HUMAN-GATED"):
                raise ValueError("Core case outside the item's profile: " + case)
        for entry in overlay:
            if "P21" not in owner[entry["case"]]["policy_requirements"] and \
                    not entry["case"].startswith("TPA-011"):
                raise ValueError("OT overlay core case is not an OT case: " + entry["case"])
        core_count += len(core)
        overlay_count += len(overlay)
    if not set(data.get("higher_effort_core_cases", {})) <= used:
        raise ValueError("Higher-effort list names a non-core case")
    from render_top10 import render
    if (ROOT / "TOP10.md").read_text() != render(data):
        raise ValueError("TOP10.md is out of date; run tools/render_top10.py")
    from build_site import build, stale_pages
    from render_top10 import load_cases
    stale = stale_pages(build(data, load_cases()))
    if stale:
        raise ValueError("site/ is out of date (%s); run tools/build_site.py" % ", ".join(stale))
    return {"items": len(items), "core": core_count, "overlay": overlay_count}


def validate_basis():
    """Every manifest parameter and OT overlay requirement has a basis class."""
    classes = {"S", "T", "P", "S / T", "T / P"}
    basis = (ROOT / "BASIS.md").read_text().split("## Parameters")[1].split("###")[0]
    rows = dict(re.findall(r"^\| ([A-Z]_[a-z]+) \| [^|]+ \| ([^|]+) \|", basis, re.M))
    manifest = set(load_yaml(ROOT / "profiles/run-template.yaml")["parameters"])
    if set(rows) != manifest:
        raise ValueError("Parameter basis mismatch: " + repr(set(rows) ^ manifest))
    if not {v.strip() for v in rows.values()} <= classes:
        raise ValueError("Unknown parameter basis class")
    policy = (ROOT / "POLICY.md").read_text()
    missing = [p for p in manifest if not re.search(r"\b%s\b" % p, policy)]
    if missing:
        raise ValueError("Parameter not defined in POLICY.md: " + repr(missing))
    overlay = (ROOT / "OT_OVERLAY.md").read_text()
    ot_rows = re.findall(r"^\| (OT-\d) \| [^|]+ \| ([^|]+) \| ([^|]+) \| [^|]+ \| ([^|]+) \|", overlay, re.M)
    if [r[0] for r in ot_rows] != ["OT-%d" % n for n in range(1, 9)]:
        raise ValueError("OT overlay must define OT-1 to OT-8")
    known = set(re.findall(r"^\| (P\d{2}) \|", policy, re.M))
    ledger = set(re.findall(r"^\| (TPA-\d{3}\.\d{2}) \|",
                            (ROOT / "results/cases-template.md").read_text(), re.M))
    for name, cls, modifies, cases in ot_rows:
        if cls.strip() not in classes:
            raise ValueError("Unknown basis class: " + name)
        if not set(re.findall(r"P\d{2}", modifies)) <= known:
            raise ValueError("Unknown policy in overlay: " + name)
        if not set(re.findall(r"TPA-\d{3}\.\d{2}", cases)) <= ledger:
            raise ValueError("Unknown case in overlay: " + name)
    return {"parameters": len(rows), "ot_requirements": len(ot_rows)}


VERSIONED = ["README.md", "POLICY.md", "BASIS.md", "OT_OVERLAY.md", "TOP10.md",
             "TRACEABILITY.md", "verification/REPORT.md", "results/template.md",
             "profiles/run-template.yaml", "profiles/top10-core.yaml",
             "review/REVIEW_SHEET.md", "results/core-self-assessment.md"]


PLACEHOLDER = "COPYRIGHT HOLDER TO BE CONFIRMED"


def check_license_files(readme):
    """Once a license is recorded as selected, the files that grant it exist."""
    expected = {"LICENSE": "Creative Commons Attribution 4.0 International",
                "LICENSE-CODE": "Apache License"}
    for name, first_line in expected.items():
        path = ROOT / name
        if not path.is_file() or not path.read_text().startswith(first_line):
            raise ValueError("%s is missing or is not the selected license" % name)
    if "CC BY 4.0" not in readme or "Apache-2.0" not in readme:
        raise ValueError("README does not name the selected licenses")
    notice = (ROOT / "NOTICE").read_text() if (ROOT / "NOTICE").is_file() else ""
    if "reproduced and distributed with the permission of The MITRE Corporation" not in notice:
        raise ValueError("NOTICE lacks the MITRE ATT&CK copyright designation")
    if PLACEHOLDER in readme or PLACEHOLDER in notice:
        raise ValueError("Copyright holder is not named in README.md and NOTICE")


def check_review_state(readme):
    """The draft says it is unreviewed for as long as GOVERNANCE.md says so."""
    governance = (ROOT / "GOVERNANCE.md").read_text()
    reviewed = not re.search(r"^\| Independent review \| Not performed \|", governance, re.M)
    if not reviewed and "**Unreviewed draft.**" not in readme:
        raise ValueError("README lacks the unreviewed-draft notice")
    if reviewed and "**Unreviewed draft.**" in readme:
        raise ValueError("README still says unreviewed; GOVERNANCE.md records a review")
    if not (ROOT / "MAINTAINERS.md").is_file():
        raise ValueError("MAINTAINERS.md is missing")
    data = load_yaml(ROOT / "profiles/top10-core.yaml")
    core = {c["case"] for item in data["items"]
            for c in item["core"] + (item.get("ot_overlay") or [])}
    for name, label in (("review/REVIEW_SHEET.md", "Review sheet"),
                        ("results/core-self-assessment.md", "Core self-assessment record")):
        text = (ROOT / name).read_text()
        listed = set(re.findall(r"^\| TPA-\d+(?: \(OT\))? \| (TPA-\d{3}\.\d{2}) \|", text, re.M))
        if listed != core:
            raise ValueError(label + " does not list the current core cases: "
                             + repr(sorted(listed ^ core)))


def validate_status():
    """Version labels agree, and README does not contradict GOVERNANCE.md.

    GOVERNANCE.md's release-gate row is the record of what has been decided.
    This catches a stale version label, a README that still calls the name
    undecided, a license claim that does not match the license files, a
    missing ATT&CK notice, an unnamed copyright holder, a missing
    unreviewed-draft notice and a review sheet that lists other cases than
    the current core cases. It does not read
    prose for other contradictions, and it does not judge whether the named
    holder is entitled to grant the license.
    """
    version = re.search(r"^## (v\S+)", (ROOT / "CHANGELOG.md").read_text(), re.M).group(1)
    for name in VERSIONED:
        found = set(re.findall(r"v\d+\.\d+-review\.\d+", (ROOT / name).read_text()))
        if found != {version}:
            raise ValueError("Version label mismatch in %s: %s, expected %s"
                             % (name, sorted(found), version))
    gate = re.search(r"^\| Name, home, license and maintainers \| ([^|]+) \|",
                     (ROOT / "GOVERNANCE.md").read_text(), re.M)
    if not gate:
        raise ValueError("GOVERNANCE.md has no name and license gate row")
    gate = gate.group(1).lower()
    readme = (ROOT / "README.md").read_text()
    name_selected = "name and project home selected" in gate
    if name_selected and re.search(r"name is undecided", readme, re.I):
        raise ValueError("README calls the name undecided; GOVERNANCE.md says selected")
    license_selected = not re.search(r"license[^;|]*not selected", gate)
    if license_selected != (ROOT / "LICENSE").is_file():
        raise ValueError("LICENSE file and GOVERNANCE.md license status disagree")
    if license_selected == ("No license has been selected" in readme):
        raise ValueError("README license statement and GOVERNANCE.md disagree")
    if license_selected:
        check_license_files(readme)
    check_review_state(readme)
    return {"version": version, "license_selected": license_selected}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--json", type=Path)
    args = parser.parse_args()
    if args.json:
        definitions = json.loads(args.json.read_text())
    else:
        import yaml
        definitions = [yaml.safe_load(p.read_text())
                       for p in sorted((ROOT / "definitions").glob("*.yaml"))]
    print(json.dumps(validate(definitions), indent=2))


if __name__ == "__main__":
    main()
