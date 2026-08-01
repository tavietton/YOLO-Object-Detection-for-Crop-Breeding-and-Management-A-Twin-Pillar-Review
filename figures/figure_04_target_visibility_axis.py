"""
Figure 4 -- The target-visibility axis (Section 6 synthesis).

A single horizontal qualitative axis running from "high visibility /
tractable" to "low visibility / hard", per Section 6's three-tier framing:
  (1) high end: harvested seed/grain (3.4), mature high-contrast fruit (4.4)
  (2) middle: densely clustered reproductive organs -- panicles, pods,
      spikelets, tassels, bolls (3.3, 4.3)
  (3) low end: disease lesions, small pests (4.2), fine-grained
      developmental/stress phenotypes (3.1-3.2)

This is the review's own interpretive synthesis ("we present this as an
interpretive synthesis ... not as a claim independently established by any
single cited source"), so the axis is explicitly unitless/qualitative: no
numeric tick values, no error bars, no fabricated measurements. Task labels
are placed at approximate, illustrative positions within their tier, not at
measured coordinates.

The lower annotation row maps Section 5's three cross-cutting technical
strategies onto the zones where Section 6 ("What this means for choosing a
strategy") argues they pay off: structural optimization and attention
concentrate at the low-visibility / densely-clustered end, while
lightweighting is explicitly described as "largely orthogonal to this
axis" (a deployment constraint, not a visibility fix) and is therefore
drawn as a full-span dashed line rather than tied to one zone.

LAYOUT NOTE (legibility redesign, matching the same fix applied across the
house-style figures): the previous version placed the qualitative axis on
an arbitrary 0-10 coordinate system, then squeezed a much wider real layout
(padding pushed the true data range to roughly 17 x 7 units) into a small
figsize -- the same figsize-vs-data-range mismatch that caused overlap
problems elsewhere in this figure set.
This version re-derives the whole layout directly in inches (1 data unit ==
1 inch on both axes): the gradient bar itself spans a fixed 6.5in (the
manuscript's actual print text width), and every other element (task
callouts, tier brackets, strategy bars, pole labels) is positioned and
sized against that real-inch bar, with figsize set equal to the true extent
afterward. No separate "large canvas that gets shrunk" step.

Output: fig4_target_visibility_axis.png (600 dpi) and
fig4_target_visibility_axis.pdf (vector) in this directory.
"""

import os
import numpy as np
import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from matplotlib.colors import LinearSegmentedColormap, to_rgba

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
# Palette -- shared "editorial" family with Fig. 1 (lineage) and Fig. 2
# (twin-pillar framework).
# ---------------------------------------------------------------------------
COL_TEXT = "#000000"
COL_MUTED = "#000000"
COL_STRUCT = "#123C5F"     # structural optimization (5.1) -- navy family
COL_ATTN = "#2E7D4F"       # attention (5.2) -- distinct forest green
COL_LIGHT = "#8A8A8A"      # lightweighting (5.3) -- neutral, orthogonal
COL_EDGE = "#4D4D4D"

cmap = LinearSegmentedColormap.from_list(
    "visibility", ["#EEF3FA", "#B9C9E4", "#7D93C0", "#41598F", "#182A4A"]
)


def sample_cmap(x, x_lo, x_hi):
    return cmap((x - x_lo) / (x_hi - x_lo))


# ---------------------------------------------------------------------------
# Type scale -- identical constants across the house-style figures so they
# all read as one system at the manuscript's actual print scale.
# ---------------------------------------------------------------------------
TITLE_FS = 14.6
AXIS_LABEL_FS = 10.5     # pole labels, tier names -- most prominent after title
HEADER_FS = 9.6         # task-box titles
LABEL_FS = 9.2
BODY_FS = 8.5           # tier detail text, strategy labels
MUTED_FS = 7.4          # small italic annotations

# ---------------------------------------------------------------------------
# Axis geometry, in real inches -- the bar spans the manuscript's actual
# 6.5in print text width directly, so 1 data unit == 1 inch throughout.
# ---------------------------------------------------------------------------
x_lo, x_hi = 0.0, 6.5
bar_y0, bar_h = 0.0, 0.42

tiers = [
    dict(x0=0.00, x1=2.02, name="Tier 1 — high visibility",
         detail="controlled background,\nlarge, high-contrast target"),
    dict(x0=2.02, x1=4.48, name="Tier 2 — densely clustered",
         detail="individually visible but\ndense, self-occluding"),
    dict(x0=4.48, x1=6.50, name="Tier 3 — low visibility",
         detail="small, low-contrast, or\nactively cryptic target"),
]

