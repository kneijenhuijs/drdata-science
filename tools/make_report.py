"""Genereert het voorbeeldrapport (verzonnen gegevens) voor /advertentietest/ en /bureaus/.

- Kaart: de 40 COROP-gebieden (CBS/PDOK, CC BY 4.0), vereenvoudigd.
- Grafiek en curve: verzonnen data met een vaste seed.

Gebruik:
  curl -o corop.json "https://service.pdok.nl/cbs/gebiedsindelingen/2024/wfs/v1_0?request=GetFeature&service=WFS&version=2.0.0&typeName=gebiedsindelingen:coropgebied_gegeneraliseerd&outputFormat=json"
  python3 tools/make_report.py corop.json

Het script vervangt het blok tussen <!-- gen:report --> en <!-- /gen:report -->
in advertentietest/index.html en bureaus/index.html.
"""

import json
import math
import random
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

TEST_REGIONS = {"Twente", "Zuidoost-Noord-Brabant", "Zuid-Limburg", "Noord-Friesland"}
CONTROL_REGIONS = {"Utrecht", "Achterhoek", "Midden-Noord-Brabant", "Noord-Limburg", "Zuidoost-Friesland", "Arnhem/Nijmegen"}
LABEL_REGION = "Utrecht"


def euro(v):
    return "€" + f"{v:,.0f}".replace(",", ".")


def effect_chart():
    rng = random.Random(20261210)
    days, test_start, lift = 42, 21, 135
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
    gx = x(33)
    gy1, gy2 = y(expected[33]), y(expected[33] - lift)

    return f'''<svg class="chart" viewBox="0 0 {w} {h}" role="img" aria-labelledby="{{p}}-chart-t {{p}}-chart-d">
  <title id="{{p}}-chart-t">Dagomzet in de toetsregio's</title>
  <desc id="{{p}}-chart-d">Verzonnen gegevens. Zes weken dagomzet. In de laatste drie weken staan de advertenties uit in de toetsregio's. De echte omzet ligt dan onder de omzet die er met advertenties zou zijn geweest.</desc>
  <rect x="{x(test_start):.1f}" y="{top}" width="{x(days - 1) - x(test_start):.1f}" height="{h - top - bottom}" class="c-test"/>
  <text x="{x(test_start) + 4:.1f}" y="{top + 12}" class="c-axis">Toets: advertenties uit</text>
  {grid}
  <polygon points="{" ".join(band_pts)}" class="c-band"/>
  <path d="{path(expected)}" class="c-expected"/>
  <path d="{path(actual)}" class="c-actual"/>
  <line x1="{gx:.1f}" x2="{gx:.1f}" y1="{gy1:.1f}" y2="{gy2:.1f}" class="c-gap"/>
  <text x="{x(test_start) + 4:.1f}" y="{y(1215):.1f}" class="c-note">dit verschil leveren je</text>
  <text x="{x(test_start) + 4:.1f}" y="{y(1215) + 13:.1f}" class="c-note">advertenties echt op</text>
  <text x="{left}" y="{h - 8}" class="c-axis">6 weken geleden</text>
  <text x="{w - right}" y="{h - 8}" text-anchor="end" class="c-axis">gisteren</text>
</svg>'''


