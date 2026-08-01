import csv
import os
from collections import defaultdict

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(SCRIPT_DIR)
DATA_DIR = os.path.join(PROJECT_ROOT, "data")

with open(os.path.join(DATA_DIR, "Item3_all_coded.csv"), encoding="utf-8-sig") as f:
    coded = {int(r["CiteNum"]): r for r in csv.DictReader(f)}

with open(os.path.join(DATA_DIR, "Supplementary_Table_S3_Master_Evidence_Table.csv"), encoding="utf-8-sig") as f:
    s3 = {int(r["CiteNum"]): r for r in csv.DictReader(f) if r["Role"] == "A"}

DOMAINS = [
    "DatasetRepresentativeness", "TrainTestIndependence", "LeakageRisk", "ExternalValidation",
    "BaselineFairness", "MetricCompleteness", "UncertaintyReporting", "HardwareLatencyReporting",
    "CodeDataAvailability", "Reproducibility",
]

merged = []
for cn, row in coded.items():
    s3row = s3.get(cn, {})
    row["Pillar"] = s3row.get("Pillar", "NA")
    row["Year"] = s3row.get("Year", "NA")
    row["ImagingPlatform"] = s3row.get("ImagingPlatform", "NA")
    row["DownstreamIntegrationLevel"] = s3row.get("DownstreamIntegrationLevel", "NA")
    merged.append(row)

print(f"Merged {len(merged)} rows (of {len(coded)} coded, {len(s3)} in S3 Role-A)")

# Overall domain summary (n, % Met, out of non-NA denominator, per Ton's "number and percentage" ask)
print("\n=== Overall domain summary (n=84) ===")
summary_rows = []
for d in DOMAINS:
    vals = [r[d].strip() for r in merged]
    n_met = vals.count("Met")
    n_partial = vals.count("Partial")
    n_notmet = vals.count("NotMet")
    n_na = vals.count("NA")
    n_total_scoreable = 84 - n_na
    pct_met = round(100 * n_met / n_total_scoreable, 1) if n_total_scoreable else 0
    summary_rows.append({
        "Domain": d, "Met": n_met, "Partial": n_partial, "NotMet": n_notmet, "NA": n_na,
        "PctMet_of_scoreable": pct_met,
    })
    print(f"  {d:28s} Met={n_met:3d} Partial={n_partial:3d} NotMet={n_notmet:3d} NA={n_na:3d}  "
          f"-> {pct_met}% Met (of {n_total_scoreable} scoreable)")

