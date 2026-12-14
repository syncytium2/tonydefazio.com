"""Draw the fireflies card figure: its before-and-after figure, in small.

Four groups, A to D, each with a baseline and a drug column. Read each panel
from the outside in, as fireflies' own page says: small dots on the tick are
ROIs (cells), the lines beside them join each slice's mean across the
treatment, and the point with a bar, furthest in, is the group mean +/- SE of
the slice means. Silent cells sit on a zero row at the foot of the axis.

The data are simulated, with a fixed seed, like the four made-up groups on
fireflies' own page. Nothing here is a recording.

Prints one <svg> to stdout, to be pasted into site/index.html in place of the
previous one. Run: python3 tools/make_fireflies_figure.py
"""
import math
import random

random.seed(20251215)  # fireflies' born date

TOP, ZERO_Y = 18.0, 96.0   # top of the scale; the zero row
LOG_LO, LOG_HI = -2.7, -0.3  # log10 Hz over the plotted range
Y_LO = 88.0                # where LOG_LO sits, above the zero row
PANEL_W, PANEL_GAP, X_START = 96.0, 8.0, 10.0

# Per group: baseline and drug log10 means for the slices, and the slice count.
GROUPS = [("A", -1.7, -1.1, 5), ("B", -1.8, -1.65, 5), ("C", -2.2, -1.35, 6), ("D", -2.25, -1.75, 6)]


def y_of(logf):
    logf = max(LOG_LO, min(LOG_HI, logf))
    return Y_LO - (logf - LOG_LO) / (LOG_HI - LOG_LO) * (Y_LO - TOP)


parts = []
for g, (name, b0, d0, nslice) in enumerate(GROUPS):
    x0 = X_START + g * (PANEL_W + PANEL_GAP)
    xb_tick, xd_tick = x0 + 10, x0 + PANEL_W - 10          # ROI columns
    xb_sl, xd_sl = x0 + 26, x0 + PANEL_W - 26              # slice means
    xb_m, xd_m = x0 + 38, x0 + PANEL_W - 38                # group mean
    parts.append(f'<text x="{x0 + PANEL_W / 2:.1f}" y="9" class="cap" text-anchor="middle">{name}</text>')
    parts.append(f'<line x1="{x0 + 2:.1f}" y1="{ZERO_Y + 4}" x2="{x0 + PANEL_W - 2:.1f}" y2="{ZERO_Y + 4}" class="ax"/>')

    sb, sd = [], []
    for s in range(nslice):
        mb = b0 + random.gauss(0, 0.28)
        md = mb + (d0 - b0) + random.gauss(0, 0.2)
        sb.append(mb)
        sd.append(md)
        parts.append(f'<line x1="{xb_sl:.1f}" y1="{y_of(mb):.1f}" x2="{xd_sl:.1f}" y2="{y_of(md):.1f}" class="sl"/>')
        parts.append(f'<circle cx="{xb_sl:.1f}" cy="{y_of(mb):.1f}" r="1.7" class="sm"/>')
        parts.append(f'<circle cx="{xd_sl:.1f}" cy="{y_of(md):.1f}" r="1.7" class="sm"/>')

    for xt, center in ((xb_tick, b0), (xd_tick, d0)):
        for _ in range(34):
            silent = random.random() < (0.32 if center < -2 else 0.18)
            y = ZERO_Y if silent else y_of(center + random.gauss(0, 0.45))
            parts.append(f'<circle cx="{xt + random.uniform(-3.2, 3.2):.1f}" cy="{y:.1f}" r="1" class="roi"/>')

    def mse(v):
        m = sum(v) / len(v)
        sd_ = math.sqrt(sum((x - m) ** 2 for x in v) / (len(v) - 1))
        return m, sd_ / math.sqrt(len(v))

    (mb, eb), (md, ed) = mse(sb), mse(sd)
    parts.append(f'<line x1="{xb_m:.1f}" y1="{y_of(mb):.1f}" x2="{xd_m:.1f}" y2="{y_of(md):.1f}" class="gm"/>')
    for x, m, e in ((xb_m, mb, eb), (xd_m, md, ed)):
        parts.append(f'<line x1="{x:.1f}" y1="{y_of(m - e):.1f}" x2="{x:.1f}" y2="{y_of(m + e):.1f}" class="se"/>')
        parts.append(f'<circle cx="{x:.1f}" cy="{y_of(m):.1f}" r="2.8" class="mark"/>')

style = (
    "<style>"
    ".ga-f .roi{fill:var(--ink);opacity:.28}"
    ".ga-f .sl{stroke:var(--ink);stroke-width:.9;opacity:.4}"
    ".ga-f .sm{fill:var(--ink);opacity:.55}"
    ".ga-f .gm{stroke:var(--c);stroke-width:1.8}"
    ".ga-f .se{stroke:var(--c);stroke-width:1.2}"
    "</style>"
)
label = ("Four simulated groups, A to D, before and after a drug: cell dots on each column, "
         "silent cells on a zero row, slice means joined across the treatment, and the group "
         "mean with its standard error.")
svg = (f'<svg class="ga ga-f" viewBox="0 0 420 104" role="img" aria-label="{label}">'
       + style + "".join(parts) + "</svg>")
print(svg)