def response_curve():
    def f(v):
        return 7000 * (1 - math.exp(-v / 5000))

    lo, hi = 0.71, 1.26
    w, h = 400, 200
    left, right, top, bottom = 48, 12, 12, 30
    x_max, y_max = 5000, 6000

    def x(v):
        return left + v * (w - left - right) / x_max

    def y(v):
        return top + (y_max - v) * (h - top - bottom) / y_max

    steps = [i * 100 for i in range(51)]
    line = " ".join(f"{'M' if i == 0 else 'L'}{x(s):.1f},{y(f(s)):.1f}" for i, s in enumerate(steps))
    band = [f"{x(s):.1f},{y(f(s) * hi):.1f}" for s in steps] + [f"{x(s):.1f},{y(f(s) * lo):.1f}" for s in reversed(steps)]
    grid = "".join(
        f'<line x1="{left}" x2="{w - right}" y1="{y(v):.1f}" y2="{y(v):.1f}" class="c-grid"/>'
        f'<text x="{left - 6}" y="{y(v) + 4:.1f}" text-anchor="end" class="c-axis">{euro(v)}</text>'
        for v in (2000, 4000, 6000)
    )
    ticks = "".join(
        f'<text x="{x(v):.1f}" y="{h - 10}" text-anchor="{a}" class="c-axis">{euro(v)}</text>'
        for v, a in ((0, "start"), (2500, "middle"), (5000, "end"))
    )
    mx = x(1000)
    return f'''<svg class="chart" viewBox="0 0 {w} {h}" role="img" aria-labelledby="{{p}}-curve-t {{p}}-curve-d">
  <title id="{{p}}-curve-t">Wat extra budget op Meta oplevert</title>
  <desc id="{{p}}-curve-d">Verzonnen gegevens. Hoe meer extra budget, hoe minder elke extra euro oplevert. De volgende €1.000 levert €900 tot €1.600 omzet op.</desc>
  {grid}
  <polygon points="{" ".join(band)}" class="c-band"/>
  <path d="{line}" class="c-actual"/>
  <line x1="{mx:.1f}" x2="{mx:.1f}" y1="{y(f(1000) * hi):.1f}" y2="{y(f(1000) * lo):.1f}" class="c-gap"/>
  <circle cx="{mx:.1f}" cy="{y(f(1000)):.1f}" r="3.5" class="c-dot"/>
  <text x="{mx + 8:.1f}" y="{y(f(1000) * lo) + 16:.1f}" class="c-note">volgende €1.000: €900 tot €1.600</text>
  {ticks}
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
    data = json.loads(Path(geojson_path).read_text())
    min_x, max_x, min_y, max_y = 10000, 280000, 300000, 625000

    def proj(pt):
        return ((pt[0] - min_x) / 1000, (max_y - pt[1]) / 1000)

    shapes, label_at = [], None
    for feature in sorted(data["features"], key=lambda f: f["properties"]["statnaam"]):
        name = feature["properties"]["statnaam"]
        cls = "m-test" if name in TEST_REGIONS else "m-control" if name in CONTROL_REGIONS else "m-rest"
        parts, biggest = [], (0, None)
        for polygon in feature["geometry"]["coordinates"]:
            outer = polygon[0]
            area = ring_area(outer)
            if area < 40_000_000:
                continue
            pts = [proj(p) for p in outer]
            # Gesloten ring: begin en eind vallen samen, dus in twee helften vereenvoudigen.
            half = len(pts) // 2
            ring = simplify(pts[: half + 1], 1.2)[:-1] + simplify(pts[half:], 1.2)
            if len(ring) < 4:
                continue
            parts.append("M" + " ".join(f"{px:.0f},{py:.0f}" for px, py in ring) + "Z")
            if area > biggest[0]:
                biggest = (area, ring)
        if parts:
            fill = ' fill="url(#{p}-hatch)"' if cls == "m-control" else ""
            shapes.append(f'<path class="{cls}"{fill} d="{"".join(parts)}"/>')
        if name == LABEL_REGION:
            ring = biggest[1]
            label_at = (sum(p[0] for p in ring) / len(ring), sum(p[1] for p in ring) / len(ring))

    w, h = (max_x - min_x) / 1000, (max_y - min_y) / 1000
    lx, ly = label_at
    return f'''<svg class="map" viewBox="0 0 {w:.0f} {h:.0f}" role="img" aria-labelledby="{{p}}-map-t {{p}}-map-d">
  <title id="{{p}}-map-t">Toetsregio's en vergelijkingsregio's</title>
  <desc id="{{p}}-map-d">Kaart van de 40 regio's van Nederland. Vier toetsregio's in de accentkleur: Noord-Friesland, Twente, Zuidoost-Noord-Brabant en Zuid-Limburg. Zes vergelijkingsregio's licht getint en gearceerd. Utrecht telt voor 18% mee in de vergelijking.</desc>
  <defs>
    <pattern id="{{p}}-hatch" width="5" height="5" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
      <rect width="5" height="5" class="m-hatch-bg"/>
      <line x1="0" y1="0" x2="0" y2="5" class="m-hatch-line"/>
    </pattern>
  </defs>
  {"".join(shapes)}
  <circle cx="{lx:.0f}" cy="{ly:.0f}" r="4" class="m-pin"/>
  <line x1="{lx - 4:.0f}" y1="{ly:.0f}" x2="{lx - 40:.0f}" y2="{ly:.0f}" class="m-lead"/>
  <text x="{lx - 44:.0f}" y="{ly + 5:.0f}" text-anchor="end" class="m-label">Utrecht 18%</text>
