---
name: dj-pdlc-spike
description: Answer a specific question through a time-boxed
  research detour or prototype. Use when an artifact at any step
  is blocked on something no document or codebase answers.
---

> Sanitized source. Identifying attribution, source locations and historical commentary were removed where present. Generic workflow guidance is retained.
> Source reference: `ai-pdlc/dj-pdlc-spike/SKILL.md`. Original SHA-256: `2532639a5cf75040c6cdeb1797ede253158a231b41a4687796e7a1e5950a700e`.

# Spike

A detour, callable from any step. The README's Entry section owns the
detour rule, including what becomes of a spike's output and code.

## Steps

1. **Write the question first.** One sentence, plus the decision it
   unblocks and the artifact that decision lives in. A spike without a
   named question is scope creep wearing a lab coat.
2. **Box it.** Agree the budget with the person (interactive) or take
   the budget the task names (headless); when the box is empty, the
   spike is over, answered or not, and says which.
3. **Prototype disposably.** Throwaway workspace, no review, no polish;
   speed of learning is the only quality bar here.
4. **Land the answer.** Write it into the blocked artifact with the
   evidence that supports it, and enough of the method that a skeptic
   can re-run it (C.1). What remains unanswered becomes a question
   (interactive) or the marker `../references/GOVERNANCE.md`'s Modes
   section defines (headless), not a guess (C.2).

## Rules

- A spike that wants to become the implementation is a signal the
  pipeline was entered too far downstream; say so and hand back to
  start.
- An answer nobody wrote down is a spike that never happened.
- Negative results are results: "this approach loses because X" is
  exactly what the Alternatives section of an architecture wants.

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