tasks = [
    dict(x=0.55, label="Harvested seed /\ngrain (3.4)", row="near"),
    dict(x=1.75, label="Mature, high-contrast\nfruit (4.4)", row="far"),
    dict(x=3.25, label="Panicles, pods, spikelets,\ntassels, bolls (3.3, 4.3)", row="near"),
    dict(x=4.95, label="Disease lesions &\nsmall pests (4.2)", row="far"),
    dict(x=6.10, label="Fine-grained developmental /\nstress phenotypes (3.1–3.2)", row="near"),
]

# ---------------------------------------------------------------------------
# Vertical layout -- computed top-down (title / pole labels / bar / task
# callouts) and bottom-up (tier brackets / strategy bars), all derived from
# the type scale so spacing always matches the font actually drawn.
# ---------------------------------------------------------------------------
box_w_task, box_h_task = 1.62, 0.44
accent_h = 0.06
pole_gap_above_bar = 0.11
pole_label_h = AXIS_LABEL_FS * 1.2 / 72.0
row_gap = pole_gap_above_bar + pole_label_h + 0.22
near_y = bar_y0 + bar_h + row_gap
far_y = near_y + box_h_task + 0.30

axis_caption_gap_below_bar = 0.22

tier_bracket_gap = 0.42
tier_bracket_y = bar_y0 - tier_bracket_gap
tier_name_gap = 0.15
tier_detail_gap = 0.30

strat_top_gap = 0.62
strat_h = 0.30
strat_pitch = 0.52
strat_y_struct = tier_bracket_y - tier_detail_gap - 0.42 - strat_top_gap
strat_y_attn = strat_y_struct - strat_pitch
strat_y_light = strat_y_attn - strat_pitch

LEFT_LABEL_W = 1.95   # room for the longest left-side strategy label
RIGHT_ANNOT_W = 1.15  # room for "strategy most relevant here"

XLIM_LEFT = x_lo - LEFT_LABEL_W
XLIM_RIGHT = x_hi + RIGHT_ANNOT_W
YLIM_BOTTOM = strat_y_light - 0.38
YLIM_TOP = far_y + box_h_task + pole_gap_above_bar + 0.62  # + title headroom

xrange_in = XLIM_RIGHT - XLIM_LEFT
yrange_in = YLIM_TOP - YLIM_BOTTOM

fig, ax = plt.subplots(figsize=(xrange_in, yrange_in))
ax.set_xlim(XLIM_LEFT, XLIM_RIGHT)
ax.set_ylim(YLIM_BOTTOM, YLIM_TOP)
ax.set_axis_off()
fig.subplots_adjust(left=0, right=1, top=1, bottom=0)

# ---------------------------------------------------------------------------
# Gradient axis bar
# ---------------------------------------------------------------------------
n_grad = 400
grad = np.linspace(0, 1, n_grad).reshape(1, -1)
ax.imshow(grad, extent=[x_lo, x_hi, bar_y0, bar_y0 + bar_h], aspect="auto",
          cmap=cmap, zorder=1)
bar_frame = FancyBboxPatch((x_lo, bar_y0), x_hi - x_lo, bar_h,
                            boxstyle="round,pad=0,rounding_size=0.04",
                            linewidth=1.2, edgecolor=COL_EDGE, facecolor="none",
                            zorder=3)
ax.add_patch(bar_frame)

# Pole labels (above the bar, left/right justified to the bar ends)
HIGH_LABEL_TEXT = "HIGH VISIBILITY / TRACTABLE"
LOW_LABEL_TEXT = "LOW VISIBILITY / HARD"
ax.text(x_lo, bar_y0 + bar_h + pole_gap_above_bar, HIGH_LABEL_TEXT,
        ha="left", va="bottom", fontsize=AXIS_LABEL_FS, fontweight="bold", color=COL_TEXT)
ax.text(x_hi, bar_y0 + bar_h + pole_gap_above_bar, LOW_LABEL_TEXT,
        ha="right", va="bottom", fontsize=AXIS_LABEL_FS, fontweight="bold", color=COL_TEXT)

# Task connector lines must not cross through the pole-label text: measure
# each label's actual rendered width (not a guessed character count) and
# treat its horizontal footprint + a small vertical gap as a no-draw band.
_renderer = fig.canvas.get_renderer()


