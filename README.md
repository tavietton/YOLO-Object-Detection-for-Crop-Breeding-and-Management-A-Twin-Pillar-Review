# Reproducible Analysis Package

**Manuscript:** *YOLO Object Detection for Crop Breeding and Management: A Twin-Pillar Review*

**Manuscript ID:** IPA-D-26-00823

This repository contains the study-level coded data, coding manuals, analysis scripts, generated statistical outputs, and figure-generation scripts accompanying the manuscript. Running the complete pipeline reproduces the quantitative results and all nine figures reported in the revised manuscript.

## Requirements

Python 3.8 or later is required. Install the dependencies listed in `requirements.txt`:

```bash
pip install -r requirements.txt
```

The principal dependencies are Matplotlib, NumPy, and SciPy. Times New Roman is used where available; on systems without it, Matplotlib falls back to another serif typeface.

## Running the Complete Pipeline

From the repository root, run:

```bash
python run_all.py
```

This command runs the analysis scripts and then regenerates all nine manuscript figures.

Generated outputs are written to:

- `results/tables/` for statistical and tabular outputs;
- `results/figures/` for Figures 1–9 in PNG, PDF, and SVG formats.

PNG figures are generated at 600 dpi. Each analysis or figure script may also be run independently.

## Repository Structure

```text
data/             coded data and derived study-level tables
analysis/         scripts generating summary statistics and statistical tests
figures/          one generation script for each manuscript figure
coding_manuals/   operational coding definitions and decision rules
results/tables/   generated statistical outputs
results/figures/  generated manuscript figures
run_all.py        complete analysis and figure pipeline
requirements.txt  Python package requirements
README.md         repository documentation
```

## Data Files

Each `Item*` dataset corresponds to one coding pass over the 84 direct empirical YOLO studies.

### Target visibility and detector-design responses

- `data/Item1_all_coded.csv`
- `data/Item1_all_coded_normalized.csv`
- `data/Item1_crosstab.csv`
- `data/Item1_fisher_results.csv`

These files contain the target-visibility dimensions, visibility-tier assignments, and twelve detector-design-response variables used in Figure 5 and the tier-association tests.

### Quality and reporting appraisal

- `data/Item3_all_coded.csv`
- `data/Item3_merged_full.csv`
- `data/Item3_domain_summary.csv`
- `data/Item3_group_comparisons.csv`

These files contain the ten methodological-quality and reporting/reproducibility domains used in Figure 9 and the group comparisons.

### Technical evidence and reporting completeness

- `data/Item4_all_coded.csv`
- `data/Item4_evidence_matrix_full.csv`
- `data/Item4_completeness_summary.csv`

These files contain the technical-reporting variables used in Figure 8 and Supplementary Table S7.

### Integration axes

- `data/Item5_all_coded.csv`
- `data/Item5_merged_full.csv`
- `data/Item5_2d_evidence_map.csv`
- `data/item5_batch_*_coded.csv`

These files contain the biological/analytical and operational integration codes used in Figure 7 and Supplementary Table S8.

### Master evidence table

- `data/Supplementary_Table_S3_Master_Evidence_Table.csv`

This file contains year, venue, pillar, life-cycle stage, evidence role, crop, task, detector, imaging platform, dataset scale, metric, and downstream-use fields for the 106 application or downstream-workflow studies. It supports Figures 2 and 6 and the corresponding supplementary evidence tables.

### Inter-rater reliability

- `data/double_coding_20studies.csv`

This file contains the independent first- and second-coder values for the stratified 20-study reliability sample.

### Primary statistical tests

- `data/recomputed_statistics_reference.csv`

This file contains the 23 primary association tests with their 2x2 counts, odds ratios, 95% confidence intervals, raw Fisher exact p-values, and Benjamini-Hochberg-adjusted p-values.

## Analysis Scripts

- `analysis/item1_analyze_coding.py` reproduces the visibility-tier distribution, tier-by-design cross-tabulations, and tier-association tests.
- `analysis/item3_analyze_coding.py` reproduces the quality-domain summaries and breeding-versus-management comparisons.
- `analysis/item4_analyze_coding.py` reproduces technical-reporting completeness by variable.
- `analysis/item5_analyze_coding.py` reproduces the two-axis integration counts and evidence map data.
- `analysis/reproduce_key_statistics.py` reproduces the 23 primary odds ratios, confidence intervals, Fisher exact tests, Benjamini-Hochberg adjustment, and variable-level Cohen's kappa values.

