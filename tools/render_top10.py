"""Render TOP10.md from profiles/top10-core.yaml. --check fails if TOP10.md differs."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load_cases():
    """Every case in definitions/, keyed by case ID."""
    import yaml
    cases = {}
    for path in sorted((ROOT / "definitions").glob("*.yaml")):
        for step in yaml.safe_load(path.read_text()).get("steps", []):
            cases[step["id"]] = step
    return cases


def render(data, cases=None):
    cases = cases or load_cases()
    items = data["items"]
    base = sum(len(i["core"]) for i in items)
    overlay = sum(len(i.get("ot_overlay", [])) for i in items)
    out = ["# Third-Party Access Security Top 10", "",
           "Generated from [profiles/top10-core.yaml](profiles/top10-core.yaml) by",
           "`python tools/render_top10.py`. Edit the YAML, not this file.", "",
           "Suite: " + data["suite_version"] + ". " + data["status"], "",
           "Ten ways third-party access to your IT and OT systems goes wrong, each with",
           "one question to ask your vendors, OEMs and service providers. Each item is",
           "backed by two core tests in the acceptance test specification.", "",
           "**10 risks. 10 questions. %d core tests.**" % base, ""]
    for item in items:
        out += ["## %s %s" % (item["id"], item["title"]), "",
                "**Ask:** " + item["ask"], "", item["why"], "",
                "**Good looks like:** " + item["good"], "",
                "**In OT:** " + item["in_ot"], "",
                "**Example (illustrative, not a reported incident):** " + item["example"], ""]
        if item["public_cases"]:
            out += ["**Real incidents on public record:**", ""]
            for report in item["public_cases"]:
                out.append("- %s, [%s](%s): %s" % (report["when"], report["who"], report["url"], report["what"]))
            out.append("")
        else:
            out += ["**Real incidents on public record:** none found yet. If you know one, see "
                    "[CONTRIBUTING.md](CONTRIBUTING.md).", ""]
        out += ["**Further reading:** " + ", ".join(item["further_reading"]) + " in [SOURCES.md](SOURCES.md).", ""]
        out += [
                "**How the core tests check it:**", ""]
        for core in item["core"] + item.get("ot_overlay", []):
            case = cases[core["case"]]
            label = core["case"] + (" (OT overlay)" if core in item.get("ot_overlay", []) else "")
            out += ["- **%s.** %s" % (label, case["action"]),
                    "  *Passes when:* " + case["expected"]]
        if item["profile"] != "BASE-HUMAN":
            out += ["", "Applies only in the %s profile." % item["profile"]]
        out.append("")
    out += ["## How to use this list", "",
            "- **First hour:** follow [QUICKSTART.md](QUICKSTART.md).",
            "- **Procurement and vendor reviews:** ask the ten questions. A vague answer is a finding.",
            "- **Acceptance testing:** run the core tests for your profile: two per item, plus",
            "  %d more where the OT overlay applies. Full acceptance uses every case in the" % overlay,
            "  selected profile.",
            "- **Home:** <https://thirdpartyaccess.org>.",
            "- **Related lists:** see [RELATED.md](RELATED.md).",
            "- **Scope:** people and automated callers from suppliers, OEMs and managed service",
            "  providers, in IT and OT. TPA-10 applies only where AI agents are used.", "",
            "## Status", "",
            "Items are numbered, not ranked: there is no incident data or practitioner vote",
            "behind an order yet. The ten items and the core cases are project selections;",
            "the selection rule and its basis are in [BASIS.md](BASIS.md). This list is an",
            "awareness document, not a certification. Passing the core tests does not mean",
            "the whole specification was met.", ""]
    return "\n".join(out)


def main():
    import yaml
    text = render(yaml.safe_load((ROOT / "profiles/top10-core.yaml").read_text()))
    target = ROOT / "TOP10.md"
    if "--check" in sys.argv:
        if not target.exists() or target.read_text() != text:
            raise SystemExit("TOP10.md is out of date; run tools/render_top10.py")
        print("TOP10.md is current")
    else:
        target.write_text(text)
        print("wrote", target)


if __name__ == "__main__":
    main()
