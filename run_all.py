"""
Reproduce every table statistic and every figure in the manuscript from the
coded data. Run from the package root:

    python run_all.py

Analysis output (printed summaries) is saved under results/tables/.
Figures are saved under results/figures/ as figure_01 ... figure_09 in three
formats: .png (600 dpi raster preview), .pdf and .svg (vector, for editorial
proofing without loss of quality). The .png files are the ones embedded in the
manuscript; the .pdf/.svg are the same figures as scalable vector art.
"""
import glob
import os
import shutil
import subprocess
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
FIG_DIR = os.path.join(ROOT, "figures")
OUT_TABLES = os.path.join(ROOT, "results", "tables")
OUT_FIGS = os.path.join(ROOT, "results", "figures")
os.makedirs(OUT_TABLES, exist_ok=True)
os.makedirs(OUT_FIGS, exist_ok=True)

ANALYSIS = [
    "item1_analyze_coding.py",
    "item3_analyze_coding.py",
    "item4_analyze_coding.py",
    "item5_analyze_coding.py",
    "reproduce_key_statistics.py",
]

FIGURES = [
    "figure_01_twin_pillar_framework.py",
    "figure_02_publication_trend.py",
    "figure_03_selection_flow.py",
    "figure_04_target_visibility_axis.py",
    "figure_05_detector_design_by_tier.py",
    "figure_06_evidence_map.py",
    "figure_07_integration_2d_map.py",
    "figure_08_reporting_completeness.py",
    "figure_09_quality_appraisal.py",
]


def run(path):
    return subprocess.run([sys.executable, path], capture_output=True, text=True)


print("=" * 64)
print("STEP 1  Analysis (coded data -> summary tables and statistics)")
print("=" * 64)
for name in ANALYSIS:
    path = os.path.join(ROOT, "analysis", name)
    res = run(path)
    log = os.path.join(OUT_TABLES, name.replace(".py", "_output.txt"))
    with open(log, "w", encoding="utf-8") as f:
        f.write(res.stdout)
        if res.stderr:
            f.write("\n[stderr]\n" + res.stderr)
    status = "ok" if res.returncode == 0 else "FAILED"
    print(f"  [{status}] {name}  -> results/tables/{os.path.basename(log)}")
    if res.returncode != 0:
        print(res.stderr)

print()
print("=" * 64)
print("STEP 2  Figures (coded data -> publication figures)")
print("=" * 64)
for i, name in enumerate(FIGURES, start=1):
    path = os.path.join(FIG_DIR, name)
    before = set(glob.glob(os.path.join(FIG_DIR, "*.png")))
    res = run(path)
    if res.returncode != 0:
        print(f"  [FAILED] {name}")
        print(res.stderr)
        continue
    after = set(glob.glob(os.path.join(FIG_DIR, "*.png")))
    new = sorted(after - before, key=os.path.getmtime)
    src = new[-1] if new else max(glob.glob(os.path.join(FIG_DIR, "*.png")), key=os.path.getmtime)
    base = src[:-4]
    made = []
    for ext in (".png", ".pdf", ".svg"):
        if os.path.exists(base + ext):
            shutil.copyfile(base + ext, os.path.join(OUT_FIGS, f"figure_{i:02d}{ext}"))
            made.append(ext)
    print(f"  [ok] {name}  -> results/figures/figure_{i:02d}{{{','.join(made)}}}")

print()
print("Done. Tables in results/tables/, figures in results/figures/.")
