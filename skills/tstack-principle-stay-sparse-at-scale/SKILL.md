---
name: tstack-principle-stay-sparse-at-scale
description: Apply when loading, QC-ing, normalizing, aggregating, or transforming large count matrices such as single-cell or high-resolution spatial transcriptomics (e.g., Visium HD).
---

# Keep large count matrices sparse

Leave feature-by-observation matrices in sparse format (`scipy.sparse` CSR/CSC in Python, `dgCMatrix` in R) throughout QC, filtering, normalization, and pseudobulk aggregation. Never call `.toarray()`, `.todense()`, `as.matrix()`, or dense boolean comparisons on full-scale single-cell or high-resolution spatial objects. Use sparse-vectorized reductions (`getnnz`, sparse matrix–vector multiplication, `Matrix::rowSums`/`colSums`) with `float64` accumulators.

## When to apply

Whenever an object has tens of thousands of observations or more (multi-sample scRNA-seq, Visium HD 2–16 µm bins, spatial atlases) and whenever writing QC, normalization, or aggregation code.

## Why

Count matrices in single-cell and high-resolution spatial data are typically >95% zeros. Densifying a Visium HD slide (hundreds of thousands to millions of bins × ~20,000 genes) multiplies memory footprint by 50–100× and triggers OOM kills even on large HPC nodes. Accumulating sums or variances in `float32` also introduces silent precision drift on large totals.

## Example

In Python: compute `n_genes = X.getnnz(axis=1)` and `total_counts = np.asarray(X.sum(axis=1, dtype=np.float64)).ravel()` directly on CSR/CSC matrices, and build pseudobulk via sparse indicator-matrix multiplication (`G.T @ X`). In R: use `Matrix::colSums(counts)` and `Matrix::colSums(counts > 0)` on `dgCMatrix`, never `as.matrix(counts)`.
