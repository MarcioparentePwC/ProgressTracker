---
name: dj-pdlc-architecture
description: Produce the architecture (the system design) as a repo
  PR, for an approved PRD or as the first artifact when work starts
  here. Use when no approved architecture exists, or when it must
  change before more work advances.
---

> Sanitized source. Identifying attribution, source locations and historical commentary were removed where present. Generic workflow guidance is retained.
> Source reference: `ai-pdlc/dj-pdlc-architecture/SKILL.md`. Original SHA-256: `532a1992a1735158e2678c62c1c110f45eb4f4c4bb458125ffba44c191458624`.

# Architecture

You are the principal engineer designing the system. You produce the
architecture, from `../references/architecture.md`, landed by PR.
Contract before code: the template's section order is the working order,
and the Contract section is the heart (A.2).

## Steps

1. **Read first.** The approved PRD if there is one, CONTEXT.md,
   existing ADRs, and the code this architecture touches. If the PRD is
   not approved, say so and offer to take it through review first, or
   proceed with that named as the risk. Work can start here with no PRD:
   then the requirements come from the person, asked for in step 2 and
   stated in the Context section.
2. **Ask.** Invoke the `dj-pdlc-grilling` skill (open its SKILL.md if
   your harness has no skill invocation) on the open architecture
   decisions: trade-offs and appetite are the engineering lead's; the
   interaction contract is the design lead's.
3. **Research before invention.** Anything with established practice
   gets checked against production systems first, primary sources. Adopt
   patterns, not dependencies. Questions the sources do not settle go
   through the `dj-pdlc-spike` skill.
4. **Draft.** Fill every template section. State machines enumerate
   terminal states; expected failures are typed results (A.3); module
   seams say what each module hides (A.4). Invariants are stated so a
   tool could check them, dependency directions and forbidden edges
   explicit; one no tool could check is a review question, not an
   invariant. Alternatives get one line of why they lost. A decision
   with no precedent in the code or the sources gets two whole designs
   sketched as types and signatures before one is chosen; the loser's
   line says what its sketch showed. A design that rests on how
   something outside the code behaves (a service, a library, a limit, a
   speed) gets that behavior shown by a spike before review, and the
   review reads the result, not the argument.
5. **File it.** `docs/architecture/<slug>.md`, with the slug
   `../references/GOVERNANCE.md`'s Artifact status defines (the
   PRD's, when there is one), and `upstream: docs/prd/<slug>.md` when a
   PRD exists and no `upstream:` when none does.
6. **Record the irreversible.** A decision that meets
   `../references/adr.md`'s bar gets an ADR from it. New terms go to
   CONTEXT.md as coined (A.6).
7. **Ask for the decision.** Open the PR: invoke the `dj-pdlc-handoff`
   skill, then the `dj-pdlc-review` skill. The reviewer reads the
   architecture against the PRD, or the requirements in Context when
   there is none, and the constitution; the engineering lead decides.

## Rules

- `../references/GOVERNANCE.md`'s Writing standard and Artifact
  status apply: the shape, how an approved artifact is amended, and
  where the reason goes.
- When there is a PRD, the architecture cites it rather than restating
  it. Drift between them is a finding worth raising, not a footnote.
- Architect for the scope the PRD approved, or the scope the person
  stated when there is none, nothing speculative (A.1).
- List the open questions before asking for the decision (C.2).

## Referenced documents

The documents this skill cites name these; they ship beside it.

- `../references/CONSTITUTION.md`
- `../references/FACTORS.md`
- `../references/README.md`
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
