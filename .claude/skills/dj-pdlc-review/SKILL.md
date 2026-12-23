---
name: dj-pdlc-review
description: Run the REVIEW and APPROVE steps of the loop for one
  artifact. Use when any artifact (intent, brainstorm, PRD, plan,
  epic, task, schema PR, red tests, green PR) is ready for review.
---

> Sanitized source. Identifying attribution, source locations and historical commentary were removed where present. Generic workflow guidance is retained.
> Source reference: `ai-pdlc/dj-pdlc-review/SKILL.md`. Original SHA-256: `110ad9f5348b7ce3d2a0d4b2c64ba99494fc12915dbc0e0d35fdb1fda9ba7951`.

# Review

One artifact, one review. The README owns which step it is and who
should look (the pipeline table); `../references/GOVERNANCE.md` owns
the finding format and the fix loop (its Review discipline section);
`../references/FACTORS.md` says when to invite a specialist. Read all
three; this skill adds only the execution order.

## Steps

1. **Check the handoff (C.3).** The drafter's package covers C.3's list,
   every item, none hollow. Missing or hollow: hand it back with what is
   missing, before spending a reviewer's attention.
2. **Say what this review is.** For a work item, read its live tracker
   content, relationships and decision history through the adapter. Name
   the artifact's step in the pipeline table, who should look, and which
   reviewers you will run.
3. **Factors and depth.** Factors per `../references/FACTORS.md`;
   depth per the Review discipline. Say which factors fire and which
   depth you chose, with one line of why.
4. **Review, fresh context.** Start a fresh-context reviewer with no
   drafting context: a subagent, or a new session where the harness has
   none, briefed with `../references/brief-reviewer.md`. Add one
   specialist per firing factor, each on its own brief:
   `../references/brief-security.md`,
   `../references/brief-architecture.md`,
   `../references/brief-performance.md` or
   `../references/brief-accessibility.md`
   (`../references/FACTORS.md` names which). On Claude Code the
   `reviewer`, `security`, `architecture`, `performance` and
   `accessibility` agents carry those briefs. Give each, with its brief,
   only: the artifact, the upstream artifact (when none exists, at
   intent or for a standard-tier task, the originating request,
   verbatim; at the tests row, the task that owns the acceptance
   criteria), `../references/CONSTITUTION.md`,
   `../references/GOVERNANCE.md`'s Review discipline and Sources
   sections, the handoff notes, and the grilling skill's decision log,
   never your summary of what the owner said.
   Paste the documents in: a fresh context cannot reach the plugin's
   files. Two questions: does it satisfy the upstream artifact, and does
   it satisfy the constitution.
5. **Findings and fixes** follow `../references/GOVERNANCE.md`'s
   Review discipline section, one finding per comment.
6. **Hand the decision to the person.** Post the review where the
   artifact lives: a comment on the PR for a PR-homed row, on the
   tracker item for a tracker-homed one. It names the step, the artifact
   and its revision, the findings and their state, the open questions,
   and it ends with the verdict line the Review discipline section
   describes, saying stop in the prose if the approach is wrong. You,
   the coordinating session, post it, never a reviewer. The person in
   the row's last column decides; record their decision beside it.

## Rules

- A reviewer is a fresh context, never the drafting session.
- Adversarial reviewers over-report; verify a finding's failure scenario
  before dispatching a fix.
- A departure from a constitution article the artifact explains is a
  reasoned exception the reviewer weighs; one it does not explain is a
  finding.
- Evidence is pasted output, never a summary of output (C.1).

## Referenced documents

The documents this skill cites name these; they ship beside it.

- `../references/README.md`
- `../references/adr.md`
- `../references/architecture.md`
- `../references/bands-yaml.md`
- `../references/brainstorm.md`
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
