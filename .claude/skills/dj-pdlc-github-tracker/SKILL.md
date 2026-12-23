---
name: dj-pdlc-github-tracker
description: Create, read, and maintain work items in GitHub. Use when
  the tracker is GitHub and work needs drafting, review, revision, or
  resumption.
---

> Sanitized source. Identifying attribution, source locations and historical commentary were removed where present. Generic workflow guidance is retained.
> Source reference: `ai-pdlc/dj-pdlc-github-tracker/SKILL.md`. Original SHA-256: `2d1943db2f015f032a97d9a0c4a49d61ff9f06e56d19dfea3fde098b50c72243`.

# GitHub tracker

Apply `../references/GOVERNANCE.md`'s Work items section. This
adapter owns GitHub API access for the other skills. The package's
tracker templates shape issue bodies; they are not source documents to
file or synchronize.

## Steps

1. **Resolve and reconcile.** Read the repository and any supplied issue
   URLs. Before creating anything, search for the originating request
   and existing work. After a timeout, read back by the stable request
   identity before retrying; an ambiguous match is a question, not a
   second issue.
2. **Draft in GitHub.** Create the epic first, then its child issues. A
   standard task stands alone. Link an upstream intent document where
   applicable. Creating a draft is not the decision on it.
3. **Classify natively.** Read the enabled issue types. Map feature to
   Feature, bug to Bug, chore to Task, and epic to Epic. For a deferred
   finding, use the applicable underlying work type. If native types are
   unavailable, use one type label as the fallback and say so on the
   issue. An unsupported mapping is a question for the person, not a
   guessed type.
4. **Relate and read back.** Use native sub-issue and blocked-by
   relations. An issue has one parent, so the sub-issue tree carries the
   component axis and the milestone field carries delivery order, one
   per issue; an epic may parent another epic where
   `../references/GOVERNANCE.md`'s grouping rule allows it. Read the
   complete paginated child list, each parent, milestone, and dependency
   list back from GitHub, because a body link is not a native
   relationship. Put navigation links near the top of a long epic:
   links, never a hand-kept checklist of child states
   (`../references/GOVERNANCE.md`'s Work items section).
5. **Review and revise in place.** Read current issue content and
   relationships for the reviewer. The coordinator supplies findings and
   decisions to post on the reviewed issue. Before an update, reread for
   concurrent edits; an unexpected change goes back to reconciliation.
   Update only the requested fields and read them back.
6. **Resume from GitHub.** Return canonical URLs, current content,
   relationships, and decision references to the requesting skill. Read
   each blocker's state, merged or still in review, against its delivery
   evidence. If a read is unavailable, say so rather than handing off on
   stale content.
7. **Move the card.** Where the repo links a Projects board, run
   `bun <this skill's directory>/issue-status.ts <issue> <column>` from
   the repo root: `In progress` when work starts, `In review` when its
   PR opens. The board's own workflows handle close and merge. With no
   board linked, the script says so and does nothing.

## Rules

- Milestones carry delivery order. Labels carry the remaining orthogonal
  axes, or the declared type fallback, only.
- Gaps return to the requesting skill's loop; filing cannot invent
  scope.
- Report partial writes precisely and keep the existing issue IDs for
  reconciliation; a partially filed epic is resumed, not restarted.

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
