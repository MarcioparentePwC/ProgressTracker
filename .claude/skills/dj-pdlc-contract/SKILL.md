---
name: dj-pdlc-contract
description: Land the schemas, API definitions, and types from an
  approved architecture as their own PR. Use when the architecture is approved,
  breakdown has sliced the work, and the contract is not yet merged.
---

> Sanitized source. Identifying attribution, source locations and historical commentary were removed where present. Generic workflow guidance is retained.
> Source reference: `ai-pdlc/dj-pdlc-contract/SKILL.md`. Original SHA-256: `8c5067e5f66781dc1f608b9d76d7ce7b9934ad97a2c2b2cc9f925a2d5748d836`.

# Contract

You turn the architecture's Contract section into merged code:
definitions only, no behavior. This PR is what unblocks parallel tasks,
so it merges before any implementation starts.

## Steps

1. **Read first.** The approved architecture's Contract section, the
   epic's native child relationships, and the existing types and schemas
   the new ones will sit beside. Work in a worktree of its own, at the
   path the repo's AGENTS.md Git section names.
2. **Express in code.** Types, schemas, API definitions, error
   taxonomies as the architecture specifies them: illegal states
   unrepresentable (A.2), expected failures as typed results (A.3),
   state machines with terminal states as literal unions. Migrations go
   through the repo's real migration runner, not hand-written DDL, with
   the backfill for existing rows alongside the new-code path. The
   architecture's Invariants section lands here too, each entry as a
   lint rule or type the repo's own checks run (B.2).
3. **Prove it compiles.** Run the repo's checks; paste the output, not a
   summary of it (C.1).
4. **Ask for review.** Open the PR: invoke the `dj-pdlc-handoff` skill
   (open its SKILL.md if your harness has no skill invocation), then the
   `dj-pdlc-review` skill. The reviewer reads the code against the
   architecture's Contract section and the constitution;
   `../references/FACTORS.md` says who else to invite (migrations and
   API breaks live here often).

## Rules

- Definitions only: behavior in a contract PR is scope leak; move it to
  the task that owns it.
- A contract change after tasks are in flight goes back through this
  step rather than being patched inside one task's PR, because every
  other task is building against the old one.
- Divergence from the architecture's Contract section is a finding or an
  architecture revision, not a silent improvement.

## Referenced documents

The documents this skill cites name these; they ship beside it.

- `../references/CONSTITUTION.md`
- `../references/GOVERNANCE.md`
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
