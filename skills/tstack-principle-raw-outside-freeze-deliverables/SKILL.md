---
name: tstack-principle-raw-outside-freeze-deliverables
description: Apply when raw files are added to a project, a script writes a working result, or a report, model, or table is about to leave the project.
---

# Raw data stays outside, and only a deliverable is frozen

Raw matrices and sequence files are a symlink or a path on a read-only store, and git ignores them. Working tables and figures use a fixed path and may be overwritten. They can be rebuilt from the raw data, the code, and the locked environment. Each run writes a manifest beside those files: the date, the git commit, the lockfile hash, and checksums of the inputs. A file that leaves the project or is cited — a report, a frozen model or weights, a released table — goes in a dated or versioned directory, records its own checksum, and the writer refuses to overwrite it.

## When to apply

When data is attached, when a step saves a table or a figure it will recompute, and when a report or a frozen artifact is handed to a reader.

## Why

A copied raw file can be edited, and then the counts are not from the measurement. A new directory on every run duplicates large objects, hides which path is current, and breaks a workflow that tracks a fixed path. Overwriting a working file is safe only when the manifest says which commit and which inputs made it. A cited file has no second chance: the reader is already holding it.

## Example

`data/raw/matrices` is a symlink, and git ignores it. `scripts/02_de.R` writes `results/02_de/tables/de.csv` and overwrites it on the next run. `results/02_de/run_manifest.yaml` records the date, the commit, the lockfile hash, and the input checksums. `reports/2026-04-02/` and `frozen/v1/` are written once. If either directory exists, the script stops.
