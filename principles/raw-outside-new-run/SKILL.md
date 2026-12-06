---
name: raw-outside-new-run
description: Apply when raw files are added to a project, or a script is about to write a table, a figure, or a fitted object.
---

# Raw data stays outside, and a run writes a new directory

Raw matrices and sequence files are a symlink, or a path on a read-only store. They are not copied into the project. A run writes a new directory, named by a date or a version. It does not replace the previous run's files. A frozen output records a checksum, and later code does not edit that file.

## When to apply

When a project is started, when data is attached, and when a script saves an output a later run could replace.

## Why

A copied raw file can be edited, and then the counts are not from the measurement. An output written on top of the last run leaves nothing to compare, and a tool that clears its output folder deletes the only copy. A frozen file without a checksum can be replaced and still look like the version the report cited.

## Example

`data/matrices` is a symlink to the read-only store, and git ignores the target. A small sample sheet may sit beside the link. The script writes `results/2026-04-02/`. If that directory already exists, the script writes a new one. The frozen weights file stores a checksum, and the next analysis writes a new file.