</svg>'''


def report(prefix, bar_title, geojson_path):
    return f'''<div class="mock">
          <div class="mock-bar">
            <span class="mock-tag">Voorbeeld · verzonnen gegevens</span>
            {bar_title}
          </div>
          <div class="mock-body">
            <div class="roas">
              <p class="roas-line">Meta zegt: <b>€4,20</b> per euro. Onze toets: <b>€1,40 tot €2,00</b>.</p>
              <div class="hbar"><span>Volgens Meta</span><div class="hbar-track"><div class="hbar-fill" style="width:93.3%"></div></div></div>
              <div class="hbar"><span>Onze toets</span><div class="hbar-track"><div class="hbar-range" style="left:31.1%;width:13.3%"></div></div></div>
            </div>

            <div class="report-grid">
              <div class="panel">
                <p class="panel-title">Wat er echt gebeurde, en wat er met advertenties was gebeurd</p>
                {effect_chart().replace("{p}", prefix)}
                <ul class="legend">
                  <li><span class="swatch line sw-actual"></span>Echte omzet</li>
                  <li><span class="swatch line sw-expected"></span>Met advertenties, volgens de vergelijking</li>
                </ul>
              </div>
              <div class="panel">
                <p class="panel-title">Waar de toets draaide</p>
                {region_map(geojson_path).replace("{p}", prefix)}
                <ul class="legend">
                  <li><span class="swatch sw-test"></span>Toetsregio</li>
                  <li><span class="swatch sw-control"></span>Vergelijkingsregio</li>
                </ul>
                <p class="map-note">Utrecht telt voor 18% mee in de vergelijking.</p>
                <p class="map-credit">Kaart: CBS/PDOK, CC BY 4.0</p>
              </div>
              <div class="panel">
                <p class="panel-title">De volgende €1.000 op Meta levert €900 tot €1.600 op</p>
                {response_curve().replace("{p}", prefix)}
                <p class="mock-muted">Extra budget op Meta per maand</p>
              </div>
              <div>
                <div class="proposal">
                  <p><strong>Voorstel:</strong> €3.000 minder retargeting, €2.000 meer nieuwe klanten.</p>
                  <div class="mock-btns" aria-hidden="true"><span class="mock-btn primary">Goedkeuren</span></div>
                </div>
                <div class="panel logbook">
                  <p class="panel-title">Eerdere toetsen</p>
                  <ol>
                    <li><time>mrt 2026</time>Meta retargeting: €0,40 per euro. Budget verlaagd.</li>
                    <li><time>jun 2026</time>Google Shopping: €2,30 per euro. Budget gelijk gehouden.</li>
                    <li><time>sep 2026</time>Meta nieuwe klanten: €1,90 per euro. Budget verhoogd.</li>
                  </ol>
                </div>
              </div>
            </div>
          </div>
        </div>'''


def inject(path, block):
    html = path.read_text()
    pattern = re.compile(r"(<!-- gen:report -->).*?(<!-- /gen:report -->)", re.S)
    assert pattern.search(html), f"marker gen:report ontbreekt in {path}"
    path.write_text(pattern.sub(lambda m: m.group(1) + "\n        " + block + "\n        " + m.group(2), html))


if __name__ == "__main__":
    geo = sys.argv[1]
    inject(
        ROOT / "advertentietest" / "index.html",
        report("at", "<span><strong>Maandrapport</strong> · Voorbeeldshop B.V. · november 2026</span>", geo),
    )
    inject(
        ROOT / "bureaus" / "index.html",
        report("bu", '<span class="agency-logo">Jouw bureau</span><span><strong>Maandrapport</strong> · Voorbeeldshop B.V. · november 2026</span>', geo),
    )
