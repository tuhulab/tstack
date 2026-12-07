---
name: tstack-principle-qc-thresholds-from-the-data
description: Apply when setting quality-control filters for cells, spatial bins, spots, segments, or samples before downstream modeling.
---

# Derive QC thresholds from the data, and annotate before filtering

Compute QC cutoffs from each sample's own distribution—such as bin-rank knees for background separation, robust `median ± k·MAD` outlier bounds on QC metrics, or negative-probe LOQ for probe-based assays—rather than applying fixed global thresholds across tissues, slides, or runs. Annotate per-stage pass/fail flags in place on the object before subsetting, log the derived thresholds and dropped counts per sample, and check whether filtering removes observations unevenly across experimental conditions.

## When to apply

During bulk, single-cell, or spatial QC whenever deciding which cells, bins, spots, ROIs, or features to keep, and before overwriting an object with a filtered subset.

## Why

Baseline UMI depth, mitochondrial fraction, and transcript capture vary sharply across tissues, cell types, and slides. A universal cutoff (such as `mito < 5%`) can silently wipe out metabolically active cell types or retain empty background in low-depth slides. Annotating flags in place preserves an auditable attrition record and exposes differential attrition across conditions before modeling begins.

## Example

Record only the statistical conventions (such as `mad_k: 3` or `loq_sd: 2`) in `config/params.yaml`. Compute per-sample bounds from the data, store stage flags (`rank_pass`, `pass_mito`, `pass_residual`, `qc_pass`) in `obs` or `colData` alongside the derived numeric thresholds in metadata, cross-tabulate `qc_pass` against `sample_id` and `condition`, inspect pre/post QC plots, and only then subset `obj[qc_pass]`.
