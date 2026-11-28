"""Build site/index.html from profiles/top10-core.yaml and definitions/.

--check fails if site/index.html differs from what would be built.
The page is self-contained: no scripts, no external assets, no tracking.
"""
import sys
from html import escape as e
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPO = "https://github.com/third-party-access-security/acceptance-tests"

# Where along the access path each item's failure happens (item field "stage").
STAGES = [("supplier", "Supplier", "People, shared logins, AI agents"),
          ("route", "Route", "VPNs, remote tools, modems"),
          ("boundary", "Access boundary", "Approve, limit, record, stop"),
          ("system", "Your system", "IT and OT targets")]

# One 24x24 line pictogram per item, in item order.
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

CSS = """
/* Layout: a dark signage band, a route diagram with ten numbered tags, then a grid of tagged cards. */
:root{
  --ink:#0f1c2b;--paper:#f3f5f7;--panel:#ffffff;--rule:#d5dbe2;--muted:#55616f;
  --tag:#ffc21a;--tag-ink:#1a1400;--link:#0b5c86;--band:#0f1c2b;--band-ink:#eef2f6;--band-muted:#a9b6c4;
  --bad:#b3261e;--bad-bg:#fbeceb;--good:#19703f;--good-bg:#e7f4ec;
  --display:"Avenir Next Condensed","Roboto Condensed","Franklin Gothic Medium","Arial Narrow",system-ui,sans-serif;
  --body:system-ui,-apple-system,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif;
  --mono:ui-monospace,"SF Mono",Menlo,Consolas,monospace;
}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){color-scheme:dark;
  --ink:#e8edf2;--paper:#0c141d;--panel:#14202d;--rule:#2a3a4b;--muted:#9babbb;
  --link:#7cc4ea;--band:#070d14;--bad:#ff8a80;--bad-bg:#2d1614;--good:#7bd3a0;--good-bg:#11271b}}
:root[data-theme="dark"]{color-scheme:dark;
  --ink:#e8edf2;--paper:#0c141d;--panel:#14202d;--rule:#2a3a4b;--muted:#9babbb;
  --link:#7cc4ea;--band:#070d14;--bad:#ff8a80;--bad-bg:#2d1614;--good:#7bd3a0;--good-bg:#11271b}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
body{margin:0;background:var(--paper);color:var(--ink);font:16px/1.55 var(--body)}
a{color:var(--link)}
a:focus-visible,summary:focus-visible{outline:3px solid var(--tag);outline-offset:2px}
.wrap{max-width:70rem;margin:0 auto;padding:0 1.25rem}
.band{background:var(--band);color:var(--band-ink)}
.band .wrap{padding-top:3rem;padding-bottom:2.25rem}
.eyebrow{font:600 .8rem/1 var(--mono);letter-spacing:.12em;text-transform:uppercase;color:var(--tag);margin:0 0 1rem}
h1{font:700 clamp(2.4rem,6vw,4.2rem)/1 var(--display);letter-spacing:.01em;text-transform:uppercase;margin:0 0 1rem;text-wrap:balance}
.lede{font-size:1.2rem;line-height:1.5;max-width:40rem;color:var(--band-muted);margin:0 0 1.75rem}
.cta{display:flex;flex-wrap:wrap;gap:.75rem}
.btn{display:inline-block;padding:.7rem 1.1rem;border-radius:4px;font-weight:600;text-decoration:none;border:2px solid var(--tag)}
.btn.primary{background:var(--tag);color:var(--tag-ink)}
.btn.ghost{color:var(--band-ink)}
.draft{background:var(--tag);color:var(--tag-ink);font-size:.95rem}
.draft .wrap{padding-top:.8rem;padding-bottom:.8rem}
.draft a{color:var(--tag-ink);font-weight:600}
section{padding:2.75rem 0}
h2{font:700 1.9rem/1.1 var(--display);text-transform:uppercase;letter-spacing:.02em;margin:0 0 .4rem;text-wrap:balance}
.sub{color:var(--muted);margin:0 0 1.5rem;max-width:44rem}
.map{overflow-x:auto;background:var(--panel);border:1px solid var(--rule);border-radius:6px;padding:1rem}
.map svg{display:block;min-width:46rem;width:100%;height:auto}
.map .st{fill:var(--paper);stroke:var(--ink);stroke-width:2}
.map .lbl{font:700 17px var(--display);text-transform:uppercase;letter-spacing:.06em;fill:var(--ink)}
.map .cap{font:12.5px var(--body);fill:var(--muted)}
.map .pipe{stroke:var(--ink);stroke-width:2;fill:none}
.map .pin circle{fill:var(--tag);stroke:var(--tag-ink);stroke-width:1.5}
.map .pin text{font:700 14px var(--mono);fill:var(--tag-ink);text-anchor:middle}
.map a:focus-visible circle{stroke-width:4}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,21rem),1fr));gap:1.25rem}
.card{background:var(--panel);border:1px solid var(--rule);border-radius:6px;display:flex;flex-direction:column;scroll-margin-top:1rem}
.card header{display:flex;gap:.9rem;align-items:center;padding:1.1rem 1.25rem .6rem}
.num{flex:none;width:2.6rem;height:2.6rem;border-radius:50%;background:var(--tag);color:var(--tag-ink);display:grid;place-items:center;font:700 1.05rem var(--mono)}
.card h3{font:700 1.35rem/1.15 var(--display);text-transform:uppercase;letter-spacing:.02em;margin:0;flex:1;text-wrap:balance}
.ico{flex:none;width:2rem;height:2rem;stroke:var(--muted);fill:none;stroke-width:1.6;stroke-linecap:round;stroke-linejoin:round}
.body{padding:0 1.25rem 1rem;display:flex;flex-direction:column;gap:.8rem;flex:1}
.ask{font-size:1.1rem;line-height:1.4;font-weight:600;margin:0;padding:.75rem .9rem;border-left:4px solid var(--tag);background:var(--paper)}
.ask span{display:block;font:600 .7rem/1 var(--mono);letter-spacing:.1em;text-transform:uppercase;color:var(--muted);margin-bottom:.4rem}
.why{margin:0;color:var(--muted)}
.pair{display:grid;gap:.5rem;margin:0}
.pair div{padding:.65rem .8rem;border-radius:4px;font-size:.95rem}
.pair dt{font:600 .7rem/1 var(--mono);letter-spacing:.1em;text-transform:uppercase;margin-bottom:.35rem}
.pair dd{margin:0}
.fails{background:var(--bad-bg)}.fails dt{color:var(--bad)}
.good{background:var(--good-bg)}.good dt{color:var(--good)}
details{border-top:1px solid var(--rule);font-size:.93rem}
summary{cursor:pointer;padding:.8rem 1.25rem;font-weight:600;color:var(--link)}
.more{padding:0 1.25rem 1.1rem;display:flex;flex-direction:column;gap:.7rem}
.more h4{font:600 .7rem/1 var(--mono);letter-spacing:.1em;text-transform:uppercase;color:var(--muted);margin:.3rem 0 0}
.more p{margin:0}
.more ul{margin:0;padding-left:1.1rem;display:flex;flex-direction:column;gap:.6rem}
.more code{font:600 .82rem var(--mono)}
.pass{color:var(--muted)}
.steps{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,17rem),1fr));gap:1.25rem}
.step{background:var(--panel);border:1px solid var(--rule);border-top:5px solid var(--ink);border-radius:6px;padding:1.1rem 1.25rem}
.step b{display:block;font:700 1.25rem/1.15 var(--display);text-transform:uppercase;margin-bottom:.4rem}
.step p{margin:0 0 .6rem;color:var(--muted)}
.state{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,13rem),1fr));gap:.75rem;list-style:none;padding:0;margin:0}
.state li{background:var(--panel);border:1px solid var(--rule);border-radius:6px;padding:.85rem 1rem;display:flex;flex-direction:column;gap:.35rem}
.pill{align-self:flex-start;font:600 .72rem/1 var(--mono);letter-spacing:.08em;text-transform:uppercase;padding:.3rem .5rem;border-radius:3px}
.pill.no{background:var(--bad-bg);color:var(--bad)}.pill.yes{background:var(--good-bg);color:var(--good)}
footer{border-top:1px solid var(--rule);color:var(--muted);font-size:.9rem}
footer .wrap{padding-top:1.5rem;padding-bottom:3rem;display:flex;flex-direction:column;gap:.6rem;max-width:52rem;margin-left:auto;margin-right:auto}
footer p{margin:0}
"""


