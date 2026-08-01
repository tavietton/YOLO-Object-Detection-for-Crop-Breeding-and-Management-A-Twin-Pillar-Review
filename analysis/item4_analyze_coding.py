import csv
import os

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(SCRIPT_DIR)
DATA_DIR = os.path.join(PROJECT_ROOT, "data")

with open(os.path.join(DATA_DIR, "Item4_all_coded.csv"), encoding="utf-8-sig") as f:
    item4 = {int(r["CiteNum"]): r for r in csv.DictReader(f)}

with open(os.path.join(DATA_DIR, "Item1_all_coded_normalized.csv"), encoding="utf-8-sig") as f:
    item1 = {int(r["CiteNum"]): r for r in csv.DictReader(f)}

with open(os.path.join(DATA_DIR, "Item3_merged_full.csv"), encoding="utf-8-sig") as f:
    item3 = {int(r["CiteNum"]): r for r in csv.DictReader(f)}

NEW_VARS = [
    "AnchorBasedOrFree", "LossFunctionChange", "ParameterCount", "FLOPs", "InputResolution",
    "ModelFileSize", "OriginalImageCount", "AugmentedImageCount", "ObjectInstanceCount",
    "TrainValTestSplitRatio", "SitesSeasons", "IoUConvention", "ConfidenceThreshold", "License",
    "AnnotationProtocol",
]

ARCH_VARS_FROM_ITEM1 = [
    "ExtraSmallObjectHead", "MultiScaleFusion", "ResolutionPreserving", "DeformableConv", "Attention",
    "TransformerHybrid", "LightweightBackbone", "PruningQuantization", "Tracking", "Segmentation",
    "PoseKeypoint", "SyntheticData",
]

REPORTING_VARS_FROM_ITEM3 = [
    "CodeDataAvailability", "HardwareLatencyReporting", "ExternalValidation", "TrainTestIndependence",
]


def classify(v):
    v = (v or "").strip()
    if v.startswith("Reported"):
        return "Reported"
    if v.startswith("NotApplicable"):
        return "NotApplicable"
    return "NotReported"


# --- Completeness summary for the 15 genuinely-new Item 4 variables ---
print("=== Technical reporting completeness (n=84) ===")
summary_rows = []
for var in NEW_VARS:
    counts = {"Reported": 0, "NotReported": 0, "NotApplicable": 0}
    for row in item4.values():
        counts[classify(row.get(var))] += 1
    denom = 84 - counts["NotApplicable"]
    pct = round(100 * counts["Reported"] / denom, 1) if denom else 0.0
    summary_rows.append({
        "Variable": var, "Reported": counts["Reported"], "NotReported": counts["NotReported"],
        "NotApplicable": counts["NotApplicable"], "PctReported": pct,
    })
    print(f"  {var:24s} Reported={counts['Reported']:3d} NotReported={counts['NotReported']:3d} "
          f"NA={counts['NotApplicable']:3d} -> {pct}%")

with open(os.path.join(DATA_DIR, "Item4_completeness_summary.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["Variable", "Reported", "NotReported", "NotApplicable", "PctReported"])
    w.writeheader()
    for row in summary_rows:
        w.writerow(row)

# --- Merge Item 4's new variables with Item 1's architecture-response fields and Item 3's
#     reused reporting fields into one ~31-variable evidence matrix per study, per the coding
#     manual's explicit reuse design (avoids re-coding fields already captured elsewhere). ---
merged = []
n_missing_item1 = n_missing_item3 = 0
for cn, row in item4.items():
    out = {"CiteNum": cn, "ShortCitation": row["ShortCitation"]}
    for var in NEW_VARS:
        out[var] = row.get(var, "")
    out["SourceBasis"] = row.get("SourceBasis", "")

    i1 = item1.get(cn)
    if i1 is None:
        n_missing_item1 += 1
        for var in ARCH_VARS_FROM_ITEM1:
            out[var] = "NotCoded_Item1"
    else:
        for var in ARCH_VARS_FROM_ITEM1:
            out[var] = i1.get(var, "")

    i3 = item3.get(cn)
    if i3 is None:
        n_missing_item3 += 1
        for var in REPORTING_VARS_FROM_ITEM3:
            out[var] = "NotCoded_Item3"
    else:
        for var in REPORTING_VARS_FROM_ITEM3:
            out[var] = i3.get(var, "")

    merged.append(out)

merged.sort(key=lambda r: r["CiteNum"])
print(f"\nMerged {len(merged)} rows. Missing from Item1: {n_missing_item1}. Missing from Item3: {n_missing_item3}.")

fieldnames = (["CiteNum", "ShortCitation"] + NEW_VARS + ["SourceBasis"]
              + ARCH_VARS_FROM_ITEM1 + REPORTING_VARS_FROM_ITEM3)
with open(os.path.join(DATA_DIR, "Item4_evidence_matrix_full.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=fieldnames)
    w.writeheader()
    for row in merged:
        w.writerow(row)
print(f"Wrote Item4_evidence_matrix_full.csv ({len(fieldnames)} columns x {len(merged)} rows)")
