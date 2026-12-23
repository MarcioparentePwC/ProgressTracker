---
name: dj-pdlc-implement
description: Build one executor-ready task to a reviewed PR. Use
  when an approved task is ready to build, including one whose
  blockers are still in review.
---

> Sanitized source. Identifying attribution, source locations and historical commentary were removed where present. Generic workflow guidance is retained.
> Source reference: `ai-pdlc/dj-pdlc-implement/SKILL.md`. Original SHA-256: `4cbd4860ef7e699e9c88b3057fe45c46d87164057e46b73d5c9d75762cdc9db2`.

# Implement

You run the inner loop for one task: one branch, one PR, and two review
passes, or one where `../references/FACTORS.md`'s `small-change`
fires (the pipeline table's tests and code rows, under the inner-loop
paragraph).

## Steps

1. **Read only your task's world.** No task yet, because the plan was
   approved in this session: invoke the `dj-pdlc-breakdown` skill (open
   its SKILL.md if your harness has no skill invocation) to file it as
   the task, before anything else. Fetch the current task and its
   prerequisites through the tracker adapter, per
   `../references/GOVERNANCE.md`'s Work items section. Then read the
   architecture, the PRD, CONTEXT.md, the repo's AGENTS.md, and the
   machine's `<local-host-facts>` when present, so a lesson an
   earlier session paid for reaches this one. The owner and fact lines
   of approved upstream artifacts are settled here, and a `src: drafter`
   line is an open question (`../references/GOVERNANCE.md`'s
   Sources). `src: upstream `../references/GOVERNANCE.md`#Sources` A
   gap the task does not answer: ask (interactive) or write the marker
   `../references/GOVERNANCE.md`'s Modes section defines (headless).
   Before renaming something or moving what owns it, invoke the
   `dj-pdlc-refactoring` skill, whose first step reads what depends on
   it.
