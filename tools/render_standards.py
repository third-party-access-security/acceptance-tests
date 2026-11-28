"""Render STANDARDS.md from standards/crosswalk.yaml.

    python tools/render_standards.py           write STANDARDS.md
    python tools/render_standards.py --check   fail if STANDARDS.md is out of date
"""
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "STANDARDS.md"


def load():
    data = yaml.safe_load((ROOT / "standards/crosswalk.yaml").read_text())
    top = yaml.safe_load((ROOT / "profiles/top10-core.yaml").read_text())
    titles = {item["id"]: item["title"] for item in top["items"]}
    return data, titles


import re

COLUMNS = [("iso27001", "ISO/IEC 27001:2022"), ("sp800_171r3", "SP 800-171r3"), ("csf2", "CSF 2.0"),
           ("cis", "CIS Controls v8.1"), ("cpsf", "CPSF 1.1 (draft)"), ("iec62443_2_1", "IEC 62443-2-1:2024"),
           ("iec62443_3_3", "IEC 62443-3-3:2013"), ("meti_factory", "METI factory checklist"), ("scs", "SCS 3/4-star")]
SYMBOL = {"direct": "\u25cf", "partial": "\u25d0", "none": "\u2013"}


def _two(control):
    control = re.sub(r"\([a-z]\)$", "", re.sub(r"(\(\d+\))\([a-z]\)$", r"\1", control))
    m = re.match(r"([A-Z]{2})-(\d+)(?:\((\d+)\))?$", control)
    return "%s-%02d" % (m.group(1), int(m.group(2))) + ("(%02d)" % int(m.group(3)) if m.group(3) else "")


def marks(item):
    """Return {column: (level, references)} for one crosswalk item; level is direct, partial or none."""
    controls = item["controls"]
    supporting = item.get("controls_are_supporting", False)
    primary = None if supporting else controls[0]
    out = {}
    for key, field in (("iso27001", "iso27001"), ("sp800_171r3", "sp800_171r3"), ("csf2", "csf2"), ("cis", "cis_v8_1")):
        pick = (lambda c: [x["safeguard"] for x in c[field]]) if key == "cis" else (lambda c: c[field])
        refs = sorted({x for c in controls for x in pick(c)})
        level = "direct" if primary and pick(primary) else ("partial" if refs else "none")
        out[key] = (level, refs)
    rows = item["cpsf_1_1_draft"]
    keys = set()
    if primary:
        keys = {_two(primary["control"])} | set(primary["sp800_171r3"])
    main = [r for r in rows if keys & set(r["cites"])]
    for key, pick in (("cpsf", lambda r: [r["requirement"]]), ("iec62443_2_1", lambda r: r["iec62443_2_1"]),
                      ("iec62443_3_3", lambda r: r["iec62443_3_3"])):
        refs = sorted({x for r in rows for x in pick(r)})
        level = "direct" if any(pick(r) for r in main) else ("partial" if refs else "none")
        out[key] = (level, refs)
    out["meti_factory"] = (item.get("meti_factory_level", "none"), item["meti_factory_checklist"])
    out["scs"] = (item.get("scs_level", "none"), [x["criterion"] for x in item["scs"]])
    return out


def cell(values):
    return ", ".join(values) if values else "none"


