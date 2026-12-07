# tstack

*Bioinformatics analysis and project craft for coding agents — inspired by [`pstack`](https://github.com/cursor/plugins/tree/main/pstack).*

`21 skills` · `14 principles` · `4 playbooks` · `Agent Skills` · `Agent Plugins`

A **principle** is one decision rule. A **playbook** is a whole job, from raw inputs to an artifact a reader can verify. `tstack` keeps the agent's statistical judgment, reproducibility craft, and reporting discipline sharp without repeating software engineering or package documentation.

```text
request ──▶ tstack-mode ──▶ playbook ──▶ principles (invariants) ──▶ verification gate
                               │
                ┌──────────────┴──────────────┐
                ▼                             ▼
    scientific-agent-skills           site HPC / pstack
 (Python APIs, assays, DBs)      (cluster ops, software craft)
```

---

## Install

Portable across Antigravity, Cursor, Claude Code, Codex, and any [Agent Plugins](https://agent-plugins.org/) host (`plugin.json` + flat `skills/`).

```bash
git clone https://github.com/tuhulab/tstack.git && cd tstack

make install-antigravity   # symlink repo into ~/.gemini/config/plugins/tstack
make install-cursor        # symlink skills/* into ~/.cursor/skills/
make install-claude        # symlink skills/* into ~/.claude/skills/
```

All exported skills are `tstack-*` namespaced so they coexist cleanly alongside `pstack` and `K-Dense-AI/scientific-agent-skills`.

---

## Usage

Start with `tstack-mode` for any non-trivial analysis task—it routes to the right playbook, loads active principles, and blocks "done" until fixture tests, boundary checks, manifests, or visual inspections pass.

```text
/tstack-mode scaffold a new bulk RNA-seq DE project with renv and config/params.yaml
/tstack-self-check audit this repo against tstack and list the top scientific risks
/tstack-reflect mine this session for durable lessons worth adding to tstack
```

### Entry points & playbooks

| Skill | Role |
|---|---|
| [`tstack-mode`](./tstack-mode/SKILL.md) | Router: picks a playbook, enforces design preflight, gates completion |
| [`self-check`](./self-check/SKILL.md) | Read-only repo scorecard (`PASS` / `FAIL` / `PARTIAL`) across all principles |
| [`reflect`](./reflect/SKILL.md) | Mines a finished session into `Accepted` / `Rejected` / `Backlog` skill edits |
| [`new-project`](./playbooks/new-project/SKILL.md) | Scaffolds layout, lockfiles, config, raw symlinks, manifest helper, fixture test |
| [`hpc-run`](./playbooks/hpc-run/SKILL.md) | 30-second cluster self-discovery, allocation pinning, smoke gates, safe teardown |
| [`evidence-to-report`](./playbooks/evidence-to-report/SKILL.md) | Render-only Quarto/slide build from `results/` + `claim_support.csv` + visual check |
| [`audit-analysis`](./playbooks/audit-analysis/SKILL.md) | Read-only scientific & reproducibility audit with severity-ranked findings |

<details>
<summary><strong>14 principles</strong> — craft (6) · statistics (5) · reporting (3)</summary>

| Group | Principle | Rule |
|---|---|---|
| Craft | [`project-layout`](./principles/project-layout/SKILL.md) | One canonical directory tree across every project |
| Craft | [`lock-the-environment`](./principles/lock-the-environment/SKILL.md) | Commit `renv.lock` (binary `pak`) / `uv.lock`; pin workflow revisions |
| Craft | [`raw-outside-freeze-deliverables`](./principles/raw-outside-freeze-deliverables/SKILL.md) | Symlink read-only raw data; overwrite working steps with a manifest; never overwrite deliverables |
| Craft | [`parameters-in-config`](./principles/parameters-in-config/SKILL.md) | Cutoffs in `config/params.yaml`, machine paths in gitignored `config/local.yaml` |
| Craft | [`tests-on-a-fixture`](./principles/tests-on-a-fixture/SKILL.md) | Fast synthetic fixture tests that never open `data/raw/` |
| Craft | [`check-the-step-output`](./principles/check-the-step-output/SKILL.md) | Assert row counts, aligned unique IDs, no `NA`/`NaN`/`Inf`, and config-driven cutoffs |
| Stats | [`keep-raw-counts`](./principles/keep-raw-counts/SKILL.md) | Preserve unnormalized counts in an explicit slot; pass raw counts to count models |
| Stats | [`validate-the-join`](./principles/validate-the-join/SKILL.md) | Assert cardinality and exact sample order; log ID-mapping drops and duplicates |
| Stats | [`check-confounding-before-modeling`](./principles/check-confounding-before-modeling/SKILL.md) | Cross-tab `batch × condition` and PCA first; model batch in design, flag complete confounding |
| Stats | [`test-the-biological-unit`](./principles/test-the-biological-unit/SKILL.md) | Test the independently assigned unit (block, `duplicateCorrelation`, or raw-count pseudobulk) |
| Stats | [`shrink-before-the-fold-cutoff`](./principles/shrink-before-the-fold-cutoff/SKILL.md) | Gate on `apeglm`-shrunken LFC (or `lfcThreshold` / `limma::treat`); symmetric `< -cutoff` down set |
| Report | [`numbers-from-the-script`](./principles/numbers-from-the-script/SKILL.md) | Every reported number is read from an output file at render time |
| Report | [`claim-register`](./principles/claim-register/SKILL.md) | Every scientific assertion maps to a code-checked row in `claim_support.csv` |
| Report | [`inspect-the-rendered-artifact`](./principles/inspect-the-rendered-artifact/SKILL.md) | Visually inspect rendered figures, PDFs, and slides—clean compile is not proof |

</details>

---

## Companion stack (not shipped here)

`tstack` stays intentionally thin and delegates outside its lane:

- **Software engineering** → [`pstack`](https://github.com/cursor/plugins/tree/main/pstack) (general coding, debugging, refactoring, PR craft)
- **Python tool & database recipes** → [`K-Dense-AI/scientific-agent-skills`](https://github.com/K-Dense-AI/scientific-agent-skills) (`scanpy`, `pydeseq2`, `bulk-rnaseq`, `pathway-enrichment`, `nextflow`, etc.)
- **Site-specific cluster ops** → any local HPC or data-transfer skill installed for your cluster (paired with `playbooks/hpc-run/SKILL.md`)

---

## Authoring & layout

```text
tstack/
├── tstack-mode/        # entry-point router
├── self-check/         # repo compliance scorecard
├── reflect/            # session-to-skill feedback loop
├── principles/         # one decision rule per directory
├── playbooks/          # end-to-end jobs
├── skills/             # generated flat tree (do not edit by hand)
├── scripts/            # sync_harness.py (validator + packager)
├── plugin.json         # Agent Plugins 1.0 manifest (+ .cursor-plugin/, .claude-plugin/)
└── CONTRIBUTING.md     # scientific bar and style rules
```

Edit source files under `principles/`, `playbooks/`, `tstack-mode/`, `self-check/`, or `reflect/`, then sync and verify before committing (CI runs `make check`):

```bash
make sync && make check
```
