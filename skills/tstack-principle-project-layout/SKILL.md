---
name: tstack-principle-project-layout
description: Apply when a project is started, a file is about to be saved somewhere new, or README.md is written or edited.
---

# Use this layout in every project

One tree, the same names every time. Working results use a fixed path and may be overwritten. A report or a frozen artifact is dated or versioned, and the writer refuses to overwrite it.

## Tree

```
├── README.md                      # code-availability note; see the README section
├── .gitignore                     # raw targets, scratch, logs, caches
├── Makefile                       # optional: one target per step, at the fixed paths below
├── CITATION.cff                   # optional
├── LICENSE                        # optional
├── config/
│   ├── params.yaml                # committed parameters and paths; points at the sample sheet
│   └── local.yaml                 # gitignored machine-specific raw data path
├── metadata/
│   ├── samplesheet.csv            # one row per sample
│   └── data_dictionary.csv        # what each column means
├── data/
│   ├── raw/                       # symlinks only, read-only, gitignored
│   ├── external/                  # genomes, annotations, gene sets; large files are symlinks
│   ├── interim/                   # optional, disposable files between steps, fixed path
│   └── processed/                 # optional, analysis-ready objects, fixed path
├── scripts/
│   ├── 01_qc.R                    # numbered steps; the source of a reported number
│   └── 02_normalize.R
├── R/                             # optional: shared functions the scripts call (or src/)
├── notebooks/                     # optional: exploration only; never the source of a reported number
├── workflow/                      # optional: Snakemake or Nextflow; targets are the fixed result paths
├── results/
│   └── 02_de/                     # fixed path for this step; safe to overwrite
│       ├── figures/
│       ├── tables/
│       └── run_manifest.yaml      # date, commit, lockfile hash, input checksums
├── reports/
│   └── 2026-04-02/                # rendered report that leaves the project; refuse to overwrite
├── frozen/
│   └── v1/                        # cited weights, model, or released table; checksum; refuse to overwrite
├── docs/                          # optional: decision log and methods
├── env/
│   ├── environment.yml            # optional conda file
│   └── Dockerfile                 # optional container
├── tests/                         # optional
├── logs/                          # optional, gitignored
└── scratch/                       # optional, gitignored
```

`renv.lock` and `uv.lock` sit at the repository root, where those tools read them. `env/` holds a container file or a conda file when the project uses one.

## README

A README for an analysis repository is a code-availability note. It has four parts and nothing else.

1. One or two sentences on what the analysis is. Name the paper and give the DOI only when they exist.
2. Where the inputs come from. For a restricted deposit, say how to request access, the filenames, and the directory the scripts read. If the record is not public yet, say so and leave the URL blank. Omit `metadata/` when the sample sheet is part of that deposit. Point only at files that are in the repository.
3. The environment restore command and the one command that reruns the analysis. Settings stay in `config/params.yaml`. Point at `INSTALLATION.md` only when install is not the restore command.
4. A footer, after a horizontal rule, in small print:

```
<sub>[@owner](https://github.com/owner) · Contributed by [@contributor](https://github.com/contributor) · Structured with [`tstack`](https://github.com/tuhulab/tstack) · [MIT](LICENSE)</sub>
```

Drop the contributor clause when the owner is the only author. Use the GitHub handle when the account has no display name. Link the license file that is actually committed.

Step tables, model formulas, thresholds, and cohort rules stay in `config/params.yaml` and the scripts.

## Required

`README.md`, `.gitignore`, `config/`, `metadata/` (omit when the README section says so), `data/raw/`, `scripts/` with numbered steps, `results/<step>/` (`figures/`, `tables/`, `run_manifest.yaml`), and the lockfile for the language in use. Add `reports/YYYY-MM-DD/` when a report leaves the project. Add `frozen/vN/` when a weights file, a model, or a table is cited or released.

## Optional

`data/external/` (required once the analysis uses a genome, an annotation, or a gene set), `data/interim/`, `data/processed/`, `R/` or `src/` for shared functions, `notebooks/`, `workflow/`, `docs/`, `env/`, `tests/`, `logs/`, `scratch/`, `Makefile` or `justfile`, `CITATION.cff`, `LICENSE`. A role this tree already names does not get a second directory.

## Names

Lowercase. Snake_case for files and step directories (`01_qc`, `run_manifest.yaml`). No spaces. Dates are `YYYY-MM-DD`. A frozen artifact is `v1`, `v2`, or a date, and that directory is not reused. The extension follows the language (`01_qc.R` or `01_qc.py`).

## When to apply

When creating a project, when adding a script, a table, a figure, or a report to one that already exists, and when writing or editing `README.md`.

## Why

The input, the rerun, and the shipped figure have to be found without guessing. A figure filed with the raw data gets treated as an input. A new directory on every run hides the current path and breaks a workflow that tracks a fixed one. A cited file on that same fixed path can be replaced after a reader has it.

## Example

`scripts/02_de.R` reads the symlink in `data/raw/` and `metadata/samplesheet.csv`. It writes `results/02_de/tables/de.csv` and `results/02_de/run_manifest.yaml`, and the next run may replace both. The report handed to a reader is `reports/2026-04-02/`. Weights a later project will load are `frozen/v1/`, written once.
