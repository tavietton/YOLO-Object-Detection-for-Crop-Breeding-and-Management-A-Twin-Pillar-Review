import csv
import os
from collections import defaultdict

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(SCRIPT_DIR)
DATA_DIR = os.path.join(PROJECT_ROOT, "data")
IN_PATH = os.path.join(DATA_DIR, "Item1_all_coded.csv")
OUT_NORMALIZED = os.path.join(DATA_DIR, "Item1_all_coded_normalized.csv")
OUT_CROSSTAB = os.path.join(DATA_DIR, "Item1_crosstab.csv")
OUT_FISHER = os.path.join(DATA_DIR, "Item1_fisher_results.csv")

DET_FIELDS = [
    "ExtraSmallObjectHead", "MultiScaleFusion", "ResolutionPreserving", "DeformableConv",
    "Attention", "TransformerHybrid", "LightweightBackbone", "PruningQuantization",
    "Tracking", "Segmentation", "PoseKeypoint", "SyntheticData",
]
DIM_FIELDS = [
    "RelativeObjectSize", "TargetDensity", "Occlusion", "Contrast",
    "BackgroundClutter", "MorphologicalVariability", "ImagingControl",
]


def norm_yn(v):
    v = v.strip().lower()
    if v in ("yes", "y"):
        return "Yes"
    if v in ("no", "n"):
        return "No"
    return "NA"


def norm_tier(v):
    v = v.strip()
    if v in ("3", "Tier 3"):
        return "Tier 3"
    if v in ("2", "Tier 2"):
        return "Tier 2"
    if v in ("1", "Tier 1"):
        return "Tier 1"
    return "Ambiguous"


with open(IN_PATH, encoding="utf-8-sig") as f:
    reader = csv.DictReader(f)
    rows = list(reader)

for r in rows:
    for f in DET_FIELDS:
        r[f] = norm_yn(r[f])
    r["Tier"] = norm_tier(r["Tier"])

with open(OUT_NORMALIZED, "w", newline="", encoding="utf-8") as f:
    fieldnames = list(rows[0].keys())
    w = csv.DictWriter(f, fieldnames=fieldnames)
    w.writeheader()
    for r in rows:
        w.writerow(r)

tier_counts = defaultdict(int)
for r in rows:
    tier_counts[r["Tier"]] += 1
print("Tier distribution (normalized):", dict(tier_counts))

source_counts = defaultdict(int)
for r in rows:
    source_counts[r["SourceBasis"].strip()] += 1
print("SourceBasis:", dict(source_counts))

# Cross-tab: Tier x each detector-response field (Yes counts, excluding Ambiguous tier)
tiers = ["Tier 1", "Tier 2", "Tier 3"]
crosstab_rows = []
for det in DET_FIELDS:
    row = {"DetectorResponse": det}
    for t in tiers:
        studies_in_tier = [r for r in rows if r["Tier"] == t]
        n = len(studies_in_tier)
        n_yes = sum(1 for r in studies_in_tier if r[det] == "Yes")
        row[f"{t}_n"] = n
        row[f"{t}_yes"] = n_yes
        row[f"{t}_pct"] = round(100 * n_yes / n, 1) if n else 0.0
    crosstab_rows.append(row)

with open(OUT_CROSSTAB, "w", newline="", encoding="utf-8") as f:
    fieldnames = ["DetectorResponse"] + [f"{t}_{s}" for t in tiers for s in ("n", "yes", "pct")]
    w = csv.DictWriter(f, fieldnames=fieldnames)
    w.writeheader()
    for row in crosstab_rows:
        w.writerow(row)

print("\nCross-tab (Tier x Detector response, % Yes):")
for row in crosstab_rows:
    print(f"  {row['DetectorResponse']:22s} T1={row['Tier 1_pct']:5.1f}% (n={row['Tier 1_n']})  "
          f"T2={row['Tier 2_pct']:5.1f}% (n={row['Tier 2_n']})  T3={row['Tier 3_pct']:5.1f}% (n={row['Tier 3_n']})")

# Fisher's exact test: Tier 3 (low visibility) vs Tier 1+2 (higher visibility) combined,
# for each detector-response field (2x2 table: tier group x yes/no)
try:
    from scipy.stats import fisher_exact
    HAVE_SCIPY = True
except ImportError:
    HAVE_SCIPY = False
    print("\nscipy not available; computing without p-values (counts only)")

fisher_rows = []
low_vis = [r for r in rows if r["Tier"] == "Tier 3"]
higher_vis = [r for r in rows if r["Tier"] in ("Tier 1", "Tier 2")]
for det in DET_FIELDS:
    a = sum(1 for r in low_vis if r[det] == "Yes")  # Tier3 + Yes
    b = sum(1 for r in low_vis if r[det] == "No")   # Tier3 + No
    c = sum(1 for r in higher_vis if r[det] == "Yes")  # Tier1/2 + Yes
    d = sum(1 for r in higher_vis if r[det] == "No")   # Tier1/2 + No
    result = {"DetectorResponse": det, "Tier3_Yes": a, "Tier3_No": b, "Tier1or2_Yes": c, "Tier1or2_No": d}
    if HAVE_SCIPY and (a + b) > 0 and (c + d) > 0:
        odds_ratio, p_value = fisher_exact([[a, b], [c, d]])
        result["OddsRatio"] = round(odds_ratio, 3) if odds_ratio != float("inf") else "inf"
        result["p_value"] = round(p_value, 4)
    else:
        result["OddsRatio"] = "NA"
        result["p_value"] = "NA"
    fisher_rows.append(result)

with open(OUT_FISHER, "w", newline="", encoding="utf-8") as f:
    fieldnames = ["DetectorResponse", "Tier3_Yes", "Tier3_No", "Tier1or2_Yes", "Tier1or2_No", "OddsRatio", "p_value"]
    w = csv.DictWriter(f, fieldnames=fieldnames)
    w.writeheader()
    for row in fisher_rows:
        w.writerow(row)

print("\nFisher's exact test (Tier 3 low-visibility vs Tier 1+2, per detector response):")
for row in fisher_rows:
    print(f"  {row['DetectorResponse']:22s} OR={row['OddsRatio']}  p={row['p_value']}  "
          f"(Tier3: {row['Tier3_Yes']}/{row['Tier3_Yes']+row['Tier3_No']}, "
          f"Tier1/2: {row['Tier1or2_Yes']}/{row['Tier1or2_Yes']+row['Tier1or2_No']})")
