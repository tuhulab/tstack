---
name: tstack-principle-inspect-the-rendered-artifact
description: Apply when a figure, Quarto report, RMarkdown document, or slide deck has been rendered and is about to be treated as done.
---

# Inspect the rendered figure or report visually

A clean compile is not verification. Render every figure, PDF, HTML report, or slide deck to its final format and visually inspect the rendered output before declaring done. Check for overlapping labels, clipped legends or margins, duplicated or mismatched collected legends across multi-panel figures, unparsed markup tags (`<i>`, `<span>`, raw LaTeX/markdown), unreadable font sizes, broken unicode/tofu boxes, `p = 0.000` formatting, colorblind-safe encoding, and prose-to-figure concordance (every gene or sample named in prose is labeled and findable in its companion figure).

## When to apply

After any figure script finishes, after any Quarto/LaTeX/slide build, and again after every font-size, layout, or data change.

## Why

Plotting and typesetting engines succeed silently while producing unreadable artifacts: overlapping volcano labels, legends clipped off the canvas or duplicated across facets, raw HTML/markdown tags printed literally after a theme override, tables overflowing a slide frame, or p-values rounded down to `0.000`. Checking only exit code 0 ships broken visuals and undermines trust in the underlying analysis.

## Example

After rendering `reports/2026-04-02/report.pdf` or `results/03_plots/figures/volcano.png`, open the actual image or rendered PDF pages (convert PDF pages to PNG if needed) and inspect them at full size. Confirm: no colliding text, legible axis titles and legends, colorblind-safe palette (e.g., Okabe–Ito) when color carries meaning, exact threshold and $n$ stated in the caption, `p < 1e-4` instead of `p = 0.000`, and every gene argued in the adjacent text is labeled on the plot.
