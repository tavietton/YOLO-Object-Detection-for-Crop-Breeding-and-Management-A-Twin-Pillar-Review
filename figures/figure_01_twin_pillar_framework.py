"""
Figure 1 -- Twin-pillar framework: YOLO applications across the crop life
cycle.

Schematic contrasting Pillar A (Breeding/Phenotyping, Section 3) against
Pillar B (Management, Section 4), organized as two parallel tracks along a
shared horizontal life-cycle axis (germination -> vegetative -> reproductive
-> maturity/harvest), plus a fifth post-detection column showing what each
pillar's output feeds into downstream (genomic selection/GWAS for breeding,
Section 3.5; harvesting robotics for management, Section 4.5). The
reproductive-stage column is marked as the one point where the two tracks
explicitly connect, since Sections 3.3 and 4.3 note that the same
panicle/pod-counting detector output serves both a breeding selection trait
and a within-season yield forecast.

The final column is drawn asymmetrically on purpose: Section 3.5 and
Section 6 ("Where the two pillars diverge") both note that breeding
applications close the phenotype-to-genomic-decision loop far less often
than management applications close the detection-to-physical-action loop,
so the breeding-side box there is rendered lighter / dashed while the
management-side box is rendered solid. This is an interpretive layout
choice grounded in the manuscript's own stated asymmetry, not new content.

LAYOUT NOTE (legibility redesign, matching the same fix applied across the
house-style figures): the previous version set a small figsize while still
laying out coordinates for a much larger canvas (a ~9-10 data-unit-wide
diagram squeezed into a ~7in figsize), which is exactly the mismatch that
caused severe text/text and text/box overlap when printed at the
manuscript's true 6.5in text width. This version defines all geometry
directly in inches (1 data unit == 1 inch on both axes) and sets figsize
equal to the actual data range, so the saved figure's native size is the
final, legible, printed size -- no separate "large canvas that gets
shrunk" step. Column pitch and the track-label chip were also tightened so
the overall canvas width lands close to the other house-style figures'
~7.3in, keeping the figure family visually consistent at the manuscript's
actual print scale.

Output: fig1_twin_pillar_framework.png (600 dpi) and
fig1_twin_pillar_framework.pdf (vector) in this directory.
"""

import os
import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle

mpl.rcParams.update({
    "font.family": "serif",
    "font.serif": ["Times New Roman", "STIXGeneral", "Nimbus Roman", "DejaVu Serif"],
    "mathtext.fontset": "stix",
    "svg.fonttype": "none",
    "pdf.fonttype": 42,
    "font.size": 10.1,
    "axes.linewidth": 0.8,
    "legend.frameon": False,
})

# ---------------------------------------------------------------------------
# Palette -- shared "editorial" family with Figs. 1/2 (the lineage and
# target-visibility figures): deep navy = Pillar A / breeding, warm
# terracotta = Pillar B / management. A jewel-tone plum marks the single
# explicit cross-pillar connection.
# ---------------------------------------------------------------------------
COL_BREED = "#123C5F"
COL_BREED_FILL = "#EAF0F7"
COL_MGMT = "#B45F1E"
COL_MGMT_FILL = "#FBEEE1"
COL_SPINE = "#9A9A9A"
COL_SHARE = "#6B3D82"
COL_SHARE_FILL = "#F2EAF3"
COL_TEXT = "#000000"
COL_MUTED = "#000000"

LANE_BREED = "#F6F9FC"
LANE_MGMT = "#FDF6F0"

# ---------------------------------------------------------------------------
# Type scale -- identical constants across the house-style figures so they
# all read as one system at the manuscript's actual print scale.
# ---------------------------------------------------------------------------
TITLE_FS = 14.6
HEADER_FS = 9.6
LABEL_FS = 9.2
BODY_FS = 8.5
YEAR_FS = 7.8
MUTED_FS = 7.4

# ---------------------------------------------------------------------------
# Content (wording unchanged from the previous version; only line-wrapping
# may differ where a narrower card required it).
# ---------------------------------------------------------------------------
stage_x = [0.0, 1.70, 3.40, 5.10]   # germination, vegetative, reproductive, maturity/harvest
end_x = 6.84                         # downstream column, set apart from the life-cycle spine

stage_labels = ["Germination", "Vegetative\ngrowth", "Reproductive\ngrowth",
                 "Maturity /\nharvest"]

