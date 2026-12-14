---
name: tstack-playbook-slide-deck
description: Apply when drafting, structuring, compiling, overflow-checking, or iterating a scientific Quarto Beamer PDF slide deck for internal review or collaborator delivery.
---

# Draft and ship a scientific Quarto PDF slide deck

A scientific slide deck is an audited communication artifact, not an exploratory notebook or a marketing pitch. Separate internal comprehension decks from collaborator briefings, keep one dated folder per revision, write evidence before inference, enforce mechanical overflow checks on every build, and visually inspect every rendered page before sending.

## Steps

### 1. Choose the deck role and folder layout
- Match structure to audience before writing slide one:
  - **Internal comprehension / review deck:** surfaces full diagnostics, sensitivity comparisons, failed checks, and unresolved methodological flags.
  - **Collaborator / decision deck:** opens with context and headline takeaways, carries a tight biological narrative in the main slides, and moves technical validations or sensitivity tables to numbered Supplementary slides (`S1`, `S2`, ...).
- Place every revision in its own dated directory (`presentations/<topic>/<YYYY-MM-DD>_<rev>/`, where `<rev>` is `comprehension`, `collaborator`, `review`, or `deck`) (`raw-outside-freeze-deliverables`). Start a new dated subfolder for each revision rather than overwriting an older delivery or creating sibling `*_revised` clones; treat `archive/` as read-only.
- Gitignore rendered binaries (`*.pdf`, `*.png`, `figures/`) per deck and include a deck-local `README.md` naming the exact upstream results directory, the figure-producer script, and the rebuild command run from inside the deck folder.

### 2. Separate shared theme assets from deck-local overrides
- Keep shared Beamer assets in a single `_slides/` directory (`beamer_header.tex`, `beamer_divs.lua`, starter `template.qmd`, and `build_pdf.sh`). Let a standard theme (such as `metropolis` at `10pt` on `16:9`) handle layout while `beamer_header.tex` defines only project palette, fonts (e.g., Type1 `FiraSans` under `pdflatex`), Unicode declarations (`\DeclareUnicodeCharacter` for `→`, `−`, `×`, `≥`, `≤`, `µ`, `⁺`), and caption environments.
- Keep long-title fixes (`title_compact.tex`) and render timestamps (`build-stamp.tex`, populated at render time and restored to a placeholder on exit) deck-local so editing one deck never breaks older decks.
- In every `.qmd` header, pin `slide-level: 2` (so content between `#` and `##` cannot silently collapse frame boundaries) and `keep-tex: true` (required for automated overflow detection). Always use relative paths for figures and filters—never absolute filesystem paths.

### 3. Generate figures dynamically and match aspect ratio to slide layout
- Produce every figure with a dedicated, reproducible script that reads only finalized on-disk tables and objects (`numbers-from-the-script`); never copy screenshots or stale plots from earlier decks.
- Choose layout by figure aspect ratio rather than shrinking plots below readability:
  - **Wide figures (`> 2:1`):** full-width stacked layout with a concise 2–4 line caption below (`beamer-width` + `beamer-height` with `keepaspectratio`).
  - **Near-square or tall figures (`< 2:1`):** two-column layout (`60%` figure beside `40%` caption) with an explicit `beamer-height` budget.
- When a frame overflows, shorten the caption or split the slide before shrinking the figure—an unreadable figure is worse than an extra slide.
- Set Markdown pipe-table column widths explicitly via proportional separator dashes (`|----------------------|:--------:|:--------:|`) and always give the first column a non-empty header.

### 4. Write in methods-section register (evidence before inference)
- Order every argument as **observation -> inference**; state the measurements first and let the conclusion close the slide or bullet.
- Keep one fact per sentence and one claim per bullet; make headings descriptive index entries rather than dramatic claims.
- Use **bold** only for quantities/denominators and short opening claim labels, and *italics* only for gene symbols and species names.
- Strip intensifiers and defensive framing (*unambiguously*, *non-negotiable*, *strictly*, *textbook*, *prove*, *not cherry-picking*); state exact limits and denominators instead, use one consistent term per concept, and avoid raw shorthand symbols (`→`, `⊥`, `∞`) as English sentence connectives.
- Ensure every biological claim aligns with `claim_support.csv` (`claim-register`) and every cited number matches the exact script output (`numbers-from-the-script`).

### 5. Run mechanical overflow checks and full-page visual inspection
- Remember that `pdflatex` silently clips frames taller than the slide without creating a continuation page or returning a fatal error, and Quarto deletes `.log` files after rendering.
- Always build with a `--check` wrapper (`build_pdf.sh <deck.qmd> --check`) that recompiles the kept `.tex` in a temporary directory, indexes frame titles, and fails (non-zero exit) on any `Overfull \vbox` or `Overfull \hbox` (target: `0 / 0` and minimal continuations).
- Visually inspect every page of the rendered PDF (`inspect-the-rendered-artifact`): verify zero overlapping text, zero clipped or duplicated collected legends, zero unparsed HTML/LaTeX markup tags, readable font sizes, clean table margins, and exact match between plotted numbers and slide prose. Re-inspect after every polish pass.

## Done when

- The deck lives in a fresh dated folder with a reproducible figure script, deck-local `README.md`, and gitignored binaries.
- Prose follows evidence-before-inference register with every number traceable to finalized analysis tables.
- The build passes `0 overfull vbox, 0 overfull hbox` under `--check` and every rendered PDF page passed visual inspection.
