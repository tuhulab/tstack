---
name: shrink-before-the-fold-cutoff
description: Apply when a gene list is about to be cut on a fold-change threshold. Shrink the log fold change, then apply the cutoff to that shrunken estimate. The down set is the negative side of the same cutoff.
---

# Shrink before the fold cutoff

A fold-change gate belongs on a shrunken log fold change. For DESeq2, shrink with apeglm before the gate. Up is above the cutoff. Down is below the negative of that cutoff.

## When to apply

When a results table is filtered on adjusted p together with `|log2FoldChange|`, or when a ranked list is handed to enrichment. Set the cutoff and the FDR before looking at which genes survive.

## Why

The maximum-likelihood log fold change of a low-count gene is large because the count is noisy. Gating on it fills the "large effect" list with genes the model does not estimate well. apeglm pulls those estimates toward zero and leaves the large, well-measured effects. The adjusted p from the shrunken fit is the one that matches the column you gate on. The gate itself is a relevance filter on top of the FDR, so say so. A down filter written as "less than the positive cutoff" keeps genes that did not go down.

## Example

`lfcShrink(dds, coef = "condition_treated_vs_control", type = "apeglm")`, then keep genes with adjusted p under the FDR cutoff and shrunken `|log2FoldChange|` above the pre-set bar. Build the down list with `< -cutoff` on that same column. Pass `type` explicitly so the shrinkage method does not follow whatever default the installed package uses.
