---
name: tstack-playbook-trajectory-analysis
description: Apply when running single-cell or spatial pseudotime, trajectory inference, gene kinetic waves, or transcription-factor cascade modeling, or testing whether adding or splitting cell compartments alters a trajectory.
---

# Run validated trajectory and pseudotime analysis

A trajectory is a hypothesis about biological continuity, not an unconditional output of a graph algorithm. Curate pure lineage inputs, respect disconnected partitions, gate downstream gene kinetics and TF regulons behind five quantitative validation checks, and stop whenever a lineage fails topology, stability, or confounding checks.

## Steps

### 1. Define the biological manifold and run lineage-aware purity QC
- Select compartments from a stated developmental or lineage hypothesis; never pool unrelated embryonic origins into a single forced trajectory without testing whether they actually connect.
- Verify curated input barcodes and subtype labels against the parent object (`validate-the-join`) and keep raw counts intact (`keep-raw-counts`).
- Remove ambient or cross-compartment contaminants (for example, erythrocyte/hemoglobin or adjacent-tissue spillover) using lineage-aware module scoring (`pmax` across pan-compartment and per-lineage programs) paired with an explicit raw-UMI floor (`qc-thresholds-from-the-data`). Log retention per fine subtype, not only globally.
- Re-embed cleanly on the filtered subset (fresh normalization excluding contaminant/HB/mitochondrial/ribosomal genes from HVGs, PCA, sample/batch integration, and UMAP) rather than reusing coordinates computed on the whole tissue atlas.

### 2. Test partition connectivity before fitting pseudotime
- Fit the principal graph with partitioning enabled (`use_partition = TRUE`); never force a single continuous pseudotime across disconnected partitions.
- When a pooled manifold shatters along organ or lineage boundaries, split and re-embed each biological lineage independently rather than stitching disconnected islands with an artificial bridge.
- In spatial datasets, when a subtype unexpectedly detaches from its annotated lineage, inspect its physical tissue coordinates, cross-subtype nearest-neighbor spatial adjacency, and differential expression before interpreting the detachment as biology—it frequently exposes an upstream cell-type mislabeling.

### 3. Root biologically and enforce five Go/Stop validation gates
Choose the trajectory root from an explicit biological prior (canonical progenitor/stem module, cycling state, or earliest developmental stage) recorded in `config/params.yaml` (`parameters-in-config`), and verify all five gates before running downstream kinetics or TF modeling:

1. **Connectivity:** The modeled lineage forms a single connected partition (near-100% finite pseudotime).
2. **Root stability:** Pseudotime correlates tightly (for example, Spearman $\rho \ge 0.90$) across at least two alternative plausible roots (such as an independent potency peak, a marker-ablated root, or an alternate progenitor subset).
3. **Independent direction check:** Ordering agrees monotonically with orthogonal biological signals—independent potency scores declining, progenitor markers falling, mature markers rising, or developmental stage advancing where unconfounded.
4. **Confounding check:** Pseudotime is not driven by library/UMI depth (`nCount_RNA`/`nFeature_RNA`), single-donor dominance, or slide/sample batch (`check-confounding-before-modeling`). When each developmental stage has only one donor, treat stage and sample as inseparable and interpret pseudotime as a within-lineage state coordinate.
5. **Embedding sensitivity (2D vs. high-D and baseline concordance):** Cross-check 2D UMAP graph pseudotime against high-dimensional trajectory inference (such as Slingshot on integrated PCs or latent space). When testing whether to add a compartment to an existing baseline trajectory, compute cell-level and subtype-median concordance against the baseline on shared clean cells to separate genuine biological shifts from 2D UMAP layout detours.

**Stop rule:** If a lineage fails connectivity, root stability, donor balance, or high-D concordance, stop at this step and report the failure as a scientific finding. Do not run gene kinetic waves or TF cascades on an unvalidated pseudotime.

### 4. Model trajectory genes and kinetic waves with a contaminant audit
- Test gene variation along the validated principal graph (for example, graph Moran's I checked across two neighborhood scales `k` for robustness) and save full ranked tables (`check-the-step-output`).
- Audit top trajectory genes for residual ambient/hemoglobin or physical boundary-contact spillover (log the rank of contaminant markers explicitly). Label boundary-contact waves transparently rather than interpreting adjacent-stroma ECM spillover as cell-autonomous transition.
- Group top trajectory genes into ordered kinetic waves along normalized pseudotime using reproducible seeds.

### 5. Infer transcription-factor cascades against a shape null
- Score TF regulon activity across ordered pseudotime bins (for example, ULM/CollecTRI on normalized expression) rather than relying on raw TF mRNA counts alone.
- Calibrate monotonic bin-level correlations against a permutation shape null (for example, 1,000 permutations of bin order) so smooth trends along small bin counts are not overstated.
- Report non-monotonic mid-trajectory regulators (transient intermediate peaks) explicitly rather than filtering solely on linear or monotonic correlation.

### 6. Project onto tissue and freeze provenance
- For spatial data, map pseudotime and subtypes onto physical coordinates in every section (both full-section context and zoomed organ views) to confirm anatomical gradients and consistency across donors.
- Keep new sensitivity analyses or compartment additions in separate dated output directories so the baseline trajectory remains intact (`raw-outside-freeze-deliverables`), write `results/<step>/run_manifest.yaml`, and inspect all summary plots visually (`inspect-the-rendered-artifact`).

## Done when

- Purity retention per fine subtype, partition structure, and all five Go/Stop gates are logged on disk for every tested lineage.
- Failed lineages were stopped cleanly rather than pushed into downstream kinetics/TF modeling.
- Validated lineages pass 2D vs. high-D cross-checks, contaminant-rank audits, permutation-calibrated TF trends, and spatial/visual inspection with reproducible provenance.
