---
name: tstack-playbook-new-project
description: Apply when starting a new bioinformatics analysis project or bringing an unorganized analysis repo up to tstack craft standards.
---

# Start a new bioinformatics project

Create a minimal, reproducible project skeleton that enforces `project-layout`, `lock-the-environment`, `raw-outside-freeze-deliverables`, `parameters-in-config`, `tests-on-a-fixture`, and `check-the-step-output` from commit one. Add optional directories only when the analysis actually needs them.

## Steps

### 1. Scaffold the required tree
Create the required structure from `project-layout`:
- `README.md`, following the README section of `project-layout`
- `.gitignore` (ignore `data/raw/`, `config/local.yaml`, `logs/`, `scratch/`, caches, and OS noise)
- `config/params.yaml` (committed analysis parameters, thresholds, `samplesheet: metadata/samplesheet.csv`)
- `config/local.yaml.example` (committed template showing machine-specific keys such as `raw_data: /path/to/readonly/raw`)
- `metadata/samplesheet.csv` and `metadata/data_dictionary.csv`, unless the README section of `project-layout` omits `metadata/`
- `data/raw/` (empty directory or symlink target; never copy raw files into git)
- `scripts/` (numbered steps, e.g., `01_qc.R` or `01_qc.py`, plus an optional runner `00_run_all.*` that enforces step order)
- `results/` (fixed per-step paths: `results/<step>/{figures,tables,run_manifest.yaml}`)
- `tests/` (fast fixture tests that never touch `data/raw/`)

Leave out optional directories (`data/external/`, `data/interim/`, `data/processed/`, `R/` or `src/`, `notebooks/`, `workflow/`, `docs/`, `env/`, `reports/`, `frozen/`) until a step requires them.

### 2. Lock the environment
- **R project:** configure `.Rprofile` to point CRAN/Bioconductor at the Posit Package Manager binary repository for the OS, initialize `renv`, install initial packages with `pak::pkg_install()`, and commit `renv.lock`.
- **Python project:** initialize `pyproject.toml`, pin dependencies with `uv`, and commit `uv.lock`.
- **Mixed or workflow project:** commit both lockfiles at the repository root and place container or conda definitions in `env/`.

### 3. Wire config and raw-data symlinks
- Create local `config/local.yaml` (gitignored) pointing at the read-only raw data store on this machine.
- Symlink raw inputs into `data/raw/` from that store and verify git ignores them (`git status` stays clean).
- Put all initial analysis thresholds (QC bounds, FDR, fold-change cutoff, random seed) in `config/params.yaml`, never hardcoded in scripts.

### 4. Add a `run_manifest.yaml` helper
Add a small shared helper (in `R/` or `src/`) that each step calls at completion to write `results/<step>/run_manifest.yaml` containing:
- run timestamp (ISO 8601)
- `git_commit` (plus dirty flag)
- `lockfile_sha256`
- `config_sha256` (hash of `config/params.yaml` only, not `config/local.yaml`)
- `input_checksums` (SHA-256 of raw inputs and `metadata/samplesheet.csv`)

### 5. Add the first fixture test and boundary check
- Create one tiny synthetic fixture under `tests/` (handful of samples and genes, zero dependency on `data/raw/`).
- Verify that the test runs locally in seconds and checks step-output invariants (row counts, unique aligned IDs, no `NA`/`NaN`/`Inf` in key columns, thresholds read from `config/params.yaml`).

### 6. Commit the clean baseline
Verify `.gitignore` excludes raw data, `config/local.yaml`, and caches, then make the initial scaffold commit before starting exploratory or production analysis.

## Done when

- `git status` is clean and no raw data or local machine paths are tracked.
- The environment restores cleanly from the committed lockfile (`renv::restore()` or `uv sync`).
- `tests/` passes without access to `data/raw/`.
- `README.md` follows the README section of `project-layout`.
