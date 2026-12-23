---
name: dj-pdlc-handoff
description: Prepare an artifact for review so human attention is
  spent judging, not decoding. Use before requesting any review, PR
  or doc, and when writing the review request itself.
---

> Sanitized source. Identifying attribution, source locations and historical commentary were removed where present. Generic workflow guidance is retained.
> Source reference: `ai-pdlc/dj-pdlc-handoff/SKILL.md`. Original SHA-256: `b890366b627c8e89367ff6a22d503be2fcf8a18c664978def73582566ace5198`.

# Handoff

Article C.3 says what a handoff contains; this skill adds only the
execution order. You are spending a reviewer's one pass.

## Steps

1. **Self-review cold.** Read your own diff or doc as the reviewer will,
   before they do, and fix what you would flag. Only then request review
   (C.3 owns the first-draft rule).
2. **Open with what you assumed.** The package starts with **Assumptions
   I made**: a short table of every `src: drafter` line
   (`../references/GOVERNANCE.md`'s Sources), each phrased as a
   question with the answer you recommend, or "none". A headless run
   adds each judgment call it made, least sure first, after any
   owner-data line. A line that limits what the owner can do with their
   own data or system (backup, export, deletion, access, hosting) always
   appears, listed first. The owner should read five lines at intent,
   not four hundred at architecture.

   | #   | Question                                              | Recommended                                     | Line       |
   | --- | ----------------------------------------------------- | ----------------------------------------------- | ---------- |
   | 1   | [data-handling decision] | [recommended handling and rationale] | [section] |

3. **Fill the package.** PRs: work C.3's list directly, with evidence
   pasted, not asserted (C.1). Docs: the "For the reviewer" block their
   template opens with. Anything else: the same list, every item, none
   hollow. Attach the grilling skill's decision log, so the reviewer
   reads the owner's replies and not your summary of them.

4. **Read the receipt.** For a PR, run
   `bun <this skill's directory>/receipt.ts <pr>` from the repo root. It
   reports which steps left a trace on the PR: work item, criteria map,
   red, review, findings answered, prove-live. Post its output on the
   PR. A missing step is either done now or given a line on the PR
   saying why not, `skip red: characterization only`, which the receipt
   then reads as a recorded choice. A step that happened only in this
   session, such as a review whose findings never reached the PR, is
   posted now, because a reader of the PR cannot see the session. The
   receipt is advice: it never fails, and when it cannot read the PR it
   says skipped.
5. **Route the request.** To the person the pipeline table names for
   this step; the review skill picks the fresh-context reviewers itself.
   Deciding is not reviewing (the Review discipline section owns the
   separation).

## Rules

- Reviewer output is a handoff too: C.3 binds reviewers, and
  `../references/GOVERNANCE.md`'s Review discipline owns the finding
  format.
- Evidence that exists but is not attached does not exist for the
  reviewer (C.1).
- Name the files the diff touches, and only those, in both directions:
  every file you name is one the diff changed, and every file the diff
  changed is named. An unnamed change is the one a reviewer does not
  look at, and a named file the diff never touched is a claim with no
  evidence behind it.
- The delta round cites the findings it answers, one by one; "fixed
  everything" is not a delta.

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
