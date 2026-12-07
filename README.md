# tstack

tstack is a private skill pack that teaches a coding agent how Tu Hu does bioinformatics analysis and project craft. A principle is one decision rule. A playbook is a whole job, such as single-cell QC, differential expression, or a client report. Version 1 stops at analysis and project craft. Software engineering stays out; later work builds on pstack instead of repeating it.

## Layout

- `tstack-mode/SKILL.md` — entry-point router that matches a job to a playbook, loads relevant principles, delegates tool/cluster mechanics to companion skills, and enforces verification gates.
- `principles/<kebab-slug>/SKILL.md` — one lesson. Frontmatter `name`, and a `description` that starts with "Apply when". Body is one short rule, when to apply it, why, and an example.
- `playbooks/<slug>/SKILL.md` — one whole job, from the inputs to an artifact a reader can check.
- `self-check/SKILL.md` — read-only project compliance audit against all active principles.
- `CONTRIBUTING.md` — the bar a lesson has to clear.

## Companion skill packs

tstack stays thin on purpose and pairs with external packs instead of repeating them:

- **Software engineering:** `pstack` (Lauren Tan) for general coding, debugging, refactoring, and PR discipline.
- **Python tool and database references:** `K-Dense-AI/scientific-agent-skills` for package APIs, assay recipes, and database queries (`scanpy`, `pydeseq2`, `bulk-rnaseq`, `pathway-enrichment`, `nextflow`, etc.). tstack sits above them as decision rules, R/Bioconductor/Quarto workflows, and verification gates.
- **Cluster infrastructure:** pair `playbooks/hpc-run/SKILL.md` with any local, site-specific HPC or data-transfer skill installed for your cluster.
