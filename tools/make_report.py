"""Genereert het voorbeeldrapport (verzonnen gegevens) voor /advertentietest/ en /bureaus/.

- Kaart: de 40 COROP-gebieden (CBS/PDOK, CC BY 4.0), vereenvoudigd.
- Grafiek: verzonnen data met een vaste seed. Kanaalcijfers in CHANNELS.

Gebruik:
  curl -o corop.json "https://service.pdok.nl/cbs/gebiedsindelingen/2024/wfs/v1_0?request=GetFeature&service=WFS&version=2.0.0&typeName=gebiedsindelingen:coropgebied_gegeneraliseerd&outputFormat=json"
  python3 tools/make_report.py corop.json

Het script vervangt de blokken tussen <!-- gen:report --> / <!-- /gen:report --> (de tegels in het
appvenster) en <!-- gen:fieldmap --> / <!-- /gen:fieldmap --> (de kaart in de donkere band)
in advertentietest/index.html en bureaus/index.html.
"""

import json
import math
import random
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

TEST_REGIONS = {"Twente", "Zuidoost-Noord-Brabant", "Zuid-Limburg", "Noord-Friesland", "Zuidoost-Drenthe", "Zeeuwsch-Vlaanderen"}
CONTROL_REGIONS = {"Utrecht", "Achterhoek", "Midden-Noord-Brabant", "Noord-Limburg", "Zuidoost-Friesland", "Arnhem/Nijmegen"}


def euro(v):
    return "€" + f"{v:,.0f}".replace(",", ".")


def effect_chart():
    rng = random.Random(20261210)
    days, test_start, lift = 56, 28, 135
    expected, actual = [], []
    for d in range(days):
        season = 120 if d % 7 in (5, 6) else (-40 if d % 7 == 1 else 0)
        e = 1480 + 2.2 * d + season + rng.gauss(0, 18)
        a = e + rng.gauss(0, 45) - (lift if d >= test_start else 0)
        expected.append(e)
        actual.append(a)
    band = 75

    w, h = 400, 230
    left, right, top, bottom = 44, 10, 14, 30
    y_min, y_max = 1100, 1900

    def x(d):
        return left + d * (w - left - right) / (days - 1)

    def y(v):
        return top + (y_max - v) * (h - top - bottom) / (y_max - y_min)

    def path(values):
        return " ".join(f"{'M' if i == 0 else 'L'}{x(i):.1f},{y(v):.1f}" for i, v in enumerate(values))

    band_pts = [f"{x(i):.1f},{y(expected[i] + band):.1f}" for i in range(test_start, days)]
    band_pts += [f"{x(i):.1f},{y(expected[i] - band):.1f}" for i in range(days - 1, test_start - 1, -1)]
    grid = "".join(
        f'<line x1="{left}" x2="{w - right}" y1="{y(v):.1f}" y2="{y(v):.1f}" class="c-grid"/>'
        f'<text x="{left - 6}" y="{y(v) + 4:.1f}" text-anchor="end" class="c-axis">{euro(v)}</text>'
        for v in (1200, 1400, 1600, 1800)
    )
    gx = x(44)
    gy1, gy2 = y(expected[44]), y(expected[44] - lift)

    return f'''<svg class="chart" viewBox="0 0 {w} {h}" role="img" aria-labelledby="{{p}}-chart-t {{p}}-chart-d">
  <title id="{{p}}-chart-t">Dagomzet in de toetsregio's</title>
  <desc id="{{p}}-chart-d">Verzonnen gegevens. Acht weken dagomzet. In de laatste vier weken staan de Meta-advertenties uit in de toetsregio's. De echte omzet ligt dan onder de omzet die je mocht verwachten als de advertenties aan waren gebleven.</desc>
  <rect x="{x(test_start):.1f}" y="{top}" width="{x(days - 1) - x(test_start):.1f}" height="{h - top - bottom}" class="c-test"/>
  <text x="{x(test_start) + 4:.1f}" y="{top + 12}" class="c-axis">Toets: advertenties uit</text>
  {grid}
  <polygon points="{" ".join(band_pts)}" class="c-band"/>
  <path d="{path(expected)}" class="c-expected"/>
  <path d="{path(actual)}" class="c-actual"/>
  <line x1="{gx:.1f}" x2="{gx:.1f}" y1="{gy1:.1f}" y2="{gy2:.1f}" class="c-gap"/>
  <text x="{left}" y="{h - 8}" class="c-axis">8 weken geleden</text>
  <text x="{w - right}" y="{h - 8}" text-anchor="end" class="c-axis">gisteren</text>
</svg>'''


