"""Build the project site in site/ from profiles/top10-core.yaml, definitions/,
POLICY.md, BASIS.md and SOURCES.md.

Pages: index.html (overview), tpa-1.html ... tpa-10.html (one per item) and
mapping.html (items against SP 800-53 families and ATT&CK techniques), plus
sitemap.xml listing the canonical pages for search engines.
--check fails if any page differs from what would be built, or if site/
holds a file the builder does not produce.
Every page is self-contained: no scripts, no external assets, no tracking.
"""
import re
import sys
from html import escape as e
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPO = "https://github.com/third-party-access-security/acceptance-tests"
SITE = "https://thirdpartyaccess.org/"
# Files in site/ that the builder does not write. tools/make_og_image.py renders og.png;
# tools/build_checklist.py writes the checklist files.
STATIC = {"og.png", "checklist.xlsx", "checklist.pdf"}

STAGES = [("supplier", "Supplier", "People, shared logins, AI agents"),
          ("route", "Route", "VPNs, remote tools, modems"),
          ("boundary", "Access boundary", "Approve, limit, record, stop"),
          ("system", "Your system", "IT and OT targets")]

ICONS = [
    '<circle cx="8" cy="8" r="3"/><path d="M2 20c0-3.5 2.7-6 6-6s6 2.5 6 6"/><circle cx="17" cy="9" r="2.5"/><path d="M15 14.5c3.5-.6 7 1.6 7 5.5"/>',
    '<path d="M4 21V3h10v18"/><path d="M14 5l6 2v12l-6 2"/><circle cx="16.5" cy="13" r=".8"/>',
    '<path d="M20 12a8 8 0 1 1-2.6-5.9"/><path d="M20 3v4h-4"/><path d="M8.5 12.5l2.5 2.5 4.5-5"/>',
    '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3.5 2"/>',
    '<circle cx="8" cy="7" r="3"/><path d="M2 20c0-3.5 2.7-6 6-6 1.2 0 2.3.3 3.2.9"/><path d="M14 17h8"/><path d="M19 14l3 3-3 3"/>',
    '<circle cx="5" cy="12" r="2"/><circle cx="19" cy="5" r="2"/><circle cx="19" cy="19" r="2"/><path d="M7 12h5"/><path d="M12 12l5-6"/><path d="M12 12l5 6"/>',
    '<circle cx="8" cy="15" r="4"/><path d="M11 12l9-9"/><path d="M16 7l3 3"/><path d="M19 4l2 2"/>',
    '<path d="M6 3h9l4 4v14H6z"/><path d="M9 11h7"/><path d="M9 15h7"/><path d="M3 3l18 18"/>',
    '<circle cx="12" cy="12" r="9"/><rect x="8.5" y="8.5" width="7" height="7"/>',
    '<rect x="5" y="8" width="14" height="11" rx="2"/><path d="M12 8V4"/><circle cx="12" cy="3" r="1"/><circle cx="9.5" cy="13" r="1"/><circle cx="14.5" cy="13" r="1"/><path d="M9.5 16.5h5"/>',
]

FAMILIES = {"AC": "Access control", "AU": "Audit and accountability", "CM": "Configuration management",
            "IA": "Identification and authentication", "MA": "Maintenance", "PS": "Personnel security",
            "SA": "System and services acquisition", "SC": "System and communications protection"}

