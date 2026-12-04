# tstack

tstack is a private skill pack that teaches a coding agent how Tu Hu does bioinformatics analysis and project craft. A principle is one decision rule. A playbook is a whole job, such as single-cell QC, differential expression, or a client report. Version 1 stops at analysis and project craft. Software engineering stays out; later work builds on pstack instead of repeating it.

## Layout

- `principles/<kebab-slug>/SKILL.md` — one lesson. Frontmatter `name`, and a `description` that starts with "Apply when". Body is one short rule, when to apply it, why, and an example.
- `playbooks/<slug>/SKILL.md` — one whole job, from the inputs to an artifact a reader can check.
- `self-check/` — placeholder. The self-check skill comes once lessons exist.
- `CONTRIBUTING.md` — the bar a lesson has to clear.