def _text_w(s, fontsize, **kwargs):
    probe = ax.text(0, 0, s, fontsize=fontsize, **kwargs)
    w = probe.get_window_extent(renderer=_renderer).width / fig.dpi
    probe.remove()
    return w


high_label_w = _text_w(HIGH_LABEL_TEXT, AXIS_LABEL_FS, fontweight="bold")
low_label_w = _text_w(LOW_LABEL_TEXT, AXIS_LABEL_FS, fontweight="bold")
pole_label_y0 = bar_y0 + bar_h + pole_gap_above_bar
pole_label_y1 = pole_label_y0 + pole_label_h
LABEL_LINE_GAP = 0.05


def label_avoid_band(x):
    """Y-band a connector line at this x must skip to clear a pole label."""
    in_high = x_lo <= x <= x_lo + high_label_w
    in_low = x_hi - low_label_w <= x <= x_hi
    if in_high or in_low:
        return (pole_label_y0 - LABEL_LINE_GAP, pole_label_y1 + LABEL_LINE_GAP)
    return None

# ---------------------------------------------------------------------------
# Three-tier brackets + labels beneath the bar
# ---------------------------------------------------------------------------
for t in tiers:
    xm = (t["x0"] + t["x1"]) / 2
    ax.plot([t["x0"] + 0.05, t["x1"] - 0.05], [tier_bracket_y, tier_bracket_y],
            color=COL_MUTED, lw=1.1, zorder=2, solid_capstyle="round")
    ax.plot([t["x0"] + 0.05, t["x0"] + 0.05], [tier_bracket_y, tier_bracket_y + 0.08],
            color=COL_MUTED, lw=1.1, zorder=2)
    ax.plot([t["x1"] - 0.05, t["x1"] - 0.05], [tier_bracket_y, tier_bracket_y + 0.08],
            color=COL_MUTED, lw=1.1, zorder=2)
    swatch_color = sample_cmap(xm, x_lo, x_hi)
    name_y = tier_bracket_y - tier_name_gap
    ax.scatter([t["x0"] + 0.13], [name_y], s=60, marker="s",
               facecolor=swatch_color, edgecolor=COL_EDGE, linewidth=0.6, zorder=3)
    ax.text(t["x0"] + 0.26, name_y, t["name"], ha="left", va="center",
            fontsize=BODY_FS, fontweight="bold", color=COL_TEXT)
    ax.text(xm, name_y - tier_detail_gap, t["detail"], ha="center", va="top",
            fontsize=MUTED_FS, color=COL_MUTED, linespacing=1.35)

ax.text((x_lo + x_hi) / 2, bar_y0 - axis_caption_gap_below_bar,
        "target size / contrast / clutter  (qualitative axis; no measured units)",
        ha="center", va="bottom", fontsize=MUTED_FS, color=COL_MUTED, fontstyle="italic")

# ---------------------------------------------------------------------------
# Illustrative task labels, positioned at approximate positions within their
# tier (qualitative placement per Section 6, not a measured scale).
# ---------------------------------------------------------------------------
for t in tasks:
    marker_y = bar_y0 + bar_h / 2
    box_bottom = near_y if t["row"] == "near" else far_y
    accent_color = sample_cmap(t["x"], x_lo, x_hi)
    ax.scatter([t["x"]], [marker_y], s=34, marker="o", facecolor=accent_color,
              edgecolor="white", linewidth=1.0, zorder=5)
    line_top = box_bottom - 0.04
    avoid = label_avoid_band(t["x"])
    if avoid is not None and avoid[0] > marker_y and avoid[1] < line_top:
        ax.plot([t["x"], t["x"]], [marker_y, avoid[0]], color=COL_EDGE,
                lw=1.0, alpha=0.55, zorder=4, solid_capstyle="round")
        ax.plot([t["x"], t["x"]], [avoid[1], line_top], color=COL_EDGE,
                lw=1.0, alpha=0.55, zorder=4, solid_capstyle="round")
    else:
        ax.plot([t["x"], t["x"]], [marker_y, line_top], color=COL_EDGE,
                lw=1.0, alpha=0.55, zorder=4, solid_capstyle="round")
    ax.scatter([t["x"]], [box_bottom - 0.04], s=12, marker="o", facecolor=COL_EDGE,
              edgecolor="none", zorder=4, alpha=0.55)
    box = FancyBboxPatch((t["x"] - box_w_task / 2, box_bottom), box_w_task, box_h_task,
                          boxstyle="round,pad=0.02,rounding_size=0.045",
                          linewidth=1.0, edgecolor=COL_EDGE, facecolor="white",
                          zorder=6)
    ax.add_patch(box)
    accent = FancyBboxPatch((t["x"] - box_w_task / 2 + 0.045, box_bottom + box_h_task - accent_h - 0.04),
                             box_w_task - 0.09, accent_h,
                             boxstyle="round,pad=0,rounding_size=0.025",
                             linewidth=0, facecolor=accent_color, zorder=7)
    ax.add_patch(accent)
    ax.text(t["x"], box_bottom + box_h_task / 2 - 0.05, t["label"], ha="center", va="center",
            fontsize=BODY_FS, color=COL_TEXT, linespacing=1.28, zorder=7)

