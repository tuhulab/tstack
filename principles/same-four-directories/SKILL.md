---
name: same-four-directories
description: Apply when a project is started, or a file is about to be saved somewhere new.
---

# Use the same four directories in every project

`data/` holds links to raw input, and the small sheets that describe them. `results/` holds intermediates, one subdirectory per run. `scripts/` holds the code. `reports/` holds the figures, tables, and the report. The next project uses these four names. A figure does not go in `data/`. A notebook does not go at the repository root.

## When to apply

When creating a project, and when adding a script, a table, or a figure to one that already exists.

## Why

The input, the rerun, and the shipped figure have to be found without guessing. A figure filed with the raw data gets treated as an input. A notebook at the root writes its table beside the counts, and the next run replaces one or the other.

## Example

The script is `scripts/de.R`. It reads the symlink in `data/` and writes `results/<run>/de.csv`. The report in `reports/` reads that file. The following project uses the same four names.