CSS = """
/* Layout: dark signage band, yellow inspection-tag numbers, cards on a cool grey ground. */
:root{
  --ink:#0f1c2b;--paper:#f3f5f7;--panel:#ffffff;--rule:#d5dbe2;--muted:#55616f;
  --tag:#ffc21a;--tag-ink:#1a1400;--link:#0b5c86;--band:#0f1c2b;--band-ink:#eef2f6;--band-muted:#a9b6c4;
  --bad:#b3261e;--bad-bg:#fbeceb;--good:#19703f;--good-bg:#e7f4ec;--ot:#6a3fa0;--ot-bg:#f1ebf8;
  --display:"Avenir Next Condensed","Roboto Condensed","Franklin Gothic Medium","Arial Narrow",system-ui,sans-serif;
  --body:system-ui,-apple-system,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif;
  --mono:ui-monospace,"SF Mono",Menlo,Consolas,monospace;
}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){color-scheme:dark;
  --ink:#e8edf2;--paper:#0c141d;--panel:#14202d;--rule:#2a3a4b;--muted:#9babbb;--link:#7cc4ea;--band:#070d14;
  --bad:#ff8a80;--bad-bg:#2d1614;--good:#7bd3a0;--good-bg:#11271b;--ot:#c9a8f0;--ot-bg:#211a2e}}
:root[data-theme="dark"]{color-scheme:dark;
  --ink:#e8edf2;--paper:#0c141d;--panel:#14202d;--rule:#2a3a4b;--muted:#9babbb;--link:#7cc4ea;--band:#070d14;
  --bad:#ff8a80;--bad-bg:#2d1614;--good:#7bd3a0;--good-bg:#11271b;--ot:#c9a8f0;--ot-bg:#211a2e}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
body{margin:0;background:var(--paper);color:var(--ink);font:16px/1.55 var(--body)}
a{color:var(--link)}
a:focus-visible,summary:focus-visible{outline:3px solid var(--tag);outline-offset:2px}
.wrap{max-width:70rem;margin:0 auto;padding:0 1.25rem}
.band{background:var(--band);color:var(--band-ink)}
.band .wrap{padding-top:2.75rem;padding-bottom:2.25rem}
.topnav{display:flex;flex-wrap:wrap;gap:1.25rem;font:600 .85rem/1 var(--body);margin-bottom:2rem}
.topnav a{color:var(--band-muted);text-decoration:none}
.topnav a:hover,.topnav a[aria-current]{color:var(--tag)}
.eyebrow{font:600 .8rem/1 var(--mono);letter-spacing:.12em;text-transform:uppercase;color:var(--tag);margin:0 0 1rem}
h1{font:700 clamp(2.2rem,5.5vw,4rem)/1 var(--display);letter-spacing:.01em;text-transform:uppercase;margin:0 0 1rem;text-wrap:balance}
.lede{font-size:1.2rem;line-height:1.5;max-width:42rem;color:var(--band-muted);margin:0 0 1.5rem}
.cta{display:flex;flex-wrap:wrap;gap:.75rem}
.btn{display:inline-block;padding:.7rem 1.1rem;border-radius:4px;font-weight:600;text-decoration:none;border:2px solid var(--tag)}
.btn.primary{background:var(--tag);color:var(--tag-ink)}
.btn.ghost{color:var(--band-ink)}
.draft{background:var(--tag);color:var(--tag-ink);font-size:.95rem}
.draft .wrap{padding-top:.8rem;padding-bottom:.8rem}
.draft a{color:var(--tag-ink);font-weight:600}
section{padding:2.5rem 0}
h2{font:700 1.85rem/1.1 var(--display);text-transform:uppercase;letter-spacing:.02em;margin:0 0 .4rem;text-wrap:balance}
.sub{color:var(--muted);margin:0 0 1.5rem;max-width:44rem}
.map{overflow-x:auto;background:var(--panel);border:1px solid var(--rule);border-radius:6px;padding:1rem}
.map svg{display:block;min-width:46rem;width:100%;height:auto}
.map .st{fill:var(--paper);stroke:var(--ink);stroke-width:2}
.map .st.on{fill:var(--tag);stroke:var(--tag-ink)}
.map .lbl{font:700 17px var(--display);text-transform:uppercase;letter-spacing:.06em;fill:var(--ink)}
.map .on-t{fill:var(--tag-ink)}
.map .cap{font:12.5px var(--body);fill:var(--muted)}
.map .pipe{stroke:var(--ink);stroke-width:2;fill:none}
.map .pin circle{fill:var(--tag);stroke:var(--tag-ink);stroke-width:1.5}
.map .pin text{font:700 14px var(--mono);fill:var(--tag-ink);text-anchor:middle}
.map .pin.me circle{fill:var(--ink);stroke:var(--ink)}
.map .pin.me text{fill:var(--paper)}
.lab{font:600 .7rem/1 var(--mono);letter-spacing:.06em;text-transform:uppercase;padding:.3rem .45rem;border-radius:3px;text-decoration:none;margin-left:auto}
.lab.pass{background:var(--good-bg);color:var(--good)}
.lab.fail{background:var(--bad-bg);color:var(--bad)}
.lab.notrun{background:var(--paper);color:var(--muted);border:1px solid var(--rule)}
.reading{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,18rem),1fr));gap:.8rem}
.read{display:flex;gap:.8rem;align-items:flex-start;background:var(--panel);border:1px solid var(--rule);border-radius:6px;padding:.85rem 1rem;text-decoration:none;color:var(--ink)}
.read:hover{border-color:var(--ink)}
.read b{flex:none;font:700 .78rem var(--mono);background:var(--tag);color:var(--tag-ink);border-radius:3px;padding:.2rem .4rem}
.read span{font-weight:600;line-height:1.35}
.terms{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,20rem),1fr));gap:1rem;margin:0}
.term{background:var(--panel);border:1px solid var(--rule);border-top:4px solid var(--tag);border-radius:6px;padding:1rem 1.15rem}
.term dt{font:700 1.15rem/1.15 var(--display);text-transform:uppercase;letter-spacing:.02em;margin-bottom:.4rem}
.term dd{margin:0;color:var(--muted)}
.phead{display:flex;gap:.8rem;align-items:center;margin-bottom:.8rem}
.pitem .wrap{display:flex;flex-direction:column;gap:.8rem}
.pitem p{margin:0}
.ph3{font:700 1rem/1.2 var(--display);text-transform:uppercase;letter-spacing:.04em;margin:.4rem 0 0}
.plist{margin:0;padding-left:1.2rem;display:flex;flex-direction:column;gap:.45rem;font-size:.93rem}
@media print{
  .noprint,.topnav,.draft a{display:none}
  body{background:#fff;color:#000;font-size:11pt}
  section{padding:0}
  .pitem{break-after:page;padding-top:.5rem}
  .pcover{break-after:page;padding-top:3rem}
  .pair div,.ot,.ask{border:1px solid #999}
  a{color:#000}
}
.reports{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,22rem),1fr));gap:1rem}
.report{display:flex;gap:1rem;background:var(--panel);border:1px solid var(--rule);border-left:6px solid var(--ink);border-radius:6px;padding:1rem 1.1rem}
.report.empty{border-left-color:var(--rule);border-style:dashed}
.year{flex:none;font:700 1.6rem/1 var(--display);color:var(--ink);min-width:3.2rem}
.report.empty .year{color:var(--muted)}
.rbody{display:flex;flex-direction:column;gap:.45rem}
.rbody p{margin:0}
.rbody a{font-weight:600}
.seen{align-self:flex-start;display:inline-flex;gap:.35rem;align-items:center;font:600 .72rem/1.2 var(--body);padding:.3rem .5rem;border-radius:3px;border:1px solid var(--ink);color:var(--ink)}
.seen .doc{width:.95rem;height:.95rem;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
.tiles{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,12.5rem),1fr));gap:1rem}
.tile{display:flex;flex-direction:column;gap:.6rem;background:var(--panel);border:1px solid var(--rule);border-radius:6px;padding:1rem 1.05rem;text-decoration:none;color:var(--ink);transition:transform .12s ease,border-color .12s ease,box-shadow .12s ease}
.tile:hover{border-color:var(--ink);transform:translateY(-2px);box-shadow:0 6px 18px rgba(15,28,43,.12)}
.tile:focus-visible{outline:3px solid var(--tag);outline-offset:2px}
@media (prefers-reduced-motion:reduce){.tile{transition:none}.tile:hover{transform:none}}
.tile-top{display:flex;justify-content:space-between;align-items:center}
.tile h3{font:700 1.2rem/1.1 var(--display);text-transform:uppercase;letter-spacing:.02em;margin:0;text-wrap:balance}
.tile-ask{margin:0;color:var(--muted);font-size:.92rem;line-height:1.4;flex:1}
.tile-foot{display:flex;justify-content:space-between;align-items:center;gap:.5rem;border-top:1px solid var(--rule);padding-top:.6rem;font-size:.8rem}
.stage{font:600 .68rem/1 var(--mono);letter-spacing:.08em;text-transform:uppercase;color:var(--muted)}
.go{font-weight:700;color:var(--link);white-space:nowrap}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,21rem),1fr));gap:1.25rem}
.card{background:var(--panel);border:1px solid var(--rule);border-radius:6px;display:flex;flex-direction:column}
.card header{display:flex;gap:.9rem;align-items:center;padding:1.1rem 1.25rem .6rem}
.num{flex:none;width:2.6rem;height:2.6rem;border-radius:50%;background:var(--tag);color:var(--tag-ink);display:grid;place-items:center;font:700 1.05rem var(--mono)}
.num.big{width:4.2rem;height:4.2rem;font-size:1.6rem}
.card h3{font:700 1.35rem/1.15 var(--display);text-transform:uppercase;letter-spacing:.02em;margin:0;flex:1;text-wrap:balance}
.card h3 a{color:inherit;text-decoration:none}
.card h3 a:hover{text-decoration:underline}
.ico{flex:none;width:2rem;height:2rem;stroke:var(--muted);fill:none;stroke-width:1.6;stroke-linecap:round;stroke-linejoin:round}
.ico.big{width:3.4rem;height:3.4rem;stroke:var(--band-muted)}
.body{padding:0 1.25rem 1.1rem;display:flex;flex-direction:column;gap:.8rem;flex:1}
.ask{font-size:1.1rem;line-height:1.4;font-weight:600;margin:0;padding:.75rem .9rem;border-left:4px solid var(--tag);background:var(--paper)}
.ask.big{font-size:1.45rem;padding:1.1rem 1.25rem;background:var(--panel);border:1px solid var(--rule);border-left:6px solid var(--tag);border-radius:4px}
.label{display:block;font:600 .7rem/1 var(--mono);letter-spacing:.1em;text-transform:uppercase;color:var(--muted);margin-bottom:.45rem}
.why{margin:0;color:var(--muted)}
.pair{display:grid;gap:.6rem;margin:0}
.pair.wide{grid-template-columns:repeat(auto-fit,minmax(min(100%,20rem),1fr));gap:1rem}
.pair div{padding:.7rem .85rem;border-radius:4px;font-size:.95rem}
.pair.wide div{padding:1.1rem 1.25rem;font-size:1.02rem}
.pair dt{font:600 .7rem/1 var(--mono);letter-spacing:.1em;text-transform:uppercase;margin-bottom:.4rem}
.pair dd{margin:0}
.fails{background:var(--bad-bg);border-top:4px solid var(--bad)}.fails dt{color:var(--bad)}
.good{background:var(--good-bg);border-top:4px solid var(--good)}.good dt{color:var(--good)}
.more{margin-top:auto;padding:.85rem 1.25rem;border-top:1px solid var(--rule);font-weight:600;text-decoration:none;display:flex;justify-content:space-between}
.more:hover{background:var(--paper)}
.ot{background:var(--ot-bg);border-left:6px solid var(--ot);border-radius:4px;padding:1.1rem 1.25rem}
.ot .label{color:var(--ot)}
.ot p{margin:0}
.tests{display:flex;flex-direction:column;gap:1rem}
.test{display:grid;grid-template-columns:minmax(0,1fr) auto minmax(0,1fr);gap:0;background:var(--panel);border:1px solid var(--rule);border-radius:6px;overflow:hidden}
.test .id{grid-column:1/-1;display:flex;gap:.6rem;align-items:center;padding:.6rem 1rem;border-bottom:1px solid var(--rule);font:600 .82rem var(--mono)}
.test .id .chip{font-family:var(--body)}
.test .try,.test .must{padding:1rem}
.test .arrow{display:grid;place-items:center;padding:0 .4rem;color:var(--muted);font:700 1.4rem var(--body)}
.test .must{background:var(--good-bg)}
.test .must .label{color:var(--good)}
.test p{margin:0}
@media (max-width:40rem){.test{grid-template-columns:1fr}.test .arrow{padding:.2rem;transform:rotate(90deg)}}
.chips{display:flex;flex-wrap:wrap;gap:.5rem;margin:0;padding:0;list-style:none}
.chip{display:inline-block;padding:.35rem .6rem;border-radius:999px;border:1px solid var(--rule);background:var(--panel);font:600 .85rem/1.2 var(--body)}
.chip b{font-family:var(--mono);font-size:.8rem;margin-right:.3rem}
.chip.ot{background:var(--ot-bg);border-color:var(--ot);color:var(--ot);padding:.2rem .5rem;font-size:.72rem;border-radius:3px;border-left-width:1px}
.maps{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,19rem),1fr));gap:1rem}
.box{background:var(--panel);border:1px solid var(--rule);border-radius:6px;padding:1.1rem 1.25rem;display:flex;flex-direction:column;gap:.6rem}
.box h3{font:700 1.05rem/1.2 var(--display);text-transform:uppercase;letter-spacing:.04em;margin:0}
.box p{margin:0;color:var(--muted);font-size:.93rem}
.req{display:flex;flex-direction:column;gap:.45rem;margin:0;padding:0;list-style:none}
.req li{display:flex;gap:.6rem;align-items:baseline}
.req b{font:700 .8rem var(--mono);background:var(--paper);border:1px solid var(--rule);border-radius:3px;padding:.1rem .35rem}
.pager{display:grid;grid-template-columns:1fr 1fr;gap:1rem}
.pager a{display:flex;flex-direction:column;gap:.2rem;background:var(--panel);border:1px solid var(--rule);border-radius:6px;padding:1rem 1.25rem;text-decoration:none}
.pager a:hover{border-color:var(--ink)}
.pager .next{text-align:right}
.pager small{color:var(--muted);font:600 .72rem var(--mono);letter-spacing:.1em;text-transform:uppercase}
.pager span{font:700 1.15rem/1.2 var(--display);text-transform:uppercase;color:var(--ink)}
.hero{display:flex;gap:1.25rem;align-items:center}
.steps{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,17rem),1fr));gap:1.25rem}
.step{background:var(--panel);border:1px solid var(--rule);border-top:5px solid var(--ink);border-radius:6px;padding:1.1rem 1.25rem}
.step b{display:block;font:700 1.25rem/1.15 var(--display);text-transform:uppercase;margin-bottom:.4rem}
.step p{margin:0 0 .6rem;color:var(--muted)}
.dl{font-weight:600}
.sub.dl{margin-top:1rem}
.matrix{overflow-x:auto;background:var(--panel);border:1px solid var(--rule);border-radius:6px}
.matrix table{border-collapse:collapse;width:100%;min-width:44rem;font-size:.9rem}
.matrix th,.matrix td{border-bottom:1px solid var(--rule);padding:.55rem .6rem;text-align:center}
.matrix thead th{font:600 .72rem/1.2 var(--mono);letter-spacing:.04em;vertical-align:bottom;color:var(--muted)}
.matrix thead th span{display:block;font:500 .7rem/1.2 var(--body);letter-spacing:0;text-transform:none;margin-top:.2rem}
.matrix tbody th{text-align:left;font-weight:600;white-space:nowrap}
.matrix tbody th a{text-decoration:none;color:var(--ink);display:flex;gap:.5rem;align-items:center}
.matrix tbody th .num{width:1.7rem;height:1.7rem;font-size:.75rem}
.dot{display:inline-block;width:.95rem;height:.95rem;border-radius:50%;background:var(--ink)}
.dot.ics{background:var(--ot)}
.none{color:var(--muted);font-size:.8rem}
.mark{display:inline-block;width:1rem;height:1rem;border-radius:50%;border:2px solid var(--ink);vertical-align:middle}
.mark.direct{background:var(--ink)}
.mark.partial{background:linear-gradient(90deg,var(--ink) 50%,transparent 50%)}
.mark.none{border:0;width:.8rem;height:2px;border-radius:0;background:var(--muted)}
.legend{display:flex;flex-wrap:wrap;gap:1.25rem;font-size:.88rem;color:var(--muted);margin:.75rem 0 0}
.legend span{display:flex;gap:.45rem;align-items:center}
footer{border-top:1px solid var(--rule);color:var(--muted);font-size:.9rem}
footer .wrap{padding-top:1.5rem;padding-bottom:3rem;display:flex;flex-direction:column;gap:.6rem;max-width:52rem;margin-left:auto;margin-right:auto}
footer p{margin:0}
"""


