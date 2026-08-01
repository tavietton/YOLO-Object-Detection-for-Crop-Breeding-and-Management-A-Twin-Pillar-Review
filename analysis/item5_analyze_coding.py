import csv
import os
from collections import Counter

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(SCRIPT_DIR)
DATA_DIR = os.path.join(PROJECT_ROOT, "data")

fieldnames = None
all_rows = []
for i in range(1, 7):
    fname = os.path.join(DATA_DIR, f"item5_batch_{i}_coded.csv")
    with open(fname, encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        if fieldnames is None:
            fieldnames = reader.fieldnames
        for row in reader:
            if None in row:
                extra = row.pop(None)
                for key in ("OperationalAxis_Rationale", "AnalyticalAxis_Rationale"):
                    if row.get(key):
                        row[key] = row[key] + ", " + ", ".join(extra)
                        break
            all_rows.append(row)

print(f"Consolidated {len(all_rows)} rows, columns: {fieldnames}")
citenums = [int(r["CiteNum"]) for r in all_rows]
print(f"Unique CiteNums: {len(set(citenums))}")
dupes = [c for c in citenums if citenums.count(c) > 1]
if dupes:
    print("DUPLICATE CiteNums:", set(dupes))

with open(os.path.join(DATA_DIR, "Item5_all_coded.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=fieldnames)
    w.writeheader()
    for row in sorted(all_rows, key=lambda r: int(r["CiteNum"])):
        w.writerow(row)

# Join Pillar from Supplementary Table S3 for group breakdowns
with open(os.path.join(DATA_DIR, "Supplementary_Table_S3_Master_Evidence_Table.csv"), encoding="utf-8-sig") as f:
    s3 = {int(r["CiteNum"]): r for r in csv.DictReader(f) if r["Role"] == "A"}

merged = []
for row in all_rows:
    cn = int(row["CiteNum"])
    s3row = s3.get(cn, {})
    row["Pillar"] = s3row.get("Pillar", "NA")
    row["Subsection"] = s3row.get("Subsection", "NA")
    merged.append(row)
merged.sort(key=lambda r: int(r["CiteNum"]))

def to_int(v):
    try:
        return int(v)
    except (ValueError, TypeError):
        return None

print("\n=== Axis 1 (Analytical) distribution, n=84 ===")
a1 = Counter(to_int(r["AnalyticalAxis"]) for r in merged)
for k in sorted(a1, key=lambda x: (x is None, x)):
    print(f"  Stage {k}: {a1[k]}")

print("\n=== Axis 2 (Operational) distribution, n=84 ===")
a2 = Counter(to_int(r["OperationalAxis"]) for r in merged)
for k in sorted(a2, key=lambda x: (x is None, x)):
    print(f"  Stage {k}: {a2[k]}")

print("\n=== 2D cross-tab (Axis1 x Axis2), all studies ===")
crosstab = Counter((to_int(r["AnalyticalAxis"]), to_int(r["OperationalAxis"])) for r in merged)
with open(os.path.join(DATA_DIR, "Item5_2d_evidence_map.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["AnalyticalAxis", "OperationalAxis", "Count", "Pillar_Breeding", "Pillar_Management"])
    for a1v in [1, 2, 3, 4, None]:
        for a2v in [1, 2, 3, 4, 5, 6, None]:
            cell_rows = [r for r in merged if to_int(r["AnalyticalAxis"]) == a1v and to_int(r["OperationalAxis"]) == a2v]
            if not cell_rows:
                continue
            n_breed = sum(1 for r in cell_rows if r["Pillar"] == "Breeding")
            n_mgmt = sum(1 for r in cell_rows if r["Pillar"] == "Management")
            w.writerow([a1v, a2v, len(cell_rows), n_breed, n_mgmt])
            print(f"  A1={a1v} A2={a2v}: n={len(cell_rows)} (breeding={n_breed}, management={n_mgmt})")

print("\n=== By pillar ===")
for pillar in ["Breeding", "Management"]:
    sub = [r for r in merged if r["Pillar"] == pillar]
    print(f"\n{pillar} (n={len(sub)}):")
    print("  Axis1:", Counter(to_int(r["AnalyticalAxis"]) for r in sub))
    print("  Axis2:", Counter(to_int(r["OperationalAxis"]) for r in sub))

with open(os.path.join(DATA_DIR, "Item5_merged_full.csv"), "w", newline="", encoding="utf-8") as f:
    fn2 = list(merged[0].keys())
    w = csv.DictWriter(f, fieldnames=fn2)
    w.writeheader()
    for r in merged:
        w.writerow(r)
print("\nWrote Item5_all_coded.csv, Item5_2d_evidence_map.csv, Item5_merged_full.csv")
