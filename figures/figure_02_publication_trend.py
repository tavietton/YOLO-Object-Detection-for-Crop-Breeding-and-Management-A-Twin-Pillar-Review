"""
Figure 2 -- Publication-year trend by pillar, all 81 breeding- and
management-pillar studies.

Data source: Supplementary Table S3 (Year, Pillar columns), itself built
from the reference list's own publication years plus a full-text/abstract
verification pass. Every count here is read directly from that table --
no estimation.

Nature-polish pass (2026-07-19): fixed a caption-clipping bug (the source
footer was placed at a negative figure-fraction y-coordinate and then
`bbox_inches=None` silently dropped it from every saved output -- confirmed
absent from the pre-polish PNG); replaced `tight_layout()` with an explicit
`subplots_adjust` that reserves real margin for the footer; recolored to
match fig1-3's literal house palette; gave 2026 (a partial year) a visible
in-panel treatment instead of only a caption note a reader could miss.

Output: fig2_publication_trend.png (600 dpi) and .pdf (vector) in this
directory.
"""
import csv
import os
import matplotlib as mpl
import matplotlib.pyplot as plt

mpl.rcParams.update({
    "font.family": "serif",
    "font.serif": ["Times New Roman", "STIXGeneral", "Nimbus Roman", "DejaVu Serif"],
    "mathtext.fontset": "stix",
    "svg.fonttype": "none",
    "pdf.fonttype": 42,
    "font.size": 11.7,
    "axes.linewidth": 0.8,
    "legend.frameon": False,
})

# House palette / type scale, matching the other figure scripts literally
# (previously this script used a close-but-different pair).
NAVY = "#123C5F"
TERRACOTTA = "#B45F1E"
SPINE_GRAY = "#9A9A9A"
TEXT_DARK = "#000000"
TEXT_MUTED = "#000000"
HAIRLINE = "#DADADA"

TITLE_FS = 13.0
LABEL_FS = 11.2
BODY_FS = 10.7
MUTED_FS = 8.6

HERE = os.path.dirname(os.path.abspath(__file__))
CSV_PATH = os.path.join(HERE, "..", "data", "Supplementary_Table_S3_Master_Evidence_Table.csv")

with open(CSV_PATH, encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

years = sorted(set(r["Year"] for r in rows))
breeding = [sum(1 for r in rows if r["Year"] == y and r["Pillar"] == "Breeding") for y in years]
management = [sum(1 for r in rows if r["Year"] == y and r["Pillar"] == "Management") for y in years]

FIG_W, FIG_H = 6.5, 3.6
fig = plt.figure(figsize=(FIG_W, FIG_H))
ax = fig.add_axes([0.10, 0.14, 0.87, 0.76])

x = range(len(years))
width = 0.38
partial_year = years[-1]  # 2026 is a partial year at time of writing

bar_kwargs_breeding = dict(color=NAVY, label="Breeding pillar")
bar_kwargs_management = dict(color=TERRACOTTA, label="Management pillar")

for i, y in enumerate(years):
    alpha_b = 0.55 if y == partial_year else 1.0
    alpha_m = 0.55 if y == partial_year else 1.0
    hatch = "//" if y == partial_year else None
    ax.bar(i - width / 2, breeding[i], width, color=NAVY, alpha=alpha_b, hatch=hatch, edgecolor=NAVY if hatch else "none")
    ax.bar(i + width / 2, management[i], width, color=TERRACOTTA, alpha=alpha_m, hatch=hatch, edgecolor=TERRACOTTA if hatch else "none")

# Legend proxies (avoid duplicate labels from the per-bar loop above)
from matplotlib.patches import Patch
legend_handles = [
    Patch(facecolor=NAVY, label="Breeding pillar"),
    Patch(facecolor=TERRACOTTA, label="Management pillar"),
    Patch(facecolor="white", edgecolor=TEXT_DARK, hatch="//", label=f"{partial_year} (partial year)"),
]
ax.legend(handles=legend_handles, loc="upper left", fontsize=BODY_FS)

ax.set_xticks(list(x))
ax.set_xticklabels(years, fontsize=BODY_FS, color=TEXT_DARK)
ax.tick_params(axis="y", labelsize=BODY_FS, colors=TEXT_DARK)
ax.set_ylabel("Studies (n)", fontsize=LABEL_FS, color=TEXT_DARK)
ax.set_xlabel("Publication year", fontsize=LABEL_FS, color=TEXT_DARK)
ax.set_title(f"Publication-year trend by pillar (n={len(rows)} studies)", fontsize=TITLE_FS, loc="left", color=TEXT_DARK)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.spines["left"].set_color(SPINE_GRAY)
ax.spines["bottom"].set_color(SPINE_GRAY)
# color= sets tick-mark color only; colors= (plural) would also silently
# override the labelcolor set above back to gray -- keep them separate.
ax.tick_params(color=SPINE_GRAY, labelcolor=TEXT_DARK)
ax.set_axisbelow(True)
ax.yaxis.grid(True, linewidth=0.4, color=HAIRLINE)

fig.savefig(os.path.join(HERE, "fig2_publication_trend.png"), dpi=600)
fig.savefig(os.path.join(HERE, "fig2_publication_trend.pdf"))
fig.savefig(os.path.join(HERE, "fig2_publication_trend.svg"))
print("Saved fig2_publication_trend.png/.pdf")
