---
name: tstack-principle-parameters-in-config
description: Apply when a script is about to name a path, a cutoff, a sample list, or a model setting, or when one of those changes.
---

# Paths and thresholds live in config

Paths, thresholds, the sample sheet, and model settings live in `config/params.yaml`. Scripts read that file. A cutoff and an absolute data path stay out of the script. The shared file is committed. The directory where raw data lives on this machine is `config/local.yaml`, which git ignores, and `data/raw/` is a symlink to that path. `results/<step>/run_manifest.yaml` records the date, the git commit, the lockfile hash, the input checksums, and the hash of the config that was used. Changing a threshold is an edit to the config and a rerun. The script is left as it was.

## When to apply

When the project is created, when a script reads data or applies a cutoff, and when a threshold, a path, or the sample list changes.

## Why

A cutoff inside a script changes the analysis in the same diff as the logic, so a later reader cannot see that only the gate moved. An absolute path committed in a script is the wrong file on the next machine. The config hash on the manifest is what ties the table to the settings that produced it.

## Example

`config/params.yaml` sets the adjusted-p cutoff, the absolute fold cutoff, and `samplesheet: metadata/samplesheet.csv`. `config/local.yaml` sets `raw_data` to the directory on this machine and is listed in `.gitignore`. `scripts/02_de.R` reads both and writes `results/02_de/`. The manifest's `config_sha256` is the hash of `config/params.yaml` (not `config/local.yaml`, which varies across machines; raw input identity is already recorded in input checksums). To move the fold cutoff, edit `params.yaml` and rerun.