def route_map(items):
    """SVG of the access path with one numbered pin per item at the stage where it fails."""
    width, box_w, box_h, gap, top = 940, 200, 150, 40, 20
    out = ['<svg viewBox="0 0 %d 200" role="img" aria-labelledby="map-title map-desc">' % width,
           '<title id="map-title">Where the ten failures happen along an access path</title>',
           '<desc id="map-desc">Four stages from left to right: supplier, route, access boundary, '
           'your system. Each of the ten items is pinned to one stage.</desc>']
    for index, (key, label, caption) in enumerate(STAGES):
        x = 20 + index * (box_w + gap)
        if index:
            out.append('<path class="pipe" d="M%d %d h%d m-9 -6 l9 6 l-9 6"/>'
                       % (x - gap + 4, top + 44, gap - 8))
        out += ['<rect class="st" x="%d" y="%d" width="%d" height="%d" rx="4"/>' % (x, top, box_w, box_h),
                '<text class="lbl" x="%d" y="%d">%s</text>' % (x + 16, top + 34, e(label)),
                '<text class="cap" x="%d" y="%d">%s</text>' % (x + 16, top + 56, e(caption))]
        here = [(n + 1, item) for n, item in enumerate(items) if item["stage"] == key]
        for slot, (number, item) in enumerate(here):
            cx = x + 34 + slot * 44
            out += ['<a class="pin" href="#%s"><title>%s</title>' % (e(item["id"].lower()), e(item["title"])),
                    '<circle cx="%d" cy="%d" r="17"/>' % (cx, top + 108),
                    '<text x="%d" y="%d">%d</text></a>' % (cx, top + 113, number)]
    out.append("</svg>")
    return "".join(out)


