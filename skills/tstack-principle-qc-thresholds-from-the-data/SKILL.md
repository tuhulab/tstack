---
name: tstack-principle-qc-thresholds-from-the-data
description: Apply when setting quality-control filters for cells, spatial bins, spots, segments, or samples before downstream modeling.
---

# Derive QC thresholds from the data, and annotate before filtering

Compute QC cutoffs from each sample's own distribution—such as bin-rank knees for background separation, robust `median ± k·MAD` outlier bounds on QC metrics, or negative-probe LOQ for probe-based assays—rather than applying fixed global thresholds across tissues, slides, or runs. When filtering ambient or spillover contamination with gene-module scores inside a heterogeneous subset, score pan-compartment and per-lineage programs separately and take their per-cell maximum (`pmax`) rather than pooling mutually exclusive lineage markers into one module, and guard exclusions with an explicit raw-UMI floor (e.g., `contaminant_umi > 0`) so control-bin score noise never drops zero-UMI cells. Annotate per-stage pass/fail flags in place on the object before subsetting, log the derived thresholds and dropped counts per sample, and check whether filtering removes observations unevenly across experimental conditions or fine cell subtypes.

## When to apply

During bulk, single-cell, or spatial QC whenever deciding which cells, bins, spots, ROIs, or features to keep, and before overwriting an object with a filtered subset.

## Why

Baseline UMI depth, mitochondrial fraction, and transcript capture vary sharply across tissues, cell types, and slides. A universal cutoff (such as `mito < 5%`) can silently wipe out metabolically active cell types or retain empty background in low-depth slides, and a single pooled module score across mutually exclusive lineages dilutes minority lineages below zero and discards clean cells. Annotating flags in place preserves an auditable attrition record and exposes differential attrition across conditions and subtypes before modeling begins.

## Example

Record only the statistical conventions (such as `mad_k: 3` or `loq_sd: 2`) in `config/params.yaml`. Compute per-sample bounds from the data, store stage flags (`rank_pass`, `pass_mito`, `pass_residual`, `qc_pass`) in `obs` or `colData` alongside the derived numeric thresholds in metadata, pair any module-score purity filter with `pmax` lineage scoring plus a raw-UMI floor, cross-tabulate `qc_pass` against `sample_id`, `condition`, and `cell_type`, inspect pre/post QC plots, and only then subset `obj[qc_pass]`.
