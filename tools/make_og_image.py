"""Render site/og.png, the link-preview image for thirdpartyaccess.org.

Social sites show this picture when someone shares a link to the site. It is a
static asset: run this script by hand after changing it, then commit the PNG.
Needs rsvg-convert and the Inter font. The SVG source is kept in this file so
the picture can be reviewed and rebuilt.
"""
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WIDTH, HEIGHT = 1200, 627

NAVY, PAPER, MUTED, TAG, TAG_INK = "#0f1c2b", "#eef2f6", "#a9b6c4", "#ffc21a", "#1a1400"


def badge(x, y, s):
    """The site icon (visitor badge on a lanyard) without its background, scaled by s."""
    return (
        '<g transform="translate(%d %d) scale(%s)">'
        '<path d="M26 4 V12 M38 4 V12" stroke="%s" stroke-width="4" stroke-linecap="round"/>'
        '<rect x="25" y="9" width="14" height="7" rx="2" fill="%s"/>'
        '<rect x="14" y="14" width="36" height="44" rx="6" fill="%s"/>'
        '<circle cx="32" cy="29" r="6.5" fill="%s"/>'
        '<path d="M21 46 C21 39 25.5 36.5 32 36.5 C38.5 36.5 43 39 43 46 Z" fill="%s"/>'
        '<path d="M14 48 H50 V52 Q50 58 44 58 H20 Q14 58 14 52 Z" fill="%s"/>'
        "</g>" % (x, y, s, TAG, PAPER, PAPER, NAVY, NAVY, TAG))


def svg():
    tags = "".join(
        '<rect x="%d" y="470" width="52" height="52" rx="8" fill="%s"/>'
        '<text x="%d" y="506" font-family="Inter" font-weight="800" font-size="26" fill="%s" '
        'text-anchor="middle">%d</text>' % (420 + i * 66, TAG, 446 + i * 66, TAG_INK, i + 1)
        for i in range(10))
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d">'
        '<rect width="100%%" height="100%%" fill="%s"/>' % (WIDTH, HEIGHT, WIDTH, HEIGHT, NAVY)
        + badge(70, 120, 5)
        + '<text x="420" y="150" font-family="Inter" font-weight="600" font-size="22" letter-spacing="3" '
        'fill="%s">VENDORS · OEMS · SERVICE PROVIDERS · AI AGENTS</text>' % TAG
        + '<text font-family="Inter Display" font-weight="800" font-size="68" fill="%s">'
        '<tspan x="420" y="240">Third-Party Access</tspan><tspan x="420" y="320">Security Top 10</tspan></text>' % PAPER
        + '<text font-family="Inter" font-size="27" fill="%s">'
        '<tspan x="420" y="385">Ten ways outside access to IT and OT goes wrong,</tspan>'
        '<tspan x="420" y="422">each with one question to ask and two tests to run.</tspan></text>' % MUTED
        + tags
        + '<text x="70" y="580" font-family="Inter" font-weight="600" font-size="24" fill="%s">thirdpartyaccess.org</text>' % PAPER
        + '<text x="1130" y="580" font-family="Inter" font-size="22" fill="%s" text-anchor="end">'
        'Public draft · Product-neutral · CC BY 4.0</text>' % MUTED
        + "</svg>\n")


def main():
    out = ROOT / "site" / "og.png"
    with tempfile.TemporaryDirectory() as tmp:
        src = Path(tmp) / "og.svg"
        src.write_text(svg())
        subprocess.run(["rsvg-convert", "-w", str(WIDTH), "-h", str(HEIGHT), str(src), "-o", str(out)], check=True)
    print("wrote %s" % out)


if __name__ == "__main__":
    sys.exit(main())
