---
name: tstack-principle-validate-the-join
description: Apply when joining sample metadata to a matrix, merging tables across steps, or mapping gene and feature identifiers across namespaces or species.
---

# Validate every join and ID mapping

Before trusting a merged table or an aligned matrix, assert its cardinality and key alignment. Sample columns in a count or expression matrix must match `metadata/samplesheet.csv` in exact set and exact order (`identical(colnames(mat), meta$sample_id)`). For gene-ID or cross-species mappings, explicitly resolve one-to-many and many-to-one collisions, check for date-mangled gene symbols, and log the exact count of mapped, unmapped, and duplicated IDs.

## When to apply

Whenever sample metadata is attached to an assay object, two result tables are joined, or identifiers are converted (Ensembl ↔ HGNC/MGI symbol, probe ↔ gene, mouse ↔ human orthologs).

## Why

A silently scrambled sample order turns a valid differential-expression script into nonsense without raising an error. A many-to-many join multiplies rows and corrupts downstream counts and p-values. Dropping unmapped or duplicated gene IDs silently changes denominators and hides missing markers.

## Example

Before building a `DESeqDataSet` or `AnnData`, reorder metadata by the matrix column names and assert `identical(colnames(counts), coldata$sample_id)` (or `(adata.obs_names == meta["sample_id"]).all()`). On joins, pass `relationship = "one-to-one"` (R `dplyr`) or `validate="one_to_one"` (pandas `merge`) so unexpected duplicates fail loudly. Write an ID-mapping audit line to the step log reporting input IDs, mapped IDs, dropped IDs, and resolved duplicates.
