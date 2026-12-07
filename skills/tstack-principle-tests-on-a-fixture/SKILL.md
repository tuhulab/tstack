---
name: tstack-principle-tests-on-a-fixture
description: Apply when adding a test, or before treating a change to an analysis script as ready to run on the study data.
---

# Test the code on a tiny fixture

A test builds a tiny dataset in code, or reads one from `tests/fixtures/`. It does not open `data/raw/`. It finishes in seconds on a machine that does not have the study files. The fixture has the shape the step expects, a handful of samples and genes, and one property the assertion checks.

## When to apply

When adding or changing a script, and before submitting the full data.

## Why

A test that needs the raw store does not run where the edit is made. The broken step is then found after a long job, or not found. A fixture with a known answer checks the code. It does not re-estimate the study.

## Example

The test builds a count matrix of two genes and four rows, two of them from the same sample, runs the aggregation, and asserts one column per sample. Nothing under `tests/` points at `data/raw/`. A downsampled run of the real matrix is a smoke job, and it still needs the raw store.
