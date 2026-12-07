---
name: tstack-principle-claim-register
description: Apply when drafting a scientific report, presentation deck, executive summary, or manuscript section that asserts biological or clinical findings.
---

# Back every scientific claim with a code-checked register

Maintain a machine-readable `claim_support` table (CSV/TSV under `results/<step>/tables/`) where each assertion the report will make is one row: `claim_id`, `claim_text`, `status`, `metric`, and `sources`. Assign `status` (`supported`, `exploratory`, `unsupported`, `contextual`) in code against pre-set thresholds from `config/params.yaml`, never by prose tone. A missing source file fails loudly or marks the claim `unsupported`. Report prose must match the computed status.

## When to apply

Before writing results prose or slide headlines for a report or deliverable, and whenever upstream analysis tables are rerun.

## Why

Prose drifts away from evidence faster than tables do. Without an explicit status gate, an underpowered subgroup ($n = 3$) or a borderline hit gets written up with the same certainty as a replicated finding, or an old headline survives after a reanalysis flips the result. Making claim status a computed output turns scientific honesty into a checkable artifact.

## Example

`scripts/05_claim_register.R` reads `results/02_de/tables/de.csv` and `config/params.yaml`, evaluates each pre-registered biological claim (`status = if (row$padj < params$fdr && abs(row$log2FoldChange) > params$lfc) "supported" else "unsupported"`), and writes `results/05_claims/tables/claim_support.csv`. The Quarto report refuses to state a claim as confirmed unless its row is `supported`; `exploratory` rows are framed as hypothesis-generating, and `unsupported` rows are reported honestly as negative results.