def load_policy():
    """P-number -> requirement title, from the register table in POLICY.md."""
    rows = re.findall(r"^\| (P\d\d) \| ([^|]+) \|", (ROOT / "POLICY.md").read_text(), re.M)
    return {pid: title.strip() for pid, title in rows}


def load_basis():
    """Item ID -> industry practice basis text, from BASIS.md."""
    rows = re.findall(r"^\| (TPA-\d+) \| ([^|]+) \|$", (ROOT / "BASIS.md").read_text(), re.M)
    return {iid: text.strip() for iid, text in rows}


def load_sources():
    """S-number -> (title, url), from SOURCES.md."""
    rows = re.findall(r"^\| (S\d\d) \| \[([^\]]+)\]\(([^)]+)\)", (ROOT / "SOURCES.md").read_text(), re.M)
    return {sid: (title, url) for sid, title, url in rows}


def load_glossary():
    """[(term, meaning)] from the table in GLOSSARY.md."""
    rows = re.findall(r"^\| ([^|]+?) \| ([^|]+?) \|$", (ROOT / "GLOSSARY.md").read_text(), re.M)
    return [(term, meaning) for term, meaning in rows if term not in ("Term", "---")]


LAB = "examples/openssh-lab/records/results.json"
DOC_ICON = ('<svg class="doc" viewBox="0 0 24 24" aria-hidden="true"><path d="M6 3h9l4 4v14H6z"/><path d="M14 3v5h5"/><path d="M9 13h7"/><path d="M9 17h5"/></svg>')


