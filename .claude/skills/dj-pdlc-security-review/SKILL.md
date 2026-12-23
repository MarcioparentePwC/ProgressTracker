---
name: dj-pdlc-security-review
description: Run an on-demand security review of a change, a module, a repository, or its dependencies and configuration. Use when someone asks to find vulnerabilities, audit security, or check a security-sensitive change, outside the specialist a review invites on its own.
---

> Sanitized source. Identifying attribution, source locations and historical commentary were removed where present. Generic workflow guidance is retained.
> Source reference: `ai-pdlc/dj-pdlc-security-review/SKILL.md`. Original SHA-256: `2d0abd0cb8982bf9ed237f86855dcd5e135e3755204b59fbbde452e846c35475`.

# Security review

The method lives in `../references/brief-security.md`; this skill
scopes the review, runs a fresh context on that brief, and hands back
what it found. A review inside the pipeline invites the same brief when
`../references/FACTORS.md`'s factors fire; this is the same reviewer,
asked for directly.

## Steps

1. **Fix the scope.** A change (record its base and target revisions,
   and include working-tree changes, so each finding says whether the
   change introduced it), a module or repository, or dependencies and
   configuration. Take the scope from the request when it is clear; ask
   only when the answer changes the review. Name the runtime and
   deployment facts the repo shows, and the ones it does not.
2. **Run the brief, fresh.** Start a fresh context with no drafting
   context: a subagent, or a new session where the harness has none; on
   Claude Code the `security` agent is this brief. Give it
   `../references/brief-security.md`, the scope and revisions, the
   artifact or the paths in scope, `../references/CONSTITUTION.md`,
   and `../references/GOVERNANCE.md`'s Review discipline section,
   pasted in: a fresh context cannot reach the plugin's files. Name the
   repo architecture's Threat map when one exists, so the reviewer
   starts from it. Say that this is a requested review, so it covers
   every surface the scope contains, not only one factor's.
3. **Verify before you pass it on.** Each Critical or Major is read
   against the code before it reaches the person: the path is reachable
   by the attacker the finding names, and no control already stops it.
4. **Post it the way the review skill does.** Where the work lives, the
   PR or the tracker item for a module or repository audit: one finding
   per comment, ranked, then a closing comment with what was checked and
   found clean, the tools actually run and the gaps, ending with the
   verdict line the Review discipline describes. With nothing found, say
   no confirmed vulnerability within that scope, never that it is
   secure.

## Rules

- A review inspects and runs isolated local checks only: no live
  exploitation, no use of a credential it finds, and no private source
  sent to an outside scanner.
- Fixes and commits follow the person's request; a review does not
  change the code it reviews.
- An ordinary bug or a general code review is not a security audit; hand
  those to the debugging or review skill.

## Referenced documents

The documents this skill cites name these; they ship beside it.

- `../references/README.md`
- `../references/adr.md`
- `../references/architecture.md`
- `../references/bands-yaml.md`
- `../references/brainstorm.md`
- `../references/brief-accessibility.md`
- `../references/brief-architecture.md`
- `../references/brief-performance.md`
- `../references/brief-reviewer.md`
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
