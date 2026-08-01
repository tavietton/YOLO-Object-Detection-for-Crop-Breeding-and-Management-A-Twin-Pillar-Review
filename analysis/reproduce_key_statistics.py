"""
Reproduce the manuscript's headline statistics from the coded data.

Two blocks:
  1. The 23-test association analysis (12 target-visibility tier x design-response
     tests + 10 breeding-vs-management quality-domain tests + 1 operational-
     integration test). For each test we recompute the odds ratio, its 95% CI,
     the Fisher exact p-value, and a Benjamini-Hochberg adjustment across all 23.
  2. Inter-rater reliability (Cohen's kappa) from the independent second coding
     of 20 studies.

Inputs (../data/):
  recomputed_statistics_reference.csv - the 23 tests with their 2x2 counts
  Item3_all_coded.csv                 - per-study quality codes (from-scratch check)
  Supplementary_Table_S3_Master_Evidence_Table.csv - pillar labels
  double_coding_20studies.csv         - first- and second-coder codes

Outputs (../results/tables/):
  key_statistics_23_tests.csv
  key_statistics_interrater_kappa.csv

Dependencies: scipy (Fisher exact test) + Python standard library.
"""
import csv
import math
import os

from scipy.stats import fisher_exact

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "data")
OUT = os.path.join(HERE, "..", "results", "tables")
os.makedirs(OUT, exist_ok=True)


def odds_ratio_ci(a, b, c, d):
    """OR and 95% CI for [[a,b],[c,d]] with a 0.5 correction when a cell is zero."""
    if 0 in (a, b, c, d):
        a, b, c, d = a + 0.5, b + 0.5, c + 0.5, d + 0.5
    orv = (a * d) / (b * c)
    se = math.sqrt(1 / a + 1 / b + 1 / c + 1 / d)
    return orv, math.exp(math.log(orv) - 1.96 * se), math.exp(math.log(orv) + 1.96 * se)


def benjamini_hochberg(pvals):
    m = len(pvals)
    order = sorted(range(m), key=lambda i: pvals[i])
    adj = [0.0] * m
    prev = 1.0
    for rank, i in enumerate(reversed(order), start=1):
        k = m - rank + 1
        prev = min(prev, pvals[i] * m / k)
        adj[i] = prev
    return adj


def cohen_kappa(a, b):
    labels = sorted(set(a) | set(b))
    idx = {lab: i for i, lab in enumerate(labels)}
    n = len(a)
    conf = [[0] * len(labels) for _ in labels]
    for x, y in zip(a, b):
        conf[idx[x]][idx[y]] += 1
    po = sum(conf[i][i] for i in range(len(labels))) / n
    row = [sum(conf[i]) for i in range(len(labels))]
    col = [sum(conf[i][j] for i in range(len(labels))) for j in range(len(labels))]
    pe = sum((row[i] / n) * (col[i] / n) for i in range(len(labels)))
    return (1.0 if pe == 1 else (po - pe) / (1 - pe)), po


def parse_fraction(s):
    yes, n = s.split("/")
    return int(yes), int(n)


# ---- 1. the 23-test association analysis ----
with open(os.path.join(DATA, "recomputed_statistics_reference.csv"), encoding="utf-8-sig") as f:
    ref = list(csv.DictReader(f))

results = []
pvals = []
for r in ref:
    yes1, n1 = parse_fraction(r["group1(breed)"])
    yes2, n2 = parse_fraction(r["group2(mgmt/Tier12)"])
    a, b, c, d = yes1, n1 - yes1, yes2, n2 - yes2
    _, p = fisher_exact([[a, b], [c, d]])
    orv, lo, hi = odds_ratio_ci(a, b, c, d)
    results.append({"family": r["family"], "test": r["test"],
                    "group1": r["group1(breed)"], "group2": r["group2(mgmt/Tier12)"],
                    "OR": round(orv, 3), "CI_low": round(lo, 3), "CI_high": round(hi, 3),
                    "p_raw": round(p, 4)})
    pvals.append(p)

for r, q in zip(results, benjamini_hochberg(pvals)):
    r["p_BH"] = round(q, 4)
    r["survives_BH_0.05"] = q < 0.05

with open(os.path.join(OUT, "key_statistics_23_tests.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(results[0].keys()))
    w.writeheader()
    w.writerows(results)

n_raw = sum(1 for r in results if r["p_raw"] < 0.05)
n_bh = sum(1 for r in results if r["survives_BH_0.05"])
strongest = min(results, key=lambda r: r["p_BH"])
print(f"Association analysis: {len(results)} tests")
print(f"  significant at raw p < 0.05:          {n_raw}")
print(f"  significant after Benjamini-Hochberg:  {n_bh}")
print(f"  strongest signal: {strongest['test']} ({strongest['family']})")
print(f"    OR {strongest['OR']} [{strongest['CI_low']}, {strongest['CI_high']}],"
      f" p={strongest['p_raw']}, p_BH={strongest['p_BH']}")

# from-scratch check on the strongest test: field-representativeness by pillar
with open(os.path.join(DATA, "Supplementary_Table_S3_Master_Evidence_Table.csv"), encoding="utf-8-sig") as f:
    pillar = {int(r["CiteNum"]): r["Pillar"] for r in csv.DictReader(f) if r["Role"] == "A"}
with open(os.path.join(DATA, "Item3_all_coded.csv"), encoding="utf-8-sig") as f:
    counts = {"Breeding": [0, 0], "Management": [0, 0]}
    for r in csv.DictReader(f):
        p = pillar.get(int(r["CiteNum"]), "")
        v = (r["DatasetRepresentativeness"] or "").strip().lower()
        if p in counts and v in ("met", "partial", "notmet"):
            counts[p][0 if v == "met" else 1] += 1
print(f"  from-scratch check (field-representative by pillar): "
      f"breeding {counts['Breeding'][0]}/{sum(counts['Breeding'])}, "
      f"management {counts['Management'][0]}/{sum(counts['Management'])}")

# ---- 2. inter-rater reliability ----
with open(os.path.join(DATA, "double_coding_20studies.csv"), encoding="utf-8-sig") as f:
    dc = list(csv.DictReader(f))

axes = ["Tier", "DatasetRepresentativeness", "TrainTestIndependence", "LeakageRisk",
        "ExternalValidation", "BaselineFairness", "MetricCompleteness", "UncertaintyReporting",
        "HardwareLatencyReporting", "CodeDataAvailability", "Reproducibility",
        "AnalyticalAxis", "OperationalAxis"]
kappa_rows = []
for ax in axes:
    first = [row[f"FirstCoder_{ax}"] for row in dc]
    second = [row[f"SecondCoder_{ax}"] for row in dc]
    k, agree = cohen_kappa(first, second)
    kappa_rows.append({"Variable": ax, "Cohen_kappa": round(k, 3),
                       "Percent_agreement": round(agree * 100, 1), "n": len(dc)})

with open(os.path.join(OUT, "key_statistics_interrater_kappa.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["Variable", "Cohen_kappa", "Percent_agreement", "n"])
    w.writeheader()
    w.writerows(kappa_rows)

print("\nInter-rater reliability (first vs second coder, n=20):")
for r in kappa_rows:
    print(f"  {r['Variable']:26s} kappa={r['Cohen_kappa']:.2f}  ({r['Percent_agreement']:.0f}% agreement)")