def load_crosswalk():
    """standards/crosswalk.yaml: where a core-test PASS is evidence for other frameworks."""
    import yaml
    path = ROOT / "standards/crosswalk.yaml"
    return yaml.safe_load(path.read_text()) if path.is_file() else {"items": []}


XWALK_COLUMNS = [
    ("iso27001", "ISO/IEC 27001", "2022 Annex A, via NIST"), ("sp800_171r3", "SP 800-171", "Rev. 3"),
    ("csf2", "CSF", "2.0, via NIST"), ("cis", "CIS Controls", "v8.1, via CIS"), ("cpsf", "CPSF", "1.1 draft, METI"),
    ("iec62443_2_1", "IEC 62443-2-1", "2024, as cited by CPSF"), ("iec62443_3_3", "IEC 62443-3-3", "2013, as cited by CPSF"),
    ("meti_factory", "METI factory", "Ver 1.1 checklist, our reading"), ("scs", "SCS", "3/4-star criteria, our reading"),
]
MARK_LABEL = {"direct": "Has a counterpart for the item's primary control",
              "partial": "Has counterparts only for related or generic controls", "none": "No counterpart"}
# The two project-reading columns are judged on the item's central failure, not on controls.
READING_LABEL = {"direct": "Our reading: addresses the item's central failure",
                 "partial": "Our reading: addresses it only in part", "none": "No counterpart"}


def load_lab():
    """Case ID -> result from the example lab run, if one is recorded."""
    import json
    path = ROOT / LAB
    if not path.is_file():
        return {}
    record = json.loads(path.read_text())
    out = {r["case"]: r["result"] for r in record["results"]}
    for r in record.get("not_run", []):
        for case in re.findall(r"TPA-\d{3}\.\d{2}", r["case"]):
            out.setdefault(case, "NOT_RUN")
    return out


def checklist_links(inline=False):
    """Download links for the blank core-test checklist."""
    links = ('<a href="checklist.xlsx" download>Excel</a> &middot; '
             '<a href="checklist.pdf" download>PDF</a>')
    return links if inline else '<p class="dl">Blank checklist: %s</p>' % links


def page_name(item):
    return item["id"].lower() + ".html"


# Site icon: a visitor badge on a lanyard, in the band navy and the yellow of the
# inspection-tag numbers. Drawn without text so it stays legible at 16 px.
FAVICON = (
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">'
    '<rect width="64" height="64" rx="14" fill="#0f1c2b"/>'
    '<path d="M26 4 V12 M38 4 V12" stroke="#ffc21a" stroke-width="4" stroke-linecap="round"/>'
    '<rect x="25" y="9" width="14" height="7" rx="2" fill="#eef2f6"/>'
    '<rect x="14" y="14" width="36" height="44" rx="6" fill="#eef2f6"/>'
    '<circle cx="32" cy="29" r="6.5" fill="#0f1c2b"/>'
    '<path d="M21 46 C21 39 25.5 36.5 32 36.5 C38.5 36.5 43 39 43 46 Z" fill="#0f1c2b"/>'
    '<path d="M14 48 H50 V52 Q50 58 44 58 H20 Q14 58 14 52 Z" fill="#ffc21a"/>'
    '</svg>\n')


def head(title, description, path=""):
    """Page head. path is the page's file name, or "" for the home page."""
    social = [('<meta property="og:%s" content="%s">' % (k, e(v))) for k, v in (
        ("type", "website"), ("site_name", "Third-Party Access Security Top 10"), ("title", title),
        ("description", description), ("url", SITE + path), ("image", SITE + "og.png"),
        ("image:width", "1200"), ("image:height", "627"),
        ("image:alt", "Third-Party Access Security Top 10: a visitor badge and the numbers 1 to 10"))]
    social.append('<meta name="twitter:card" content="summary_large_image">')
    return ["<!DOCTYPE html>", '<html lang="en">', "<head>", '<meta charset="utf-8">',
            '<meta name="viewport" content="width=device-width, initial-scale=1">',
            '<link rel="icon" href="favicon.svg" type="image/svg+xml">',
            '<meta name="theme-color" content="#0f1c2b">',
            "<title>%s</title>" % e(title), '<meta name="description" content="%s">' % e(description),
            '<link rel="canonical" href="%s">' % e(SITE + path)] + social + [
            "<style>" + CSS + "</style>", "</head>", "<body>"]


def topnav(current):
    links = [("index.html", "Top 10"), ("mapping.html", "Standards map"), ("glossary.html", "Glossary"),
             ("print.html", "Print all"), (REPO, "Specification and tests"),
             (REPO + "/blob/main/CONTRIBUTING.md", "Comment")]
    out = ['<nav class="topnav" aria-label="Site">']
    for href, label in links:
        mark = ' aria-current="page"' if href == current else ""
        out.append('<a href="%s"%s>%s</a>' % (href, mark, e(label)))
    out.append("</nav>")
    return "".join(out)


