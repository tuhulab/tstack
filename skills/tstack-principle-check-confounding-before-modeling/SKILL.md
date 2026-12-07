---
name: tstack-principle-check-confounding-before-modeling
description: Apply when preparing to fit a differential expression, regression, or group-comparison model on samples that span batches, plates, slides, cohorts, or processing dates.
---

# Check confounding before modeling

Cross-tabulate the biological contrast against every technical covariate (`batch`, `plate`, `slide`, `center`, `sex`) and inspect an unsupervised PCA or MDS colored by both biology and batch before fitting a model. When batch is unconfounded with the contrast, include batch in the model design matrix rather than adjusting counts beforehand. When batch is completely confounded with the contrast, stop and flag it—no statistical adjustment can separate the two.

## When to apply

After QC and normalization, before running `DESeq`, `lmFit`, `glmQLFit`, or any cross-group test, and whenever samples are combined across runs or cohorts.

## Why

Batch effects are often larger than biological effects. Correcting a matrix upstream (e.g., ComBat or Harmony) and then testing on the adjusted values distorts degrees of freedom and can fabricate significance or erase signal. If every treated sample sits in batch A and every control sits in batch B, the contrast is unidentifiable; fitting a model anyway reports batch differences as biology.

## Example

Run `table(coldata$condition, coldata$batch)` and inspect the first four PCs colored by `condition` and `batch`. If both conditions appear across batches, fit `~ batch + condition` on raw counts (or `~ donor + condition` for paired designs) and use batch-corrected values only for visualization. If the cross-table is block-diagonal (complete confounding), stop, document the design rank deficiency, and ask the user how to proceed before testing.