def simplify(points, tol):
    if len(points) < 3:
        return points
    (x1, y1), (x2, y2) = points[0], points[-1]
    dx, dy = x2 - x1, y2 - y1
    norm = math.hypot(dx, dy) or 1e-9
    idx, dmax = 0, 0.0
    for i in range(1, len(points) - 1):
        px, py = points[i]
        d = abs(dy * px - dx * py + x2 * y1 - y2 * x1) / norm
        if d > dmax:
            idx, dmax = i, d
    if dmax <= tol:
        return [points[0], points[-1]]
    return simplify(points[: idx + 1], tol)[:-1] + simplify(points[idx:], tol)


def ring_area(ring):
    return abs(sum(ring[i][0] * ring[i - 1][1] - ring[i - 1][0] * ring[i][1] for i in range(len(ring)))) / 2


def region_map(geojson_path):
    data = json.loads(Path(geojson_path).read_text(encoding="utf-8"))
    min_x, max_x, min_y, max_y = 10000, 280000, 300000, 625000

    def proj(pt):
        return ((pt[0] - min_x) / 1000, (max_y - pt[1]) / 1000)

    shapes = []
    for feature in sorted(data["features"], key=lambda f: f["properties"]["statnaam"]):
        name = feature["properties"]["statnaam"]
        cls = "m-test" if name in TEST_REGIONS else "m-control" if name in CONTROL_REGIONS else "m-rest"
        parts = []
        for polygon in feature["geometry"]["coordinates"]:
            outer = polygon[0]
            if ring_area(outer) < 40_000_000:
                continue
            pts = [proj(p) for p in outer]
            # Gesloten ring: begin en eind vallen samen, dus in twee helften vereenvoudigen.
            half = len(pts) // 2
            ring = simplify(pts[: half + 1], 1.2)[:-1] + simplify(pts[half:], 1.2)
            if len(ring) < 4:
                continue
            parts.append("M" + " ".join(f"{px:.0f},{py:.0f}" for px, py in ring) + "Z")
        if parts:
            fill = ' fill="url(#{p}-hatch)"' if cls == "m-control" else ""
            shapes.append(f'<path class="{cls}"{fill} d="{"".join(parts)}"/>')

    w, h = (max_x - min_x) / 1000, (max_y - min_y) / 1000
    return f'''<svg class="map" viewBox="0 0 {w:.0f} {h:.0f}" role="img" aria-labelledby="{{p}}-map-t {{p}}-map-d">
  <title id="{{p}}-map-t">Regio's zonder advertenties en ter vergelijking</title>
  <desc id="{{p}}-map-d">Kaart van de 40 regio's van Nederland. In zes regio's stonden de Meta-advertenties uit: Noord-Friesland, Zuidoost-Drenthe, Twente, Zuidoost-Noord-Brabant, Zuid-Limburg en Zeeuwsch-Vlaanderen. Zes regio's ter vergelijking zijn licht getint en gearceerd.</desc>
  <defs>
    <pattern id="{{p}}-hatch" width="5" height="5" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
      <rect width="5" height="5" class="m-hatch-bg"/>
      <line x1="0" y1="0" x2="0" y2="5" class="m-hatch-line"/>
    </pattern>
  </defs>
  {"".join(shapes)}
</svg>'''


CHANNELS = [
    ("Google Shopping", 2.30, "good", "verdient zichzelf terug", "jun 2026"),
    ("Meta, nieuwe klanten", 2.10, "good", "verdient zichzelf terug", "nov 2026"),
    ("Meta, retargeting", 0.40, "bad", "kost je geld", "mrt 2026"),
]
SCALE_MAX = 3.0
LIMIT = 1.80


def money(v):
    return "€" + f"{v:.2f}".replace(".", ",")


def channel_rows():
    limit = f"{LIMIT / SCALE_MAX * 100:.1f}%"
    rows = [f'<div class="r-scale"><span style="left:{limit}">jouw grens {money(LIMIT)}</span></div>']
    for name, value, status, verdict, when in CHANNELS:
        rows.append(
            f'<div class="r-row">'
            f'<span class="r-label">{name}</span>'
            f'<span class="r-track"><span class="r-bar {status}" style="width:{value / SCALE_MAX * 100:.1f}%"></span>'
            f'<span class="r-limit" style="left:{limit}"></span></span>'
            f'<span class="r-val">{money(value)}</span>'
            f'<span class="r-verdict"><span class="dot {status}"></span>{verdict}</span>'
            f'<span class="r-when">getoetst {when}</span>'
            f'</div>'
        )
    return "\n                ".join(rows)