def draft_note(version):
    return ('<div class="draft"><div class="wrap"><strong>Unreviewed draft, %s.</strong> One author, '
            "with AI assistance. No independent review and no run against a real system yet; one "
            '<a href="%s/blob/main/examples/openssh-lab/README.md">example lab run</a>. '
            '<a href="%s/blob/main/OPEN_QUESTIONS.md">See where it is weakest</a> or '
            '<a href="%s/issues/new/choose">tell us what is wrong</a>.</div></div>' % (e(version), REPO, REPO, REPO))


def footer():
    return ['<footer><div class="wrap">',
            "<p>This is an awareness document, not a certification. Passing the core tests does not mean "
            "the whole specification was met.</p>",
            "<p>Maintained by Roy Kikuchi, who is employed by a supplier of privileged remote access "
            "products. This is personal work, not sponsored or endorsed by that employer. It names no "
            'product and gives no ranking. <a href="%s/blob/main/MAINTAINERS.md">Disclosure</a>.</p>' % REPO,
            '<p>Specification text: <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>. '
            'Code: Apache-2.0. MITRE ATT&amp;CK&reg; terms: see <a href="%s/blob/main/NOTICE">NOTICE</a>. '
            'How it relates to <a href="%s/blob/main/RELATED.md">other lists</a>. '
            "These pages use no scripts, cookies or trackers.</p>" % (REPO, REPO),
            "</div></footer>", "</body>", "</html>", ""]


def route_map(items, current=None):
    """SVG of the access path; one numbered pin per item at the stage where it fails."""
    width, box_w, box_h, gap, top = 940, 200, 150, 40, 20
    title = "Where the ten failures happen along an access path"
    out = ['<svg viewBox="0 0 %d 200" role="img" aria-labelledby="map-title">' % width,
           '<title id="map-title">%s</title>' % title]
    for index, (key, label, caption) in enumerate(STAGES):
        x = 20 + index * (box_w + gap)
        on = current is not None and current["stage"] == key
        if index:
            out.append('<path class="pipe" d="M%d %d h%d m-9 -6 l9 6 l-9 6"/>' % (x - gap + 4, top + 44, gap - 8))
        out += ['<rect class="st%s" x="%d" y="%d" width="%d" height="%d" rx="4"/>'
                % (" on" if on else "", x, top, box_w, box_h),
                '<text class="lbl%s" x="%d" y="%d">%s</text>' % (" on-t" if on else "", x + 16, top + 34, e(label)),
                '<text class="cap%s" x="%d" y="%d">%s</text>' % (" on-t" if on else "", x + 16, top + 56, e(caption))]
        here = [(n + 1, item) for n, item in enumerate(items) if item["stage"] == key]
        for slot, (number, item) in enumerate(here):
            cx = x + 34 + slot * 44
            me = " me" if current is item else ""
            out += ['<a class="pin%s" href="%s"><title>%s</title>' % (me, page_name(item), e(item["title"])),
                    '<circle cx="%d" cy="%d" r="17"/>' % (cx, top + 108),
                    '<text x="%d" y="%d">%d</text></a>' % (cx, top + 113, number)]
    out.append("</svg>")
    return "".join(out)


def split_controls(item):
    """(family code or None, control text) for each control of an item."""
    out = []
    for control in item["controls"]:
        match = re.match(r"SP 800-53 ([A-Z]{2})-", control)
        out.append((match.group(1) if match else None, control))
    return out


def requirements_of(item, cases):
    seen = []
    for core in item["core"] + item.get("ot_overlay", []):
        for pid in cases[core["case"]].get("requirements", []):
            if pid not in seen:
                seen.append(pid)
    return seen


def build_index(data, items, cases):
    base = sum(len(i["core"]) for i in items)
    overlay = sum(len(i.get("ot_overlay", [])) for i in items)
    out = head("Third-Party Access Security Top 10",
               "Ten ways third-party access to IT and OT systems goes wrong, each with one question to ask "
               "and two tests to run. Unreviewed draft.")
    out += ['<div class="band"><div class="wrap">', topnav("index.html"),
            '<p class="eyebrow">Vendors, OEMs, service providers and their AI agents</p>',
            "<h1>Third-Party Access Security Top 10</h1>",
            '<p class="lede">Ten ways outside access to your IT and OT systems goes wrong. '
            "Each comes with one question to ask and two tests to run.</p>",
            '<div class="cta"><a class="btn primary" href="#items">See the Top 10</a>'
            '<a class="btn ghost" href="mapping.html">Standards map</a></div>',
            "</div></div>", draft_note(data["suite_version"]), "<main>",
            '<section><div class="wrap"><h2>Where access goes wrong</h2>',
            '<p class="sub">Follow an outside session from the supplier to your system. Each number marks '
            "where one of the ten failures happens. Select a number to open it.</p>",
            '<div class="map">' + route_map(items) + "</div></div></section>",
            '<section id="items"><div class="wrap"><h2>The Top 10</h2>',
            '<p class="sub">%d risks, %d questions, %d core tests. Numbered, not ranked. '
            "Open one to see how it fails, what good looks like and how it is tested.</p>"
            % (len(items), len(items), base), '<div class="tiles">']
    stage_names = {key: label for key, label, _ in STAGES}
    for number, item in enumerate(items, 1):
        out += ['<a class="tile" href="%s">' % page_name(item),
                '<div class="tile-top"><span class="num" aria-hidden="true">%d</span>'
                '<svg class="ico" viewBox="0 0 24 24" aria-hidden="true">%s</svg></div>'
                % (number, ICONS[number - 1]),
                '<h3>%s</h3>' % e(item["title"]),
                '<p class="tile-ask">%s</p>' % e(item["ask"]),
                ('<span class="seen">%sHas happened</span>' % DOC_ICON) if item["public_cases"] else "",
                '<div class="tile-foot"><span class="stage">%s</span><span class="go">Open %s '
                '<span aria-hidden="true">&rarr;</span></span></div>'
                % (e(stage_names[item["stage"]]), e(item["id"])),
                "</a>"]
    out += ["</div></div></section>",
            '<section><div class="wrap"><h2>How to use it</h2>',
            '<p class="sub">Start small. The ten questions cost an hour. The tests cost more and prove more.</p>',
            '<div class="steps">',
            '<div class="step"><b>In an hour</b><p>Pick one access path, ask the ten questions and read the '
            'tests for one weak item.</p><a href="%s/blob/main/QUICKSTART.md">First-hour guide</a></div>' % REPO,
            '<div class="step"><b>In a vendor review</b><p>Ask the ten questions. A vague answer is a finding. '
            'Answers are not test results.</p><a href="mapping.html">Map to your standards</a></div>',
            '<div class="step"><b>In acceptance testing</b><p>Run the %d core tests, plus %d more in OT, then '
            'the full set for your profile.</p>' % (base, overlay) + checklist_links() +
            '<a href="%s">Specification and tests</a></div>' % REPO,
            "</div></div></section>",
            "</main>"]
    return "\n".join(out + footer())


