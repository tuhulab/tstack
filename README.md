# 🧬 tstack

**Bioinformatics analysis and project craft for coding agents — inspired by [`pstack`](https://github.com/cursor/plugins/tree/main/pstack).**

```bash
git clone https://github.com/tuhulab/tstack.git && cd tstack
make install-antigravity   # or: make install-cursor | make install-claude
```

**Start with three commands:**
- 🧭 **`/tstack-mode`** — routes to a playbook, enforces design preflight, gates "done" on verification
- ✅ **`/tstack-self-check`** — read-only compliance scorecard across all 16 principles
- 🔁 **`/tstack-reflect`** — mines a finished session into durable skill updates

**Playbooks:**
[`new-project`](playbooks/new-project/SKILL.md) &nbsp;·&nbsp; [`hpc-run`](playbooks/hpc-run/SKILL.md) &nbsp;·&nbsp; [`spatial-visium-hd`](playbooks/spatial-visium-hd/SKILL.md) &nbsp;·&nbsp; [`spatial-geomx`](playbooks/spatial-geomx/SKILL.md) &nbsp;·&nbsp; [`evidence-to-report`](playbooks/evidence-to-report/SKILL.md) &nbsp;·&nbsp; [`audit-analysis`](playbooks/audit-analysis/SKILL.md)

**16 principles** (`principles/`):
- **Craft:** [`project-layout`](principles/project-layout/SKILL.md) · [`lock-the-environment`](principles/lock-the-environment/SKILL.md) · [`raw-outside-freeze-deliverables`](principles/raw-outside-freeze-deliverables/SKILL.md) · [`parameters-in-config`](principles/parameters-in-config/SKILL.md) · [`tests-on-a-fixture`](principles/tests-on-a-fixture/SKILL.md) · [`check-the-step-output`](principles/check-the-step-output/SKILL.md) · [`stay-sparse-at-scale`](principles/stay-sparse-at-scale/SKILL.md)
- **Stats:** [`keep-raw-counts`](principles/keep-raw-counts/SKILL.md) · [`qc-thresholds-from-the-data`](principles/qc-thresholds-from-the-data/SKILL.md) · [`validate-the-join`](principles/validate-the-join/SKILL.md) · [`check-confounding-before-modeling`](principles/check-confounding-before-modeling/SKILL.md) · [`test-the-biological-unit`](principles/test-the-biological-unit/SKILL.md) · [`shrink-before-the-fold-cutoff`](principles/shrink-before-the-fold-cutoff/SKILL.md)
- **Report:** [`numbers-from-the-script`](principles/numbers-from-the-script/SKILL.md) · [`claim-register`](principles/claim-register/SKILL.md) · [`inspect-the-rendered-artifact`](principles/inspect-the-rendered-artifact/SKILL.md)

**Pairs with** (not repeated here): [`pstack`](https://github.com/cursor/plugins/tree/main/pstack) (software craft) · [`scientific-agent-skills`](https://github.com/K-Dense-AI/scientific-agent-skills) (Python APIs & DBs) · your local site HPC skill.

**Editing skills?** Edit `principles/`, `playbooks/`, `tstack-mode/`, `self-check/`, or `reflect/`, then run `make sync && make check` to update the portable `skills/` tree (`plugin.json` + `.cursor-plugin/` + `.claude-plugin/`). See [CONTRIBUTING.md](CONTRIBUTING.md).

<sub>Built by [@tuhulab](https://github.com/tuhulab) · 25 skills · Agent Skills & Agent Plugins ready.</sub>
