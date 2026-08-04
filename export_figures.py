#!/usr/bin/env python3
"""Emits standalone SVGs of each figure for the Devpost gallery.

The page's figures rely on CSS custom properties and classes defined in the
document, so they can't be lifted out as-is. This resolves them to literal
values, inlines the class rules, and adds a title card."""

import re, os

C = {
    "--ground": "#E9ECEA", "--paper": "#F5F7F5", "--ink": "#191E1F",
    "--ink-2": "#47514F", "--ink-3": "#737E7C", "--rule": "#C4CCC9",
    "--rule-2": "#D9E0DD", "--brass": "#8F6614", "--brass-2": "#C89A3A",
    "--brass-bg": "#F0E4C6", "--verd": "#2A6459", "--verd-bg": "#D6E7E2",
    "--rock": "#DCE1DE", "--rock-2": "#CFD6D2",
}
SERIF, SANS, MONO = "Georgia, serif", "Helvetica, Arial, sans-serif", "Menlo, Courier, monospace"

CSS = f"""
.au{{fill:{C['--brass-2']}}} .rock{{fill:{C['--rock']}}}
.strata-line{{stroke:{C['--rule']};stroke-width:1;opacity:.55}}
.stroke{{fill:none;stroke:{C['--ink-2']};stroke-width:1.6;stroke-linejoin:round}}
.stroke-t{{fill:none;stroke:{C['--ink-3']};stroke-width:1.1}}
.fill-paper{{fill:{C['--paper']}}} .fill-ground{{fill:{C['--ground']}}}
.t-lab{{font-family:{MONO};font-size:11px;letter-spacing:1.3px;fill:{C['--ink-3']}}}
.t-big{{font-family:{SERIF};font-size:27px;font-weight:600;fill:{C['--ink']}}}
.t-sm{{font-family:{MONO};font-size:11.5px;fill:{C['--ink-2']}}}
.t-bd{{font-family:{SANS};font-size:12.5px;fill:{C['--ink']}}}
.t-bd-b{{font-family:{SANS};font-size:12.5px;font-weight:700;fill:{C['--ink']}}}
"""

html = open("index.html", encoding="utf-8").read()
svgs = re.findall(r"(<svg [^>]*viewBox=\"([^\"]+)\"[^>]*>)(.*?)</svg>", html, re.S)
print(f"found {len(svgs)} figures")


def resolve(s):
    # my "---- LABEL ----" dividers are illegal in XML comments (no "--" allowed)
    s = re.sub(r"<!--.*?-->", "", s, flags=re.S)
    s = re.sub(r"var\((--[a-z0-9-]+)\)", lambda m: C.get(m.group(1), "#000"), s)
    # CSS text-transform doesn't survive rasterisation — bake it in
    s = re.sub(r'(class="t-lab"[^>]*>)([^<]+)(</text>)',
               lambda m: m.group(1) + m.group(2).upper() + m.group(3), s)
    return s


def wrap(body, vb, w, h, extra=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" width="{w}" '
            f'height="{h}"><style>{CSS}</style>'
            f'<rect x="0" y="0" width="{w}" height="{h}" fill="{C["--paper"]}"/>'
            f"{extra}{body}</svg>")


os.makedirs("gallery", exist_ok=True)
out = []
for i, (_, vb, body) in enumerate(svgs, 1):
    w, h = [float(v) for v in vb.split()[2:]]
    open(f"gallery/fig{i}.svg", "w", encoding="utf-8").write(
        wrap(resolve(body), vb, int(w), int(h)))
    out.append(f"fig{i}.svg  {int(w)}x{int(h)}")

# ---- title card: the cross-section under a headline, at 3:2 ----------------
_, vb1, body1 = svgs[0]
TITLE = f"""
<text x="46" y="74" style="font-family:{SERIF};font-size:52px;font-weight:600;fill:{C['--ink']}">Aotearoa Urban Mine Register</text>
<text x="46" y="118" style="font-family:{SERIF};font-size:25px;fill:{C['--ink-2']}">New Zealand's next mine is the one already sitting in its drawers.</text>
<text x="46" y="163" style="font-family:{MONO};font-size:15px;letter-spacing:1.6px;fill:{C['--brass']}">&lt;2% RECYCLED &#183; ONLY OECD COUNTRY WITH NO NATIONAL SCHEME &#183; 454 TONNES IN DRAWERS</text>
<line x1="46" y1="184" x2="954" y2="184" stroke="{C['--rule']}" stroke-width="1"/>
"""
open("gallery/cover.svg", "w", encoding="utf-8").write(
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 667" width="1000" '
    f'height="667"><style>{CSS}</style>'
    f'<rect width="1000" height="667" fill="{C["--paper"]}"/>{TITLE}'
    f'<g transform="translate(0,187)">{resolve(body1)}</g></svg>')
out.append("cover.svg  1000x667")

# ---- the finding, as its own card -----------------------------------------
open("gallery/finding.svg", "w", encoding="utf-8").write(
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 667" width="1000" '
    f'height="667"><rect width="1000" height="667" fill="{C["--paper"]}"/>'
    f'<rect x="70" y="150" width="4" height="330" fill="{C["--brass"]}"/>'
    f'<text x="112" y="196" style="font-family:{MONO};font-size:15px;letter-spacing:1.6px;fill:{C["--ink-3"]}">THEN WE DIVIDED IT BY THE NUMBER OF PHONES</text>'
    f'<text x="112" y="262" style="font-family:{MONO};font-size:27px;fill:{C["--ink-2"]}">US$8.96 M  &#247;  2,670,790  =  '
    f'<tspan fill="{C["--brass"]}" font-weight="700">US$3.36</tspan></text>'
    f'<text x="112" y="356" style="font-family:{SERIF};font-size:56px;font-weight:600;fill:{C["--ink"]}">Nobody empties a drawer</text>'
    f'<text x="112" y="418" style="font-family:{SERIF};font-size:56px;font-weight:600;fill:{C["--ink"]}">for three dollars.</text>'
    f'<text x="112" y="472" style="font-family:{SANS};font-size:19px;fill:{C["--ink-2"]}">So the redemption price has to be split — and reuse has to subsidise recovery.</text>'
    f"</svg>")
out.append("finding.svg  1000x667")

print("\n".join(out))