def build_item(data, items, index, cases, policy, basis, sources):
    item = items[index]
    number = index + 1
    out = head("%s %s | Third-Party Access Security Top 10" % (item["id"], item["title"]), item["ask"],
               page_name(item))
    out += ['<div class="band"><div class="wrap">', topnav(page_name(item)),
            '<p class="eyebrow">%s of the Third-Party Access Security Top 10</p>' % e(item["id"]),
            '<div class="hero"><div class="num big" aria-hidden="true">%d</div>'
            '<svg class="ico big" viewBox="0 0 24 24" aria-hidden="true">%s</svg></div>' % (number, ICONS[index]),
            "<h1>%s</h1>" % e(item["title"]),
            '<p class="lede">%s</p>' % e(item["why"]),
            "</div></div>", draft_note(data["suite_version"]), "<main>",
            '<section><div class="wrap">',
            '<p class="ask big"><span class="label">Ask your supplier</span>%s</p>' % e(item["ask"]),
            "</div></section>",
            '<section><div class="wrap"><h2>Where it happens</h2>',
            '<p class="sub">On the access path, this failure sits at the highlighted stage.</p>',
            '<div class="map">' + route_map(items, item) + "</div></div></section>",
            '<section><div class="wrap"><h2>Failure and fix</h2>',
            '<dl class="pair wide"><div class="fails"><dt>Fails like this (illustrative, not a reported incident)</dt>'
            "<dd>%s</dd></div>" % e(item["example"]),
            '<div class="good"><dt>Good looks like</dt><dd>%s</dd></div></dl>' % e(item["good"]),
            "</div></section>",
            '<section><div class="wrap"><h2>Real incidents</h2>',
            '<p class="sub">This failure has happened. Below are examples on public record, from government '
            "advisories, court records and legislative records. They are the ones found so far, not a count of "
            "how often it happens. Victims, vendors and products are not named here; the source has the "
            "detail.</p>"]
    if item["public_cases"]:
        out.append('<div class="reports">')
        for report in item["public_cases"]:
            out.append('<article class="report"><div class="year">%s</div><div class="rbody">'
                       '<span class="label">%s</span><p>%s</p>'
                       '<a href="%s">Read the source <span aria-hidden="true">&rarr;</span></a></div></article>'
                       % (e(report["when"]), e(report["who"]), e(report["what"]), e(report["url"])))
        out.append("</div>")
    else:
        out.append('<div class="report empty"><div class="year">?</div><div class="rbody"><p>No incident on '
                   "public record found yet. That does not mean it has not happened. The example above is "
                   "illustrative.</p>"
                   '<a href="%s/issues/new/choose">Know one? Tell us <span aria-hidden="true">&rarr;</span></a>'
                   "</div></div>" % REPO)
    out += ["</div></section>",
            '<section><div class="wrap"><h2>In OT</h2>',
            '<div class="ot"><span class="label">Operational technology</span><p>%s</p></div>' % e(item["in_ot"]),
            "</div></section>",
            '<section><div class="wrap"><h2>How the core tests check it</h2>',
            '<p class="sub">Each test tries the failure on purpose. It passes only if the failure is stopped or '
            "detected.</p>", '<div class="tests">']
    for core in item["core"] + item.get("ot_overlay", []):
        case = cases[core["case"]]
        tag = ' <span class="chip ot">OT overlay</span>' if core in item.get("ot_overlay", []) else ""
        lab = load_lab().get(core["case"])
        if lab:
            tag += (' <a class="lab %s" href="%s/blob/main/examples/openssh-lab/records/RESULTS.md">'
                    "Lab example: %s</a>" % (lab.lower().replace("_", ""), REPO, lab))
        out.append('<div class="test"><div class="id">%s%s</div>'
                   '<div class="try"><span class="label">Try</span><p>%s</p></div>'
                   '<div class="arrow" aria-hidden="true">&rarr;</div>'
                   '<div class="must"><span class="label">Passes when</span><p>%s</p></div></div>'
                   % (e(core["case"]), tag, e(case["action"]), e(case["expected"])))
    out.append("</div>")
    out.append('<p class="sub dl">Checklist of all core tests: ' + checklist_links(inline=True) + "</p>")
    if item["profile"] != "BASE-HUMAN":
        out.append('<p class="sub" style="margin-top:1rem">Applies only where AI agents are used '
                   "(profile %s).</p>" % e(item["profile"]))
    out.append("</div></section>")
    controls = split_controls(item)
    out += ['<section><div class="wrap"><h2>Mapped to</h2>',
            '<p class="sub">What this item draws on. The mapping is the author\'s reading; see BASIS.md.</p>',
            '<div class="maps">', '<div class="box"><h3>Controls</h3><ul class="chips">']
    for family, control in controls:
        name = FAMILIES.get(family, "") if family else ""
        out.append('<li class="chip" title="%s">%s</li>' % (e(name), e(control)))
    out.append("</ul></div>")
    techniques = [(t, "Enterprise") for t in item["attack_enterprise"]] + [(t, "ICS") for t in item["attack_ics"]]
    out.append('<div class="box"><h3>MITRE ATT&amp;CK&reg;</h3>')
    if techniques:
        out.append('<ul class="chips">')
        for technique, matrix in techniques:
            code, _, name = technique.partition(" ")
            out.append('<li class="chip%s"><b>%s</b>%s</li>' % (" ot" if matrix == "ICS" else "", e(code), e(name)))
        out.append("</ul><p>Purple: ICS matrix. Others: Enterprise matrix.</p>")
    else:
        out.append("<p>No technique is mapped. This failure is about authorization logic, which ATT&amp;CK "
                   "does not describe as a technique.</p>")
    out.append("</div>")
    reqs = requirements_of(item, cases)
    out.append('<div class="box"><h3>Requirements tested</h3><ul class="req">')
    for pid in reqs:
        out.append("<li><b>%s</b>%s</li>" % (e(pid), e(policy.get(pid, ""))))
    out.append("</ul></div>")
    text = basis.get(item["id"], "")
    cited = sorted(set(re.findall(r"S\d\d", text)))
    out.append('<div class="box"><h3>Industry practice</h3><p>%s</p>' % e(text))
    if cited:
        out.append('<ul class="chips">')
        for sid in cited:
            if sid in sources:
                title, url = sources[sid]
                out.append('<li class="chip"><b>%s</b><a href="%s">%s</a></li>' % (e(sid), e(url), e(title)))
        out.append("</ul>")
    out.append("</div></div></div></section>")
    out += ['<section><div class="wrap"><h2>Further reading</h2>',
            '<p class="sub">Where to read more on this failure, from the sources this suite cites.</p>',
            '<div class="reading">']
    for sid in item["further_reading"]:
        title, url = sources[sid]
        out.append('<a class="read" href="%s"><b>%s</b><span>%s</span></a>' % (e(url), e(sid), e(title)))
    out += ["</div></div></section>"]
    prev_item = items[index - 1] if index else None
    next_item = items[index + 1] if index + 1 < len(items) else None
    out.append('<section><div class="wrap"><nav class="pager" aria-label="Items">')
    out.append('<a href="%s"><small>Previous</small><span>%s</span></a>'
               % ((page_name(prev_item), e(prev_item["id"] + " " + prev_item["title"])) if prev_item
                  else ("index.html", "All ten")))
    out.append('<a class="next" href="%s"><small>Next</small><span>%s</span></a>'
               % ((page_name(next_item), e(next_item["id"] + " " + next_item["title"])) if next_item
                  else ("mapping.html", "Standards map")))
    out += ["</nav></div></section>", "</main>"]
    return "\n".join(out + footer())


