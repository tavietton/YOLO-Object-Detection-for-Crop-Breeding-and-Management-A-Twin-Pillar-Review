"""
Figure 8 -- Technical reporting completeness, all 84 direct-YOLO studies (2026-07-21).

Data source: data/Item4_completeness_summary.csv (audit_trail/item4_analyze_coding.py).

Output: fig8_technical_completeness.png (600 dpi) and .pdf (vector).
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
})

NAVY = "#123C5F"
TERRACOTTA = "#B45F1E"
SPINE_GRAY = "#9A9A9A"
TEXT_DARK = "#000000"
TEXT_MUTED = "#000000"
HAIRLINE = "#DADADA"

HERE = os.path.dirname(os.path.abspath(__file__))
CSV_PATH = os.path.join(HERE, "..", "data", "Item4_completeness_summary.csv")

with open(CSV_PATH, encoding="utf-8-sig") as f:
    rows = list(csv.DictReader(f))

LABELS = {
    "AnchorBasedOrFree": "Anchor-based vs. anchor-free",
    "LossFunctionChange": "Loss-function modification",
    "ParameterCount": "Parameter count",
    "FLOPs": "FLOPs",
    "InputResolution": "Input resolution",
    "ModelFileSize": "Model file size",
    "OriginalImageCount": "Original image count",
    "AugmentedImageCount": "Augmented image count",
    "ObjectInstanceCount": "Object instance count",
    "TrainValTestSplitRatio": "Train/val/test split ratio",
    "SitesSeasons": "Sites / seasons count",
    "IoUConvention": "IoU convention (evaluation)",
    "ConfidenceThreshold": "Confidence threshold",
    "License": "Dataset/code license",
    "AnnotationProtocol": "Annotation protocol",
}
rows.sort(key=lambda r: float(r["PctReported"]))
labels = [LABELS[r["Variable"]] for r in rows]
pcts = [float(r["PctReported"]) for r in rows]
n_denom = [84 - int(r["NotApplicable"]) for r in rows]

FIG_W, FIG_H = 6.5, 5.4
fig, ax = plt.subplots(figsize=(FIG_W, FIG_H))
y = range(len(labels))
colors = [TERRACOTTA if p < 20 else (NAVY if p >= 50 else "#C99A5B") for p in pcts]
bars = ax.barh(y, pcts, color=colors, height=0.62)

for i, (p, n) in enumerate(zip(pcts, n_denom)):
    ax.text(p + 1.5, i, f"{p:.0f}% (n={n})", va="center", fontsize=9.9, color=TEXT_DARK)

ax.set_yticks(list(y))
ax.set_yticklabels(labels, fontsize=10.9)
ax.set_xlabel("% of studies with variable explicitly reported", fontsize=11.2)
ax.set_xlim(0, 118)
ax.set_xticks([0, 20, 40, 60, 80, 100])
ax.set_title("Technical reporting completeness, all 84 direct-YOLO studies",
             fontsize=11.5, loc="left")
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.spines["left"].set_color(SPINE_GRAY)
ax.spines["bottom"].set_color(SPINE_GRAY)
ax.xaxis.grid(True, linewidth=0.4, color=HAIRLINE)
ax.set_axisbelow(True)

fig.subplots_adjust(left=0.34, right=0.96, top=0.93, bottom=0.10)
fig.savefig(os.path.join(HERE, "fig8_technical_completeness.png"), dpi=600)
fig.savefig(os.path.join(HERE, "fig8_technical_completeness.pdf"))
fig.savefig(os.path.join(HERE, "fig8_technical_completeness.svg"))
print("Saved fig8_technical_completeness.png/.pdf")
