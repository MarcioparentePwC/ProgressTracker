> Sanitized source. Identifying attribution, source locations and historical commentary were removed where present. Generic workflow guidance is retained.
> Source reference: `ai-pdlc/dj-pdlc-architecture/references/stage-plan.md`. Original SHA-256: `1e2f01845fdd48a9fd82bff14dec92df8c7560571025b25e65adb4d55c9aa5be`.

# Plan

Ideas stop waiting for someone to write them up, and good practice is
applied while artifacts are written, not discovered in review weeks
later. Steps: intent, brainstorm, prd, architecture, breakdown (the
pipeline table in README.md says who looks at each).

## What changes

Anything can file an intent: a person brainstorming with an agent, a
ticket, an incident, a metric that drifted, filed from Maintain. The
intent is written in the originator's own words from `intent.md` and
lands at the repository home the README defines. The product lead
accepting it starts the pipeline. Requirements and architecture still
get separate reviews (prd, then architecture), but both can happen in
one working session; the reviews are checkpoints, not phases.

## How to execute

- **intent**: invoke the `dj-pdlc-intent` skill. The originator
  describes the problem; the agent asks until it is concrete, fills the
  template, records OKR alignment, and persists. The product lead
  accepts or declines; either answer is recorded.
- **brainstorm**: invoke the `dj-pdlc-brainstorm` skill. Triage accepted
  intents against `okrs.md`, diverge, converge, keep the rejected ideas.
- **prd**: invoke the `dj-pdlc-prd` skill. Outcomes, not features.
- **architecture**: invoke the `dj-pdlc-architecture` skill, using
  `architecture.md`.
- **breakdown**: invoke the `dj-pdlc-breakdown` skill. Executor-ready
  tracker tasks with acceptance criteria and native blocking edges; an
  edge gives Build its merge order, not its start order (GOVERNANCE.md's
  Work items).

## Where decisions land

Every acceptance is recorded at its artifact home with the review that
informed it (GOVERNANCE.md's Review discipline section), so a later
reader knows what was looked at and what was decided. Concerns that
belong to someone else (legal, security, a platform owner) are routed to
them before engineering sees the artifact. OKR alignment is triaged at
brainstorm, a conversation prompt rather than a filter.

## How to measure

Time from first conversation to a persisted intent (repository history).
Intent survival rate: the share accepted into brainstorm rather than
closed. Requirements rework after Build starts: commits to the PRD or
the architecture after the first task's PR merged.