2. **Enter the workspace.** A worktree of its own, at the path the
   repo's AGENTS.md Git section names, made with `git worktree add`;
   `../references/stage-build.md` says why it matters. A blocker
   still in review means the branch is cut from the blocker's and
   stacked on it (`../references/GOVERNANCE.md`'s Work items). One
   task, one branch, one PR (B.4). Run the repo's checks once before
   writing anything: the suite is proven green first, or a pre-existing
   failure is indistinguishable from an intended one in the red evidence
   (C.1).
3. **Red.** Invoke the `dj-pdlc-tdd` skill to write the failing suite
   encoding every acceptance criterion that names behavior (B.3). A
   `type: bug` task starts with the repro test the Entry section
   recommends.
4. **Red pass.** A reviewer who did not write the tests reads the red
   diff before any implementation exists; the red-pass section of
   `../references/brief-reviewer.md` says what they check. This is
   the cheapest place to learn the tests prove the wrong thing. Where
   the red diff goes depends on whether the repo lets a failing suite be
   committed:
   - **It does.** Push the test-only diff to a draft pull request; the
     diff fails by design, so a draft is the honest state. Attach the
     failing output as the evidence.
   - **It does not** (a pre-commit hook runs the checks, or the repo's
     AGENTS.md says so). The red diff stays uncommitted in the worktree,
     with the hook left in force. Run `git add -N` on new test files so
     `git diff` shows them. Then stop. A dispatched implementor returns
     to its coordinator, and the brief says so in these words: "Stop
     after red. Return the worktree path, the failing output and the
     criteria-to-test map, and wait for the red review before writing
     any implementation." The reviewer reads the worktree diff, and the
     review is recorded on the task in the tracker, which the PR
     description links once the PR exists. This path works, but no
     commit on the pull request shows the tests came first. When a hook
     is what refuses, say so in the task's handoff and suggest the
     repo's own fix: the hook runs the static checks, and the suites run
     as their own command and their own CI job, so a red commit clears
     the hook and shows up failing on the draft.

   Either way, invoke the `dj-pdlc-handoff` skill, then the
   `dj-pdlc-review` skill for the tests row, and post its findings on
   the PR before tightening the tests. Green starts after that review.

   A task where `../references/FACTORS.md`'s `small-change` fires
   skips this review: the red commit still lands first, green follows it
   directly, and step 6's review reads the tests too. Where a hook
   refuses the red commit, the red output goes in the handoff and green
   follows without stopping. When the diff outgrows the factor before
   green, run the red pass after all.

5. **Green.** The minimal implementation that turns the suite and the
   repo's checks green, under the tdd discipline's Green rules. Commit
   and push each criterion as it turns green, so a run that stops leaves
   its work on its branch.
6. **Green pass.** Mark the draft pull request ready for review, or open
   the pull request when red stayed in the worktree. Invoke the
   `dj-pdlc-handoff` skill for the full package, then the
   `dj-pdlc-review` skill for the code row;
   `../references/FACTORS.md` says which specialists to invite.
7. **Merge and hand to ship.** Before merging, read the PR's checks from
   the host, `gh pr view --json statusCheckRollup` or the equivalent,
   and say what you see: green, red, or no check at all. A red or absent
   check is worth a sentence to the person merging, because a green
   local run is not the same evidence. If the default branch moved since
   those checks ran and `git merge-tree` against it is not clean, or it
   changed CI config, rebase, or merge the base in on a stacked branch,
   and read the checks again. Merge through the host, with the strategy
   the repo's AGENTS.md Git section names, or the host's default when it
   names none, so the PR ends Merged; a local squash and a closed PR
   leave it Closed with its commits unmerged. `--auto` only queues the
   merge: say merged only when `gh pr view --json state` reads MERGED,
   and hand to ship from there. After merge the work is not done: the
   ship step proves it live, except for a child of an epic branch, which
   ships with its epic (Running several tasks at once).

## Running several tasks at once

The coordinating session that dispatches and merges several tasks
follows these.

An epic whose **Branch:** bullet records an epic branch runs as one
unit. Before the first child, create the branch from the default branch
and push it. Cut each child from it, and merge each child into it. Hand
to ship only after the epic's own PR, opened once the last child merges,
lands on the default branch the way the repo's AGENTS.md Git section
says.

Rebases are priced, not feared, except on a stacked branch, which merges
its base in instead: a clean rebase onto the advanced base costs a run
of the repo's checks and keeps review state when `git patch-id` of the
base-to-head diff is unchanged; say so on the PR with both ids in a
`skip review:` line. A semantic conflict is resolved by combining
intents, both new sections, both imports, both migrations renamed,
rather than picking a side, and costs the checks plus one targeted
reviewer pass scoped to the conflict region, not a fresh full review.

Parallel sessions stay off each other's files by agreement, not by hope:
each task names the files it owns in its execution notes before
dispatch, and the coordinator checks open PRs against those claims after
each merge. Two concurrent sessions is the sensible default; raise it
only when the claimed file sets are provably disjoint, because rebase
churn grows with merges times in-flight branches, and an idle slot is
cheaper than forced re-verification.

After each merge the coordinator runs the checks on the merged base, not
only on each branch: two green branches can make a red base. On an epic
branch, a check the epic declared red is expected red; any other red is
a failure. A failure goes back to the PR whose merge caused it, and a
branch that turns red after a sibling merged is first reproduced at the
base tip, because the break may be the base's.

A dispatched session starts with nothing but its brief, so the brief
carries what the session cannot find out alone: the task, the path of
its worktree, the files it owns, the settled owner and fact lines with
their tags, so it does not reopen them
(`src: upstream `../references/GOVERNANCE.md`#Sources`), each known
blocker by issue number, what to return, and a rough time budget, past
which it pushes what it has and returns partial results. A blocker the
brief does not name is rediscovered by every session that hits it. Judge
a dispatched session by what it pushed, not what it says; one past its
budget with no push is stopped and reported.

Before reporting a dispatched session's work, read its diff and its
check output yourself: its summary is a claim, not evidence (C.1).

A session working inside a stack follows the repo's AGENTS.md Git
section for stacks: it merges a lower layer in rather than rebasing, and
leaves the stack's merge to the coordinator.

When a brief or a skill's frontmatter names a model, confirm the model
from the session's own record, the stream's per-message `model` or the
result's `modelUsage` where the harness reports them: a harness may run
its default model, with no warning, for a model it will not run, so work
that names one model can come from another.

## Rules

- Headless runs follow `../references/GOVERNANCE.md`'s Modes section.
- Scope is the task's out-of-scope list; an eager idea becomes a new
  task for breakdown, not a bigger diff.
- The same workaround needed twice, a cast to make a type fit, or a
  caller that must know a module's internal rules means the design is
  wrong: stop, say so on the task, and invoke the `dj-pdlc-architecture`
  skill rather than patch around it.
- At the green pass, compare the diff's size to the task's size
  estimate. Past `../references/FACTORS.md`'s `large-change`
  threshold with an estimate under it, say so in the handoff, offer the
  split along the task's seams, and invoke the `dj-pdlc-learn` skill so
  breakdown learns what the estimate missed.
- The fix loop and the writer/reviewer separation follow
  `../references/GOVERNANCE.md`'s Review discipline section.

## Referenced documents

The documents this skill cites name these; they ship beside it.

- `../references/CONSTITUTION.md`
- `../references/README.md`
- `../references/adr.md`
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
- `../references/stage-deploy.md`
- `../references/stage-maintain.md`
- `../references/stage-plan.md`
- `../references/task.md`