breed_boxes = [
    ("Seedling /\nemergence\nphenotyping (3.1)", "Emergence rate,\nvigor scoring"),
    ("Vegetative-stage\ntrait extraction\n(3.2)", "Leaf/node counts,\ncanopy area,\nresistance screening"),
    ("Reproductive-stage\nphenotyping (3.3)", "Panicle, pod, spikelet,\ntassel counting"),
    ("Seed/grain\nphenotyping (3.4)", "Count, size, shape,\nquality grading"),
]
mgmt_boxes = [
    ("Stand\nestablishment\n(4.1)", "Seedling QC,\ngap detection"),
    ("Vegetative-stage\nmonitoring (4.2)", "Pest, disease, weed\ndetection"),
    ("Reproductive-stage\nmonitoring / yield\nforecasting (4.3)", "Spike, flower,\nfruit-set, boll counting"),
    ("Maturity & harvest\ndecision (4.4)", "Ripeness / quality\nclassification"),
]

breed_end = ("Image phenotype →\ngenomic selection /\nGWAS (3.5)",
             "Four published pipelines;\nindividual case studies,\nnot yet routine use")
mgmt_end = ("Harvesting\nrobotics (4.5)",
            "Detection → grasp-point\nlocalization → physical pick")

# ---------------------------------------------------------------------------
# Card geometry -- header height computed per card from its own line count
# (2- vs 3-line titles), line heights derived from the type scale above so
# vertical spacing always matches whatever font size is actually drawn.
# ---------------------------------------------------------------------------
box_w, box_h = 1.50, 1.24
HEADER_LINE_H = HEADER_FS * 1.22 / 72.0
HEADER_PAD_TOP = 0.09
HEADER_PAD_BOTTOM = 0.08
DETAIL_GAP = 0.09
DETAIL_LINE_H = BODY_FS * 1.30 / 72.0


def draw_card(x, y_bottom, title, detail, edge, fill, header_fill, dashed=False, alpha=1.0):
    ls = (0, (4.2, 2.6)) if dashed else "solid"
    top = y_bottom + box_h

    body = FancyBboxPatch((x - box_w / 2, y_bottom), box_w, box_h,
                           boxstyle="round,pad=0.0,rounding_size=0.05",
                           linewidth=1.15, edgecolor=edge, facecolor=fill,
                           linestyle=ls, alpha=alpha, zorder=3)
    ax.add_patch(body)

    n_header_lines = title.count("\n") + 1
    header_h = HEADER_PAD_TOP + HEADER_PAD_BOTTOM + n_header_lines * HEADER_LINE_H
    header_inset = 0.045
    header = FancyBboxPatch((x - box_w / 2 + header_inset, top - header_h),
                             box_w - 2 * header_inset, header_h,
                             boxstyle="round,pad=0.0,rounding_size=0.04",
                             linewidth=1.0 if dashed else 0, edgecolor=edge if dashed else "none",
                             facecolor=header_fill, linestyle=ls, alpha=alpha, zorder=4)
    ax.add_patch(header)
    ax.text(x, top - HEADER_PAD_TOP, title, ha="center", va="top",
            fontsize=HEADER_FS, fontweight="bold",
            color="white" if not dashed else edge,
            linespacing=1.22, alpha=alpha, zorder=5)

    ax.text(x, top - header_h - DETAIL_GAP, detail, ha="center", va="top",
            fontsize=BODY_FS, color=COL_MUTED, linespacing=1.30, alpha=alpha, zorder=5)


# ---------------------------------------------------------------------------
# Vertical layout (breeding row above the spine, management row below).
# ---------------------------------------------------------------------------
spine_y = 0.0
breed_y0 = 0.62
mgmt_y0 = -2.21
lane_pad = 0.20

lane_x0 = stage_x[0] - 2.35
lane_x1 = end_x + 0.72

divider_x = (stage_x[-1] + end_x) / 2
divider_y_top = breed_y0 + box_h + lane_pad + 0.07
tag_w, tag_h = 1.15, 0.26

tag_x0 = lane_x0 + 0.12
track_tag_w, track_tag_h = 1.30, 0.80
breed_track_y = breed_y0 + box_h / 2
mgmt_track_y = mgmt_y0 + box_h / 2

repro_x = stage_x[2]

