---
name: dj-pdlc-debugging
description: Find a defect's root cause before changing anything.
  Use on any bug, test failure, or unexpected behavior, before
  proposing or writing a fix.
---

> Sanitized source. Identifying attribution, source locations and historical commentary were removed where present. Generic workflow guidance is retained.
> Source reference: `ai-pdlc/dj-pdlc-debugging/SKILL.md`. Original SHA-256: `21ee01cabbaf9cd30805641e29ce2f28d56bc57605a69aed06caf3ed73919155`.

# Debugging

Fix causes, not symptoms (A.1). Nothing is edited until the cause is
demonstrated.

## Steps

1. **Reproduce first.** No reproduction, no fix.
   `../references/task.md`'s Defect section says what the task states
   and when the repro test exists. When the repro is not a deterministic
   test, see the broken end state twice, with a reset between, before
   calling it reproduced. The same pair checks a fix someone else wrote:
   the symptom on its base, gone on its head. A missing half is
   inconclusive, not a pass. Before calling the environment a blocker,
   restate the defect without the platform's nouns and try it where you
   can. Label that result translated, not exact.
2. **Read the actual failure.** The real error text, the real code path,
   the real data; not a summary or a memory of them.
3. **Hypothesize competitively.** More than one candidate cause, then
   the cheapest observation that discriminates between them. Instrument
   and look; a fix on a guess is a second bug. For a behavior that
   worked before, seed the candidates from the history of the code
   involved, and `git bisect` when a known-good commit exists. For time,
   memory or cost symptoms, the observation is a captured profile, heap
   snapshot or trace, not a reading of the source. A cause it shows
   without a before-and-after capture is still a hypothesis.
4. **Fix the cause.** The repro test goes red to green; existing tests
   stay green (the Defect section's Must not change line).
5. **Sweep for siblings.** The same wrong pattern elsewhere is the same
   bug; find it now, while the cause is loaded in context.
6. **Close the loop.** A defect that was invisible until someone tripped
   over it is also an observability gap (D.3); invoke the
   `dj-pdlc-learn` skill (open its SKILL.md if your harness has no skill
   invocation) to land that lesson.

## Rules

- Do not stack a second speculative change on an unverified first; back
  out, then discriminate. Two failed fixes that share a premise put the
  premise under test before a third.
- Two surviving hypotheses is a finding to report, not a coin to flip
  (C.2).
- A fix that only makes the symptom unobservable is a break with good
  manners; the post-condition is the cause demonstrated, not the alarm
  silenced.
- A red check gets one rerun when it looks like a flake, and the same
  failure twice is a real defect. A failure in code the diff never
  touched is first reproduced at the base tip, as implement says of
  sibling merges.

## Referenced documents

The documents this skill cites name these; they ship beside it.

- `../references/CONSTITUTION.md`
- `../references/FACTORS.md`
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
