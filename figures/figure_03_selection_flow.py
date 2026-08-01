"""
Figure 3 -- Curated-corpus composition and complementary literature-search procedures.

Panels:
(a) Curated evidence-corpus composition.
(b) CrossRef/arXiv search-verification rerun (19 July 2026).
(c) Scopus/Web of Science coverage screen (20-21 July 2026).

The three panels show distinct procedures. Panel (c) does not feed directly into
the complete 84-study analytical corpus; only the 25 verified breeding studies
are shown as entering the targeted breeding-pillar expansion.

Output: figure_03.png (600 dpi), figure_03.pdf and figure_03.svg.
"""
import os
import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Polygon

mpl.rcParams.update({
    "font.family": "serif",
    "font.serif": ["Times New Roman", "STIXGeneral", "Nimbus Roman", "DejaVu Serif"],
    "mathtext.fontset": "stix",
    "svg.fonttype": "path",
    "pdf.fonttype": 42,
    "font.size": 9.2,
    "axes.linewidth": 0,
})

HERE = os.path.dirname(os.path.abspath(__file__))
NAVY = "#123C5F"
TERRACOTTA = "#B45F1E"
TEAL = "#2A7A73"
GRAY = "#9A9A9A"
LIGHT = "#EFEFEF"
WHITE = "#FFFFFF"
BLACK = "#000000"

fig = plt.figure(figsize=(8.2, 7.7))
gs = fig.add_gridspec(2, 2, height_ratios=[1.0, 1.32], hspace=0.22, wspace=0.12)
ax_a = fig.add_subplot(gs[0, 0])
ax_b = fig.add_subplot(gs[0, 1])
ax_c = fig.add_subplot(gs[1, :])
for ax in (ax_a, ax_b, ax_c):
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")


def box(ax, cx, cy, w, h, text, fc=WHITE, ec=NAVY, color=BLACK,
        fs=8.2, lw=1.05, radius=0.025):
    p = FancyBboxPatch(
        (cx-w/2, cy-h/2), w, h,
        boxstyle=f"round,pad=0.008,rounding_size={radius}",
        facecolor=fc, edgecolor=ec, linewidth=lw
    )
    ax.add_patch(p)
    ax.text(cx, cy, text, ha="center", va="center", fontsize=fs,
            color=color, linespacing=1.14)
    return p


def arrow(ax, x0, y0, x1, y1, color=GRAY, lw=0.95):
    ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle="-|>",
                                 mutation_scale=8.5, linewidth=lw, color=color))


def panel_label(ax, text):
    ax.text(0.5, -0.035, text, ha="center", va="top", fontsize=9.1,
            style="italic", clip_on=False)

# ---------------- Panel (a): corpus composition ----------------
box(ax_a, 0.50, 0.88, 0.67, 0.13,
    "150 sources\n(curated evidence corpus)", fs=9.0)
box(ax_a, 0.28, 0.65, 0.42, 0.17,
    "106 application/\nworkflow studies\n(Role A, B, C)", fs=7.9)
box(ax_a, 0.76, 0.65, 0.39, 0.17,
    "44 review, dataset,\n& architecture sources\n(Roles D, E, F)", fs=7.5)
arrow(ax_a, 0.42, 0.81, 0.30, 0.74)
arrow(ax_a, 0.58, 0.81, 0.74, 0.74)

box(ax_a, 0.25, 0.39, 0.37, 0.15,
    "84 direct-YOLO\nstudies (Role A)", fc=NAVY, ec=NAVY, color=WHITE, fs=8.3)
box(ax_a, 0.70, 0.39, 0.42, 0.15,
    "22 non-YOLO comparator/\ndownstream-workflow studies\n(Roles B, C)",
    fc=TERRACOTTA, ec=TERRACOTTA, color=WHITE, fs=7.4)
arrow(ax_a, 0.27, 0.56, 0.25, 0.47)
arrow(ax_a, 0.35, 0.57, 0.64, 0.47)

box(ax_a, 0.13, 0.14, 0.23, 0.14,
    "40\nbreeding pillar", fc=NAVY, ec=NAVY, color=WHITE, fs=8.0)
box(ax_a, 0.38, 0.14, 0.23, 0.14,
    "44\nmanagement pillar", fc=NAVY, ec=NAVY, color=WHITE, fs=8.0)
arrow(ax_a, 0.21, 0.315, 0.14, 0.22)
arrow(ax_a, 0.29, 0.315, 0.37, 0.22)
panel_label(ax_a, "(a) Curated evidence-corpus composition")

