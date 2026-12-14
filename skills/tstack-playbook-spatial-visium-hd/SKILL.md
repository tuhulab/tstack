---
name: tstack-playbook-spatial-visium-hd
description: Apply when analyzing 10x Visium HD binned or cell-segmented spatial transcriptomics data from raw Space Ranger outputs through QC, spatial domains, and condition comparisons.
---

# Analyze Visium HD spatial transcriptomics

Visium HD resolves expression on dense 2–16 µm capture grids (or segmented cells), not droplets. Respect bin-level semantics, keep matrices sparse at HD scale, verify tissue registration on histology early, and never test individual bins as biological replicates.

## Steps

### 1. Lock bin resolution and paths in config
- Set the target resolution (`2um`, `8um`, `16um`, or segmented cells), QC conventions (`mad_k`, neighbor connectivity), and sample sheet path in `config/params.yaml` (`parameters-in-config`).
- When comparing resolutions (e.g., 8 µm vs. 16 µm), keep them in separate fixed output paths (`results/01_qc_8um/`, `results/01_qc_16um/`) rather than overwriting one resolution with another.

### 2. Load raw counts sparsely and verify histology registration
- Read `binned_outputs/square_0XXum/` counts, `tissue_positions.parquet`, and `scalefactors_json.json` from symlinked read-only `data/raw/` (`raw-outside-freeze-deliverables`).
- Preserve raw integer counts in an explicit slot (`keep-raw-counts`) and keep the count matrix sparse (`stay-sparse-at-scale`); never call `.toarray()` or `as.matrix()`.
- Immediately plot raw total UMIs overlaid on the H&E image in physical µm coordinates to verify orientation, scale factor, and tissue alignment before running any QC or modeling (`inspect-the-rendered-artifact`).

### 3. Run per-bin, data-driven QC (not droplet QC)
- Do not apply droplet assumptions (empty-droplet barcode models or doublet callers) blindly to square bins; bin-level capture sits on tissue, tissue holes, or empty glass.
- Apply `qc-thresholds-from-the-data` per slide/section:
  1. Separate tissue bins from empty-glass/ambient background using the bin-rank knee (log-rank vs. log-UMI curve).
  2. Compute per-bin sparse QC metrics (total UMIs, detected genes, mitochondrial/ribosomal/coding fractions, feature-vs-UMI residuals) and flag outliers with robust `median ± k·MAD` bounds.
  3. Apply morphological spatial cleanup on the bin grid to remove isolated stray bins outside tissue.
- Annotate per-stage flags in place (`rank_pass`, `pass_mito`, `pass_residual`, `spatial_pass`, `qc_pass`), record derived thresholds and bin retention per slide and condition, and visually inspect spatial QC maps (kept vs. removed bins on tissue) before subsetting.

### 4. Define domains or niches and validate against histology
- Build anatomical domains, cell-type labels, or spatial neighborhoods (on binned or segmented-cell data) using reproducible seeds recorded in `config/params.yaml`.
- Overlay inferred domains and canonical lineage markers directly onto the H&E histology image to confirm anatomical plausibility; check whether any putative domain is driven by library depth, slide batch, or tissue edge artifacts (`check-confounding-before-modeling`).
- Compute cross-subtype spatial nearest-neighbor adjacency alongside differential expression to catch transcriptionally similar but anatomically mislabeled cell types (for example, surface/edge cells annotated as an internal-organ basal layer) before downstream modeling.
- Account for physical boundary-contact spillover in segmented cells (such as trace basement-membrane ECM transcripts in adjacent basal cells) by excluding ubiquitous boundary markers from strict cross-compartment contamination filters and flagging contact-driven gene waves rather than over-interpreting them as cell-autonomous transitions.
- If calling cell–cell communication or ligand–receptor enrichment, verify spatial co-localization and specificity across neighboring cell types rather than reporting ubiquitous ligands as specific hits.

### 5. Aggregate to the biological unit for condition DE
- Never test bin-vs-bin across conditions as independent replicates (`test-the-biological-unit`).
- Sum raw counts from `layers["counts"]` / `assays$counts` (`keep-raw-counts`) into pseudobulk profiles per biological unit (patient/animal/specimen) and domain or cell type.
- Check `slide × condition` and `batch × condition` confounding (`check-confounding-before-modeling`), fit with explicit shrinkage or threshold testing (`shrink-before-the-fold-cutoff`), and run enrichment against the expressed gene universe.

### 6. Verify outputs and write manifests
- Run `tests-on-a-fixture` on small synthetic spatial grids before full-slide runs, and `check-the-step-output` on every written table (`results/<step>/tables/`).
- Write `results/<step>/run_manifest.yaml` recording commit, lockfile hash, `config_sha256` (`params.yaml`), input checksums, bin size, and derived per-slide QC thresholds.

## Done when

- Histology registration and spatial QC maps were visually inspected on every slide.
- All QC steps stayed sparse, annotated flags in place, and logged per-slide attrition without differential attrition surprises.
- Condition-level tests ran on biological-unit pseudobulk (not individual bins), and boundary checks + `run_manifest.yaml` passed.