# ---------------------------------------------------------------------------
# Geometry is now fully determined -- compute the exact data-range extent
# and use it directly as figsize (1 data unit == 1 inch), matching the
# same approach used across the house-style figures so nothing gets
# silently rescaled later.
# ---------------------------------------------------------------------------
XLIM_LEFT = lane_x0 - 0.14
XLIM_RIGHT = lane_x1 + 0.14
YLIM_TOP = divider_y_top + tag_h + 0.62   # headroom for the title line
YLIM_BOTTOM = mgmt_y0 - 0.50

xrange_in = XLIM_RIGHT - XLIM_LEFT
yrange_in = YLIM_TOP - YLIM_BOTTOM

fig, ax = plt.subplots(figsize=(xrange_in, yrange_in))
ax.set_xlim(XLIM_LEFT, XLIM_RIGHT)
ax.set_ylim(YLIM_BOTTOM, YLIM_TOP)
ax.set_axis_off()
fig.subplots_adjust(left=0, right=1, top=1, bottom=0)

# ---------------------------------------------------------------------------
# Swimlane backgrounds (drawn first, lowest zorder)
# ---------------------------------------------------------------------------
ax.add_patch(Rectangle((lane_x0, breed_y0 - lane_pad), lane_x1 - lane_x0,
                        box_h + 2 * lane_pad, facecolor=LANE_BREED,
                        edgecolor="none", zorder=0))
ax.add_patch(Rectangle((lane_x0, mgmt_y0 - lane_pad), lane_x1 - lane_x0,
                        box_h + 2 * lane_pad, facecolor=LANE_MGMT,
                        edgecolor="none", zorder=0))

# ---------------------------------------------------------------------------
# Central life-cycle spine
# ---------------------------------------------------------------------------
ax.plot([stage_x[0] - 0.42, stage_x[-1] + 0.42], [spine_y, spine_y],
        color=COL_SPINE, lw=1.8, zorder=1, solid_capstyle="round")
arrow = FancyArrowPatch((stage_x[-1] + 0.28, spine_y), (stage_x[-1] + 0.50, spine_y),
                         arrowstyle="-|>", mutation_scale=13, color=COL_SPINE, lw=1.8, zorder=1)
ax.add_patch(arrow)

# Harvest-boundary divider before the downstream column, capped with a small
# labeled tag so it reads as a deliberate section break rather than stray text.
ax.plot([divider_x, divider_x], [mgmt_y0 - lane_pad - 0.04, divider_y_top + 0.04],
        color="#BFBFBF", lw=1.0, linestyle=(0, (4, 3)), zorder=0)
tag = FancyBboxPatch((divider_x - tag_w / 2, divider_y_top), tag_w, tag_h,
                      boxstyle="round,pad=0.0,rounding_size=0.13",
                      linewidth=0.8, edgecolor="#B9B9B9", facecolor="#F4F4F4", zorder=8)
ax.add_patch(tag)
ax.text(divider_x, divider_y_top + tag_h / 2, "HARVEST BOUNDARY", ha="center", va="center",
        fontsize=MUTED_FS, fontweight="bold", color="#000000", zorder=9)

for x, lab in zip(stage_x, stage_labels):
    ax.scatter([x], [spine_y], s=52, marker="o", facecolor="white",
              edgecolor=COL_SPINE, linewidth=1.4, zorder=6)
    ax.text(x, spine_y - 0.20, lab, ha="center", va="top", fontsize=LABEL_FS,
            fontweight="bold", color=COL_TEXT, zorder=6, linespacing=1.15,
            bbox=dict(boxstyle="round,pad=0.22", facecolor="white", edgecolor="none"))

ax.text((stage_x[0] + stage_x[-1]) / 2, -0.62,
        "Crop life-cycle stage →", ha="center", va="top", fontsize=MUTED_FS,
        color=COL_MUTED, fontstyle="italic")

# ---------------------------------------------------------------------------
# Downstream column marker + label
# ---------------------------------------------------------------------------
ax.scatter([end_x], [spine_y], s=52, marker="o", facecolor="white",
          edgecolor=COL_SPINE, linewidth=1.4, zorder=6)
ax.text(end_x, spine_y - 0.20, "POST-\nDETECTION", ha="center", va="top",
        fontsize=LABEL_FS, fontweight="bold", color="#000000", zorder=6, linespacing=1.15,
        bbox=dict(boxstyle="round,pad=0.22", facecolor="white", edgecolor="none"))
ax.text(end_x, spine_y - 0.52, "what the output\nfeeds into",
        ha="center", va="top", fontsize=MUTED_FS, color=COL_MUTED, fontstyle="italic",
        linespacing=1.2, zorder=6)

