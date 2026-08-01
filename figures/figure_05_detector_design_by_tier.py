"""
Figure 4 (revised) -- Target-visibility tier x detector-design-response
heatmap, from the completed Item 1 full-text coding of all 84 direct-YOLO
studies (2026-07-21).

Data source: data/Item1_crosstab.csv, itself built from
data/Item1_all_coded_normalized.csv (audit_trail/item1_analyze_coding.py).

Output: fig4b_visibility_detector_heatmap.png (600 dpi) and .pdf (vector).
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
})

HERE = os.path.dirname(os.path.abspath(__file__))
CSV_PATH = os.path.join(HERE, "..", "data", "Item1_crosstab.csv")

with open(CSV_PATH, encoding="utf-8-sig") as f:
    rows = list(csv.DictReader(f))

DET_LABELS = {
    "ExtraSmallObjectHead": "Extra small-object head",
    "MultiScaleFusion": "Multi-scale fusion (FPN/PAN/BiFPN)",
    "ResolutionPreserving": "Resolution-preserving ops",
    "DeformableConv": "Deformable convolution",
    "Attention": "Attention module",
    "TransformerHybrid": "Transformer hybrid",
    "LightweightBackbone": "Lightweight backbone",
    "PruningQuantization": "Pruning / quantization",
    "Tracking": "Tracking (multi-frame)",
    "Segmentation": "Segmentation head",
    "PoseKeypoint": "Pose / keypoint head",
    "SyntheticData": "Synthetic training data",
}
tiers = ["Tier 1", "Tier 2", "Tier 3"]
tier_n = {t: rows[0][f"{t}_n"] for t in tiers}
data = np.array([[float(r[f"{t}_pct"]) for t in tiers] for r in rows])
row_labels = [DET_LABELS[r["DetectorResponse"]] for r in rows]

FIG_W, FIG_H = 7.2, 5.0
fig, ax = plt.subplots(figsize=(FIG_W, FIG_H))
im = ax.imshow(data, cmap="Blues", vmin=0, vmax=70, aspect="auto")

ax.set_xticks(range(len(tiers)))
ax.set_xticklabels([f"{t}\n(n={tier_n[t]})" for t in tiers], fontsize=11.1)
ax.set_yticks(range(len(row_labels)))
ax.set_yticklabels(row_labels, fontsize=10.7)

for i in range(data.shape[0]):
    for j in range(data.shape[1]):
        val = data[i, j]
        color = "white" if val > 40 else "black"
        ax.text(j, i, f"{val:.0f}%", ha="center", va="center", fontsize=9.9, color=color)

ax.set_title("Detector-design response by target-visibility tier", fontsize=13.0, loc="left")
cbar = fig.colorbar(im, ax=ax, fraction=0.035, pad=0.03)
cbar.set_label("% of studies in tier", fontsize=10.4)

fig.subplots_adjust(left=0.38, right=0.955, top=0.90, bottom=0.14)
fig.savefig(os.path.join(HERE, "fig4b_visibility_detector_heatmap.png"), dpi=600)
fig.savefig(os.path.join(HERE, "fig4b_visibility_detector_heatmap.pdf"))
fig.savefig(os.path.join(HERE, "fig4b_visibility_detector_heatmap.svg"))
print("Saved fig4b_visibility_detector_heatmap.png/.pdf")
