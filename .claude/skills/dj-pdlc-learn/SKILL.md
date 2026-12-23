---
name: dj-pdlc-learn
description: Route corrections, wrong assumptions, repeated
  mistakes, and agent failures into the files that own them. Use in
  the same session as the discovery, and for post-mortems.
---

> Sanitized source. Identifying attribution, source locations and historical commentary were removed where present. Generic workflow guidance is retained.
> Source reference: `ai-pdlc/dj-pdlc-learn/SKILL.md`. Original SHA-256: `f706f900a4f6fa8780dcecf3b5b9dc2e808f4b1448282f0fd45893dfb9240c33`.

# Learn

A lesson that stays in the conversation is lost. You land it in its one
owning file, in the form most likely to be applied next time: a check
where the repo has one, a sentence where it does not.

## Steps

1. **Name the lesson and its owner.** An agent failing or thrashing at a
   task is a lesson like any other. The lesson is the capability that
   was missing, a tool, a document, a check, or an abstraction the
   harness did not provide. The owner is the file that supplies it. One
   file per fact. An engineering principle belongs in
   `../references/CONSTITUTION.md`. A term belongs in CONTEXT.md. A
   decision meeting `../references/adr.md`'s bar belongs in an ADR.
   Domain policy or a hard-won repo fact belongs in that repo's
   AGENTS.md repo articles. A machine truth (a host's container CLI,
   credential layout, memory limits, tool quirks) belongs in that
   machine's `<local-host-facts>`, created on first write and
   never committed to any repo. A process lesson belongs in the README's
   pipeline, `../references/GOVERNANCE.md`, or
   `../references/FACTORS.md`. A defect in this package belongs in
   the file that owns the fact. A finding class the reviewer should stop
   raising belongs in the suppression list
   `../references/brief-reviewer.md` owns.
2. **Draft the smallest edit.** Prefer a check the repo's own tooling
   runs (a linter rule, a type, a failing test of the behavior) over a
   written rule, and a written rule over a longer prompt (B.2). A rule
   nobody can cite in review is culture, not constitution. Before a new
   check lands, show it failing on the real past mistake that prompted
   it.
3. **Land it through the normal loop.** A pull request for a repo file;
   a pull request to this package for a package file. Invoke the
   `dj-pdlc-review` skill (open its SKILL.md if your harness has no
   skill invocation) for either.
4. **Post-mortems for silent failures** answer first: which
   observability gap (D.3) let this stay invisible, and the fix for that
   gap becomes a task of its own at the breakdown step.

## Rules

- Same session as the discovery, or it did not happen.
- Lessons left in `.ai-pdlc/lessons/`, by a session-end hook where the
  harness runs one or by hand, are proposed one edit at a time, for the
  person's approval; a file is deleted once each of its lessons is
  landed or declined.
- One owning file per lesson; restating it in a second file is drift
  waiting to happen.
- The boundary: a repo's own lessons go to that repo's owning files
  (AGENTS.md and its kin). Improvements to this package go to its issue
  tracker from outside the package, and to the owning file inside it.
  Platform-level improvements go to NC OS feedback where NC OS is
  installed.
- Corrections of an agent's repeated mistake are process findings, not
  embarrassments; file them like any other.

## Referenced documents

The documents this skill cites name these; they ship beside it.

- `../references/README.md`
- `../references/architecture.md`
- `../references/bands-yaml.md`
- `../references/brainstorm.md`
- `../references/brief-accessibility.md`
- `../references/brief-architecture.md`
- `../references/brief-performance.md`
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
