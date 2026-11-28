"""Build site/index.html from profiles/top10-core.yaml and definitions/.

--check fails if site/index.html differs from what would be built.
The page is self-contained: no scripts, no external assets, no tracking.
"""
import sys
from html import escape as e
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPO = "https://github.com/third-party-access-security/acceptance-tests"

CSS = """
:root{--bg:#fbfaf7;--fg:#1c1b19;--muted:#5f5b53;--line:#dcd8cf;--card:#fff;--accent:#8a3b12;--note:#fff4e0}
@media (prefers-color-scheme:dark){:root{--bg:#161513;--fg:#ebe7df;--muted:#a8a296;--line:#35322c;--card:#1e1d1a;--accent:#e9a36f;--note:#2c2418}}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--fg);font:17px/1.6 Georgia,"Times New Roman",serif}
main,header,footer{max-width:46rem;margin:0 auto;padding:0 1.25rem}
header{padding-top:3.5rem}
h1{font-size:2.3rem;line-height:1.15;margin:0 0 .6rem;letter-spacing:-.01em}
h2{font-size:1.45rem;line-height:1.25;margin:0 0 .5rem}
h3{font:600 .8rem/1.3 system-ui,sans-serif;text-transform:uppercase;letter-spacing:.08em;color:var(--muted);margin:1.4rem 0 .35rem}
p{margin:.5rem 0}
a{color:var(--accent)}
.lede{font-size:1.2rem;color:var(--muted);margin:0 0 1.5rem}
.note{background:var(--note);border-left:4px solid var(--accent);padding:.9rem 1.1rem;margin:1.5rem 0;font:15px/1.5 system-ui,sans-serif}
.count{font:600 .95rem/1.4 system-ui,sans-serif;margin:1.5rem 0}
nav ol{columns:2;column-gap:2rem;padding-left:1.4rem;font:15px/1.9 system-ui,sans-serif}
@media (max-width:34rem){nav ol{columns:1}h1{font-size:1.9rem}}
article{background:var(--card);border:1px solid var(--line);border-radius:6px;padding:1.5rem 1.5rem 1.2rem;margin:1.5rem 0}
.id{font:600 .8rem/1 system-ui,sans-serif;color:var(--accent);letter-spacing:.06em}
.ask{font-size:1.2rem;font-style:italic;margin:.6rem 0 1rem}
.tests{font:15px/1.5 system-ui,sans-serif;padding-left:1.1rem;margin:.3rem 0}
.tests li{margin:.6rem 0}
.tests code{font:600 13px/1 ui-monospace,Menlo,monospace}
.pass{color:var(--muted)}
section{margin:3rem 0}
footer{border-top:1px solid var(--line);margin-top:3rem;padding-top:1.5rem;padding-bottom:3rem;font:14px/1.6 system-ui,sans-serif;color:var(--muted)}
"""


def build(data, cases):
    items = data["items"]
    base = sum(len(i["core"]) for i in items)
    out = ["<!DOCTYPE html>", '<html lang="en">', "<head>", '<meta charset="utf-8">',
           '<meta name="viewport" content="width=device-width, initial-scale=1">',
           "<title>Third-Party Access Security Top 10</title>",
           '<meta name="description" content="Ten ways third-party access to IT and OT systems '
           'goes wrong, each with one question to ask and two tests to run. Unreviewed draft.">',
           "<style>" + CSS + "</style>", "</head>", "<body>", "<header>",
           "<h1>Third-Party Access Security Top 10</h1>",
           '<p class="lede">Ten ways access by vendors, OEMs, service providers and their AI '
           "agents goes wrong, in IT and OT. Each comes with one question to ask and two tests "
           "to run.</p>",
           '<p class="note"><strong>Unreviewed draft, %s.</strong> One author wrote this with AI '
           "assistance. Nobody independent has reviewed it, and no test has been run against a "
           "real system. Do not base an acceptance decision on it yet. "
           '<a href="%s/blob/main/OPEN_QUESTIONS.md">See where it is weakest</a> and '
           '<a href="%s/issues/new/choose">tell us what is wrong</a>.</p>'
           % (e(data["suite_version"]), REPO, REPO),
           '<p class="count">10 risks. 10 questions. %d core tests. Numbered, not ranked.</p>' % base,
           "</header>", "<main>", '<nav aria-label="The ten items"><ol>']
    for item in items:
        out.append('<li><a href="#%s">%s</a></li>' % (e(item["id"].lower()), e(item["title"])))
    out.append("</ol></nav>")
    for item in items:
        out += ['<article id="%s">' % e(item["id"].lower()),
                '<div class="id">%s</div>' % e(item["id"]),
                "<h2>%s</h2>" % e(item["title"]),
                '<p class="ask">%s</p>' % e(item["ask"]),
                "<p>%s</p>" % e(item["why"]),
                "<h3>Good looks like</h3>", "<p>%s</p>" % e(item["good"]),
                "<h3>In OT</h3>", "<p>%s</p>" % e(item["in_ot"]),
                "<h3>Example (illustrative, not a reported incident)</h3>",
                "<p>%s</p>" % e(item["example"]),
                "<h3>How the core tests check it</h3>", '<ul class="tests">']
        for core in item["core"] + item.get("ot_overlay", []):
            case = cases[core["case"]]
            tag = " (OT overlay)" if core in item.get("ot_overlay", []) else ""
            out.append('<li><code>%s</code>%s. %s<br><span class="pass">Passes when: %s</span></li>'
                       % (e(core["case"]), tag, e(case["action"]), e(case["expected"])))
        out.append("</ul>")
        if item["profile"] != "BASE-HUMAN":
            out.append("<p>Applies only where AI agents are used.</p>")
        out.append("</article>")
    out += ["<section>", "<h2>How to use it</h2>",
            '<p><strong>In an hour:</strong> pick one access path, ask the ten questions and read '
            'the tests for one weak item. <a href="%s/blob/main/QUICKSTART.md">First-hour guide</a>.</p>' % REPO,
            "<p><strong>In procurement and vendor reviews:</strong> ask the ten questions. A vague "
            "answer is a finding. Answers are not test results.</p>",
            '<p><strong>In acceptance testing:</strong> run the core tests, then the full set for your '
            'profile. <a href="%s">Specification and tests</a>.</p>' % REPO,
            "</section>", "<section>", "<h2>How to comment</h2>",
            '<p>Open an issue and name the item or test you mean. Every comment gets a written, '
            'published answer. <a href="%s/blob/main/CONTRIBUTING.md">How to comment</a>.</p>' % REPO,
            "</section>", "</main>", "<footer>",
            "<p>The list is numbered, not ranked: there is no incident data or practitioner survey "
            "behind an order yet. It is an awareness document, not a certification. Passing the "
            "core tests does not mean the whole specification was met.</p>",
            '<p>Maintained by Roy Kikuchi, who is employed by a supplier of privileged remote access '
            "products. This is personal work, not sponsored or endorsed by that employer. It names "
            'no product and gives no ranking. <a href="%s/blob/main/MAINTAINERS.md">Disclosure</a>.</p>' % REPO,
            '<p>Specification text: <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>. '
            'Code: Apache-2.0. MITRE ATT&amp;CK terms: see <a href="%s/blob/main/NOTICE">NOTICE</a>. '
            'How it relates to <a href="%s/blob/main/RELATED.md">other lists</a>. '
            "This page uses no scripts, cookies or trackers.</p>" % (REPO, REPO),
            "</footer>", "</body>", "</html>", ""]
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
