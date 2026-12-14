"""Draw the cerebro card figure: what a visitor meets on cerebro's Detect screen.

Left: a loose-patch trace in noise, with downward action currents. A dashed
peak threshold crosses it, and every event that passes the threshold gets a
stem and a dot, as in cerebro's viewer. One small event stays above the
threshold and gets no mark. Right: four event snippets from the review gallery,
the first one selected.

The data are simulated, with a fixed seed. Nothing here is a recording.

Prints one <svg> to stdout, to be pasted into site/index.html in place of the
previous one. Run: python3 tools/make_cerebro_figure.py
"""
import math
import random

random.seed(20260918)  # cerebro's born date

# Trace panel, in the 420-wide frame every card figure shares.
X0, X1 = 6.0, 300.0
BASE = 30.0        # baseline, in px
THRESH = 54.0      # dashed peak threshold
DOT_Y = 94.0       # where each detected event's dot sits
N = 600

# Event times (fraction of the panel) and depths (px below baseline).
EVENTS = [(0.07, 42), (0.16, 38), (0.30, 13), (0.41, 44), (0.47, 35),
          (0.62, 40), (0.79, 37), (0.86, 45), (0.93, 33)]


def shape(t):
    """A biphasic action current: a small upward lobe, then a sharp trough."""
    if t < -6 or t > 14:
        return 0.0
    up = 0.22 * math.exp(-((t + 2.5) / 1.6) ** 2)
    down = -math.exp(-(t / 1.1) ** 2) if t < 0 else -math.exp(-t / 2.2)
    return up + down


def trace(x0, x1, n, events, noise):
    pts = []
    for i in range(n):
        u = i / (n - 1)
        y = BASE + random.gauss(0, noise)
        for at, depth in events:
            y -= depth * shape((u - at) * n / 2.2)
        pts.append((x0 + u * (x1 - x0), y))
    return pts


def path(pts):
    return "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)


main = trace(X0, X1, N, EVENTS, 1.6)

parts = []
parts.append(f'<line x1="{X0}" y1="{THRESH}" x2="{X1}" y2="{THRESH}" class="dl"/>')
parts.append(f'<path d="{path(main)}" class="ap"/>')
for at, depth in EVENTS:
    if BASE + depth < THRESH:
        continue  # does not cross the threshold: no mark
    i = round(at * (N - 1))
    win = main[max(0, i - 4): i + 8]
    x, y = max(win, key=lambda p: p[1])  # the trough is the largest y
    parts.append(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{x:.1f}" y2="{DOT_Y}" class="stem"/>')
    parts.append(f'<circle cx="{x:.1f}" cy="{DOT_Y}" r="2.6" class="mark"/>')

# Review gallery: a 2 x 2 grid of event snippets.
GX, GY, GW, GH, GAP = 318.0, 8.0, 46.0, 42.0, 4.0
for k in range(4):
    cx = GX + (k % 2) * (GW + GAP)
    cy = GY + (k // 2) * (GH + GAP)
    cls = "tile sel" if k == 0 else "tile"
    parts.append(f'<rect x="{cx:.1f}" y="{cy:.1f}" width="{GW}" height="{GH}" rx="2" class="{cls}"/>')
    depth = (30, 26, 33, 28)[k]
    snip = []
    m = 60
    for i in range(m):
        u = i / (m - 1)
        y = 14 + random.gauss(0, 0.9) - depth * shape((u - 0.4) * m / 3.2) * 0.62
        snip.append((cx + 3 + u * (GW - 6), cy + y))
    parts.append(f'<path d="{path(snip)}" class="snip"/>')

style = (
    "<style>"
    ".ga-c .ap{stroke-width:.9;opacity:.85}"
    ".ga-c .stem{stroke:var(--c);stroke-width:1;opacity:.7}"
    ".ga-c .tile{fill:var(--surface);stroke:var(--rule);stroke-width:1}"
    ".ga-c .tile.sel{stroke:var(--c);stroke-width:1.6}"
    ".ga-c .snip{fill:none;stroke:var(--ink);stroke-width:.8;opacity:.8;stroke-linejoin:round}"
    "</style>"
)
label = ("A simulated loose-patch trace with downward action currents. Events that cross "
         "the dashed threshold are marked with a dot; one small event is not. Beside it, "
         "four events in cerebro's review gallery, the first selected.")
svg = (f'<svg class="ga ga-c" viewBox="0 0 420 104" role="img" aria-label="{label}">'
       + style + "".join(parts) + "</svg>")
print(svg)
