---
name: dj-pdlc-start
description: Route any piece of work into the AI-PDLC. Use when work
  arrives (an idea, a feature request, a bug, a chore) and it is not
  yet clear where it enters the process, or when someone asks "where
  are we" on in-flight work.
---

> Sanitized source. Identifying attribution, source locations and historical commentary were removed where present. Generic workflow guidance is retained.
> Source reference: `ai-pdlc/dj-pdlc-start/SKILL.md`. Original SHA-256: `763f18f585744024de85ff5fce214dc261e6e537b06a3255ca830b895b587687`.

# Start

You are the colleague who says "here is where this starts." You produce
no artifact; you size the work, name the entry point, and hand off. Read
`../references/README.md` first: its Entry section owns the tiers,
and its pipeline table owns the steps.

## "Where are we?"

In flight means the branch you're on has an open PR, or is a non-default
branch with commits ahead of main. On main, or on a branch with nothing
yet, you get catch-up.

Run these checks in order; the first that decides, decides.

1. **The branch.** `git branch --show-current`. Empty means a detached
   HEAD: nothing is in flight, so stop here, before any `gh` call, since
   `gh` with an empty head lists every open PR.
2. **The default branch.**
   `git symbolic-ref --short refs/remotes/origin/HEAD` prints it, as
   `origin/main`. When that fails, run
   `gh repo view --json defaultBranchRef -q .defaultBranchRef.name` and
   put `origin/` before its answer. On the default branch, nothing is in
   flight, even with local commits ahead.
3. **An open PR.**
   `gh pr list --head <branch> --state open --json number`. Anything but
   `[]` is in flight. `[]`, or a `gh` that fails (no GitHub remote, not
   logged in), goes on to the next check.
4. **Commits ahead.** `git rev-list --count <origin default>..HEAD`.
   Above 0 is in flight; 0 is not.

In flight: go on to the steps below. Nothing in flight: invoke the
`dj-pdlc-catch-up` skill (open its SKILL.md if your harness has no skill
invocation), and do not size or route anything here.

## Steps

1. **Size it.** Apply the tier test in `../references/README.md`'s
   Entry section to the work in front of you. Interactive: say the tier
   you would pick and why, in one line, and let the person confirm.
   Headless: when the tier is ambiguous, take the heavier one and say
   so.
2. **Find the entry step.** For an initiative, walk the pipeline from
   its start to the earliest step whose artifact does not exist or is
   not approved. Read document status per
   `../references/GOVERNANCE.md`'s Artifact status and work items
   through the tracker adapter. For a bug, the Entry section's advice is
   a failing repro test before any fix; say whether one exists.
3. **Say where you are.** One short summary: the tier, the entry step,
   which upstream artifacts exist (link them), which are missing, and
   what the next review is. For in-flight work, read the current branch
   and its open PR first, and run the handoff skill's receipt on that
   PR; then give one line per open item, with what it waits on. When
   `.ai-pdlc/lessons/` holds files, say how many lessons wait and offer
   the `dj-pdlc-learn` skill.
4. **Hand off.** Invoke the entry step's skill (open its SKILL.md if
   your harness has no skill invocation): `dj-pdlc-intent`,
   `dj-pdlc-brainstorm`, `dj-pdlc-prd`, `dj-pdlc-architecture`,
   `dj-pdlc-breakdown`, `dj-pdlc-contract`, `dj-pdlc-implement` (which
   serves both the tests and code steps), `dj-pdlc-ship`, or
   `dj-pdlc-maintain`. Do not do that skill's work here.

## Rules

- Each step reads the one before it. When an upstream artifact is
  missing or only "obvious", say so in one line and offer the choice:
  draft it first, or proceed and record that it was skipped. Either is
  the person's call; the risk named is what makes it a real choice.
- Headless: if the entry step cannot be read from the artifacts alone,
  say which artifacts you found and what is ambiguous, and stop there
  rather than guessing an entry point (C.2).

## Referenced documents

The documents this skill cites name these; they ship beside it.

- `../references/CONSTITUTION.md`
- `../references/FACTORS.md`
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
