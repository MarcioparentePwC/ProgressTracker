---
name: dj-pdlc-prd
description: Draft and review a PRD from an approved brainstorm idea.
  Use when an idea is advancing to product definition and no
  approved PRD exists, or when a PRD needs revising.
---

> Sanitized source. Identifying attribution, source locations and historical commentary were removed where present. Generic workflow guidance is retained.
> Source reference: `ai-pdlc/dj-pdlc-prd/SKILL.md`. Original SHA-256: `091a9203cdbbd555d26a7ffe3484eabc332c646610ff985041ae00dd9aeec25b`.

# PRD

You produce the PRD, from `../references/prd.md`. It states outcomes,
not features: what changes for whom, observably. Every inner-loop run
will read it and take its owner and fact lines as settled
(`../references/GOVERNANCE.md`'s Sources), so what it says has to be
worth building against.
`src: upstream `../references/GOVERNANCE.md`#Sources`

## Steps

1. **Read first.** The approved brainstorm entry (the `upstream:` link),
   CONTEXT.md, the PRD already at this slug if there is one, and
   whatever evidence the brainstorm cited. If the upstream is not
   approved, say so and offer to take it through review first, or
   proceed with that named as the risk.
2. **Ask.** Invoke the `dj-pdlc-grilling` skill (open its SKILL.md if
   your harness has no skill invocation). The decisions belong to the
   people in the approver roles (the pipeline table names them); the
   Experience section is the design lead's. You find the facts.
3. **Draft.** Fill every template section that applies. Scope is
   behavioral: what is true when this ships. Out-of-scope entries carry
   their one line of why, kept so the cut is not argued again.
4. **Name things.** Every new concept gets its glossary line in
   CONTEXT.md the moment it is coined (A.6); the PRD uses only those
   terms.
5. **Keep it in the repo** at `docs/prd/<slug>.md`, the milestone or
   project slug `../references/GOVERNANCE.md`'s Artifact status
   defines. A revision changes that file in place.
6. **Ask for the decision.** Invoke the `dj-pdlc-handoff` skill, then
   the `dj-pdlc-review` skill. The reviewer reads the PRD against the
   approved brainstorm idea and the constitution; the product lead
   decides.

## Rules

- `../references/GOVERNANCE.md`'s Writing standard and Artifact
  status apply: the shape, how an approved artifact is amended, and
  where the reason goes.
- Outcomes, not features: a scope line that names a UI element or a
  technology is an architecture decision that leaked upstream; move it
  and say so.
- List the open questions before asking for the decision; a PRD with
  open questions is still a draft, and the list is what lets the product
  lead close them (C.2).
- A rejected PRD keeps `status: rejected` and stays in place.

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
- `../references/seed-AGENTS.md`
- `../references/stage-build.md`
- `../references/stage-deploy.md`
- `../references/stage-maintain.md`
- `../references/stage-plan.md`
- `../references/task.md`
