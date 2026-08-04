#!/usr/bin/env python3
"""Generates index.html. The gold specks are scattered deterministically
(seeded) so the illustrations are reproducible rather than hand-placed."""

import random

random.seed(1987)


def scatter(n, x0, y0, w, h, rmin, rmax, avoid=None, pad=2.4):
    out, tries = [], 0
    while len(out) < n and tries < 60000:
        tries += 1
        x, y = random.uniform(x0, x0 + w), random.uniform(y0, y0 + h)
        r = random.uniform(rmin, rmax)
        if avoid and avoid(x, y):
            continue
        if any((x - a) ** 2 + (y - b) ** 2 < (r + c + pad) ** 2 for a, b, c in out):
            continue
        out.append((x, y, r))
    if len(out) < n:
        raise SystemExit(f"only placed {len(out)}/{n} specks — widen the region")
    return out


def specks(pts):
    return "".join(
        f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.2f}" class="au"/>' for x, y, r in pts
    )


# ---- Fig 1 : cross-section -------------------------------------------------
in_shaft = lambda x, y: 200 < x < 258
ORE_1 = specks(scatter(13, 60, 330, 350, 120, 1.5, 2.5, in_shaft))
DRAWER = specks(scatter(58, 668, 194, 178, 52, 1.5, 2.5))

# ---- Fig 2 : grade at equal area ------------------------------------------
ORE_5 = specks(scatter(5, 16, 16, 288, 148, 2.7, 2.7))
PHONE_141 = specks(scatter(141, 16, 16, 288, 148, 2.7, 2.7))

# ---- Fig 5 : sensitivity to the refurbishable share -----------------------
# P(r) = r*v_work + (1-r)*v_dead, in NZD. Solved in sensitivity.wls; the bar
# geometry is computed here so the chart cannot drift from the arithmetic.
V_WORK, V_DEAD = 60.00, 3.3562777
SHARES = [0, .10, .20, .25, .30, .35, .40, .50, .60]
Y0, PLOT_H, AXIS_MAX = 232, 192, 40.0
PX = PLOT_H / AXIS_MAX
SLOT, BAR = 65.0, 40.0

bars, ticks = [], []
for i, r in enumerate(SHARES):
    mat, reuse = (1 - r) * V_DEAD, r * V_WORK
    x = 66 + i * SLOT + (SLOT - BAR) / 2
    hm, hr = mat * PX, reuse * PX
    hot = abs(r - .35) < 1e-9
    bars.append(
        f'<rect x="{x:.1f}" y="{Y0-hm:.1f}" width="{BAR}" height="{hm:.1f}" fill="var(--brass)"/>'
        f'<rect x="{x:.1f}" y="{Y0-hm-hr:.1f}" width="{BAR}" height="{hr:.1f}" fill="var(--verd)"/>'
        + (f'<rect x="{x-4:.1f}" y="{Y0-hm-hr-6:.1f}" width="{BAR+8}" height="{hm+hr+10:.1f}" '
           f'fill="none" stroke="var(--ink)" stroke-width="1.4"/>' if hot else '')
        + f'<text class="t-sm" x="{x+BAR/2:.1f}" y="{Y0+16}" text-anchor="middle">{int(r*100)}%</text>'
        + f'<text class="t-sm" x="{x+BAR/2:.1f}" y="{Y0-hm-hr-11:.1f}" text-anchor="middle"'
          f'{" font-weight=\'700\'" if hot else ""}>{mat+reuse:.0f}</text>'
    )
for v in (0, 10, 20, 30, 40):
    y = Y0 - v * PX
    ticks.append(
        f'<line x1="66" y1="{y:.1f}" x2="650" y2="{y:.1f}" stroke="var(--rule)" stroke-width="1"/>'
        f'<text class="t-sm" x="58" y="{y+4:.1f}" text-anchor="end">{v}</text>'
    )
SENS = "".join(ticks) + "".join(bars)

# ---- rock strata hairlines for fig 1 --------------------------------------
STRATA = "".join(
    f'<line x1="20" y1="{y}" x2="470" y2="{y}" class="strata-line"/>'
    for y in (338, 372, 406, 440)
)

