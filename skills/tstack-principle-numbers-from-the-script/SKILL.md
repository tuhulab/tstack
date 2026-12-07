---
name: tstack-principle-numbers-from-the-script
description: Apply when a report, slide, or methods paragraph is about to state a count, a fold, a p-value, or a sample size. Read it from the file the analysis wrote.
---

# Numbers come from the script

A number in a report is a read of an output file. The script that computed it is the source. A number with no generating script is not ready to report.

## When to apply

When writing or editing a report, a slide, a methods paragraph, or a table a reader will quote. Also when a result is copied from an older deck into a new one.

## Why

A typed number has no denominator and no rerun. It stays after the analysis changes, and a reader cannot check it against the table it claims to come from. One unchecked fold is enough to ship a result the data do not contain. A methods sentence that the script does not perform is the same failure.

## Example

The report loads the evidence table at build time (`read_csv` of the summary the DE script wrote, or `json.loads` of the stats output). Counts in the prose are computed in that chunk. A table with no generating script stays out of the deck. After a contrast is recomputed, rebuild the report from the new file.
