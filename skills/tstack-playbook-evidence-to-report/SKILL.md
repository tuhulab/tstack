---
name: tstack-playbook-evidence-to-report
description: Apply when building, updating, or shipping a Quarto report, RMarkdown document, or slide deck from completed analysis outputs.
---

# Build a report strictly from audited evidence

Reports and decks are render-only consumers of `results/<step>/`. Never recompute models inside a report, never paste numbers from memory or an older deck, and never ship a compiled file without visually inspecting the rendered output.

## Steps

### 1. Freeze the evidence inputs and check integrity
- Confirm every upstream step has completed cleanly and written `results/<step>/tables/` and `results/<step>/run_manifest.yaml`.
- Run `check-the-step-output` across every table the report will read. Never pull numbers from `notebooks/`, `scratch/`, or `data/interim/`.
- Verify that every threshold cited in methods or captions matches `config/params.yaml`.

### 2. Build or refresh the claim register
- Apply `claim-register`: run the claim-register script to generate `results/<step>/tables/claim_support.csv` with code-assigned `status` (`supported`, `exploratory`, `unsupported`, `contextual`), exact `metric`, and `sources`.
- If a desired claim lacks a generating script or source table, do not improvise it in prose—either add the upstream evidence script first or drop the claim.

### 3. Draft render-only prose and tables
- Apply `numbers-from-the-script`: load evidence CSVs/JSONs at render time and compute inline counts, fold changes, p-values, and sample sizes in code chunks.
- Match prose strength to `claim_support.status`: state `exploratory` rows as hypothesis-generating, label small-$n$ subgroups as descriptive, and report `unsupported` rows honestly with their numbers.
- Ensure every methods sentence matches what the committed scripts actually run (filters, exclusions, blocking, shrinkage, multiple-testing correction).
- Check that no raw patient identifiers or restricted metadata appear anywhere in tables, text, or embedded plots.

### 4. Verify figures and captions
- Every gene, pathway, or sample argued in prose must be labeled and findable in its companion figure.
- Use a colorblind-safe palette (e.g., Okabe–Ito) whenever color encodes meaning.
- State the exact thresholds, biological $n$ per group, and column/scale definitions in every figure caption; format extreme p-values as `p < 1e-4` (never `p = 0.000`).
- For slide decks, pair with `guide/playbooks/slide-deck/SKILL.md` for Beamer layout, aspect-ratio sizing, methods-section slide register, and mechanical `--check` overflow gating.

### 5. Write to a dated deliverable directory
- Apply `raw-outside-freeze-deliverables`: render into a new `reports/YYYY-MM-DD/` directory and refuse to overwrite an existing dated deliverable.
- Record a short provenance note or checksum manifest inside `reports/YYYY-MM-DD/` tying the deliverable to the git commit, `config_sha256`, and upstream `run_manifest.yaml` files.

### 6. Visually inspect the rendered artifact
- Apply `inspect-the-rendered-artifact`: open the rendered PDF/HTML/PNGs (convert PDF pages to images if inspecting programmatically) at full size.
- Check for overlapping labels, clipped legends or margins, unreadable fonts, broken characters, overflowed tables, and spot-check at least three reported numbers against their source CSVs.
- Re-inspect after any font-size, panel, or data change.

## Done when

- Every number in prose, tables, and slides is read from `results/<step>/` at render time.
- Every biological assertion maps to a row in `claim_support.csv` and matches its computed status.
- The rendered output sits in a fresh `reports/YYYY-MM-DD/` directory with provenance/checksums and passed visual inspection.
