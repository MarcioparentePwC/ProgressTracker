---
name: dj-pdlc-module-context
description: Keep a short, verified context document beside a module, so the next session finds its way without rediscovering it. Use before exploring an unfamiliar module, when an exploration was large enough to be worth keeping, or when a change makes a module's context wrong.
---

> Sanitized source. Identifying attribution, source locations and historical commentary were removed where present. Generic workflow guidance is retained.
> Source reference: `ai-pdlc/dj-pdlc-module-context/SKILL.md`. Original SHA-256: `1fc8b4c4add30be28effddd9348ed492d771143a79cd5878dbf136e8a075ce97`.

# Module context

Knowledge about a module lives next to its code and changes with it
(D.5). This skill keeps that knowledge in one short document per module,
verified against the source, so a later session reads one page instead
of searching the tree again. Use the document to steer exploration, and
check any claim you are about to rely on against the code and tests.

## Steps

1. **Pick the boundary.** A package, a service, or a cohesive subsystem,
   never every directory. If the module already has a document that
   serves this purpose, maintain that one; otherwise use `.context.md`
   in the module's directory. Link related modules' documents rather
   than copying from them.
2. **Read it before exploring.** Note which claims matter for the task.
   Compare the document's recorded baseline commit with the module's
   history, its recorded sources outside the module, and the working
   tree, staged, unstaged and untracked. A date alone does not prove a
   document fresh. A changed file means its section needs a look, not a
   rewrite of the whole document; with no usable baseline, check the
   claims you need directly.
3. **Fill the gaps you hit.** Read entry points, public interfaces,
   callers, dependencies, tests and history, aimed at the question in
   front of you. Keep what you saw apart from what you infer, and mark
   what is still uncertain instead of presenting a guess as a decision.
   Stop when the document supports the task.
4. **Write what takes several searches to find again.** Roughly 50 to
   100 lines, more only when the module earns it, in this shape, with
   empty sections left out:

   ```markdown
   # Module: [name]

   Reviewed: [date]
   Baseline: [commit inspected, or unavailable]
   Sources: [module paths, and dependencies outside it that shape it]
   Coverage: [what was reviewed, uncommitted changes included, gaps]

   ## Purpose and boundaries
   ## Entry points and flow
   ## Contracts and constraints
   ## Why it is shaped this way
   ## Dependencies
   ## Validation
   ```

   Why it is shaped this way holds the constraints a change must keep,
   each with its source, marked seen or inferred; an ADR is cited, not
   restated. Paths and symbol names beat line numbers, which go stale.
   Leave out inventories of every file, copied code, and a history of
   edits.

5. **Keep it true in the same change.** When a change alters the
   module's behavior, interfaces, dependencies or invariants, update the
   document in that PR. Record the commit you actually inspected, and
   never claim it includes work still in the working tree. Move the
   baseline forward only after checking the whole recorded scope; after
   a partial review, keep the old baseline and record the narrower
   coverage. A document that was read and is still right stays
   unchanged, date included.
6. **Check before finishing.** Every path and symbol it names exists,
   every claim matches the code and tests you read, and anything you
   could not verify is named as a gap.

## Rules

- One fact, one place: the document points at detailed docs instead of
  restating them.
- A stale claim found during any task is fixed in that task.
- Judge the document by the next task it serves: did it lead to the
  right code and tests with fewer searches? Its length is not the
  measure.
