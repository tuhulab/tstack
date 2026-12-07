# tstack

tstack is a private skill pack that teaches a coding agent how Tu Hu does bioinformatics analysis and project craft. A principle is one decision rule. A playbook is a whole job, such as single-cell QC, differential expression, or a client report. Version 1 stops at analysis and project craft. Software engineering stays out; later work builds on pstack instead of repeating it.

## Layout

- `tstack-mode/SKILL.md` — entry-point router that matches a job to a playbook, loads relevant principles, delegates tool/cluster mechanics to companion skills, and enforces verification gates.
- `principles/<kebab-slug>/SKILL.md` — one lesson. Frontmatter `name`, and a `description` that starts with "Apply when". Body is one short rule, when to apply it, why, and an example.
- `playbooks/<slug>/SKILL.md` — one whole job, from the inputs to an artifact a reader can check.
- `self-check/SKILL.md` — read-only project compliance audit against all active principles.
- `reflect/SKILL.md` — mines a finished session for durable lessons and proposes edits or new skills.
- `skills/` — generated flat Agent Skills tree (`tstack-*` namespaced to avoid collisions with `pstack` and other packs), kept in sync by `python3 scripts/sync_harness.py`.
- `plugin.json`, `.cursor-plugin/plugin.json`, `.claude-plugin/plugin.json` — portable Agent Plugin manifests.
- `CONTRIBUTING.md` — the bar a lesson has to clear.

## Install & packaging

After editing any source skill under `principles/`, `playbooks/`, `tstack-mode/`, `self-check/`, or `reflect/`, regenerate the flat `skills/` tree and verify:

```bash
make sync
make check
```

Local installation into common harnesses:

```bash
make install-antigravity   # symlinks this repo to ~/.gemini/config/plugins/tstack
make install-cursor        # symlinks skills/* into ~/.cursor/skills/
make install-claude        # symlinks skills/* into ~/.claude/skills/
```

The repository also ships standard `plugin.json`, `.cursor-plugin/plugin.json`, and `.claude-plugin/plugin.json` manifests for plugin loaders that consume a Git repo directly.

## Companion skill packs

tstack stays thin on purpose and pairs with external packs instead of repeating them:

- **Software engineering:** `pstack` (Lauren Tan) for general coding, debugging, refactoring, and PR discipline.
- **Python tool and database references:** `K-Dense-AI/scientific-agent-skills` for package APIs, assay recipes, and database queries (`scanpy`, `pydeseq2`, `bulk-rnaseq`, `pathway-enrichment`, `nextflow`, etc.). tstack sits above them as decision rules, R/Bioconductor/Quarto workflows, and verification gates.
- **Cluster infrastructure:** pair `playbooks/hpc-run/SKILL.md` with any local, site-specific HPC or data-transfer skill installed for your cluster.
