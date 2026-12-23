> Sanitized source. Identifying attribution, source locations and historical commentary were removed where present. Generic workflow guidance is retained.
> Source reference: `ai-pdlc/dj-pdlc-architecture/references/stage-build.md`. Original SHA-256: `d881dfef31b4709b000f67ec8d17e6c6ddec0d357ed0b844796fa842aa7c79c5`.

# Build

Each task starts from an approved work item, institutional knowledge is
files the agent reads, and every session verifies its own work. Steps:
contract, tests, code (the pipeline table in README.md says who looks at
each); together they are the inner loop, run once per task.

## What changes

The contract merges first and unblocks parallel work. Every task starts
from an approved work item and verifies its own work before a person
sees it. The README's inner-loop paragraph owns the review passes and
the parallelism rule; breakdown's native tracker dependency edges are
the parallelism map, and one engineer steers several sessions.

The rules for running several tasks at once live in the implement skill,
in its section of that name, where the coordinating session reads them.

## Workspace entry

Each task gets a workspace of its own: a git worktree on its own branch,
cut from the base and at the path the repo's AGENTS.md Git section
names. A task whose epic's **Branch:** bullet records an epic branch
names that branch as its base. Worktrees share one `.git`, so hooks,
config, remotes, refs and the stash are repo-wide: a fixture that needs
to mutate any of them belongs in a throwaway `mktemp -d` repo, never in
the worktree. Run the repo's checks in the worktree before editing and
on resume, so a pre-existing failure is told apart from one you caused.

## How to execute

- **contract**: invoke the `dj-pdlc-contract` skill. Definitions only;
  types compile as the evidence.
- **tests and code**: invoke the `dj-pdlc-implement` skill per task; it
  runs the tdd discipline and both review passes.
- **Feedback loop**: every session gets a way to verify its own work,
  and the repo treats that surface as an investment, not a given: at
  minimum the repo's checks, a build, or a screenshot diff. At best a
  per-session instance of the running system whose logs and metrics the
  session can inspect, torn down with the session, so the agent
  reproduces the bug, validates the fix, and attaches the evidence
  itself. The repo's AGENTS.md records what its surface provides, and
  the verification skill builds one where none exists (invoke the
  `dj-pdlc-verification` skill). Verification is part of done (C.1). A
  check or lint failure message is written for the agent that reads it:
  it names the violation and the remediation, because the message lands
  in the context of the run that will fix it.
- **Institutional knowledge**: the repo's AGENTS.md (or CLAUDE.md)
  carries what a new joiner needs. A mistake made twice becomes a line
  in it, and an agent failing or thrashing at a task routes through the
  learn skill the same way: the fix is a missing capability with an
  owner, not a longer prompt. Practice that should be applied
  consistently becomes a skill; practice the repo wants held
  mechanically gets a linter rule or a test the repo's own checks run
  (B.2).

## Where decisions land

The review at each pass is recorded on the PR (GOVERNANCE.md's Review
discipline section). Factors invite specialists per FACTORS.md. A repo
that wants a practice held per action, protected paths, credential
hygiene, a test-file lock during a bug fix, writes its own hook for it;
the package ships none.

## How to measure

Share of tasks merging from the first implementation pass, and time from
plan approval to merged PR. Rework cycles per change. How often a
repeated mistake shows the knowledge file failed to catch it.