def report(prefix, geojson_path):
    return f'''<div class="app-grid">
            <div class="tile">
              <p class="r-kicker">Het antwoord</p>
              <p class="r-headline">Je Meta-advertenties leveren minder op dan Meta zegt.</p>
              <div class="r-figures">
                <p class="r-fig meta">Meta zegt: €1 levert<strong>€4,20</strong> op</p>
                <p class="r-fig ours">Onze toets: €1 levert<strong>€1,40 tot €2,00</strong> op</p>
              </div>
              <p class="r-sub">Een deel van de klanten die Meta meetelt, had ook zonder advertentie gekocht.</p>
            </div>
            <div class="tile t-proposal">
              <p class="tile-title">Ons voorstel</p>
              <p>Zet <strong>€5.000 minder</strong> op retargeting en <strong>€2.000 meer</strong> op Google Shopping.</p>
              <p>Je geeft €3.000 per maand minder uit en houdt naar schatting <strong>€3.500 tot €4.500 meer winst</strong> over.</p>
              <p class="app-muted">Waarom Google Shopping? Daar levert de volgende €1.000 naar verwachting nog €2.000 op.</p>
              <div class="app-btns"><span class="app-btn primary">Ja, doen</span><span class="app-btn">Nee</span></div>
              <p class="app-muted">Na jouw ja passen wij het aan in je advertentieaccount. Je ziet elke wijziging terug in je logboek.</p>
            </div>
            <div class="tile span-all">
              <p class="tile-title">Wat levert elke €1 echt op?</p>
              <div class="r-rows">
                {channel_rows()}
              </div>
              <p class="r-note">Jouw grens: elke €1 moet minstens €1,80 opleveren. Dat rekenen we uit met je marge.</p>
            </div>
            <div class="tile span-all">
              <p class="tile-title">Zo hebben we het gemeten</p>
              <div class="method-grid">
                <div class="panel">
                  <p class="panel-title">In 6 van de 40 regio's stonden je Meta-advertenties 4 weken uit.</p>
                  {region_map(geojson_path).replace("{p}", prefix)}
                  <ul class="legend">
                    <li><span class="swatch sw-test"></span>advertenties uit</li>
                    <li><span class="swatch sw-control"></span>ter vergelijking</li>
                  </ul>
                  <p class="map-credit">Kaart: CBS/PDOK, CC BY 4.0</p>
                </div>
                <div class="panel">
                  <p class="panel-title">In de regio's zonder advertenties zakte de omzet. Dat verschil leveren je advertenties echt op.</p>
                  {effect_chart().replace("{p}", prefix)}
                  <ul class="legend">
                    <li><span class="swatch line sw-actual"></span>Echte omzet</li>
                    <li><span class="swatch line sw-expected"></span>Verwacht als de advertenties aan waren gebleven</li>
                  </ul>
                </div>
              </div>
            </div>
            <div class="tile">
              <p class="tile-title">Hoe zeker is dit?</p>
              <div class="meter"><span>twijfel</span><span>redelijk</span><span class="on">zeker genoeg</span></div>
              <p class="r-note">Zeker genoeg om op te beslissen. In 9 van de 10 gevallen ligt het echte cijfer tussen €1,40 en €2,00.</p>
            </div>
            <div class="tile log">
              <p class="tile-title">Eerdere toetsen</p>
              <ol>
                <li><span class="mark-bad" aria-label="slecht">✗</span><time>mrt 2026</time><span>Meta retargeting: €0,40 per €1. Budget verlaagd.</span></li>
                <li><span class="mark-good" aria-label="goed">✓</span><time>jun 2026</time><span>Google Shopping: €2,30 per €1. Budget gelijk gehouden.</span></li>
                <li><span class="mark-good" aria-label="goed">✓</span><time>nov 2026</time><span>Meta nieuwe klanten: €2,10 per €1. Budget verhoogd.</span></li>
              </ol>
            </div>
          </div>'''


def field_map(prefix, geojson_path):
    """Dezelfde kaart, als decoratieve signatuur in de donkere band (aria-hidden)."""
    svg = region_map(geojson_path).replace("{p}", prefix)
    svg = re.sub(r"\s*<title.*?</title>|\s*<desc.*?</desc>", "", svg, flags=re.S)
    return svg.replace('class="map"', 'class="fieldmap"').replace(' role="img"', ' aria-hidden="true" focusable="false"').replace(
        f' aria-labelledby="{prefix}-map-t {prefix}-map-d"', ""
    )


def inject(path, name, block):
    html = path.read_text(encoding="utf-8")
    pattern = re.compile(rf"(<!-- gen:{name} -->).*?(<!-- /gen:{name} -->)", re.S)
    assert pattern.search(html), f"marker gen:{name} ontbreekt in {path}"
    path.write_text(pattern.sub(lambda m: m.group(1) + "\n          " + block + "\n          " + m.group(2), html), encoding="utf-8")


if __name__ == "__main__":
    geo = sys.argv[1]
    for page, prefix in (("advertentietest", "at"), ("bureaus", "bu")):
        path = ROOT / page / "index.html"
        inject(path, "report", report(prefix, geo))
        inject(path, "fieldmap", field_map(f"{prefix}f", geo))