HTML = f"""<!doctype html>
<html lang="en-NZ">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Aotearoa Urban Mine Register</title>
<meta name="description" content="New Zealand's richest deposit of recoverable electronics sits in household drawers. A proposal to certify it as a mineral reserve.">
<meta property="og:title" content="Aotearoa Urban Mine Register">
<meta property="og:description" content="New Zealand's richest deposit of recoverable electronics sits in household drawers.">
<meta property="og:type" content="article">
<style>
:root {{
  --ground:    #E9ECEA;
  --paper:     #F5F7F5;
  --ink:       #191E1F;
  --ink-2:     #47514F;
  --ink-3:     #737E7C;
  --rule:      #C4CCC9;
  --rule-2:    #D9E0DD;
  --brass:     #8F6614;
  --brass-2:   #C89A3A;
  --brass-bg:  #F0E4C6;
  --verd:      #2A6459;
  --verd-bg:   #D6E7E2;
  --rock:      #DCE1DE;
  --rock-2:    #CFD6D2;

  --serif: Charter, "Iowan Old Style", "Palatino Linotype", Palatino, Georgia, serif;
  --sans: system-ui, -apple-system, "Segoe UI", Roboto, sans-serif;
  --mono: ui-monospace, "SF Mono", SFMono-Regular, Menlo, monospace;
}}
@media (prefers-color-scheme: dark) {{
  :root {{
    --ground: #121618; --paper: #191F21; --ink: #E0E6E4; --ink-2: #AEB9B7;
    --ink-3: #7F8B89; --rule: #2C3437; --rule-2: #232A2C; --brass: #D9A94F;
    --brass-2: #E8C27C; --brass-bg: #2C2413; --verd: #6BBBA9; --verd-bg: #13302B;
    --rock: #1F2629; --rock-2: #262E31;
  }}
}}
:root[data-theme="dark"] {{
  --ground: #121618; --paper: #191F21; --ink: #E0E6E4; --ink-2: #AEB9B7;
  --ink-3: #7F8B89; --rule: #2C3437; --rule-2: #232A2C; --brass: #D9A94F;
  --brass-2: #E8C27C; --brass-bg: #2C2413; --verd: #6BBBA9; --verd-bg: #13302B;
  --rock: #1F2629; --rock-2: #262E31;
}}
:root[data-theme="light"] {{
  --ground: #E9ECEA; --paper: #F5F7F5; --ink: #191E1F; --ink-2: #47514F;
  --ink-3: #737E7C; --rule: #C4CCC9; --rule-2: #D9E0DD; --brass: #8F6614;
  --brass-2: #C89A3A; --brass-bg: #F0E4C6; --verd: #2A6459; --verd-bg: #D6E7E2;
  --rock: #DCE1DE; --rock-2: #CFD6D2;
}}

*, *::before, *::after {{ box-sizing: border-box; }}
body {{
  margin: 0; background: var(--ground); color: var(--ink);
  font-family: var(--sans); font-size: 17px; line-height: 1.6;
  -webkit-font-smoothing: antialiased;
}}
.page {{ max-width: 1000px; margin: 0 auto; padding: 0 26px 90px; }}
.prose {{ max-width: 60ch; display: flex; flex-direction: column; gap: 16px; }}
p {{ margin: 0; }}
h1, h2 {{ font-family: var(--serif); font-weight: 600; margin: 0;
         letter-spacing: -0.015em; text-wrap: balance; }}
h1 {{ font-size: clamp(2.5rem, 6.5vw, 4.4rem); line-height: 1.0; }}
h2 {{ font-size: clamp(1.5rem, 3.2vw, 2rem); line-height: 1.18; }}
strong {{ font-weight: 640; }}

.tag {{ font-family: var(--mono); font-size: 0.7rem; letter-spacing: 0.15em;
       text-transform: uppercase; color: var(--ink-3); }}

/* ---------- masthead ---------- */
.mast {{ padding: 68px 0 44px; display: flex; flex-direction: column; gap: 22px; }}
.thesis {{ font-family: var(--serif); font-size: clamp(1.2rem, 2.6vw, 1.55rem);
          line-height: 1.42; color: var(--ink-2); max-width: 30ch; }}

/* ---------- figures ---------- */
figure {{ margin: 0; display: flex; flex-direction: column; gap: 12px; }}
.frame {{ border: 1px solid var(--rule); background: var(--paper); overflow-x: auto; }}
.frame svg {{ display: block; width: 100%; height: auto; }}
.frame svg {{ min-width: 600px; }}
.frame.wide svg {{ min-width: 880px; }}
figcaption {{ display: flex; gap: 14px; align-items: baseline; max-width: 72ch; }}
figcaption .n {{ font-family: var(--mono); font-size: 0.7rem; letter-spacing: 0.1em;
                text-transform: uppercase; color: var(--brass); white-space: nowrap; }}
figcaption p {{ font-size: 0.9rem; color: var(--ink-2); }}

.au {{ fill: var(--brass-2); }}
.rock {{ fill: var(--rock); }}
.rock-2 {{ fill: var(--rock-2); }}
.strata-line {{ stroke: var(--rule); stroke-width: 1; opacity: 0.55; }}
.stroke {{ fill: none; stroke: var(--ink-2); stroke-width: 1.6; stroke-linejoin: round; }}
.stroke-t {{ fill: none; stroke: var(--ink-3); stroke-width: 1.1; }}
.fill-paper {{ fill: var(--paper); }}
.fill-ground {{ fill: var(--ground); }}
.t-lab {{ font-family: var(--mono); font-size: 11px; letter-spacing: 0.12em;
         text-transform: uppercase; fill: var(--ink-3); }}
.t-big {{ font-family: var(--serif); font-size: 27px; font-weight: 600; fill: var(--ink); }}
.t-sm {{ font-family: var(--mono); font-size: 11.5px; fill: var(--ink-2); }}
.t-bd {{ font-family: system-ui, sans-serif; font-size: 12.5px; fill: var(--ink); }}
.t-bd-b {{ font-family: system-ui, sans-serif; font-size: 12.5px; font-weight: 640; fill: var(--ink); }}

/* ---------- ledger ---------- */
.ledger {{ border-top: 1px solid var(--ink); }}
.ledger div {{ display: grid; grid-template-columns: 150px 1fr;
              gap: 20px; padding: 15px 0; border-bottom: 1px solid var(--rule); align-items: baseline; }}
.ledger b {{ font-family: var(--serif); font-size: 1.75rem; font-weight: 600;
            font-variant-numeric: tabular-nums; line-height: 1; }}
.ledger span {{ font-size: 0.92rem; color: var(--ink-2); }}

/* ---------- statements ---------- */
.statement {{ font-family: var(--serif); font-size: clamp(1.5rem, 3.6vw, 2.3rem);
             line-height: 1.22; max-width: 21ch; text-wrap: balance; }}
.statement .hl {{ color: var(--brass); }}

.finding {{ display: flex; flex-direction: column; gap: 18px;
           border-left: 2px solid var(--brass); padding: 4px 0 4px 26px; }}
.sum {{ font-family: var(--mono); font-size: clamp(0.82rem, 2vw, 1rem);
       color: var(--ink-2); letter-spacing: -0.01em; }}
.sum .r {{ color: var(--brass); font-weight: 700; }}

/* ---------- table ---------- */
.scroll {{ overflow-x: auto; border: 1px solid var(--rule); background: var(--paper); }}
table {{ border-collapse: collapse; width: 100%; min-width: 540px; font-size: 0.88rem; }}
th, td {{ text-align: left; padding: 10px 15px; border-bottom: 1px solid var(--rule-2); vertical-align: top; }}
thead th {{ font-family: var(--mono); font-size: 0.64rem; text-transform: uppercase;
           letter-spacing: 0.1em; color: var(--ink-3); font-weight: 500;
           border-bottom: 1px solid var(--rule); white-space: nowrap; }}
tbody tr:last-child td {{ border-bottom: none; }}
td.n {{ font-family: var(--mono); font-variant-numeric: tabular-nums; white-space: nowrap; }}
td .src {{ color: var(--ink-3); font-size: 0.8rem; }}
tr.tot td {{ background: var(--brass-bg); font-weight: 640; border-top: 1px solid var(--brass); }}

/* ---------- asks ---------- */
.asks {{ border-top: 1px solid var(--ink); }}
.ask {{ display: grid; grid-template-columns: 88px 1fr; gap: 22px;
       padding: 20px 0; border-bottom: 1px solid var(--rule); }}
.ask .k {{ font-family: var(--mono); font-size: 0.68rem; letter-spacing: 0.1em;
          text-transform: uppercase; color: var(--brass); padding-top: 4px; }}
.ask b {{ font-family: var(--serif); font-size: 1.18rem; font-weight: 600; display: block; margin-bottom: 5px; }}
.ask p {{ font-size: 0.92rem; color: var(--ink-2); max-width: 58ch; }}

/* ---------- limits ---------- */
.limits {{ display: flex; flex-direction: column; gap: 11px; max-width: 68ch; }}
.limits li {{ font-size: 0.92rem; color: var(--ink-2); }}
.limits ul {{ margin: 0; padding-left: 1.1em; display: flex; flex-direction: column; gap: 11px; }}

/* ---------- spacing ---------- */
section {{ padding: 58px 0 0; display: flex; flex-direction: column; gap: 26px; }}
.rule {{ height: 1px; background: var(--rule); margin-top: 58px; }}

footer {{ margin-top: 62px; padding-top: 26px; border-top: 1px solid var(--rule);
         display: flex; flex-direction: column; gap: 12px; }}
footer p, footer li {{ font-size: 0.82rem; color: var(--ink-3); }}
footer a {{ color: var(--verd); }}
footer ul {{ margin: 0; padding-left: 1.1em; display: flex; flex-direction: column; gap: 4px; }}
a:focus-visible {{ outline: 2px solid var(--verd); outline-offset: 3px; }}

@media (max-width: 620px) {{
  body {{ font-size: 16px; }}
  .page {{ padding: 0 18px 64px; }}
  .ledger div {{ grid-template-columns: 110px 1fr; gap: 14px; }}
  .ask {{ grid-template-columns: 1fr; gap: 6px; }}
  figcaption {{ flex-direction: column; gap: 5px; }}
}}
</style>
</head>
<body>
<div class="page">

<header class="mast">
  <p class="tag">Resource Renewal Initiative 2026 · Proposal</p>
  <h1>Aotearoa<br>Urban Mine&nbsp;Register</h1>
  <p class="thesis">New Zealand's next mine is the one already sitting in its drawers.</p>
</header>

<!-- ============ FIG 1 : cross-section ============ -->
<figure>
  <div class="frame wide">
    <svg viewBox="0 0 1000 480" role="img" aria-label="A cross-section. On the left, a mine headframe with a shaft descending into rock containing thirteen sparse gold specks, labelled 5 grams per tonne. On the right, a house standing on the surface with an open drawer containing fifty-eight densely packed gold specks, labelled 141 grams per tonne.">
      <!-- underground mass -->
      <rect x="0" y="300" width="1000" height="180" class="rock"/>
      {STRATA}
      <line x1="0" y1="300" x2="1000" y2="300" stroke="var(--ink-2)" stroke-width="1.6"/>

      <!-- ---- LEFT: the conventional mine ---- -->
      <path d="M 194 300 L 220 170 M 264 300 L 238 170 M 203 256 L 255 256 M 211 213 L 247 213" class="stroke"/>
      <rect x="213" y="155" width="32" height="15" class="fill-paper stroke"/>
      <circle cx="229" cy="146" r="9" class="stroke"/>
      <rect x="206" y="300" width="46" height="168" class="fill-ground"/>
      <line x1="206" y1="300" x2="206" y2="468" class="stroke-t"/>
      <line x1="252" y1="300" x2="252" y2="468" class="stroke-t"/>
      {ORE_1}
      <text x="40" y="132" class="t-lab">Conventional ore body</text>
      <text x="40" y="106" class="t-big">5 g/t</text>
      <text x="40" y="152" class="t-sm">13 specks shown, to scale</text>

      <!-- ---- RIGHT: the house ---- -->
      <path d="M 600 300 L 600 168 L 748 84 L 896 168 L 896 300" class="fill-paper stroke"/>
      <!-- chest of drawers -->
      <rect x="660" y="182" width="196" height="118" class="fill-ground stroke"/>
      <!-- top drawer standing open, full of metal -->
      <rect x="666" y="188" width="184" height="58" class="fill-paper stroke"/>
      {DRAWER}
      <!-- the two closed drawers below it -->
      <rect x="666" y="252" width="184" height="20" class="fill-paper stroke-t"/>
      <rect x="666" y="278" width="184" height="18" class="fill-paper stroke-t"/>
      <line x1="742" y1="262" x2="774" y2="262" class="stroke-t"/>
      <line x1="742" y1="287" x2="774" y2="287" class="stroke-t"/>

      <text x="600" y="60" class="t-big">141 g/t</text>
      <text x="722" y="60" class="t-lab">The same metal</text>
      <text x="722" y="44" class="t-lab">28× the grade</text>
      <text x="424" y="206" class="t-lab">One open drawer</text>
      <path d="M 556 202 L 596 202" class="stroke-t"/>

      <text x="470" y="292" class="t-lab" text-anchor="middle">Surface</text>
    </svg>
  </div>
  <figcaption>
    <span class="n">Fig. 1</span>
    <p>One of these requires digging. New Zealand has no national scheme for the other,
       and the scheme it has designed cannot reach it.</p>
  </figcaption>
</figure>

<!-- ============ THE LEDGER ============ -->
<section>
  <p class="tag">Where New Zealand stands</p>
  <div class="ledger">
    <div><b>&lt;2%</b><span>of the country's e-waste is recycled. About 97,000 tonnes a year goes to landfill.</span></div>
    <div><b>1 of 1</b><span>New Zealand is the only OECD country with no regulated national e-waste scheme.</span></div>
    <div><b>6 years</b><span>since e-waste was declared a priority product. The scheme was designed in 2023 and is still waiting for endorsement.</span></div>
    <div><b>98%</b><span>of what little is recovered is exported to South Korea unrefined — then bought back as refined metal.</span></div>
  </div>
</section>

<!-- ============ THE BLIND SPOT ============ -->
<section>
  <p class="tag">The blind spot</p>
  <p class="statement">The scheme charges a fee when you buy a <span class="hl">new</span> device.</p>
  <div class="prose">
    <p>No fee was ever paid on the phone already in your drawer. So the scheme has no
       money attached to it and no claim over it — and that is where the richest
       material in the country happens to be.</p>
    <p>Every proposal currently in front of New Zealand policymakers is about collection:
       more drop-off points, more events, a levy for the trucks. That is the right answer
       for waste already moving. <strong>A drawer is not an access problem.</strong> A 2006
       survey found 85% of New Zealanders willing to carry items to a local collection
       point. Twenty years later the rate is still under 2%. Willingness was never the
       constraint.</p>
  </div>
</section>

<!-- ============ FIG 2 : grade ============ -->
<figure style="margin-top:34px">
  <div class="frame">
    <svg viewBox="0 0 680 268" role="img" aria-label="Two equal boxes showing gold content per tonne. The left box, gold ore, holds five specks. The right box, end-of-life handsets, holds 141 specks.">
      <g transform="translate(20,54)">
        <rect x="0" y="0" width="320" height="180" class="fill-ground" stroke="var(--rule)"/>
        {ORE_5}
        <text x="0" y="-30" class="t-big">5 g</text>
        <text x="0" y="-12" class="t-lab">per tonne of gold ore</text>
        <text x="0" y="202" class="t-sm">Dug, crushed, hauled.</text>
      </g>
      <g transform="translate(360,54)">
        <rect x="0" y="0" width="320" height="180" class="fill-ground" stroke="var(--brass)"/>
        {PHONE_141}
        <text x="0" y="-30" class="t-big">141 g</text>
        <text x="0" y="-12" class="t-lab">per tonne of end-of-life handsets</text>
        <text x="0" y="202" class="t-sm">Already mined and refined.</text>
      </g>
    </svg>
  </div>
  <figcaption>
    <span class="n">Fig. 2</span>
    <p>Equal areas, actual counts. Manufacturing concentrates metal that geology spreads
       thin — which is why a drawer outperforms an orebody.</p>
  </figcaption>
</figure>

<!-- ============ MECHANISM ============ -->
<section>
  <p class="tag">The proposal</p>
  <h2>Certify the drawer as a reserve, then finance it like one</h2>
  <div class="prose">
    <p>The <strong>JORC Code</strong> — the Australasian standard for reporting mineral
       reserves — has been mandatory in New Zealand Stock Exchange listing rules since
       <strong>1992</strong>. It is not a metaphor borrowed from another industry. It is the
       instrument that makes an undeveloped deposit financeable, and it already has legal
       force here.</p>
  </div>
</section>

<figure>
  <div class="frame wide">
    <svg viewBox="0 0 1000 300" role="img" aria-label="Four stages. Measure the household stock. Certify it under a JORC-derived code. Finance against the certified reserve. Mobilise it by paying households, with working devices paid about 60 dollars and routed to reuse, and dead devices paid about 3 dollars and routed to material recovery. Revenue from both returns to the fund.">
      <defs>
        <marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
          <path d="M0 0 L10 5 L0 10 z" fill="var(--ink-3)"/>
        </marker>
        <marker id="av" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
          <path d="M0 0 L10 5 L0 10 z" fill="var(--verd)"/>
        </marker>
      </defs>

      <g class="t-lab">
        <text x="20" y="24">01 — Measure</text><text x="265" y="24">02 — Certify</text>
        <text x="510" y="24">03 — Finance</text><text x="755" y="24">04 — Mobilise</text>
      </g>

      <!-- 01 -->
      <rect x="20" y="40" width="200" height="128" class="fill-paper" stroke="var(--rule)"/>
      <text class="t-bd" x="34" y="64">Sales &amp; import history</text>
      <text class="t-bd" x="34" y="88">Household survey panel</text>
      <text class="t-bd" x="34" y="112">Material composition</text>
      <text class="t-bd" x="34" y="128">database</text>
      <line x1="34" y1="140" x2="206" y2="140" stroke="var(--rule)"/>
      <text class="t-bd-b" x="34" y="158">National stock estimate</text>

      <!-- 02 -->
      <rect x="265" y="40" width="200" height="128" class="fill-paper" stroke="var(--rule)"/>
      <text class="t-bd-b" x="279" y="64">Urban Resource</text>
      <text class="t-sm" x="279" y="80">Inferred → Measured</text>
      <text class="t-bd-b" x="279" y="106">Urban Reserve</text>
      <text class="t-sm" x="279" y="122">Probable → Proven</text>
      <line x1="279" y1="134" x2="451" y2="134" stroke="var(--rule)"/>
      <text class="t-sm" x="279" y="152">Signed by a</text>
      <text class="t-sm" x="279" y="164">Competent Person</text>

      <!-- 03 -->
      <rect x="510" y="40" width="200" height="128" class="fill-paper" stroke="var(--rule)"/>
      <text class="t-bd" x="524" y="64">Forward sale of</text>
      <text class="t-bd" x="524" y="80">certified tonnage</text>
      <text class="t-bd" x="524" y="106">Debt against reserve</text>
      <line x1="524" y1="126" x2="696" y2="126" stroke="var(--rule)"/>
      <text class="t-bd-b" x="524" y="148">Redemption Fund</text>
      <text class="t-sm" x="524" y="162">self-capitalising</text>

      <!-- 04 -->
      <rect x="755" y="40" width="200" height="34" class="fill-paper" stroke="var(--rule)"/>
      <text class="t-bd" x="769" y="62">Does it power on?</text>

      <rect x="755" y="86" width="200" height="46" fill="var(--verd-bg)" stroke="var(--verd)"/>
      <text class="t-sm" x="769" y="104" fill="var(--verd)" font-weight="700">YES</text>
      <text class="t-bd-b" x="812" y="104">NZ$60</text>
      <text class="t-sm" x="769" y="122">→ refurbish &amp; resell</text>

      <rect x="755" y="144" width="200" height="46" fill="var(--brass-bg)" stroke="var(--brass)"/>
      <text class="t-sm" x="769" y="162" fill="var(--brass)" font-weight="700">NO</text>
      <text class="t-bd-b" x="812" y="162">NZ$3</text>
      <text class="t-sm" x="769" y="180">→ material recovery</text>

      <g stroke="var(--ink-3)" stroke-width="1.4" marker-end="url(#a)">
        <line x1="224" y1="104" x2="259" y2="104"/>
        <line x1="469" y1="104" x2="504" y2="104"/>
        <line x1="714" y1="57" x2="749" y2="57"/>
      </g>

      <path d="M 855 196 L 855 236 L 610 236 L 610 174" stroke="var(--verd)" stroke-width="1.4"
            fill="none" stroke-dasharray="4 4" marker-end="url(#av)"/>
      <text class="t-sm" x="622" y="230" fill="var(--verd)">revenue from both legs returns to the fund</text>

      <path d="M 790 196 L 790 272 L 120 272 L 120 176" stroke="var(--ink-3)" stroke-width="1"
            fill="none" stroke-dasharray="3 5" marker-end="url(#a)"/>
      <text class="t-sm" x="132" y="266">returned devices are written back — the estimate improves with use</text>
    </svg>
  </div>
  <figcaption>
    <span class="n">Fig. 3</span>
    <p>The dashed lines are the point: both output legs pay back into the fund, so the
       scheme sustains itself instead of waiting on an appropriation — which is exactly
       what has stalled the existing design since 2023.</p>
  </figcaption>
</figure>

<!-- ============ ASSAY ============ -->
<section>
  <p class="tag">The assay · hoarded handsets</p>
  <div class="scroll">
    <table>
      <thead><tr><th class="n">#</th><th>Input</th><th class="n">Value</th><th>Basis</th></tr></thead>
      <tbody>
        <tr><td class="n">1</td><td>NZ households</td><td class="n">1,780,527</td><td class="src">2023 Census</td></tr>
        <tr><td class="n">2</td><td>Hoarded handsets per household</td><td class="n">1.5</td><td class="src">Conservative — surveys show 76–79% hoard at least one</td></tr>
        <tr><td class="n">3</td><td>Handsets in drawers</td><td class="n">2,670,790</td><td class="src">1 × 2</td></tr>
        <tr><td class="n">4</td><td>Mass each</td><td class="n">170 g</td><td class="src">battery included</td></tr>
        <tr><td class="n">5</td><td>Total stock</td><td class="n">454 t</td><td class="src">3 × 4</td></tr>
        <tr><td class="n">6</td><td>Gold grade</td><td class="n">141 g/t</td><td class="src">Conservative; other studies cite up to 340</td></tr>
        <tr><td class="n">7</td><td>Contained gold</td><td class="n">64.0 kg</td><td class="src">5 × 6</td></tr>
        <tr><td class="n">8</td><td>Gold value</td><td class="n">US$8.31 M</td><td class="src">at US$129.83/g, 3 Aug 2026</td></tr>
        <tr><td class="n">9</td><td>Copper value</td><td class="n">US$0.65 M</td><td class="src">10% by mass at US$14,368/t</td></tr>
        <tr class="tot"><td class="n">10</td><td>Total priced value</td><td class="n">US$8.96 M</td><td class="src">Silver, palladium, cobalt, aluminium and rare earths excluded — the real figure is higher</td></tr>
      </tbody>
    </table>
  </div>
</section>

<!-- ============ THE FINDING ============ -->
<section>
  <p class="tag">Then we divided it by the number of phones</p>
  <div class="finding">
    <p class="sum">US$8.96 M &nbsp;÷&nbsp; 2,670,790 devices &nbsp;=&nbsp; <span class="r">US$3.36</span></p>
    <p class="statement">Nobody empties a drawer for three dollars.</p>
    <div class="prose">
      <p>This broke the design, and it was the most useful thing that happened. Material
         recovery cannot generate a payment large enough to change anyone's behaviour —
         which is, we think, the real reason recycling schemes never reach household
         hoards. Better collection logistics cannot fix a number this small.</p>
      <p>The reuse side can. A working second-hand handset nets about
         <strong>NZ$60</strong> after refurbishment — roughly eighteen times the material
         value. So the redemption price has to be split, with reuse subsidising recovery.
         <strong>Differentiated pricing is not a refinement. It is what makes the scheme
         solvent.</strong></p>
      <p>And it produces the right environmental outcome for free: because the working
         device pays more, the household sorts it into reuse without anyone inspecting
         or enforcing anything.</p>
    </div>
  </div>
</section>

<!-- ============ FIG 4 : ratios ============ -->
<figure style="margin-top:34px">
  <div class="frame">
    <svg viewBox="0 0 680 250" role="img" aria-label="Three comparisons. Ore grade: handsets 141 grams per tonne against ore 5, twenty-eight times. Supportable redemption price: working device 60 dollars against dead device 3.36, eighteen times. Avoided emissions: reuse 36,000 tonnes against recovery 1,300, twenty-eight times.">
      <g transform="translate(24,34)">
        <text class="t-lab" x="0" y="0">Ore grade</text>
        <text class="t-sm" x="0" y="22">handsets</text>
        <rect x="112" y="12" width="440" height="13" fill="var(--verd)"/>
        <text class="t-sm" x="562" y="22">141 g/t</text>
        <text class="t-sm" x="0" y="44">gold ore</text>
        <rect x="112" y="34" width="15.6" height="13" fill="var(--brass)"/>
        <text class="t-sm" x="562" y="44">5 g/t</text>
        <text class="t-big" x="440" y="-4" font-size="19" fill="var(--brass)">28×</text>
      </g>
      <g transform="translate(24,116)">
        <text class="t-lab" x="0" y="0">Redemption price the material supports</text>
        <text class="t-sm" x="0" y="22">works</text>
        <rect x="112" y="12" width="440" height="13" fill="var(--verd)"/>
        <text class="t-sm" x="562" y="22">NZ$60</text>
        <text class="t-sm" x="0" y="44">dead</text>
        <rect x="112" y="34" width="24.6" height="13" fill="var(--brass)"/>
        <text class="t-sm" x="562" y="44">NZ$3.36</text>
        <text class="t-big" x="440" y="-4" font-size="19" fill="var(--brass)">18×</text>
      </g>
      <g transform="translate(24,198)">
        <text class="t-lab" x="0" y="0">Emissions avoided</text>
        <text class="t-sm" x="0" y="22">reuse</text>
        <rect x="112" y="12" width="440" height="13" fill="var(--verd)"/>
        <text class="t-sm" x="562" y="22">36,000 t</text>
        <text class="t-sm" x="0" y="44">recovery</text>
        <rect x="112" y="34" width="15.9" height="13" fill="var(--brass)"/>
        <text class="t-sm" x="562" y="44">1,300 t</text>
        <text class="t-big" x="440" y="-4" font-size="19" fill="var(--brass)">28×</text>
      </g>
    </svg>
  </div>
  <figcaption>
    <span class="n">Fig. 4</span>
    <p>The economics and the carbon are unrelated calculations that give the same
       instruction: pay more for the working device. That agreement is what makes
       reuse-first pricing defensible rather than merely appealing.</p>
  </figcaption>
</figure>

<!-- ============ FIG 5 : sensitivity ============ -->
<section>
  <p class="tag">The number everything hangs on</p>
  <h2>How much can the scheme actually afford to pay?</h2>
  <div class="prose">
    <p>The refurbishable share is the one input we cannot yet source from New Zealand
       data, and the whole scheme rests on it. So rather than assert 35% and move on,
       here is what every value of it implies.</p>
  </div>
</section>

<figure>
  <div class="frame">
    <svg viewBox="0 0 680 268" role="img" aria-label="Stacked columns showing the maximum average redemption price in New Zealand dollars against the refurbishable share, from 0 to 60 percent. The material contribution stays near 3 dollars at every level while the reuse contribution rises from zero to 36 dollars. The 35 percent column, at 23 dollars, is highlighted.">
      <text class="t-lab" x="8" y="16">NZ$ per device returned</text>
      {SENS}
      <text class="t-lab" x="66" y="264">Share of returned devices that still work →</text>
      <rect x="486" y="8" width="11" height="11" fill="var(--verd)"/>
      <text class="t-sm" x="503" y="18">from reuse</text>
      <rect x="586" y="8" width="11" height="11" fill="var(--brass)"/>
      <text class="t-sm" x="603" y="18">from metal</text>
    </svg>
  </div>
  <figcaption>
    <span class="n">Fig. 5</span>
    <p>Computed in Wolfram Language (<code>sensitivity.wls</code>). The brass sliver is
       the metal. It never grows, at any share.</p>
  </figcaption>
</figure>

<section>
  <div class="prose">
    <p>At the assumed 35% share the reserve supports an average redemption of about
       <strong>NZ$23 per device</strong> — of which the metal contributes NZ$2.18 and
       reuse contributes NZ$21. Inverting the curve gives the planning numbers directly:
       paying an average of <strong>NZ$20 needs a 29% share; NZ$25 needs 38%</strong>,
       which is above what we assumed.</p>
    <p>That last figure is the useful one, because it turns the proposal's weakest
       assumption into a specific, falsifiable target for the regional trial in Ask 03.
       If a trial returns a share below roughly 21%, the scheme cannot support even
       NZ$15 per device and the design has to change rather than be re-costed.</p>
  </div>
</section>

<!-- ============ ASKS ============ -->
<section>
  <p class="tag">What we are asking for</p>
  <h2>Three steps, none requiring new legislation</h2>
  <div class="asks">
    <div class="ask">
      <span class="k">Ask 01</span>
      <div><b>Commission a household stock survey</b>
      <p>The Ministry for the Environment already names missing data as a barrier in its own
         work programme. A survey moves the estimate from <em>Inferred</em> to <em>Indicated</em>
         — and is worth having whatever is done with it. This is the cheap one.</p></div>
    </div>
    <div class="ask">
      <span class="k">Ask 02</span>
      <div><b>Refer an urban-mining annex to JORC</b>
      <p>JORC is maintained by AusIMM and already binding here through NZX listing rules. An
         annex covering anthropogenic stocks would disturb nothing and give every
         jurisdiction a shared vocabulary. A standard nobody adopts is just a document.</p></div>
    </div>
    <div class="ask">
      <span class="k">Ask 03</span>
      <div><b>Trial the split price in one region</b>
      <p>One territorial authority, one device class, twelve months. The question is narrow
         and empirical: at what payment does a drawer actually open — and how much does that
         change if the device still works?</p></div>
    </div>
  </div>
</section>

<!-- ============ LIMITS ============ -->
<section>
  <p class="tag">What could break this</p>
  <div class="limits">
    <ul>
      <li><strong>The stock estimate is <em>Inferred</em>.</strong> The 1.5 handsets per household
          figure comes from UK, US and European surveys, not New Zealand ones. Under JORC that
          gets labelled honestly rather than presented as fact — and replacing it is Ask 01.</li>
      <li><strong>The 35% refurbishable share carries the whole scheme.</strong> Reuse subsidises
          recovery, so if the true figure is much below 25%, the redemption prices have to come down.</li>
      <li><strong>Refurbishment capacity is small and slow to build</strong> — slower than a
          collection network. And the reserve is valued at spot, so commodity prices cut both ways.</li>
    </ul>
  </div>
</section>

<footer>
  <p class="tag">Sources &amp; workings</p>
  <p>Every figure above is computed from stated inputs in
     <a href="https://github.com/Shivang-creator/aotearoa-urban-mine-register/blob/main/verify.py">verify.py</a>,
     and the full five-section proposal is in
     <a href="https://github.com/Shivang-creator/aotearoa-urban-mine-register/blob/main/PROPOSAL.md">PROPOSAL.md</a>.
     The illustrations on this page are generated by
     <a href="https://github.com/Shivang-creator/aotearoa-urban-mine-register/blob/main/build.py">build.py</a>
     — the specks are placed by seeded scatter, and the counts are the real counts.</p>
  <ul>
    <li>NZ Ministry for the Environment — Waste and Resource Efficiency Work Programme 2024–2026; Basel Convention e-waste consultation.</li>
    <li>TechCollect NZ — E-Product Stewardship, Aotearoa New Zealand. RNZ — <em>Why we send our precious e-waste offshore</em>.</li>
    <li>JORC Code 2012; AusIMM Codes and Standards (NZX incorporation since 1992).</li>
    <li>Stats NZ 2023 Census. UNDP urban mining. Material Focus and SellCell hoarding surveys, 2025. Trading Economics spot prices, Aug 2026.</li>
  </ul>
  <p style="margin-top:6px">Prepared for the Resource Renewal Initiative 2026, New Zealand Environmental Health Organization Committee. CC BY 4.0.</p>
</footer>

</div>
</body>
</html>
"""

open("index.html", "w", encoding="utf-8").write(HTML)
print(f"index.html written — {len(HTML):,} bytes")
