---
name: tstack-principle-test-the-biological-unit
description: Apply when a test, a p-value, or an interval is about to be computed on cells, spots, regions, or technical replicates. Put the independent experimental unit in the design, and name that unit next to the result.
---

# Test the biological unit

The row of the test is the unit that was independently assigned. Cells from one donor, regions from one patient, and time points from one animal are repeated measures on that unit. A random split of one library is one library.

## When to apply

Before `DESeq`, `lmFit`, a rank test, or any p-value. Again when the result is written down: the n in the sentence is the n in the design.

## Why

Repeated measures that are treated as independent make the standard error too small, so the p-value describes the assay. With a handful of units, the smallest possible p-value is fixed by how many ways those units can be relabelled. A p-value below that floor means the test was on the wrong rows.

## Example

Paired samples from the same subject use `~ subject + condition`. For single-cell or spatial data, aggregate raw counts to pseudobulk (one profile per biological unit and cell type) before running differential expression. Several regions from one patient: estimate the within-patient correlation (`duplicateCorrelation` on the patient id) or collapse to one profile per patient and show the call survives. A contrast between subjects uses the covariates that differ between them. When the only replication is a split of one library, report the description and stop before a test.