with open(os.path.join(DATA_DIR, "Item3_domain_summary.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["Domain", "Met", "Partial", "NotMet", "NA", "PctMet_of_scoreable"])
    w.writeheader()
    for row in summary_rows:
        w.writerow(row)

# Group comparisons via Fisher's exact test (Met vs. not-Met[Partial+NotMet], NA excluded)
try:
    from scipy.stats import fisher_exact
    HAVE_SCIPY = True
except ImportError:
    HAVE_SCIPY = False

def fisher_group(group_a, group_b, domain):
    a_met = sum(1 for r in group_a if r[domain].strip() == "Met")
    a_notmet = sum(1 for r in group_a if r[domain].strip() in ("Partial", "NotMet"))
    b_met = sum(1 for r in group_b if r[domain].strip() == "Met")
    b_notmet = sum(1 for r in group_b if r[domain].strip() in ("Partial", "NotMet"))
    if HAVE_SCIPY and (a_met + a_notmet) > 0 and (b_met + b_notmet) > 0:
        odds_ratio, p = fisher_exact([[a_met, a_notmet], [b_met, b_notmet]])
        return a_met, a_notmet, b_met, b_notmet, (round(odds_ratio, 3) if odds_ratio != float("inf") else "inf"), round(p, 4)
    return a_met, a_notmet, b_met, b_notmet, "NA", "NA"

comparisons = []

# 1. Breeding vs Management
breeding = [r for r in merged if r["Pillar"] == "Breeding"]
management = [r for r in merged if r["Pillar"] == "Management"]
print(f"\n=== Breeding (n={len(breeding)}) vs Management (n={len(management)}) ===")
for d in DOMAINS:
    a_met, a_notmet, b_met, b_notmet, orat, p = fisher_group(breeding, management, d)
    comparisons.append({"Comparison": "Breeding_vs_Management", "Domain": d,
                         "GroupA_Met": a_met, "GroupA_NotMet": a_notmet,
                         "GroupB_Met": b_met, "GroupB_NotMet": b_notmet,
                         "OddsRatio": orat, "p_value": p})
    print(f"  {d:28s} Breeding {a_met}/{a_met+a_notmet}  Management {b_met}/{b_met+b_notmet}  p={p}")

# 2. Controlled vs field imaging (heuristic: ImagingPlatform text contains lab/controlled/greenhouse/tissue culture -> controlled)
def is_controlled(platform):
    p = platform.lower()
    return any(k in p for k in ["lab", "controlled", "greenhouse", "tissue culture", "cabinet", "microscope", "indoor"])

controlled = [r for r in merged if is_controlled(r["ImagingPlatform"])]
field = [r for r in merged if r["ImagingPlatform"] not in ("NA", "") and not is_controlled(r["ImagingPlatform"])]
print(f"\n=== Controlled imaging (n={len(controlled)}) vs Field imaging (n={len(field)}) ===")
for d in DOMAINS:
    a_met, a_notmet, b_met, b_notmet, orat, p = fisher_group(controlled, field, d)
    comparisons.append({"Comparison": "Controlled_vs_Field", "Domain": d,
                         "GroupA_Met": a_met, "GroupA_NotMet": a_notmet,
                         "GroupB_Met": b_met, "GroupB_NotMet": b_notmet,
                         "OddsRatio": orat, "p_value": p})
    print(f"  {d:28s} Controlled {a_met}/{a_met+a_notmet}  Field {b_met}/{b_met+b_notmet}  p={p}")

# 3. Earlier vs recent publication (split at 2024, i.e. <=2023 vs >=2024)
def year_int(y):
    try:
        return int(y)
    except (ValueError, TypeError):
        return None

earlier = [r for r in merged if (year_int(r["Year"]) or 0) <= 2023]
recent = [r for r in merged if (year_int(r["Year"]) or 9999) >= 2024]
print(f"\n=== Earlier (<=2023, n={len(earlier)}) vs Recent (>=2024, n={len(recent)}) ===")
for d in DOMAINS:
    a_met, a_notmet, b_met, b_notmet, orat, p = fisher_group(earlier, recent, d)
    comparisons.append({"Comparison": "Earlier_vs_Recent", "Domain": d,
                         "GroupA_Met": a_met, "GroupA_NotMet": a_notmet,
                         "GroupB_Met": b_met, "GroupB_NotMet": b_notmet,
                         "OddsRatio": orat, "p_value": p})
    print(f"  {d:28s} Earlier {a_met}/{a_met+a_notmet}  Recent {b_met}/{b_met+b_notmet}  p={p}")

# 4. Measurement-only vs decision-support/robotic (from DownstreamIntegrationLevel)
def is_measurement_only(level):
    return "measurement only" in level.lower()

def is_decision_or_robotic(level):
    lv = level.lower()
    return ("decision support" in lv) or ("robotic" in lv) or ("autonomous" in lv)

measurement_only = [r for r in merged if is_measurement_only(r["DownstreamIntegrationLevel"])]
decision_robotic = [r for r in merged if is_decision_or_robotic(r["DownstreamIntegrationLevel"])]
print(f"\n=== Measurement-only (n={len(measurement_only)}) vs Decision-support/Robotic (n={len(decision_robotic)}) ===")
for d in DOMAINS:
    a_met, a_notmet, b_met, b_notmet, orat, p = fisher_group(measurement_only, decision_robotic, d)
    comparisons.append({"Comparison": "MeasurementOnly_vs_DecisionRobotic", "Domain": d,
                         "GroupA_Met": a_met, "GroupA_NotMet": a_notmet,
                         "GroupB_Met": b_met, "GroupB_NotMet": b_notmet,
                         "OddsRatio": orat, "p_value": p})
    print(f"  {d:28s} MeasOnly {a_met}/{a_met+a_notmet}  DecisionRobotic {b_met}/{b_met+b_notmet}  p={p}")

with open(os.path.join(DATA_DIR, "Item3_group_comparisons.csv"), "w", newline="", encoding="utf-8") as f:
    fieldnames = ["Comparison", "Domain", "GroupA_Met", "GroupA_NotMet", "GroupB_Met", "GroupB_NotMet", "OddsRatio", "p_value"]
    w = csv.DictWriter(f, fieldnames=fieldnames)
    w.writeheader()
    for row in comparisons:
        w.writerow(row)

sig = [c for c in comparisons if isinstance(c["p_value"], float) and c["p_value"] < 0.05]
print(f"\n=== Significant (p<0.05) comparisons: {len(sig)} ===")
for c in sig:
    print(f"  {c['Comparison']} / {c['Domain']}: p={c['p_value']}")

with open(os.path.join(DATA_DIR, "Item3_merged_full.csv"), "w", newline="", encoding="utf-8") as f:
    fieldnames = list(merged[0].keys())
    w = csv.DictWriter(f, fieldnames=fieldnames)
    w.writeheader()
    for r in merged:
        w.writerow(r)