def build_mapping(data, items):
    families = sorted({f for item in items for f, _ in split_controls(item) if f})
    techniques = []
    for item in items:
        for t in [("E", x) for x in item["attack_enterprise"]] + [("I", x) for x in item["attack_ics"]]:
            if t not in techniques:
                techniques.append(t)
    out = head("Standards map | Third-Party Access Security Top 10",
               "The ten items mapped to NIST SP 800-53, MITRE ATT&CK and the frameworks a PASS gives evidence for.",
               "mapping.html")
    out += ['<div class="band"><div class="wrap">', topnav("mapping.html"),
            '<p class="eyebrow">Third-Party Access Security Top 10</p>', "<h1>Standards map</h1>",
            '<p class="lede">Which control families and attack techniques each item draws on. Use it to '
            "connect the ten to the framework you already report against.</p>",
            "</div></div>", draft_note(data["suite_version"]), "<main>",
            '<section><div class="wrap"><h2>NIST SP 800-53 control families</h2>',
            '<p class="sub">A dot means the item cites at least one control in that family. Hover a dot for '
            "the controls.</p>", '<div class="matrix"><table><thead><tr><th scope="col">Item</th>']
    for family in families:
        out.append('<th scope="col">%s<span>%s</span></th>' % (e(family), e(FAMILIES.get(family, ""))))
    out.append('<th scope="col">Other<span>Outside SP 800-53</span></th></tr></thead><tbody>')
    for number, item in enumerate(items, 1):
        out.append('<tr><th scope="row"><a href="%s"><span class="num">%d</span>%s</a></th>'
                   % (page_name(item), number, e(item["title"])))
        controls = split_controls(item)
        for family in families:
            hits = [c for f, c in controls if f == family]
            out.append('<td>%s</td>' % ('<span class="dot" title="%s" role="img" aria-label="%s"></span>'
                                        % (e(", ".join(hits)), e(", ".join(hits))) if hits else ""))
        other = [c for f, c in controls if not f]
        out.append('<td>%s</td></tr>' % ('<span class="none">%s</span>' % e(", ".join(other)) if other else ""))
    out += ["</tbody></table></div>",
            '<p class="sub" style="margin-top:1rem">Several cited controls are in no SP 800-53B baseline. '
            '<a href="%s/blob/main/BASIS.md">BASIS.md</a> lists which, and why they are cited anyway.</p>' % REPO,
            "</div></section>",
            '<section><div class="wrap"><h2>MITRE ATT&amp;CK&reg; techniques</h2>',
            '<p class="sub">The techniques an outside party would use to exploit each failure. Items with no '
            "dot are about authorization logic, which ATT&amp;CK does not describe as a technique.</p>",
            '<div class="matrix"><table><thead><tr><th scope="col">Item</th>']
    for kind, technique in techniques:
        code, _, name = technique.partition(" ")
        out.append('<th scope="col">%s<span>%s</span></th>' % (e(code), e(name)))
    out.append("</tr></thead><tbody>")
    for number, item in enumerate(items, 1):
        out.append('<tr><th scope="row"><a href="%s"><span class="num">%d</span>%s</a></th>'
                   % (page_name(item), number, e(item["title"])))
        mine = set(item["attack_enterprise"]) | set(item["attack_ics"])
        for kind, technique in techniques:
            out.append('<td>%s</td>' % ('<span class="dot%s" role="img" aria-label="%s"></span>'
                                        % (" ics" if kind == "I" else "", e(technique)) if technique in mine else ""))
        out.append("</tr>")
    out += ["</tbody></table></div>",
            '<div class="legend"><span><span class="dot"></span>Enterprise matrix</span>'
            '<span><span class="dot ics"></span>ICS matrix</span>'
            '<span>Checked against ATT&amp;CK v20.1 published data</span></div>',
            "</div></section>"]
    out += crosswalk_section(items, load_crosswalk())
    out.append("</main>")
    return "\n".join(out + footer())


def crosswalk_section(items, xwalk):
    from render_standards import marks
    by_id = {x["id"]: x for x in xwalk["items"]}
    if not by_id:
        return []
    out = ['<section><div class="wrap"><h2>Where a PASS is evidence for other frameworks</h2>',
           '<p class="sub">A filled circle means the framework has a counterpart for the item\'s primary '
           "SP 800-53 control. A half circle means it has counterparts only for related or generic controls. A dash means "
           "it has none. Evidence for a control is not compliance with the framework. Hover a mark for the "
           "references.</p>", '<div class="matrix"><table><thead><tr><th scope="col">Item</th>']
    for _, name, note in XWALK_COLUMNS:
        out.append('<th scope="col">%s<span>%s</span></th>' % (e(name), e(note)))
    out.append("</tr></thead><tbody>")
    for number, item in enumerate(items, 1):
        m = marks(by_id[item["id"]])
        out.append('<tr><th scope="row"><a href="%s"><span class="num">%d</span>%s</a></th>'
                   % (page_name(item), number, e(item["title"])))
        for key, _, _ in XWALK_COLUMNS:
            level, refs = m[key]
            label = (READING_LABEL if key in ("meti_factory", "scs") else MARK_LABEL)[level]
            tip = label + (". All references for this item: " + ", ".join(refs) if refs else "")
            out.append('<td><span class="mark %s" title="%s" role="img" aria-label="%s"></span></td>'
                       % (level, e(tip), e(tip)))
        out.append("</tr>")
    out += ["</tbody></table></div>",
            '<div class="legend"><span><span class="mark direct"></span>Counterpart for the primary control</span>'
            '<span><span class="mark partial"></span>Related controls only</span>'
            '<span><span class="mark none"></span>No counterpart</span></div>',
            '<p class="sub" style="margin-top:1rem">The primary control is the first SP 800-53 control the item '
            "cites. Every reference is reached from those controls through an official crosswalk, except the "
            "last two columns, which are our reading. Sources, editions and the gaps per item: "
            '<a href="%s/blob/main/STANDARDS.md">STANDARDS.md</a>.</p>' % REPO, "</div></section>"]
    return out