# ---------------- Panel (b): CrossRef/arXiv verification ----------------
counts = [272, 227, 107, 96, 3]
labels = [
    "272 items retrieved\n(33 queries × 2 sources; top 5 each)",
    "227 unique items\n(deduplicated by DOI/arXiv ID)",
    "107 judged on-topic\n(title-level screen)",
    "96 new candidates\n(+11 already cited, not shown)",
    "3 added to corpus\n(93 logged, not added)",
]
y_top, y_bottom = 0.94, 0.08
seg_h = (y_top-y_bottom)/5
wmax, wmin = 0.82, 0.46
widths = [max(wmin, wmax*c/counts[0]) for c in counts]
for i, lab in enumerate(labels):
    top = y_top-i*seg_h
    bot = top-seg_h
    wt = widths[i]
    wb = widths[i+1] if i < 4 else widths[i]*0.93
    last = i == 4
    poly = Polygon([(0.5-wt/2, top), (0.5+wt/2, top),
                    (0.5+wb/2, bot), (0.5-wb/2, bot)],
                   closed=True, facecolor=TEAL if last else LIGHT,
                   edgecolor=TEAL if last else GRAY, linewidth=1.0)
    ax_b.add_patch(poly)
    ax_b.text(0.5, (top+bot)/2, lab, ha="center", va="center",
              fontsize=7.7, color=WHITE if last else BLACK, linespacing=1.13)
panel_label(ax_b, "(b) CrossRef/arXiv search-verification rerun (19 July 2026)")

# ---------------- Panel (c): Scopus/Web of Science coverage ----------------
# Left-to-right main screening flow
main_x = [0.070, 0.220, 0.370, 0.545, 0.725, 0.905]
main_labels = [
    "10,252 records\nretrieved",
    "1,892 retained after\ntitle-and-abstract\nfiltering",
    "1,038 retained after\nDOI deduplication",
    "979 new candidates after\nremoving represented records\nand CrossRef/arXiv-log items",
    "967 unique records after\nDOI and normalized-title\ndeduplication",
    "632 crop-relevant records\nassessed for eligibility",
]
main_widths = [0.12, 0.15, 0.14, 0.19, 0.16, 0.16]
for x, lab, w in zip(main_x, main_labels, main_widths):
    box(ax_c, x, 0.82, w, 0.17, lab, fc=LIGHT, ec=GRAY, fs=7.0, radius=0.018)
for i in range(len(main_x)-1):
    arrow(ax_c, main_x[i]+main_widths[i]/2, 0.82,
          main_x[i+1]-main_widths[i+1]/2, 0.82)
ax_c.text(0.075, 0.94, "Scopus and Web of Science", ha="center", va="bottom",
          fontsize=7.4, color=BLACK)

# Eligibility triage from 632
triage = [(0.675, "529 eligible", NAVY),
          (0.805, "46 potentially\neligible", NAVY),
          (0.925, "57 ineligible", GRAY)]
for x, lab, ec in triage:
    box(ax_c, x, 0.57, 0.105, 0.12, lab, fc=WHITE, ec=ec, fs=6.9, radius=0.015)
    arrow(ax_c, 0.905, 0.735, x, 0.64)

# Combine eligible + potentially eligible only
box(ax_c, 0.74, 0.37, 0.23, 0.12,
    "575 eligible or\npotentially eligible records", fc=LIGHT, ec=GRAY, fs=7.3)
arrow(ax_c, 0.675, 0.505, 0.715, 0.43)
arrow(ax_c, 0.805, 0.505, 0.765, 0.43)

# Pillar classification
pillars = [(0.555, "526\nmanagement"), (0.74, "27\nbreeding"), (0.915, "22 pillar-\nambiguous")]
for x, lab in pillars:
    box(ax_c, x, 0.17, 0.14, 0.105, lab, fc=WHITE, ec=NAVY, fs=7.2, radius=0.015)
    arrow(ax_c, 0.74, 0.305, x, 0.225)

# Only verified breeding candidates enter targeted expansion
box(ax_c, 0.74, 0.025, 0.25, 0.085,
    "25 direct-YOLO breeding studies confirmed\nand included in targeted breeding expansion",
    fc=TEAL, ec=TEAL, color=WHITE, fs=6.8, radius=0.014)
arrow(ax_c, 0.74, 0.115, 0.74, 0.068, color=TEAL, lw=1.05)

panel_label(ax_c, "(c) Scopus/Web of Science coverage screen (20–21 July 2026)")

fig.suptitle("Curated-corpus composition and literature-search procedures",
             fontsize=13.0, y=0.985)
fig.subplots_adjust(left=0.025, right=0.975, top=0.94, bottom=0.07)
for ext, kwargs in [("png", {"dpi": 600}), ("pdf", {}), ("svg", {})]:
    fig.savefig(os.path.join(HERE, f"figure_03.{ext}"),
                bbox_inches="tight", pad_inches=0.12, **kwargs)
print("Saved figure_03.png/.pdf/.svg")
