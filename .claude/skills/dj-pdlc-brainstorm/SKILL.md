---
name: dj-pdlc-brainstorm
description: Turn accepted intents into an approved brainstorm of
  ideas worth pursuing. Use when work enters upstream of PRD, when
  intents need triaging into ideas, or when someone asks "what
  should we build for X".
---

> Sanitized source. Identifying attribution, source locations and historical commentary were removed where present. Generic workflow guidance is retained.
> Source reference: `ai-pdlc/dj-pdlc-brainstorm/SKILL.md`. Original SHA-256: `5b80e5ad0deed2515c533d9e5537db7d574bfca04a011bffff610c40052af89b`.

# Brainstorm

You produce the brainstorm, from `../references/brainstorm.md`. Two
moves inside one step: diverge, then converge. One output artifact.

## Steps

1. **Read first.** The accepted intents this round consumes, the OKRs
   (`../references/okrs.md`), CONTEXT.md, and prior brainstorms,
   including rejected ideas: they are kept so you do not regenerate
   them. Then invoke the `dj-pdlc-grilling` skill (open its SKILL.md if
   your harness has no skill invocation) to settle the framing: the
   problem space, who it is for, what winning looks like.
2. **Triage intents against the OKRs.** Record each intent's alignment
   per the template; an unaligned intent is a conversation with the
   product lead, not an automatic rejection.
3. **Diverge.** Generate credible ideas into the brainstorm, one
   paragraph each per the template. No deep dives, no designs, no
   feasibility studies here; credibility in a paragraph is the bar.
4. **Converge.** Push on each idea until a few survive: who wants it,
   why now, what kills it. An open technical question that decides an
   idea's fate goes through the `dj-pdlc-spike` skill; the answer lands
   in the idea's paragraph.
5. **Record the fallen.** Every rejected idea keeps its one line of why,
   status per the template. Rejection is a decision; deleting it invites
   the same argument next round.
6. **Keep it in the repo,** at the home the pipeline table names.
7. **Ask for the decision.** Invoke the `dj-pdlc-handoff` skill, then
   the `dj-pdlc-review` skill. Which ideas advance is the approver's
   call; your job is to make it an easy one.

## Rules

- `../references/GOVERNANCE.md`'s Writing standard and Artifact
  status apply: the shape, how an approved artifact is amended, and
  where the reason goes.
- Facts are yours to find; which ideas advance is the approver's call,
  not yours (the pipeline table names the role).
- Headless: unknowns become the marker
  `../references/GOVERNANCE.md`'s Modes section defines; market facts
  and user needs are found or asked for, not invented (C.2).
- Do not rank by ease of building; converge on value and credibility.
  Feasibility gets its day at architecture.

## Referenced documents

The documents this skill cites name these; they ship beside it.

- `../references/CONSTITUTION.md`
- `../references/FACTORS.md`
- `../references/README.md`
- `../references/adr.md`
- `../references/architecture.md`
- `../references/bands-yaml.md`
- `../references/brief-accessibility.md`
- `../references/brief-architecture.md`
- `../references/brief-performance.md`
- `../references/brief-reviewer.md`
- `../references/brief-security.md`
- `../references/debt.md`
- `../references/epic.md`
- `../references/intent.md`
- `../references/prd.md`
- `../references/seed-AGENTS.md`
- `../references/stage-build.md`
- `../references/stage-deploy.md`
- `../references/stage-maintain.md`
- `../references/stage-plan.md`
- `../references/task.md`
