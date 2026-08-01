"""
Figure 9 -- Two-dimensional integration evidence map, all 84 direct-YOLO studies (2026-07-21).
Replaces the single five-stage DownstreamIntegrationLevel scale (former Figure 6) with two
independent axes per Ton's explicit critique that a breeding image-to-GWAS pipeline and a
harvesting robot are not comparable "how far along the same line."

Data source: data/Item5_2d_evidence_map.csv (audit_trail/item5_analyze_coding.py).

Output: fig9_integration_2d_map.png (600 dpi) and .pdf (vector).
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
})

NAVY = "#123C5F"
TERRACOTTA = "#B45F1E"
SPINE_GRAY = "#9A9A9A"
TEXT_DARK = "#000000"
TEXT_MUTED = "#000000"
HAIRLINE = "#DADADA"

HERE = os.path.dirname(os.path.abspath(__file__))
CSV_PATH = os.path.join(HERE, "..", "data", "Item5_2d_evidence_map.csv")

with open(CSV_PATH, encoding="utf-8-sig") as f:
    rows = list(csv.DictReader(f))

A1_LABELS = {1: "1. Detection\noutput", 2: "2. Derived\nbiological trait",
             3: "3. Association /\nprediction", 4: "4. Demonstrated\nselection/mgmt decision"}
A2_LABELS = {1: "1. Offline\nmeasurement", 2: "2. Human\ndecision support",
             3: "3. Integrated\ndownstream module", 4: "4. Actuated\nprototype",
             5: "5. Autonomous\nfield action", 6: "6. Routine\noperational use"}

grid_total = np.zeros((4, 6))
grid_breed = np.zeros((4, 6))
grid_mgmt = np.zeros((4, 6))
n_na = 0
for row in rows:
    a1 = row["AnalyticalAxis"]
    a2 = row["OperationalAxis"]
    if a1 in ("None", "", None) or a2 in ("None", "", None):
        n_na += int(row["Count"])
        continue
    a1i, a2i = int(a1), int(a2)
    grid_total[a1i - 1, a2i - 1] = int(row["Count"])
    grid_breed[a1i - 1, a2i - 1] = int(row["Pillar_Breeding"])
    grid_mgmt[a1i - 1, a2i - 1] = int(row["Pillar_Management"])

FIG_W, FIG_H = 8.4, 5.6
fig, ax = plt.subplots(figsize=(FIG_W, FIG_H))

im = ax.imshow(grid_total, cmap="Blues", vmin=0, aspect="auto")

for i in range(4):
    for j in range(6):
        n = int(grid_total[i, j])
        if n == 0:
            continue
        b, m = int(grid_breed[i, j]), int(grid_mgmt[i, j])
        txt = f"{n}\n(B{b} / M{m})"
        color = "white" if n >= grid_total.max() * 0.6 else TEXT_DARK
        ax.text(j, i, txt, ha="center", va="center", fontsize=9.6, color=color)

ax.set_xticks(range(6))
ax.set_xticklabels([A2_LABELS[k] for k in range(1, 7)], fontsize=9.0)
ax.set_yticks(range(4))
ax.set_yticklabels([A1_LABELS[k] for k in range(1, 5)], fontsize=9.6)
ax.set_xlabel("Axis 2 -- Operational integration", fontsize=11.7, labelpad=8)
ax.set_ylabel("Axis 1 -- Biological/analytical integration", fontsize=11.7, labelpad=8)
ax.set_title("Two-dimensional integration evidence map, all 84 direct-YOLO studies",
             fontsize=12.0, loc="left")
for spine in ax.spines.values():
    spine.set_visible(False)
ax.set_xticks(np.arange(-0.5, 6, 1), minor=True)
ax.set_yticks(np.arange(-0.5, 4, 1), minor=True)
ax.grid(which="minor", color="white", linewidth=1.5)
ax.tick_params(which="minor", length=0)

fig.subplots_adjust(left=0.26, right=0.985, top=0.90, bottom=0.16)
fig.savefig(os.path.join(HERE, "fig9_integration_2d_map.png"), dpi=600)
fig.savefig(os.path.join(HERE, "fig9_integration_2d_map.pdf"))
fig.savefig(os.path.join(HERE, "fig9_integration_2d_map.svg"))
print("Saved fig9_integration_2d_map.png/.pdf")
