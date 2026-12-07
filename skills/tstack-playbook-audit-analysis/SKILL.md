---
name: tstack-playbook-audit-analysis
description: Apply when asked to review, critique, verify, or sanity-check an existing bioinformatics repository, notebook, manuscript, or slide deck without modifying it.
---

# Audit an analysis for scientific and craft defects

Run a read-only audit of the code, outputs, and narrative. Do not edit files or rerun models unless the user asks for fixes afterward. Every finding must cite exact file paths, line ranges, and the concrete failure mode.

## Steps

### 1. Map the claim-to-code chain
- Read `README.md`, `AGENTS.md`/`CLAUDE.md`, `config/`, `metadata/`, `scripts/`, and the target report or slide deck.
- Trace which script generates each table and figure cited in the deliverable. Flag any table, figure, or number that has no generating script or comes from an exploratory notebook.

### 2. Audit experimental design and statistical validity
Check each modeling step against core statistical invariants:
- **Biological unit (`test-the-biological-unit`):** Are cells, spots, regions, time points, or technical splits being tested as independent replicates? Does the reported $n$ match the design $n$, and is any p-value below the permutation floor for that $n$?
- **Confounding (`check-confounding-before-modeling`):** Is batch/plate/slide confounded with condition? Were batch-corrected matrices fed into DE instead of raw counts with batch in the design?
- **Raw counts (`keep-raw-counts`):** Were normalized, log-transformed, or TPM/CPM values passed to count-based models or pseudobulk?
- **Fold shrinkage and signs (`shrink-before-the-fold-cutoff`):** Were fold cutoffs applied to unshrunk MLE estimates, was shrinkage method left implicit, or is a down-regulated filter mis-signed (e.g., `< cutoff` instead of `< -cutoff`)?
- **Enrichment and leakage:** Does ORA use the tested/expressed gene universe (not the whole genome)? For ML or scoring models, did data splits leak across donors, patients, or cohorts, or fit preprocessing outside training folds?

### 3. Audit data integrity and joins
- **Joins and IDs (`validate-the-join`):** Are sample IDs verified in exact order against the count matrix? Could many-to-many joins or unlogged gene-ID mappings silently drop or duplicate rows?
- **Boundary invariants (`check-the-step-output`):** Are `NA`/`NaN`/`Inf`, duplicate IDs, dropped samples, or drifted cutoffs caught between steps?

### 4. Audit reproducibility and craft
- **Environment (`lock-the-environment`):** Are lockfiles (`renv.lock`, `uv.lock`) and workflow revisions pinned?
- **Config and raw data (`parameters-in-config`, `raw-outside-freeze-deliverables`):** Are raw inputs kept read-only and out of git? Are thresholds and machine paths separated from scripts? Do outputs have manifests or checksums?
- **Tests (`tests-on-a-fixture`):** Can tests run locally without mounting raw data?

### 5. Audit report and figure concordance
- **Numbers and methods (`numbers-from-the-script`, `claim-register`):** Spot-check reported counts, fold changes, and p-values against the actual output tables. Check that written methods match the code (e.g., whether outliers were actually dropped vs. imputed).
- **Visual inspection (`inspect-the-rendered-artifact`):** If rendered figures or PDFs exist, check for label collisions, clipped legends, `p = 0.000`, missing prose-cited genes, and overstated claims on small-$n$ or negative results.

### 6. Produce a severity-ranked findings report
Group findings into four tiers, citing exact file paths and line numbers for every item:
- **Critical (invalidates conclusion):** wrong biological unit, confounded design, scrambled sample join, fabricated/wrong reported numbers, normalized counts in NB model, train/test donor leakage.
- **Major (changes results or blocks reproducibility):** unshrunk fold gates, wrong enrichment universe, missing lockfile, undocumented exclusions, methods–code mismatch.
- **Minor (craft or presentation):** hardcoded thresholds in scripts, missing fixture tests, visual clipping or `p = 0.000`.
- **Verified clean:** briefly list the checks that passed so the reader knows what was actually audited.

## Done when

- No project files were modified (read-only audit).
- Every finding cites exact file paths/lines, names the failure mode, and gives a concrete fix.
- Spot-checks verified reported numbers against the underlying output files, and passed checks are stated explicitly.
