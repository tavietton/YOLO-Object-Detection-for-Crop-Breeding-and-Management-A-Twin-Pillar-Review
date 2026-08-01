"""
Figure 5 -- Crop-stage x task evidence map, all 81 breeding- and
management-pillar studies.

Data source: Supplementary Table S3 (Subsection, Pillar columns). Rows are
the ten subsections (life-cycle stage x pillar) used as Sections 3.1-3.5
and 4.1-4.5 headings in the main text; each cell is a direct study count,
not an estimate.

Nature-polish pass (2026-07-19): fixed the same caption-clipping bug as
fig4/fig6; made the stack a true stack (explicit `left=` offset instead of
two same-origin bars relying on z-order/opacity); replaced the redundant
"Breeding: "/"Management: " tick-label prefix (repeated on every row) with
the manuscript's own subsection numbers plus a neutral group header and
divider, since navy already carries a different meaning here (direct-YOLO,
not pillar) and must not be reused as a second, pillar-level color cue;
added an in-bar direct-YOLO count label.

Second polish pass (2026-07-19b, user-reported): text color changed from
#212121 to true black (#000000) to match Nature convention; legend was
still colliding with row 3.3's bar under the first pass's bbox_to_anchor
tuning, so xlim now reserves a dedicated whitespace lane past the longest
bar (max(counts)+9 instead of +2.2) that the legend anchors into --
correct regardless of which row it ends up next to, rather than tuned to
one specific row's bar length.

Output: fig5_evidence_heatmap.png (600 dpi) and .pdf (vector) in this
directory.
"""
import csv
import os
import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np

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

NAVY = "#123C5F"
TERRACOTTA = "#B45F1E"
SPINE_GRAY = "#9A9A9A"
TEXT_DARK = "#000000"
TEXT_MUTED = "#000000"
HAIRLINE = "#DADADA"
CONTEXTUAL_GRAY = "#C8C8C8"

TITLE_FS = 13.0
LABEL_FS = 11.2
BODY_FS = 10.4
MUTED_FS = 8.6

HERE = os.path.dirname(os.path.abspath(__file__))
CSV_PATH = os.path.join(HERE, "..", "data", "Supplementary_Table_S3_Master_Evidence_Table.csv")

with open(CSV_PATH, encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

LABELS = [
    ("3.1", "3.1 — Germination/seedling", "Breeding"),
    ("3.2", "3.2 — Vegetative", "Breeding"),
    ("3.3", "3.3 — Reproductive", "Breeding"),
    ("3.4", "3.4 — Seed/grain", "Breeding"),
    ("3.5", "3.5 — GWAS-linkage", "Breeding"),
    ("4.1", "4.1 — Stand establishment", "Management"),
    ("4.2", "4.2 — Vegetative monitoring", "Management"),
    ("4.3", "4.3 — Reproductive/yield-forecast", "Management"),
    ("4.4", "4.4 — Maturity/harvest", "Management"),
    ("4.5", "4.5 — Harvesting robotics", "Management"),
]
counts = [sum(1 for r in rows if r["Subsection"] == code) for code, _, _ in LABELS]
a_counts = [sum(1 for r in rows if r["Subsection"] == code and r["Role"] == "A") for code, _, _ in LABELS]
bc_counts = [c - a for c, a in zip(counts, a_counts)]

FIG_W, FIG_H = 6.5, 4.6
fig = plt.figure(figsize=(FIG_W, FIG_H))
AX_LEFT, AX_BOTTOM, AX_W, AX_H = 0.44, 0.20, 0.50, 0.62
ax = fig.add_axes([AX_LEFT, AX_BOTTOM, AX_W, AX_H])

y_pos = np.arange(len(LABELS))

# True stack: direct-YOLO segment from 0, contextual segment offset by left=a_counts.
ax.barh(y_pos, a_counts, color=NAVY, label="Direct-YOLO (Role A)", zorder=3)
ax.barh(y_pos, bc_counts, left=a_counts, color=CONTEXTUAL_GRAY, label="Non-YOLO / contextual (Role B, C)", zorder=3)

ax.set_yticks(y_pos)
ax.set_yticklabels([lbl for _, lbl, _ in LABELS], fontsize=9.0, color=TEXT_DARK)
ax.invert_yaxis()
ax.set_xlabel("Studies (n)", fontsize=LABEL_FS, color=TEXT_DARK)
fig.text(0.06, 0.94, f"Evidence map: study count by crop-life-cycle stage and pillar (n={len(rows)})",
         fontsize=TITLE_FS, ha="left", va="top", color=TEXT_DARK)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.spines["left"].set_color(SPINE_GRAY)
ax.spines["bottom"].set_color(SPINE_GRAY)
# color= sets tick-mark color only; colors= (plural) would also silently
# override tick-label color back to gray -- keep them separate.
ax.tick_params(color=SPINE_GRAY, labelcolor=TEXT_DARK, labelsize=9.0)
ax.set_axisbelow(True)
ax.xaxis.grid(True, linewidth=0.4, color=HAIRLINE, zorder=0)
ax.set_xlim(0, max(counts) + 9.0)

# Total-count label at bar end, and a white in-bar direct-YOLO count where the
# navy segment is wide enough to hold legible white text.
for i, (code, _, _) in enumerate(LABELS):
    ax.text(counts[i] + 0.15, i, str(counts[i]), va="center", fontsize=BODY_FS, color=TEXT_DARK)
    if a_counts[i] >= 2:
        ax.text(a_counts[i] / 2, i, str(a_counts[i]), va="center", ha="center",
                 fontsize=BODY_FS - 0.6, color="white", zorder=4)

# Group divider + neutral headers, replacing the old per-row "Breeding:"/"Management:" prefix.
# Placed as vertical text in its own column well left of the (long) tick labels,
# rather than to their immediate left, to avoid the text/text collision that
# approach produced.
divider_y = 4.5
ax.axhline(divider_y, color=SPINE_GRAY, linewidth=0.6, xmax=1.0)


def row_center_to_fig_y(row_center, n_rows=10):
    frac = row_center / n_rows  # 0 at top row, 1 at bottom row (axis is inverted)
    return (AX_BOTTOM + AX_H) - frac * AX_H


fig.text(0.018, row_center_to_fig_y(2.0), "BREEDING PILLAR",
         rotation=90, ha="center", va="center", fontsize=7.5, color=TEXT_MUTED, weight="bold")
fig.text(0.018, row_center_to_fig_y(7.0), "MANAGEMENT PILLAR",
         rotation=90, ha="center", va="center", fontsize=7.5, color=TEXT_MUTED, weight="bold")

# Legend moved BELOW the plot (horizontal, 2 columns) so it can never overlap a
# bar regardless of bar length — the earlier in-plot "lower right" placement
# collided with the 4.4/4.5 bars once the fonts were enlarged.
ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.13), ncol=2,
          fontsize=BODY_FS - 1.2, frameon=False, columnspacing=1.8, handlelength=1.3)

fig.savefig(os.path.join(HERE, "fig5_evidence_heatmap.png"), dpi=600)
fig.savefig(os.path.join(HERE, "fig5_evidence_heatmap.pdf"))
fig.savefig(os.path.join(HERE, "fig5_evidence_heatmap.svg"))
print("Saved fig5_evidence_heatmap.png/.pdf")
