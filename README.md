# seif-skills

A collection of Claude Code skills. Each skill lives in `skills/<name>/` with a `SKILL.md` entry point.

| Skill | What it does |
|---|---|
| `debugger` | Hypothesis-driven debugging workflow using read-only investigation scripts. |
| `grill-me` | Grilling session that stress-tests a plan against your project's domain model and updates CONTEXT.md / ADRs inline. |
| `microworld` | Builds an interactive "micro world" so you can understand a diff, feature, or plan by playing with it instead of reading it. |
| `explain-diff` | Produces a rich, interactive HTML explanation of a code change, diff, branch, or PR. |
| `plan` | Controlled technical writing (CTE, ASD-STE100, Google style, Diátaxis) for precise, translatable docs. |
| `delegate-to-devin` | Delegates a set of Linear tickets to a lead Devin bot in Slack: one post and one thread for each ticket, one PR each, QA at each head. |
| `world-class-designer` | Takes a brief to the level of a top design studio: questions, broad ideas, a board that a fresh critic scores each round until 9/10, then a fal.ai film that scrubs on scroll. |

## Install

Copy any skill folder into your user-level skills directory:

```sh
cp -R skills/<name> ~/.claude/skills/
```

or into a project's `.claude/skills/` to scope it to that repo.