# ---------------------------------------------------------------------------
# Track labels (left margin) -- colored chips echoing the card header style
# ---------------------------------------------------------------------------
for y, color, text in [
    (breed_track_y, COL_BREED, "PILLAR A\nBreeding &\nPhenotyping"),
    (mgmt_track_y, COL_MGMT, "PILLAR B\nManagement"),
]:
    chip = FancyBboxPatch((tag_x0, y - track_tag_h / 2), track_tag_w, track_tag_h,
                           boxstyle="round,pad=0.0,rounding_size=0.07",
                           linewidth=0, edgecolor="none", facecolor=color, zorder=3)
    ax.add_patch(chip)
    ax.text(tag_x0 + track_tag_w / 2, y, text, ha="center", va="center",
            fontsize=LABEL_FS, fontweight="bold", color="white", linespacing=1.25, zorder=4)

# ---------------------------------------------------------------------------
# Stage cards
# ---------------------------------------------------------------------------
for x, (title, detail) in zip(stage_x, breed_boxes):
    draw_card(x, breed_y0, title, detail, COL_BREED, COL_BREED_FILL, COL_BREED)
    ax.plot([x, x], [spine_y + 0.09, breed_y0], color=COL_BREED, lw=0.9,
            alpha=0.55, zorder=2)

for x, (title, detail) in zip(stage_x, mgmt_boxes):
    draw_card(x, mgmt_y0, title, detail, COL_MGMT, COL_MGMT_FILL, COL_MGMT)
    ax.plot([x, x], [mgmt_y0 + box_h, spine_y - 0.09], color=COL_MGMT, lw=0.9,
            alpha=0.55, zorder=2)

# Downstream column cards (asymmetric: breeding dashed/lighter, management solid)
draw_card(end_x, breed_y0, breed_end[0], breed_end[1], COL_BREED, COL_BREED_FILL,
          COL_BREED_FILL, dashed=True, alpha=0.75)
ax.plot([end_x, end_x], [spine_y + 0.09, breed_y0], color=COL_BREED, lw=0.9,
        alpha=0.4, linestyle=(0, (3, 2)), zorder=2)

draw_card(end_x, mgmt_y0, mgmt_end[0], mgmt_end[1], COL_MGMT, COL_MGMT_FILL, COL_MGMT)
ax.plot([end_x, end_x], [mgmt_y0 + box_h, spine_y - 0.09], color=COL_MGMT, lw=0.9,
        alpha=0.55, zorder=2)

# ---------------------------------------------------------------------------
# Explicit cross-pillar connection at the reproductive stage (Sections 3.3 &
# 4.3: the same panicle/pod-counting detector output serves both purposes)
# ---------------------------------------------------------------------------
conn = FancyArrowPatch((repro_x, breed_y0), (repro_x, mgmt_y0 + box_h),
                        arrowstyle="<|-|>", mutation_scale=12, lw=1.6,
                        color=COL_SHARE, zorder=5,
                        connectionstyle="arc3,rad=0.0")
ax.add_patch(conn)
mid_y = (breed_y0 + mgmt_y0 + box_h) / 2 + 0.34
label_box = FancyBboxPatch((repro_x - 0.72, mid_y - 0.21), 1.44, 0.42,
                            boxstyle="round,pad=0.02,rounding_size=0.05",
                            linewidth=1.1, edgecolor=COL_SHARE,
                            facecolor=COL_SHARE_FILL, zorder=6)
ax.add_patch(label_box)
ax.text(repro_x, mid_y, "shared detector output:\nselection trait = yield forecast",
        ha="center", va="center", fontsize=MUTED_FS, fontweight="bold",
        color=COL_SHARE, linespacing=1.25, zorder=7)

# ---------------------------------------------------------------------------
# Title
# ---------------------------------------------------------------------------
ax.text(XLIM_LEFT, YLIM_TOP - 0.08, "Twin-pillar framework: YOLO applications across the crop life cycle",
        ha="left", va="top", fontsize=TITLE_FS, fontweight="bold", color=COL_TEXT)

out_dir = os.path.dirname(os.path.abspath(__file__))
out_base = os.path.join(out_dir, "fig1_twin_pillar_framework")
fig.savefig(out_base + ".png", dpi=600)
fig.savefig(out_base + ".pdf")
fig.savefig(out_base + ".svg")
plt.close(fig)
print("Saved:", out_base + ".png", "and", out_base + ".pdf")
print("Figure size (in):", xrange_in, "x", yrange_in)
