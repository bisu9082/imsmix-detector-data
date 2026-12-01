#!/usr/bin/env python3
"""TOC graphic, ACS Chemical Health & Safety: 3.5 x 1.375 in at actual size.

The two training simulants, neither on the naming instrument's list in either
of its modes, each returned the name of an authentic agent of the class the
simulant stands in for, in both modes. Drawn from the measured single-agent
data (table3_imsB_single.csv); no generative image tools used.
"""
import csv, re, os, sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
import matplotlib.patches as mpatches

DATA = sys.argv[1] if len(sys.argv) > 1 else "data"
OUT  = sys.argv[2] if len(sys.argv) > 2 else "figures"
os.makedirs(OUT, exist_ok=True)

ORANGE = "#eb6834"
INK, SEC, SURF, GRID = "#0b0b0b", "#52514e", "white", "#cfcec9"

rows = list(csv.DictReader(open(os.path.join(DATA, "table3_imsB_single.csv"),
                                encoding="utf-8-sig")))
tbl = {(r["mode"], r["agent"]): r for r in rows}

def names(raw):
    raw = re.sub(r"\(\s*[\d/]+\s*\)", "", raw or "")
    return ", ".join(t.strip() for t in re.split(r";| or ", raw) if t.strip())

CASES = [("DPGME", "DPGME", "nerve-agent simulant"),
         ("MeS",   "MeS",   "blister simulant")]
MODES = ["CWA", "STD"]

for key, _, _ in CASES:
    for m in MODES:
        assert tbl[(m, key)]["spec_footnote"] == "out_of_spec", (m, key)

W, H = 3.5, 1.375
plt.rcParams.update({"font.family": "DejaVu Sans", "text.color": INK})
fig = plt.figure(figsize=(W, H), facecolor=SURF)
ax = fig.add_axes([0, 0, 1, 1]); ax.set_facecolor(SURF)
ax.set_xlim(0, W); ax.set_ylim(0, H); ax.axis("off")

ax.text(0.10, H - 0.15, "Not on the list. Named as an agent anyway.",
        fontsize=8.8, fontweight="bold", color=INK, va="center")

X_VIAL, X_SUB, X_ARR0, X_ARR1 = 0.18, 0.36, 1.46, 1.74
X_PILL = {"CWA": 1.80, "STD": 2.57}
PILL_W = 0.70
ROW_Y = [0.70, 0.30]

for m in MODES:
    ax.text(X_PILL[m] + PILL_W / 2, 0.98, m + " mode", fontsize=6.0,
            color=SEC, ha="center", va="center")

def vial(xc, yc):
    bw, bh = 0.088, 0.145
    ax.add_patch(mpatches.FancyBboxPatch(
        (xc - bw / 2, yc - bh / 2 - 0.012), bw, bh,
        boxstyle="round,pad=0,rounding_size=0.024",
        linewidth=0.8, edgecolor=SEC, facecolor="white", zorder=3))
    ax.plot([xc - bw / 2 - 0.013, xc + bw / 2 + 0.013],
            [yc + bh / 2 - 0.012] * 2, color=SEC, lw=0.8, zorder=4)
    ax.add_patch(mpatches.Rectangle((xc - bw / 2 + 0.012, yc - bh / 2),
                                    bw - 0.024, 0.048,
                                    facecolor=GRID, edgecolor="none", zorder=4))
    for dx, ph in ((-0.021, 0.0), (0.021, np.pi)):
        t = np.linspace(0, 1, 24)
        ax.plot(xc + dx + 0.011 * np.sin(2 * np.pi * t + ph),
                yc + bh / 2 + 0.014 + 0.074 * t,
                color=GRID, lw=0.9, solid_capstyle="round", zorder=3)

for y, (key, label, sub) in zip(ROW_Y, CASES):
    vial(X_VIAL, y + 0.03)
    ax.text(X_SUB, y + 0.085, label, fontsize=8.4, fontweight="bold",
            color=INK, va="center", ha="left")
    ax.text(X_SUB, y - 0.075, sub, fontsize=6.0, color=SEC,
            va="center", ha="left")
    ax.annotate("", xy=(X_ARR1, y + 0.02), xytext=(X_ARR0, y + 0.02),
                arrowprops=dict(arrowstyle="-|>,head_width=0.10,head_length=0.20",
                                color=GRID, lw=1.1, shrinkA=0, shrinkB=0))
    for m in MODES:
        ax.add_patch(FancyBboxPatch((X_PILL[m], y - 0.078), PILL_W, 0.196,
                                    boxstyle="round,pad=0,rounding_size=0.046",
                                    facecolor=ORANGE, edgecolor="none", zorder=3))
        ax.text(X_PILL[m] + PILL_W / 2, y + 0.02,
                names(tbl[(m, key)]["reported_species"]),
                fontsize=8.0, fontweight="bold", color="white",
                ha="center", va="center", zorder=4)

ax.text(0.10, 0.075,
        "Each simulant took the name of an authentic agent of the class it stands in for",
        fontsize=6.2, color=SEC, va="center")

fig.savefig(os.path.join(OUT, "fig_toc.pdf"), facecolor=SURF)
fig.savefig(os.path.join(OUT, "fig_toc.png"), dpi=600, facecolor=SURF)
print("-> fig_toc  (%.3f x %.3f in)" % (W, H))
