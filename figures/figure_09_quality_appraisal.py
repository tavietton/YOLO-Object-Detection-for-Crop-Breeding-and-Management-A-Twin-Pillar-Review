"""
Figure 9 -- Quality and reporting appraisal, two panels, all 84 direct-YOLO studies.

Panel (a): methodological-validity / risk-of-bias domains.
Panel (b): reporting / reproducibility domains.
Met rate = Met / (Met + Partial + NotMet); NA cases excluded from the denominator.

Data source: ../data/Item3_all_coded.csv
Output: figure_09_quality_appraisal.png (600 dpi) and .pdf (vector).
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
MID = "#C99A5B"
SPINE_GRAY = "#9A9A9A"
TEXT_DARK = "#000000"
HAIRLINE = "#DADADA"

HERE = os.path.dirname(os.path.abspath(__file__))
CSV_PATH = os.path.join(HERE, "..", "data", "Item3_all_coded.csv")

with open(CSV_PATH, encoding="utf-8-sig") as f:
    coded = list(csv.DictReader(f))


def met_scoreable(domain):
    met = partial = notmet = 0
    for row in coded:
        v = (row[domain] or "").strip().lower()
        if v.startswith("met"):
            met += 1
        elif v.startswith("partial"):
            partial += 1
        elif v.startswith("notmet") or v.startswith("not met"):
            notmet += 1
    return met, met + partial + notmet


PANELS = [
    ("(a) Methodological validity / risk of bias", [
        ("DatasetRepresentativeness", "Field-representative evaluation"),
        ("BaselineFairness", "Fair baseline comparison"),
        ("ExternalValidation", "Independent external validation"),
        ("LeakageRisk", "Leakage safeguards"),
        ("TrainTestIndependence", "Leakage-resistant train/test split"),
    ]),
    ("(b) Reporting / reproducibility completeness", [
        ("MetricCompleteness", "Metric completeness"),
        ("HardwareLatencyReporting", "Hardware / latency reporting"),
        ("Reproducibility", "Reproducibility (implementation)"),
        ("CodeDataAvailability", "Code / data availability"),
        ("UncertaintyReporting", "Uncertainty reporting"),
    ]),
]

fig, axes = plt.subplots(1, 2, figsize=(9.6, 3.236))
for ax, (title, domains) in zip(axes, PANELS):
    items = []
    for col, label in domains:
        m, n = met_scoreable(col)
        items.append((m / n * 100, m, n, label))
    items.sort(key=lambda t: t[0])
    pcts = [t[0] for t in items]
    labels = [t[3] for t in items]
    y = range(len(items))
    colors = [TERRACOTTA if p < 20 else (NAVY if p >= 50 else MID) for p in pcts]
    ax.barh(list(y), pcts, color=colors, height=0.62)
    for i, (p, m, n, label) in enumerate(items):
        ax.text(p + 2, i, f"{p:.0f}% ({m}/{n})", va="center", fontsize=9.9, color=TEXT_DARK)
    ax.set_yticks(list(y))
    ax.set_yticklabels(labels, fontsize=10.9)
    ax.set_xlabel('% of scoreable studies coded "Met"', fontsize=11.2)
    ax.set_xlim(0, 118)
    ax.set_xticks([0, 20, 40, 60, 80, 100])
    ax.set_title(title, fontsize=11.0, loc="left")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color(SPINE_GRAY)
    ax.spines["bottom"].set_color(SPINE_GRAY)
    ax.xaxis.grid(True, linewidth=0.4, color=HAIRLINE)
    ax.set_axisbelow(True)

fig.subplots_adjust(left=0.24, right=0.985, top=0.86, bottom=0.15, wspace=0.42)
fig.savefig(os.path.join(HERE, "figure_09_quality_appraisal.png"), dpi=600)
fig.savefig(os.path.join(HERE, "figure_09_quality_appraisal.pdf"))
fig.savefig(os.path.join(HERE, "figure_09_quality_appraisal.svg"))
print("Saved figure_09_quality_appraisal.png/.pdf")
