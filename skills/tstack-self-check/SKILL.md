---
name: tstack-self-check
description: Apply when verifying whether a bioinformatics project complies with tstack principles before a milestone, handoff, PR, or report release.
---

# Self-check a project against tstack

Audit the current repository against every principle in `tstack/guide/principles/` and return a concise, evidence-backed pass/fail table. Read-only by default: report concrete gaps with file paths and line numbers, and apply fixes only when the user asks.

## Steps

### 1. Inventory the project and active principles
- Inspect the repository tree, `README.md`, `.gitignore`, `config/`, `metadata/`, `scripts/`, `results/`, `reports/`, `frozen/`, `tests/`, and lockfiles (`renv.lock`, `uv.lock`, `env/`).
- Check every principle under `guide/principles/*/SKILL.md` (so newly added principles are always included).

### 2. Evaluate each category with concrete evidence

**Project craft and reproducibility**
- `project-layout`: required directories exist, snake_case naming, no duplicate roles.
- `lock-the-environment`: `renv.lock` (with Posit Package Manager binaries + `pak` in `.Rprofile`/setup) and/or `uv.lock` committed; workflow revisions pinned.
- `raw-outside-freeze-deliverables`: `data/raw/` is symlinked/external and gitignored; working results sit at fixed `results/<step>/` paths with `run_manifest.yaml`; shipped `reports/YYYY-MM-DD/` and `frozen/vN/` directories refuse overwrite and record checksums.
- `parameters-in-config`: thresholds, paths, and sample sheet live in `config/params.yaml`; machine-specific raw paths stay in gitignored `config/local.yaml`; `run_manifest.yaml` hashes `config/params.yaml` only.
- `tests-on-a-fixture`: `tests/` builds or reads tiny synthetic fixtures and passes without `data/raw/`.
- `check-the-step-output`: automated checks assert row counts, unique aligned IDs, no `NA`/`NaN`/`Inf` in key columns, and read cutoffs from `config/params.yaml` rather than hardcoding stale expected counts.

**Statistical and data rigor**
- `keep-raw-counts`: raw unnormalized counts are preserved in an explicit slot and passed to count-based models and pseudobulk.
- `stay-sparse-at-scale`: large single-cell or high-resolution spatial matrices stay sparse (no `.toarray()` / `as.matrix()` on full objects; sparse reductions use float64 accumulators).
- `qc-thresholds-from-the-data`: QC bounds derive per sample from the data (knee, MAD, or negative-probe LOQ), flags are annotated in place before subsetting, and differential attrition across conditions is checked.
- `validate-the-join`: sample-matrix column alignment is asserted (`identical`), join cardinality is checked, and gene-ID mapping losses/duplicates are logged.
- `check-confounding-before-modeling`: `batch × condition` cross-tabs and PCA/MDS checks precede DE; batch sits in the design matrix rather than adjusting counts upstream; complete confounding is flagged.
- `test-the-biological-unit`: model rows match the independently assigned experimental unit (paired blocking, `duplicateCorrelation`, or raw-count pseudobulk); reported $n$ matches design $n$.
- `shrink-before-the-fold-cutoff`: fold-change cutoffs act on shrunken LFC (`apeglm` passed explicitly) or direct threshold tests (`lfcThreshold` / `limma::treat()`); down sets use `< -cutoff`.

**Evidence and reporting**
- `numbers-from-the-script`: every number in reports, tables, and slides is loaded from `results/<step>/` at render time; methods prose matches actual script behavior.
- `claim-register`: scientific claims map to code-checked rows in `claim_support.csv`, and prose tone matches computed `status`.
- `inspect-the-rendered-artifact`: rendered figures/PDFs/decks exist and were visually checked for label collisions, clipping, `p = 0.000`, colorblind safety, and prose-to-figure concordance.

### 3. Output a structured compliance scorecard
For each principle, report:
- **Status:** `PASS`, `FAIL`, `PARTIAL`, or `N/A` (with one-line reason if `N/A`)
- **Evidence:** exact file path(s) and line range(s) inspected
- **Fix (for `FAIL`/`PARTIAL`):** smallest concrete action to reach `PASS`

End with the top 3 highest-impact fixes ordered by scientific risk first (statistical validity and wrong numbers before layout polish).

## Done when

- Every principle in `guide/principles/*/SKILL.md` has an explicit status backed by inspected files (no guessed passes).
- No repository files were modified unless the user requested fixes.
