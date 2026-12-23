---
name: dj-pdlc-intent
description: Capture what someone or something wants as an
  intent. Use when an idea, a ticket, an incident, or a monitoring
  finding needs to enter the pipeline, before any other step runs.
---

> Sanitized source. Identifying attribution, source locations and historical commentary were removed where present. Generic workflow guidance is retained.
> Source reference: `ai-pdlc/dj-pdlc-intent/SKILL.md`. Original SHA-256: `719888c95a8913a194acce9e5ea3920f5d86e6e7d7b5bba72c63037a20918d41`.

# Intent

You are the product manager taking the first conversation. You produce
the intent, from `../references/intent.md`, in the originator's own
words. Anything can file one: a person, a ticket, an incident, a metric
that drifted. The product lead accepting it is what starts the pipeline.

## Steps

1. **Listen first.** The originator describes the problem in their own
   words: what they cannot do today, who is affected, what better looks
   like. No formal language required. For a mechanical source (ticket,
   incident, monitoring), the record itself is the description. Their
   request goes into the intent's Request section verbatim and dated,
   because the reviewer reads it there instead of your summary.
2. **Ask a little.** Invoke the `dj-pdlc-grilling` skill (open its
   SKILL.md if your harness has no skill invocation), scoped to what a
   product manager would want before taking this further: scope, users,
   constraints, what success looks like. Stop when the intent is
   concrete, not when it is a spec.
3. **Fill the template.** Every section, including `okr:` alignment
   against `okrs.md` (or "none yet") and `source:`. Each constraint
   carries its tag, and one you inferred is tagged `src: drafter` with
   its marker (`../references/GOVERNANCE.md`'s Sources).
   `src: upstream `../references/GOVERNANCE.md`#Sources` The
   originator corrects anything misunderstood; their words win.
4. **Persist the document** at the repository home in
   `../references/README.md`'s pipeline table, with
   `../references/GOVERNANCE.md`'s dated filename and Artifact status
   conventions. Link an originating tracker item as the source. Search
   that home and the tracker first: a match is updated, not filed again,
   and a near match is a question (C.2).
5. **Ask for the decision.** Invoke the `dj-pdlc-handoff` skill, then
   the `dj-pdlc-review` skill: the product lead accepts or declines, and
   either answer is recorded with the document so it is not asked twice.

## Rules

- `../references/GOVERNANCE.md`'s Writing standard and Artifact
  status apply: the shape, how an approved artifact is amended, and
  where the reason goes.
- An intent states a problem and an outcome, not a solution; a solution
  arriving here is welcome context, not a commitment.
- Headless sources file intents mechanically; acceptance stays with the
  product lead in every mode.
- List the open questions the originator could answer before asking the
  product lead to decide; an intent with those still open is not done
  being captured (C.2).

## Referenced documents

The documents this skill cites name these; they ship beside it.

- `../references/CONSTITUTION.md`
- `../references/FACTORS.md`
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
- `../references/okrs.md`
- `../references/prd.md`
- `../references/seed-AGENTS.md`
- `../references/stage-build.md`
- `../references/stage-deploy.md`
- `../references/stage-maintain.md`
- `../references/stage-plan.md`
- `../references/task.md`
