# AIPDLC@DJ

A local sandbox for testing the AI-PDLC skills in Claude Code. Nothing here is a product yet; the repo exists so the skills have somewhere to run.

## Layout

```
AGENTS.md              repo map and the Process block every session follows
CLAUDE.md              imports AGENTS.md so Claude Code loads it
CONTEXT.md             glossary
.github/CODEOWNERS     PRD owner line (login still to be filled in)
.claude/skills/        25 skills, /dj-pdlc-<name>
.claude/skills/references/   documents the skills cite (keep beside the skills)
.claude/agents/        reviewer, security, architecture, performance, accessibility
```

`docs/` folders are not pre-created; each appears when its first artifact lands.

## Start

Open Claude Code in this folder. Type `/` to confirm the `dj-pdlc-*` skills are listed, and `/agents` to see the five reviewers.

- `/dj-pdlc-start` for new work: it sizes the ask and hands off to the right step.
- `/dj-pdlc-catch-up` for "what happened here?".

## The loop

Every step is draft, then review, then approve. The agent and you draft the artifact (intent, brainstorm, PRD, architecture, breakdown, contract, tests, code, ship, maintain). A fresh-context reviewer who did not draft it reads it against the artifact upstream and the constitution, with findings ranked. You then decide: go, change or stop, and the decision is recorded where the artifact lives. Details are in `.claude/skills/references/README.md` and `GOVERNANCE.md`.

## Known gaps

- There is no `makefile` skill, so `make` commands in AGENTS.md are a marked open question and `make` is not installed.
- The tracker is not set up. Skills that file work items in GitHub issues (`breakdown`, `github-tracker`, `implement`, `start`, `review`) stop and say there is no tracker until a GitHub repo exists.
- The skills are sanitized copies, so some reference external material that was removed.
- The product lead's GitHub login in `.github/CODEOWNERS` is an open marker.
