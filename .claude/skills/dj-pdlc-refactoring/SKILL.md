---
name: dj-pdlc-refactoring
description: Restructure existing code without changing what it does. Use when renaming, moving, extracting, inlining or splitting code, simplifying a dependency, or fixing a structural problem, with no change to observable behavior.
---

> Sanitized source. Identifying attribution, source locations and historical commentary were removed where present. Generic workflow guidance is retained.
> Source reference: `ai-pdlc/dj-pdlc-refactoring/SKILL.md`. Original SHA-256: `9c6dc149209e924ea015590c515d781d20463d9c143fddc5853fe5360a47ae78`.

# Refactoring

A refactor changes structure and nothing a caller can observe. Its
reason is one of the design articles: the simpler shape (A.1), a deeper
module (A.4), or a decision repeated in a second place (A.5). Its proof
is the suite, which pins the behavior the refactor must keep (B.3).

## Steps

1. **Read what depends on it.** Before renaming something or moving what
   owns it: its callers, `git grep` for the name, including strings,
   configuration, serialized fields and command names a type checker
   cannot see, and `git log` for its files. The lines that mention a
   name are not the size of the change. A public name is a published
   contract; renaming one is an API change, not a refactor.
2. **Prove the baseline.** Run the repo's checks and the focused tests
   for the scope. A failure that is already there is recorded apart, and
   one that blocks checking the affected behavior is resolved first.
3. **Pin the behavior you are about to move.** Scope it to the functions
   and branches being restructured, plus the callers and boundaries
   whose behavior could change: success paths, alternate branches,
   boundaries, errors, side effects and their order. Where the suite
   does not pin a path, add characterization tests first: run the
   current code on representative inputs, assert what it actually does
   at a stable boundary, and see them pass on the original before they
   judge the change. A quirk they preserve is labeled observed, not
   endorsed. A mechanical change already held by the suite and the type
   checker needs no new tests.
4. **Move in small steps.** Remove what is already dead first, as its
   own step, so the reshape moves less. One logical change, then the
   focused tests, then the next. A step that breaks something is
   corrected or undone, that step only. A pinned test that fails means
   the code changed behavior: fix the code, never the assertion. A bug
   found on the way is recorded and fixed, if at all, as its own step
   with its own test, never folded into the refactor.
5. **Check what moved, not just what changed.** Compare the original
   functions with their replacements: changed-line coverage misses logic
   that was removed or relocated. Run the repo's full checks, then read
   the diff for changed contracts, error behavior, side-effect order,
   how many times and in what order expressions run, short-circuits,
   initialization order, imports, and abstraction nobody asked for
   (A.1).
6. **Update the module's context** in the same change when its structure
   or interfaces moved: invoke the `dj-pdlc-module-context` skill (open
   its SKILL.md if your harness has no skill invocation).

## Rules

- A size, a parameter count or an inheritance depth is a reason to look,
  never on its own a reason to change.
- Report what the suite showed for the cases it exercised; passing tests
  are evidence for those cases, not proof of equivalence for every
  input. For a large move, diff the old and new code's outputs on the
  same recorded inputs and paste the result.
