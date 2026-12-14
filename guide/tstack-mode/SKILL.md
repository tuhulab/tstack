---
name: tstack-mode
description: Apply when starting a non-trivial bioinformatics analysis, pipeline, report, or review task and you want tstack to route the workflow, enforce scientific principles, and verify outputs before declaring done.
---

# tstack-mode

Entry-point orchestrator for rigorous bioinformatics work. Classify the job, pick the right playbook, load the relevant principles, delegate package/cluster mechanics to companion skills when available, and refuse to declare done until the verification gates pass.

## 1. Route the request

Match the task to a playbook first:

| Request | Playbook / Skill |
|---|---|
| Start a new analysis repo or reorganize an existing one | `guide/playbooks/new-project/SKILL.md` |
| Run heavy jobs, workflows, or transfers on HPC / cloud | `guide/playbooks/hpc-run/SKILL.md` |
| Analyze 10x Visium HD spatial transcriptomics data | `guide/playbooks/spatial-visium-hd/SKILL.md` |
| Analyze NanoString GeoMx DSP spatial data | `guide/playbooks/spatial-geomx/SKILL.md` |
| Run single-cell or spatial trajectory / pseudotime analysis | `guide/playbooks/trajectory-analysis/SKILL.md` |
| Build or update a Quarto report, manuscript tables, or evidence summary | `guide/playbooks/evidence-to-report/SKILL.md` |
| Draft, compile, and verify a scientific Quarto Beamer PDF slide deck | `guide/playbooks/slide-deck/SKILL.md` |
| Review or critique an existing repo, notebook, or deck (read-only) | `guide/playbooks/audit-analysis/SKILL.md` |
| Check project compliance against all tstack rules | `guide/self-check/SKILL.md` |
| Capture durable lessons from a finished session | `guide/reflect/SKILL.md` |
| General analysis step (QC, DE, enrichment, spatial, modeling) | Follow Steps 2–4 below directly |

**Companion delegation (do not reinvent the wheel):**
- **Python packages, assays, databases:** defer API/library recipes to `K-Dense-AI/scientific-agent-skills` when installed (`scanpy`, `anndata`, `scvi-tools`, `pydeseq2`, `bulk-rnaseq`, `pathway-enrichment`, `nextflow`, `database-lookup`, etc.), while keeping `tstack` principles in force as invariants.
- **Cluster specifics:** pair `guide/playbooks/hpc-run/SKILL.md` with any locally installed site-specific HPC or transfer skill.
- **General software engineering:** defer pure coding, refactoring, and PR craft to `pstack`.

## 2. Preflight before writing analysis code

Before touching models or heavy compute:
1. Read `README.md`, `AGENTS.md`/`CLAUDE.md`, `config/params.yaml`, and `metadata/samplesheet.csv` (never rediscover project gotchas).
2. Confirm the **estimand**, **biological unit**, **confounders/batch structure**, and **data privacy posture** (pseudonymized IDs only; raw data stays outside git).
3. If a major analytical or study-design choice is ambiguous (contrast definition, blocking vs. exclusion, QC outlier handling, confounded batch), present 2–3 options with trade-offs and **ask the user**—do not silently pick for the domain expert.

## 3. Apply principles as active invariants

Load and enforce every principle relevant to the current step:
- **Setup & data:** `project-layout`, `lock-the-environment`, `raw-outside-freeze-deliverables`, `parameters-in-config`, `keep-raw-counts`, `stay-sparse-at-scale`, `validate-the-join`, `qc-thresholds-from-the-data`
- **Modeling & inference:** `check-confounding-before-modeling`, `test-the-biological-unit`, `shrink-before-the-fold-cutoff`
- **Testing & step boundaries:** `tests-on-a-fixture`, `check-the-step-output`
- **Reporting & delivery:** `numbers-from-the-script`, `claim-register`, `inspect-the-rendered-artifact`

## 4. Verification gate (required before declaring done)

Never declare an analysis task complete on exit code 0 or a clean compile alone. Before finishing, prove the applicable gates passed:
- **Code changed:** fixture tests (`tests-on-a-fixture`) pass without accessing `data/raw/`.
- **Step output written:** boundary assertions (`check-the-step-output`) pass and `results/<step>/run_manifest.yaml` is written with commit, lockfile hash, `config_sha256` (`params.yaml`), and input checksums.
- **Report or figure built:** numbers come from `results/<step>/`, claims match `claim_support.csv`, output sits in a dated `reports/YYYY-MM-DD/` directory, and the rendered file was visually inspected (`inspect-the-rendered-artifact`).
- **HPC job finished:** outputs verified on persistent storage and idle interactive allocations stopped.

When a session uncovers a new recurring scientific or craft pitfall not yet covered by `tstack`, run `guide/reflect/SKILL.md` to distill it into a candidate skill edit.
