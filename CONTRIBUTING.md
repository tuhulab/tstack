# Contributing a lesson

One lesson per pull request. A lesson is one file:

- `principles/<kebab-slug>/SKILL.md` for a single rule
- `playbooks/<slug>/SKILL.md` for a whole job

## Shape

```yaml
---
name: kebab-slug
description: Apply when ...
---
```

The description starts with "Apply when". The body is one short rule, when to apply it, why, and one example. Direct. No filler. Say the decision the agent should make.

A playbook is the same voice, longer only because the job has steps. Each step is a decision, not a tour of a tool.

## The bar

A pattern becomes a principle only if both are true:

1. It shows up in at least two of Tu's analysis repos.
2. It holds up scientifically. Doing it often is not enough.

Do not copy a habit because Tu did it. If the habit is weak or wrong and it recurs, write an "avoid" lesson and name the failure mode.

A repo that belongs to a collaborator is not evidence. Say so and leave it out.

## What the skill text may contain

Generalize. The `SKILL.md` has no client names, organisation names, project names, sample or data descriptions, results, or anything from SSI. Those specifics stay in the pull request description, as links into the private repos.

## Pull request description

- **Evidence.** Permalinks (commit SHA, with `#L` line ranges) to the exact files and lines in at least two seed repos.
- **Why it matters scientifically.**
- **Counter-example,** if one exists: a place in the seeds where the lesson was broken, and what that cost or risked.