# ---------------------------------------------------------------------------
# Section 5 strategy relevance annotations. Structural optimization (5.1)
# and attention (5.2) are drawn as filled gradient mini-bars whose alpha
# ramps from near-transparent at the tractable pole to full strength by the
# Tier 1/Tier 2 boundary and then holds. Lightweighting (5.3) stays a
# uniform, full-strength, full-span dashed line, since it is explicitly
# orthogonal to this axis.
# ---------------------------------------------------------------------------


def fading_bar(x0, x1, y, height, color, fade_end, alpha_min=0.10,
               alpha_max=0.92, n=400, zorder=2):
    xs = np.linspace(x0, x1, n)
    t = np.clip((xs - x0) / (fade_end - x0), 0.0, 1.0)
    alphas = alpha_min + t * (alpha_max - alpha_min)
    base = to_rgba(color)
    img = np.zeros((1, n, 4))
    img[0, :, 0], img[0, :, 1], img[0, :, 2] = base[0], base[1], base[2]
    img[0, :, 3] = alphas
    ax.imshow(img, extent=[x0, x1, y - height / 2, y + height / 2],
              aspect="auto", zorder=zorder, interpolation="bilinear")
    frame = FancyBboxPatch((x0, y - height / 2), x1 - x0, height,
                            boxstyle="round,pad=0,rounding_size=0.02",
                            linewidth=0.8, edgecolor=COL_EDGE, facecolor="none",
                            alpha=0.5, zorder=zorder + 1)
    ax.add_patch(frame)


fading_bar(x_lo, x_hi, strat_y_struct, strat_h, COL_STRUCT, fade_end=tiers[1]["x0"])
ax.text(x_lo - 0.14, strat_y_struct, "Structural optimization (5.1)",
        ha="right", va="center", fontsize=BODY_FS, color=COL_TEXT, fontweight="bold")

fading_bar(x_lo, x_hi, strat_y_attn, strat_h, COL_ATTN,
           fade_end=tiers[1]["x0"] + 0.35)
ax.text(x_lo - 0.14, strat_y_attn, "Attention mechanisms (5.2)",
        ha="right", va="center", fontsize=BODY_FS, color=COL_TEXT, fontweight="bold")

ax.plot([x_lo, x_hi], [strat_y_light, strat_y_light], color=COL_LIGHT, lw=2.0,
        linestyle=(0, (5, 3)), alpha=0.9, zorder=2, solid_capstyle="round")
ax.text(x_lo - 0.14, strat_y_light,
        "Lightweighting (5.3) — orthogonal\nto this axis (deployment constraint)",
        ha="right", va="center", fontsize=BODY_FS, color=COL_TEXT, fontweight="bold",
        linespacing=1.35)

ax.text(x_hi + 0.14, (strat_y_struct + strat_y_attn) / 2,
        "strategy most\nrelevant here",
        ha="left", va="center", fontsize=MUTED_FS, color=COL_MUTED, fontstyle="italic",
        linespacing=1.35)

# ---------------------------------------------------------------------------
# Title
# ---------------------------------------------------------------------------
ax.text(XLIM_LEFT, YLIM_TOP - 0.08, "The target-visibility axis: a cross-domain synthesis",
        ha="left", va="top", fontsize=TITLE_FS, fontweight="bold", color=COL_TEXT)

out_dir = os.path.dirname(os.path.abspath(__file__))
out_base = os.path.join(out_dir, "fig4_target_visibility_axis")
fig.savefig(out_base + ".png", dpi=600)
fig.savefig(out_base + ".pdf")
fig.savefig(out_base + ".svg")
plt.close(fig)
print("Saved:", out_base + ".png", "and", out_base + ".pdf")
print("Figure size (in):", xrange_in, "x", yrange_in)