def build(data, cases):
    items = data["items"]
    if sorted({i["stage"] for i in items} - {s[0] for s in STAGES}):
        raise ValueError("Unknown stage in profiles/top10-core.yaml")
    base = sum(len(i["core"]) for i in items)
    overlay = sum(len(i.get("ot_overlay", [])) for i in items)
    out = ["<!DOCTYPE html>", '<html lang="en">', "<head>", '<meta charset="utf-8">',
           '<meta name="viewport" content="width=device-width, initial-scale=1">',
           "<title>Third-Party Access Security Top 10</title>",
           '<meta name="description" content="Ten ways third-party access to IT and OT systems '
           'goes wrong, each with one question to ask and two tests to run. Unreviewed draft.">',
           "<style>" + CSS + "</style>", "</head>", "<body>",
           '<div class="band"><div class="wrap">',
           '<p class="eyebrow">Vendors, OEMs, service providers and their AI agents</p>',
           "<h1>Third-Party Access Security Top 10</h1>",
           '<p class="lede">Ten ways outside access to your IT and OT systems goes wrong. '
           "Each comes with one question to ask and two tests to run.</p>",
           '<div class="cta"><a class="btn primary" href="#items">See the ten</a>'
           '<a class="btn ghost" href="%s">Specification and tests</a></div>' % REPO,
           "</div></div>",
           '<div class="draft"><div class="wrap"><strong>Unreviewed draft, %s.</strong> One author, '
           "with AI assistance. No independent review and no run against a real system yet. "
           '<a href="%s/blob/main/OPEN_QUESTIONS.md">See where it is weakest</a> or '
           '<a href="%s/issues/new/choose">tell us what is wrong</a>.</div></div>'
           % (e(data["suite_version"]), REPO, REPO),
           "<main>",
           '<section><div class="wrap"><h2>Where access goes wrong</h2>',
           '<p class="sub">Follow an outside session from the supplier to your system. '
           "Each number marks where one of the ten failures happens. Select a number to read it.</p>",
           '<div class="map">' + route_map(items) + "</div></div></section>",
           '<section id="items"><div class="wrap"><h2>The ten</h2>',
           '<p class="sub">%d risks, %d questions, %d core tests. Numbered, not ranked.</p>'
           % (len(items), len(items), base),
           '<div class="grid">']
    for number, item in enumerate(items, 1):
        out += ['<article class="card" id="%s">' % e(item["id"].lower()),
                '<header><div class="num" aria-hidden="true">%d</div><h3>%s</h3>'
                '<svg class="ico" viewBox="0 0 24 24" aria-hidden="true">%s</svg></header>'
                % (number, e(item["title"]), ICONS[number - 1]),
                '<div class="body">',
                '<p class="ask"><span>Ask your supplier</span>%s</p>' % e(item["ask"]),
                '<p class="why">%s</p>' % e(item["why"]),
                '<dl class="pair"><div class="fails"><dt>Fails like this (illustrative)</dt><dd>%s</dd></div>'
                '<div class="good"><dt>Good looks like</dt><dd>%s</dd></div></dl>'
                % (e(item["example"]), e(item["good"])),
                "</div>",
                "<details><summary>In OT, and how it is tested</summary>", '<div class="more">',
                "<h4>In OT</h4>", "<p>%s</p>" % e(item["in_ot"]),
                "<h4>Core tests (%s)</h4>" % e(item["id"]), "<ul>"]
        for core in item["core"] + item.get("ot_overlay", []):
            case = cases[core["case"]]
            tag = " (OT overlay)" if core in item.get("ot_overlay", []) else ""
            out.append('<li><code>%s</code>%s. %s<br><span class="pass">Passes when: %s</span></li>'
                       % (e(core["case"]), tag, e(case["action"]), e(case["expected"])))
        out.append("</ul>")
        if item["profile"] != "BASE-HUMAN":
            out.append("<p>Applies only where AI agents are used.</p>")
        out += ["</div>", "</details>", "</article>"]
    out += ["</div></div></section>",
            '<section><div class="wrap"><h2>How to use it</h2>',
            '<p class="sub">Start small. The ten questions cost an hour. The tests cost more and prove more.</p>',
            '<div class="steps">',
            '<div class="step"><b>In an hour</b><p>Pick one access path, ask the ten questions and read the '
            'tests for one weak item.</p><a href="%s/blob/main/QUICKSTART.md">First-hour guide</a></div>' % REPO,
            '<div class="step"><b>In a vendor review</b><p>Ask the ten questions. A vague answer is a finding. '
            'Answers are not test results.</p><a href="%s/blob/main/TOP10.md">The ten in full</a></div>' % REPO,
            '<div class="step"><b>In acceptance testing</b><p>Run the %d core tests, plus %d more in OT, then '
            'the full set for your profile.</p><a href="%s">Specification and tests</a></div>'
            % (base, overlay, REPO),
            "</div></div></section>",
            '<section><div class="wrap"><h2>What has and has not been done</h2>',
            '<p class="sub">Read this before you rely on anything here.</p>',
            '<ul class="state">',
            '<li><span class="pill no">Not done</span>Independent review</li>',
            '<li><span class="pill no">Not done</span>Run against a real system</li>',
            '<li><span class="pill no">Not done</span>Ranking from data or a survey</li>',
            '<li><span class="pill yes">Open</span>Comments, each answered in public. '
            '<a href="%s/blob/main/CONTRIBUTING.md">How to comment</a></li>' % REPO,
            "</ul></div></section>", "</main>", '<footer><div class="wrap">',
            "<p>This is an awareness document, not a certification. Passing the core tests does not mean "
            "the whole specification was met.</p>",
            "<p>Maintained by Roy Kikuchi, who is employed by a supplier of privileged remote access "
            "products. This is personal work, not sponsored or endorsed by that employer. It names no "
            'product and gives no ranking. <a href="%s/blob/main/MAINTAINERS.md">Disclosure</a>.</p>' % REPO,
            '<p>Specification text: <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>. '
            'Code: Apache-2.0. MITRE ATT&amp;CK terms: see <a href="%s/blob/main/NOTICE">NOTICE</a>. '
            'How it relates to <a href="%s/blob/main/RELATED.md">other lists</a>. '
            "This page uses no scripts, cookies or trackers.</p>" % (REPO, REPO),
            "</div></footer>", "</body>", "</html>", ""]
    return "\n".join(out)


def main():
    import yaml
    sys.path.insert(0, str(ROOT / "tools"))
    from render_top10 import load_cases
    text = build(yaml.safe_load((ROOT / "profiles/top10-core.yaml").read_text()), load_cases())
    target = ROOT / "site/index.html"
    if "--check" in sys.argv:
        if not target.exists() or target.read_text() != text:
            raise SystemExit("site/index.html is out of date; run tools/build_site.py")
        print("site/index.html is current")
    else:
        target.parent.mkdir(exist_ok=True)
        target.write_text(text)
        print("wrote", target)


if __name__ == "__main__":
    main()