def render(data, titles):
    out = [
        "# Standards correspondence",
        "",
        "Version: %s. Sources read: %s." % (data["version"], data["read"]),
        "",
        "This page shows where a PASS on the Top 10 core tests can serve as **evidence for**",
        "a control or requirement in other frameworks. It does not show compliance,",
        "conformance or certification. A management-system standard such as ISO/IEC 27001",
        "or a program standard such as IEC 62443-2-1 also needs scope, risk assessment,",
        "policy, audit and review that these tests do not cover. A PASS is one piece of",
        "technical evidence for the controls listed, for the deployment and date tested.",
        "",
        "## How each column was built",
        "",
        "| Column | Source | Kind |",
        "| --- | --- | --- |",
    ]
    for s in data["sources"]:
        out.append("| %s | %s. Built from: %s | %s |" % (s["key"], s["name"], s["via"], s["kind"]))
    out += [
        "",
        "Rules used:",
        "",
        "- The SP 800-53 controls are the ones each item already cites in",
        "  [profiles/top10-core.yaml](profiles/top10-core.yaml). Every other column is",
        "  reached from those controls through the source named above. Nothing is",
        "  mapped by similarity of wording.",
        "- \"none\" means the source lists the control with no counterpart, or does not",
        "  list it. It is a finding, not a gap in this table.",
        "- A control enhancement is looked up as itself. A counterpart of the base",
        "  control is not carried over to the enhancement.",
        "- CPSF rows: a CPSF requirement is listed when a row of Appendix C (draft)",
        "  cites one of the item's SP 800-53 controls or their SP 800-171r3",
        "  requirements. The ISO and IEC references are the ones cited in those same",
        "  rows. CPSF version 1.1 is a public-comment draft (closing 2026-12-22); the",
        "  references may change.",
        "- IEC 62443 clause numbers are shown as CPSF cites them. Their text was not",
        "  read for this release.",
        "- CIS Safeguards are listed with the relationship CIS states, read left to",
        "  right: \"subset\" means the Safeguard is narrower than the SP 800-53 control,",
        "  \"superset\" broader, \"equivalent\" the same concept. The CIS mapping is",
        "  licensed CC BY-NC-ND 4.0 by the Center for Internet Security; this page",
        "  cites Safeguard numbers only and does not reproduce it. Its \"Unmapped\"",
        "  sheets list AC-12 and AU-11 as unmapped although its main sheet maps them;",
        "  this page follows the main sheet.",
        "- METI factory checklist and SCS columns are the project's reading of those",
        "  documents. No official crosswalk links them to SP 800-53. The English",
        "  labels are the project's paraphrases.",
        "",
        "Not mapped in this release: ISA/IEC 62443-2-4 (text not available,",
        "no official crosswalk), METI sector guidelines other than factory systems,",
        "and IoT-SSF.",
        "",
    ]
    out += ["## Summary", "",
            "\u25cf direct: %s" % data["marks"]["direct"], "",
            "\u25d0 partial: %s" % data["marks"]["partial"], "",
            "\u2013 none: %s" % data["marks"]["none"], "",
            "| Item | Primary SP 800-53 control | " + " | ".join(n for _, n in COLUMNS) + " |",
            "| --- | --- | " + " | ".join("---" for _ in COLUMNS) + " |"]
    for item in data["items"]:
        m = marks(item)
        primary = "none (supporting controls only)" if item.get("controls_are_supporting") else item["controls"][0]["control"]
        out.append("| %s | %s | %s |" % (item["id"], primary, " | ".join(SYMBOL[m[k][0]] for k, _ in COLUMNS)))
    out.append("")
    fl, sl = data["meti_factory_labels"], data["scs_labels"]
    for item in data["items"]:
        out += ["## %s %s" % (item["id"], titles[item["id"]]), "",
                "Core cases: %s." % ", ".join(item["core_cases"]), ""]
        if item.get("controls_are_supporting"):
            out += ["The item cites no SP 800-53 control directly. The controls below support",
                    "its policies (P17, P18) and are generic access controls.", ""]
        out += ["| SP 800-53 | ISO/IEC 27001:2022 (NIST) | SP 800-171r3 | CSF 2.0 (NIST) | CIS Controls v8.1 (CIS) |",
                "| --- | --- | --- | --- | --- |"]
        for c in item["controls"]:
            cis = ["%s (%s)" % (x["safeguard"], x["relationship"].lower()) for x in c["cis_v8_1"]]
            out.append("| %s | %s | %s | %s | %s |" % (c["control"], cell(c["iso27001"]), cell(c["sp800_171r3"]),
                                                     cell(c["csf2"]), cell(cis)))
        out.append("")
        if item["cpsf_1_1_draft"]:
            out += ["CPSF 1.1 (draft) Appendix C rows citing these controls:", "",
                    "| CPSF requirement | Cites | ISO/IEC 27001:2022 (CPSF) | IEC 62443-2-1:2024 | IEC 62443-3-3:2013 |",
                    "| --- | --- | --- | --- | --- |"]
            for r in item["cpsf_1_1_draft"]:
                out.append("| %s | %s | %s | %s | %s |" % (r["requirement"], cell(r["cites"]), cell(r["iso27001"]),
                                                          cell(r["iec62443_2_1"]), cell(r["iec62443_3_3"])))
            out.append("")
        else:
            out += ["CPSF 1.1 (draft) Appendix C: no row cites these controls.", ""]
        if item["meti_factory_checklist"]:
            out += ["METI factory guidelines Ver 1.1, Appendix E checklist (project reading, %s): %s"
                    % (item.get("meti_factory_level", "none"), item.get("meti_factory_note", "")), ""]
            out += ["- %s: %s" % (n, fl[n]) for n in item["meti_factory_checklist"]]
        else:
            out += ["METI factory guidelines Ver 1.1, Appendix E checklist: no matching item."]
        out.append("")
        if item["scs"]:
            out += ["SCS ★3/★4 evaluation criteria (project reading, %s): %s"
                    % (item.get("scs_level", "none"), item.get("scs_note", "")), ""]
            out += ["- %s (%s): %s" % (s["criterion"], s["level"], sl[s["criterion"]]) for s in item["scs"]]
        else:
            out += ["SCS ★3/★4 evaluation criteria: no matching criterion."]
        out.append("")
        if item.get("gap"):
            out += ["**Where the frameworks stop:** %s" % item["gap"], ""]
    return "\n".join(out).rstrip() + "\n"


def main():
    data, titles = load()
    missing = [i for i in titles if i not in {x["id"] for x in data["items"]}]
    if missing:
        raise SystemExit("crosswalk.yaml lacks items: %s" % ", ".join(missing))
    text = render(data, titles)
    if "--check" in sys.argv:
        if not OUT.is_file() or OUT.read_text() != text:
            raise SystemExit("STANDARDS.md is out of date; run tools/render_standards.py")
        print("STANDARDS.md is current")
    else:
        OUT.write_text(text)
        print("wrote STANDARDS.md")


if __name__ == "__main__":
    main()