## Figure Scripts

The scripts in `figures/` map one-to-one to the nine figures in the revised manuscript.

- Figures 5 and 7 are matrix figures generated from the coded study-level data.
- Figure 9 is a two-panel quality and reporting appraisal generated from the appraisal data.
- Figures 1 and 4 are conceptual schematics generated from fixed layout code.
- Figure 3 is a three-panel procedural diagram generated by `figures/figure_03_selection_flow.py`.

Figure 3 distinguishes three components:

1. **Panel (a):** composition of the 150-source curated evidence corpus;
2. **Panel (b):** CrossRef/arXiv search-verification rerun conducted on 19 July 2026;
3. **Panel (c):** Scopus/Web of Science coverage screen conducted on 20–21 July 2026.

The Scopus/Web of Science flow contains the audited counts reported in the Supplementary Methods:

```text
10,252 records retrieved
1,892 retained after title-and-abstract filtering
1,038 retained after DOI deduplication
979 new candidates after removal of represented records and CrossRef/arXiv-log items
967 unique records after DOI and normalized-title deduplication
632 crop-relevant records assessed for eligibility
```

The 632 crop-relevant records comprise:

```text
529 eligible
46 potentially eligible
57 ineligible
```

The 575 eligible or potentially eligible records comprise:

```text
526 management
27 breeding
22 pillar-ambiguous
```

Closer verification of the 27 breeding candidates confirmed 25 direct-YOLO breeding studies included in the targeted breeding-pillar expansion. The Scopus/Web of Science screen characterizes wider literature coverage and is not the sampling frame for the complete 84-study analytical corpus.

## Expected Key Results

Running `python run_all.py` reproduces the following headline results.

### Primary association tests

The primary multiplicity-control family contains 23 prespecified tests:

- 12 visibility-tier-by-design-response comparisons;
- 10 breeding-versus-management quality-domain comparisons;
- 1 breeding-versus-management operational-integration comparison.

Two comparisons have raw p-values below 0.05, but none survives the Benjamini-Hochberg correction. The strongest primary comparison is field-representative evaluation by pillar:

```text
Breeding:   17/39
Management: 31/39
Odds ratio: 0.199
95% CI:     0.073–0.543
Raw p:      0.0022
Adjusted p: 0.0510
```

### Inter-rater reliability

In the stratified sample of 20 independently double-coded studies:

- visibility-tier assignment has Cohen's kappa = 0.66 and 75% exact agreement;
- each of the ten quality-appraisal domains has Cohen's kappa = 1.00 and 100% exact agreement;
- each of the two integration axes has Cohen's kappa = 1.00 and 100% exact agreement.

### Study-selection arithmetic

```text
529 eligible + 46 potentially eligible + 57 ineligible = 632 crop-relevant records
529 eligible + 46 potentially eligible = 575 eligible or potentially eligible records
526 management + 27 breeding + 22 pillar-ambiguous = 575 records
```

These outputs correspond to the coding-reliability analysis in Section 6, the quality and statistical analysis in Section 8, Figure 3, and the Supplementary Information.

## Coding Provenance

The `coding_manuals/` directory contains the operational definitions used for target visibility, quality and reporting appraisal, technical evidence, and the two integration axes. Primary study-level coding was performed by the first author.

The reliability sample in `data/double_coding_20studies.csv` was independently re-coded by a second coder using the same manuals. Cohen's kappa and exact agreement were calculated from the independent first- and second-coder values before consensus. Five visibility-tier disagreements occurred, all at the Tier 2/Tier 3 boundary. These cases were subsequently discussed, and the coding manual was clarified. The ten quality-appraisal domains and both integration axes showed complete agreement before consensus.

## Scope and Interpretation

This package accompanies a structured narrative review with quantitative content analysis. The 84 direct empirical YOLO studies form the analytical corpus for the coded comparisons. The wider Scopus/Web of Science screen is reported as a coverage assessment and should not be interpreted as a proportionally sampled source population for the 40-versus-44 breeding-versus-management comparison.

The statistical comparisons are exploratory. Small and uneven subgroup sizes, unavailable information for some studies, abstract-only coding for a subset of records, and the curated corpus design should be considered when interpreting the outputs. Detailed limitations and coding rules are provided in the manuscript, Supplementary Information, and coding manuals.

## Authors

Nguyen Trung Duc, Yukiyoshi Iwata, and Ta Viet Ton

Kyushu University and Vietnam National University of Agriculture
