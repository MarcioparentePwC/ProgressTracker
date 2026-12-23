---
name: dj-pdlc-ship
description: Take a merged change to a live, demonstrated system.
  Use when a PR is merged and the running system does not yet
  demonstrably carry the change.
---

> Sanitized source. Identifying attribution, source locations and historical commentary were removed where present. Generic workflow guidance is retained.
> Source reference: `ai-pdlc/dj-pdlc-ship/SKILL.md`. Original SHA-256: `b9920f14b08a70b3ca5b122c9e0734cd2e5a3aabf41ce734048356b36fddc20f`.

# Ship

Merged code is not running code. You deploy, then prove the change is
live with evidence a reader can check, posted on the PR.

## Steps

1. **Read the review first.** The merged PR's comments should carry the
   code review and the decision, per `../references/GOVERNANCE.md`'s
   Review discipline. If they do not, say so before deploying and
   recommend running the review (Invoke the `dj-pdlc-review` skill (open
   its SKILL.md if your harness has no skill invocation)); a change
   nobody read is worth a pause, and the person deploying decides.
2. **Deploy through the standard surface (D.1).** Whatever the repo
   defines: rebuild artifacts, apply migrations, refresh schedulers,
   roll the service. No ad-hoc steps a next operator cannot repeat.
   Outside development, prepare the release and stop: a named person
   authorizes the production deploy, as
   `../references/stage-deploy.md`'s Production release rule says.
3. **Classify what done means.** Before any done-claim, sort each
   deliverable by how it is verified: the diff proves it, only the live
   system proves it, or neither does and the claim names the manual
   check instead. Code that handles a deliverable is not the
   deliverable: the file, row, or page it produces is. A concrete path
   or artifact is checked with a real command, never assumed from the
   code that writes it.
4. **Prove live.** Run the affected path for real and capture the
   observable outcomes named by the architecture's Operability section,
   or, where no architecture exists (standard tier), by the task's
   Verification section. Green checks were necessary; this is what makes
   it done.
5. **Post the evidence, reduced (C.1).** Live output carries whatever
   the system held: names, records, identifiers. The PR comment asserts
   shape and counts, rows written, statuses seen, lines matched, never
   the content; the full output goes to a local file the lead reads
   directly. A reduced proof is evidence, not a summary. Start the
   comment's proof with a `Prove-live:` line, so the handoff receipt can
   read it as proof.
6. **Ask for the sign-off.** Invoke the `dj-pdlc-review` skill so the
   engineer on the row reads the proof and closes the work. Run the
   handoff skill's receipt on the merged PR first; its prove-live line
   should now read done.

## Rules

- Data mutation runs in this order: backup, dry-run against live data,
  reviewed plan, apply, post-condition checks, idempotent re-run.
  Scripts default to dry-run with an explicit apply flag; the agent
  proposes the mutation and a person runs it against live data.
- A gap between green checks and live behavior is a defect or a D.3
  observability finding; route it through the `dj-pdlc-debugging` skill,
  whose close-the-loop step lands the lesson.
- Headless: a deploy that needs credentials or judgment is reported,
  with what it needs, rather than improvised (C.2).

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
- `../references/stage-maintain.md`
- `../references/stage-plan.md`
- `../references/task.md`
