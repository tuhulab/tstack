![tstack — bioinformatics craft for coding agents](guide/assets/banner.jpg)

**Opinionated bioinformatics craft for coding agents.**

Coding agents already know how to write code, yet still struggle with bioinformatics analysis — treating exit code `0` as done. `tstack` is a field guide your agent actually enforces: checking study design, verifying every reported number, and structuring projects for biomedical research. Works with Antigravity, Cursor, and Claude Code.

## Try it

Tell your agent:

```text
Install tstack from https://github.com/tuhulab/tstack
```

Then run [`/tstack-mode`](guide/tstack-mode/SKILL.md):

```text
/tstack-mode [describe your analysis task]
```

Also: [`/tstack-self-check`](guide/self-check/SKILL.md) (read-only audit) · [`/tstack-reflect`](guide/reflect/SKILL.md) (capture session lessons).

<sub>Or via CLI: `npx skills add tuhulab/tstack` · local clone: `make install-antigravity` · `make install-cursor` · `make install-claude`.</sub>

## The guide

Every file works standalone as a concise reference and loads directly as an agent skill.

**8 playbooks** (`guide/playbooks/`) — end-to-end workflows from inputs to verified deliverables:
[`new-project`](guide/playbooks/new-project/SKILL.md) · [`hpc-run`](guide/playbooks/hpc-run/SKILL.md) · [`spatial-visium-hd`](guide/playbooks/spatial-visium-hd/SKILL.md) · [`spatial-geomx`](guide/playbooks/spatial-geomx/SKILL.md) · [`trajectory-analysis`](guide/playbooks/trajectory-analysis/SKILL.md) · [`evidence-to-report`](guide/playbooks/evidence-to-report/SKILL.md) · [`slide-deck`](guide/playbooks/slide-deck/SKILL.md) · [`audit-analysis`](guide/playbooks/audit-analysis/SKILL.md)

**16 principles** (`guide/principles/`) — one decision rule per file, enforced as invariants:
- **Craft:** [`project-layout`](guide/principles/project-layout/SKILL.md) · [`lock-the-environment`](guide/principles/lock-the-environment/SKILL.md) · [`raw-outside-freeze-deliverables`](guide/principles/raw-outside-freeze-deliverables/SKILL.md) · [`parameters-in-config`](guide/principles/parameters-in-config/SKILL.md) · [`tests-on-a-fixture`](guide/principles/tests-on-a-fixture/SKILL.md) · [`check-the-step-output`](guide/principles/check-the-step-output/SKILL.md) · [`stay-sparse-at-scale`](guide/principles/stay-sparse-at-scale/SKILL.md)
- **Stats:** [`keep-raw-counts`](guide/principles/keep-raw-counts/SKILL.md) · [`qc-thresholds-from-the-data`](guide/principles/qc-thresholds-from-the-data/SKILL.md) · [`validate-the-join`](guide/principles/validate-the-join/SKILL.md) · [`check-confounding-before-modeling`](guide/principles/check-confounding-before-modeling/SKILL.md) · [`test-the-biological-unit`](guide/principles/test-the-biological-unit/SKILL.md) · [`shrink-before-the-fold-cutoff`](guide/principles/shrink-before-the-fold-cutoff/SKILL.md)
- **Report:** [`numbers-from-the-script`](guide/principles/numbers-from-the-script/SKILL.md) · [`claim-register`](guide/principles/claim-register/SKILL.md) · [`inspect-the-rendered-artifact`](guide/principles/inspect-the-rendered-artifact/SKILL.md)

## Stack & contributing

- **Pairs with** (not repeated here): [`pstack`](https://github.com/cursor/plugins/tree/main/pstack) (software craft) · [`scientific-agent-skills`](https://github.com/K-Dense-AI/scientific-agent-skills) (Python APIs & DBs) · your local HPC skill.
- **Edit or contribute:** edit source files in `guide/principles/`, `guide/playbooks/`, `guide/tstack-mode/`, `guide/self-check/`, or `guide/reflect/`, then run `make sync && make check` to update `skills/`. See [CONTRIBUTING.md](CONTRIBUTING.md).

---

<sub>Built by [@tuhulab](https://github.com/tuhulab) · Inspired by [`pstack`](https://github.com/cursor/plugins/tree/main/pstack) ([@poteto](https://github.com/poteto)) · 27 skills · Agent Skills & Agent Plugins ready · MIT</sub>