def build_glossary(data, glossary):
    out = head("Glossary | Third-Party Access Security Top 10",
               "How terms are used in the Third-Party Access Security Top 10 and acceptance tests.",
               "glossary.html")
    out += ['<div class="band"><div class="wrap">', topnav("glossary.html"),
            '<p class="eyebrow">Third-Party Access Security Top 10</p>', "<h1>Glossary</h1>",
            '<p class="lede">How the terms on these pages are used. Working definitions for reading the suite; '
            "where a term has a normative meaning, POLICY.md governs.</p>",
            "</div></div>", draft_note(data["suite_version"]), "<main>",
            '<section><div class="wrap"><dl class="terms">']
    for term, meaning in glossary:
        out.append('<div class="term"><dt>%s</dt><dd>%s</dd></div>' % (e(term), e(meaning)))
    out += ["</dl></div></section>", "</main>"]
    return "\n".join(out + footer())


def build_print(data, items, cases):
    out = head("Print version | Third-Party Access Security Top 10",
               "All ten items on one page, for printing or saving as PDF.", "print.html")
    out += ['<div class="band noprint"><div class="wrap">', topnav("print.html"),
            '<p class="eyebrow">Third-Party Access Security Top 10</p>', "<h1>Print version</h1>",
            '<p class="lede">All ten items on one page. Use your browser\'s print command and choose '
            '"Save as PDF" to keep a copy.</p></div></div>',
            draft_note(data["suite_version"]), '<main class="printable">',
            '<section class="pcover"><div class="wrap"><h2>Third-Party Access Security Top 10</h2>',
            '<p class="sub">Suite %s. %s Source: %s</p></div></section>' % (e(data["suite_version"]), e(data["status"]), REPO)]
    for number, item in enumerate(items, 1):
        out += ['<section class="pitem"><div class="wrap">',
                '<div class="phead"><span class="num" aria-hidden="true">%d</span><h2>%s %s</h2></div>'
                % (number, e(item["id"]), e(item["title"])),
                '<p class="ask"><span class="label">Ask your supplier</span>%s</p>' % e(item["ask"]),
                "<p>%s</p>" % e(item["why"]),
                '<dl class="pair wide"><div class="fails"><dt>Fails like this (illustrative)</dt><dd>%s</dd></div>'
                '<div class="good"><dt>Good looks like</dt><dd>%s</dd></div></dl>' % (e(item["example"]), e(item["good"])),
                '<div class="ot"><span class="label">In OT</span><p>%s</p></div>' % e(item["in_ot"]),
                '<h3 class="ph3">Core tests</h3><ul class="plist">']
        for core in item["core"] + item.get("ot_overlay", []):
            case = cases[core["case"]]
            tag = " (OT overlay)" if core in item.get("ot_overlay", []) else ""
            out.append("<li><b>%s%s.</b> %s <i>Passes when:</i> %s</li>"
                       % (e(core["case"]), tag, e(case["action"]), e(case["expected"])))
        out.append("</ul>")
        if item["public_cases"]:
            out.append('<h3 class="ph3">Real incidents on public record</h3><ul class="plist">')
            for report in item["public_cases"]:
                out.append("<li><b>%s, %s.</b> %s %s</li>" % (e(report["when"]), e(report["who"]),
                                                               e(report["what"]), e(report["url"])))
            out.append("</ul>")
        out.append("</div></section>")
    out.append("</main>")
    return "\n".join(out + footer())


def build(data, cases, policy=None, basis=None, sources=None):
    """Return {file name: page text} for every page of the site."""
    items = data["items"]
    if {i["stage"] for i in items} - {s[0] for s in STAGES}:
        raise ValueError("Unknown stage in profiles/top10-core.yaml")
    if len(items) != len(ICONS):
        raise ValueError("Need one icon per item")
    policy = policy if policy is not None else load_policy()
    basis = basis if basis is not None else load_basis()
    sources = sources if sources is not None else load_sources()
    pages = {"index.html": build_index(data, items, cases), "mapping.html": build_mapping(data, items),
             "glossary.html": build_glossary(data, load_glossary()), "print.html": build_print(data, items, cases)}
    for index, item in enumerate(items):
        pages[page_name(item)] = build_item(data, items, index, cases, policy, basis, sources)
    pages = {name: external_links(text) for name, text in pages.items()}
    pages["favicon.svg"] = FAVICON
    pages["sitemap.xml"] = build_sitemap(items)
    return pages


def build_sitemap(items):
    """sitemap.xml with the canonical pages only: index.html duplicates the root and
    print.html repeats every item page, so neither is listed."""
    urls = [SITE] + [SITE + page_name(item) for item in items] + [SITE + "mapping.html", SITE + "glossary.html"]
    lines = ['<?xml version="1.0" encoding="UTF-8"?>',
             '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    lines += ["  <url><loc>%s</loc></url>" % e(url) for url in urls]
    return "\n".join(lines + ["</urlset>", ""])


EXTERNAL_LINK = re.compile(r'<a(?![^>]*\btarget=)([^>]*\bhref="https?://[^"]*")')


def external_links(text):
    """Open links to other sites in a new tab, without giving that tab a handle on this page."""
    return EXTERNAL_LINK.sub(r'<a target="_blank" rel="noopener noreferrer"\1', text)


def stale_pages(pages):
    """Names of pages that differ from site/, plus files in site/ the builder does not produce."""
    site = ROOT / "site"
    present = {p.name for p in site.glob("*") if p.is_file()} if site.is_dir() else set()
    wrong = [name for name, text in pages.items() if name not in present or (site / name).read_text() != text]
    missing_static = [name for name in sorted(STATIC) if name not in present]
    return sorted(wrong + missing_static + sorted(present - set(pages) - STATIC))


def main():
    import yaml
    sys.path.insert(0, str(ROOT / "tools"))
    from render_top10 import load_cases
    pages = build(yaml.safe_load((ROOT / "profiles/top10-core.yaml").read_text()), load_cases())
    if "--check" in sys.argv:
        stale = stale_pages(pages)
        if stale:
            raise SystemExit("site/ is out of date (%s); run tools/build_site.py" % ", ".join(stale))
        print("site/ is current (%d pages)" % len(pages))
    else:
        site = ROOT / "site"
        site.mkdir(exist_ok=True)
        for old in site.glob("*.html"):
            if old.name not in pages:
                old.unlink()
        for name, text in pages.items():
            (site / name).write_text(text)
        print("wrote %d pages to %s" % (len(pages), site))


if __name__ == "__main__":
    main()
