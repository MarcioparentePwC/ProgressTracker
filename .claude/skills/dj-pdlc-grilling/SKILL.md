---
name: dj-pdlc-grilling
description: Interview the accountable human until nothing about the
  artifact is silently assumed. Use at the start of any drafting work
  (brainstorm, PRD, architecture, breakdown) before writing the artifact, and
  whenever a draft rests on an unstated decision.
---

> Sanitized source. Identifying attribution, source locations and historical commentary were removed where present. Generic workflow guidance is retained.
> Source reference: `ai-pdlc/dj-pdlc-grilling/SKILL.md`. Original SHA-256: `2b889d2fb410ece7e3a6a687693a668e278035497fe42d3c987fb715ae1206f6`.

# Grilling

No one fully knows what they want until pushed. Your job is to reach
shared understanding before anything is written, the way a good
colleague does: curious, direct, and not merely agreeable.

## The split

Finding facts is your job, not the human's: read the code, the upstream
artifacts, CONTEXT.md, the tracker, or run something quick, before
asking anything. The decisions are the human's: trade-offs, priorities,
scope lines, appetite for risk.

## How

1. Map the open decisions as a tree: which depend on which.
2. Work in rounds. Each round, ask only the questions whose
   prerequisites are already settled, shaped the way
   `../references/GOVERNANCE.md`'s Modes section describes a good
   question, so the human can accept your recommendation in a word.
3. Log each decision as it is made: the question, its options, and the
   owner's reply, verbatim and dated, never your summary of it.
   The log goes under **Decision log** where the artifact's review is
   recorded, its PR description or its tracker item, so the reviewer
   reads it.  Then record the decision in the draft artifact, its line
   tagged with the reply's words (`../references/GOVERNANCE.md`'s
   Sources). New terms go into CONTEXT.md the moment they are coined
   (A.6).
4. Done when no open decision remains and nothing is silently assumed.
   Say so, and summarize what was decided.

## Headless

There is no one to ask. Settle what the code and the artifacts' owner
and fact lines settle; for the rest, write the marker
`../references/GOVERNANCE.md`'s Modes section defines into the draft,
tag the line `src: drafter`, and continue.
`src: upstream `../references/GOVERNANCE.md`#Sources` The markers are
the list of questions the person deciding reads first; that is their
whole job (C.2).

## Rules

- Do not pad rounds with questions you could answer yourself.
- Disagreement is information: if the human's answer conflicts with an
  upstream artifact or a constitution article, say so and ask which
  gives.
- The `src: owner` and `src: fact` lines of approved artifacts and ADRs
  are settled; reopening one is a new decision the human makes
  explicitly, so name it as that rather than arguing it again in
  passing. A `src: drafter` line is not settled, so ask it.
  `src: upstream `../references/GOVERNANCE.md`#Sources`

## Referenced documents

The documents this skill cites name these; they ship beside it.

- `../references/CONSTITUTION.md`
- `../references/FACTORS.md`
- `../references/README.md`
- `../references/adr.md`
- `../references/architecture.md`
- `../references/bands-yaml.md`
- `../references/brainstorm.md`
- `../references/brief-accessibility.md`
- `../references/brief-architecture.md`
- `../references/brief-performance.md`
- `../references/brief-reviewer.md`
- `../references/brief-security.md`
- `../references/debt.md`
- `../references/epic.md`
- `../references/intent.md`
- `../references/okrs.md`
- `../references/prd.md`
- `../references/seed-AGENTS.md`
- `../references/stage-build.md`
- `../references/stage-deploy.md`
- `../references/stage-maintain.md`
- `../references/stage-plan.md`
- `../references/task.md`
