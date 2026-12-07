---
name: tstack-playbook-spatial-geomx
description: Apply when analyzing NanoString GeoMx DSP spatial transcriptomics or protein data (WTA, CTA, or protein panels) from segment QC through normalization, patient-blocked modeling, and reporting.
---

# Analyze GeoMx DSP spatial data

GeoMx profiles targeted regions and compartments (AOIs/segments) nested within slides and patients. Treat repeated segments from the same patient as clustered measures, enforce segment- and probe-level QC before modeling, and verify that key findings survive patient-level aggregation.

## Steps

### 1. Audit segment hierarchy and sample joins first
- Inspect `metadata/samplesheet.csv` and confirm every segment row carries `segment_id`, `roi_id`, `slide_id`, `patient_id` (pseudonymized), `compartment` (e.g., tumor vs. stroma), `condition`, `area`, and `nuclei`.
- Run `validate-the-join` so segment IDs in the count matrix match metadata in exact set and exact order.
- Cross-tabulate `patient_id × slide_id × compartment × condition` (`check-confounding-before-modeling`) to spot slide-confounded contrasts or single-patient subgroups before fitting any model.

### 2. Run segment QC, probe QC, and LOQ filtering
- Store QC conventions (minimum reads/saturation, nuclei/area floors, LOQ SD multiplier, target detection fraction) in `config/params.yaml` (`parameters-in-config`).
- **Segment QC (`qc-thresholds-from-the-data`):** Evaluate sequencing saturation, aligned/deduplicated reads, nuclei count, surface area, and negative-probe geometric mean (background signal). Annotate per-criterion pass/fail flags in place rather than dropping segments silently; check whether exclusions concentrate in one slide, compartment, or condition.
- **Probe & target QC:** Run probe-level outlier checks before collapsing probes to gene targets. Compute per-segment Limit of Quantification (`LOQ`, e.g., negative-probe `GeoMean × GeoSD^k`) and filter targets by detection rate within each relevant compartment rather than pooling biologically distinct compartments blindly.
- Save a segment- and target-attrition summary table to `results/01_qc/tables/`.

### 3. Normalize appropriately and verify diagnostics
- Preserve raw counts (`keep-raw-counts`) in an explicit slot before normalizing.
- Evaluate normalization (Q3 / upper-quartile, background, or TMM/voom size factors) by checking Q3-to-negative-probe separation, RLE plots, and PCA colored by `compartment`, `slide_id`, `patient_id`, `nuclei`, and `condition` (`check-confounding-before-modeling`).
- Do not feed batch-corrected matrices (e.g., ComBat) into differential expression; include unconfounded technical covariates in the model design instead.

### 4. Model repeated segments per patient (`test-the-biological-unit`)
- Multiple ROIs/segments from one patient are repeated measures, never independent replicates. Account for patient clustering explicitly:
  - In `limma-voom`: estimate within-patient correlation with `duplicateCorrelation(v, design, block = patient_id)` and pass `block = patient_id, correlation = dupcor$consensus` to `lmFit()`.
  - Or fit a linear mixed model with patient (and slide, if applicable) random intercepts (`~ condition + covariates + (1 | patient_id)`).
- Always run a **one-profile-per-patient sensitivity check** (collapsing segments within `patient_id × compartment`) and report whether the primary calls hold up at the patient level.
- Report both **patient $n$** and **segment $n$** next to every contrast and figure; never state segment count as biological sample size.

### 5. Gate effects cleanly and verify outputs
- Apply `shrink-before-the-fold-cutoff` (`limma::treat()` or explicit shrunken LFC with symmetric `< -cutoff` down sets) and run pathway enrichment against the compartment-expressed target universe.
- Run `tests-on-a-fixture` (e.g., a tiny multi-patient, multi-ROI synthetic matrix checking patient blocking and one-profile collapse) before full runs, and `check-the-step-output` on all exported tables.
- Write `results/<step>/run_manifest.yaml` and visually inspect diagnostic, PCA, volcano, and compartment plots (`inspect-the-rendered-artifact`).

## Done when

- Segment hierarchy, ID alignment, and `patient × slide × condition` confounding were audited before modeling.
- Segment QC, probe outlier checks, and compartment-aware LOQ filtering were logged in place with attrition tables.
- Primary DE blocked on patient (with a one-profile-per-patient sensitivity check), both patient $n$ and segment $n$ are reported, and boundary checks + `run_manifest.yaml` + visual checks passed.
