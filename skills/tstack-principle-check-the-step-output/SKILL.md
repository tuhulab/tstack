---
name: tstack-principle-check-the-step-output
description: Apply when a step writes a table that a later step or a report will trust.
---

# Check the table at the step boundary

When a step writes `results/<step>/tables/`, an automated check reads that file and asserts its invariants. The number of rows matches the sample sheet, or the gene count matches the input. Sample ids and gene ids are unique and aligned with the metadata. Key columns have no missing or non-finite values (`NA`, `NaN`, `Inf`). A count the report or the next step will quote is computed from that file inside the check. The cutoff in the assertion is the cutoff in `config/params.yaml`. An expected count typed into a test is only for the fixture, whose size the test itself built.

## When to apply

When a step saves a table, and when a report reads one.

## Why

A table can drop a sample, repeat a gene, or leave a key column empty and still be a file the next script opens. A count pasted into the test from an earlier run stays after the table changes. That is a reported number with no source. The test that reads the file fails when the two disagree.

## Example

After `scripts/02_de.R`, the test reads `results/02_de/tables/de.csv` and `metadata/samplesheet.csv`. It asserts one row per gene id, no missing id, and that the number of genes passing the cutoff in `config/params.yaml` equals the count in `results/02_de/tables/summary.csv`. The test contains no cutoff of its own.
