---
name: tstack-principle-keep-raw-counts
description: Apply when loading, normalizing, subsetting, integrating, or modeling count-based sequencing data (bulk RNA-seq, scRNA-seq, spatial transcriptomics).
---

# Keep raw counts intact

Store unnormalized integer counts in an explicit slot (`layers["counts"]` in AnnData, `assays$counts` in SingleCellExperiment or Seurat) before normalizing, scaling, selecting variable genes, or running batch integration. Pass only raw counts to count-based models (DESeq2, edgeR, PyDESeq2, scVI, pseudobulk DE). Never infer raw-count provenance from integer-looking values alone, and never overwrite the raw count slot.

## When to apply

When creating an analysis object from a count matrix, before normalization or HVG subsetting, and before fitting any count model or building pseudobulk profiles.

## Why

Negative-binomial and count-based generative models rely on the mean–variance relationship and library-size offsets of raw counts. Feeding log-normalized, TPM, CPM, scaled, or batch-corrected matrices breaks dispersion estimation and inflates false positives. Subsetting genes in place before saving raw counts also discards genes needed later for pseudobulk DE or enrichment universes.

## Example

In Python: immediately save `adata.layers["counts"] = adata.X.copy()` on load and assert non-negative, finite integers before `normalize_total` and `log1p`; keep a full-gene object for pseudobulk aggregation. In R: pass raw `counts(sce)` (or summed raw counts per biological unit and cell type) to `DESeqDataSetFromMatrix()` or `DGEList()`, never log-normalized or ComBat-adjusted values.
