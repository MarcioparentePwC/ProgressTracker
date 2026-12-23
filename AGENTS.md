# AIPDLC@DJ

A local sandbox for testing the AI-PDLC skills in Claude Code, for the person who owns this repo. [NEEDS CLARIFICATION: one-paragraph description of what this system does and for whom | recommended: replace this line with the owner's own paragraph]

## Commands

[NEEDS CLARIFICATION: `make` is not installed on this machine and there is no code yet, so no build, test or lint commands exist | recommended: add a Makefile with `help` and `check` targets when the first code lands]

The `makefile` skill the process mentions is not available in this install.

## Git

Defaults: change a line here to override it.

- Commits follow Conventional Commits: `<type>(<scope>): <subject>`,
  imperative, under 72 characters; the body says why.
- Branches are `<kind>/<issue>-<slug>`, or `<kind>/<slug>` with no
  issue, where kind is `feature`, `fix`, `refactor`, `chore` or `docs`.
- A worktree lives flat under `.worktrees/`, named for its branch
  without the kind: `feature/example-change` is
  `.worktrees/example-change`, and with no issue the slug is the
  name, `chore/fix-readme-typo` is `.worktrees/fix-readme-typo`. A
  read-only checkout for comparing is named for what it is,
  `.worktrees/main-control`. By hand:
  `git worktree add ".worktrees/${branch#*/}" -b "$branch" origin/HEAD`,
  which branches from the default branch, whatever it is named; a child
  of an epic with an epic branch branches from `origin/<epic branch>`
  instead. A dispatched agent gets the worktree's path in its brief. Add
  `.worktrees/` to `.gitignore`.
- A task's PR targets the default branch and squash-merges through the
  host, so it ends Merged. When its epic records an epic branch, named
  `<kind>/<issue>-<slug>` for the epic's issue, the children
  squash-merge into that branch instead, and the epic branch merges into
  the default branch with a merge commit, not a squash. A PR into any
  branch but the default closes no issue, so the epic's own PR carries
  `Closes #<child>` for each child.
- The default branch reads as one commit per PR, so
  `git log --first-parent` is the change log. The only merge commits on
  it are an epic branch's, and a release flow's where this file names
  one; every other PR squashes, whoever presses the button.
- The PR title is the squash commit's subject, in the form above, with
  no issue number: the host appends `(#<pr>)` unless the merge passes
  the subject, which then carries it, and the work item lives in the
  body's work-item line.
- Merge with
  `gh pr merge <n> --squash --subject "<PR title> (#<n>)" --body "<why>"`:
  the subject is passed because the host's default can take a one-commit
  PR's commit subject instead, and the body is a sentence or two on why,
  in place of the host's default list of branch commits. Branch commits
  are working notes, and the squash drops them. `gh stack merge` takes
  neither flag, so a stack's layers get the host's defaults; the setting
  below makes their subject right.
- A repo that wants this held, not remembered, sets the squash commit
  title to the PR title, and a ruleset on the default branch whose
  allowed merge methods are squash only. An epic branch's or a release
  flow's merge commit is then made by someone on the ruleset's bypass
  list; check that the bypass covers merge methods before relying on it.
- A PR that builds on another open PR is stacked with the `gh stack`
  extension, so the chain of bases lives on the host. Check for it
  first: `gh stack --version` fails when it is not installed. Then say
  so, give `gh extension install github/gh-stack`, and chain by hand
  until it is: open each PR with `--base` set to the branch below it.
  Once it is installed, `gh stack link` over the open PRs adopts them.
  - Link bottom to top with
    `gh stack link --base <trunk> <bottom> ... <top>`. `--base` defaults
    to the default branch; name it anyway, because a stack inside an
    epic targets the epic branch. `link` needs no local stack tracking,
    so it never rebases a branch another session works in.
  - Nobody rebases or force-pushes a stacked branch. A layer takes a
    lower layer's change by merging it in.
  - Every layer squash-merges into the trunk, as an unstacked PR into
    that branch would; no layer merges into the layer below it.
    `gh stack merge <pr> --squash` merges that PR and every unmerged PR
    below it, all or nothing. Always pass the method: without one it
    reuses the last method used. It checks only that each layer is open
    and not a draft, so first read each layer below with `gh pr view`
    and confirm it is approved and its checks are green. A refusal is a
    stop, never something to work around.
  - Chained by hand, merge from the bottom: squash the lowest PR into
    the trunk, then set the next PR's base to the trunk
    (`gh pr edit <n> --base <trunk>`) before merging it, so it never
    lands in the branch below. If it then conflicts, merge the trunk
    into its branch.
- Never force-push the default branch.

## Process

<!-- ai-pdlc-seed-begin v3 -->

This repo works with AI-PDLC. The skills are the `dj-pdlc` plugin,
installed once per person; enter via `dj-pdlc-start`. Principles:
CONSTITUTION.md in that plugin, plus the repo rules below. A hand-off
names the next skill as `dj-pdlc-<name>`: invoke it by that name, or
open its SKILL.md where the harness has no skill invocation. These rules
hold in every session, whether or not a skill is running; a line in this
file outside this block overrides any of them. The init skill replaces
the block on upgrade, so edit outside it.

### Before any code

- **Trivial work** (the pipeline README's Entry section: the diff fits
  in one sentence): do it. Its PR says
  `**Work item:** none, because trivial`.
- **Anything else is a tracker item before anyone writes its code.**
  When the person approves a plan, invoke the `dj-pdlc-breakdown` skill
  to file it as a task in this repo's tracker (GitHub issues, for a
  GitHub repo), then build. The approval covers the filing, so do not
  ask again.
- **Assign whoever does the work when it starts, not at filing; its PR
  says `Closes #N`, or `Refs #N` if partial** (GOVERNANCE.md's Work
  items section). Where the repo links a board, move the card with the
  github-tracker skill's issue-status script.

### Call the skill at its moment

| The moment                                                                  | Skill                |
| --------------------------------------------------------------------------- | -------------------- |
| New work, or "where are we?", "what's next?"                                | dj-pdlc-start        |
| "Catch me up", or what happened in the repo over a time                     | dj-pdlc-catch-up     |
| The person approves a plan, or asks for an issue                            | dj-pdlc-breakdown    |
| About to write code for a filed task                                        | dj-pdlc-implement    |
| A bug, a failing test, a red check, an error: before any fix                | dj-pdlc-debugging    |
| Writing or changing a design doc, ARCHITECTURE.md or an ADR                 | dj-pdlc-architecture |
| Writing or changing a PRD or a product's scope                              | dj-pdlc-prd          |
| About to open a PR or ask anyone to review anything                         | dj-pdlc-handoff      |
| Something is ready for review                                               | dj-pdlc-review       |
| A PR merged and nobody has seen it work live                                | dj-pdlc-ship         |
| "How do I know this works?" with no way to run it                           | dj-pdlc-verification |
| The person corrects you, repeats an instruction, or an assumption was wrong | dj-pdlc-learn        |

### Writing to the person

They read you between other threads, so a reply stands alone and fits on
one screen, about fifteen lines. A review or PR comment that carries
pasted evidence follows its own section and still opens with its
takeaway.

- The first line is the takeaway: what changed and what you need from
  them, or that nothing is needed.
- Every issue, PR, ADR, section or criterion number you name gets a
  plain-words gloss in parentheses the first time: "#<issue> (ClickHouse S3
  backups, weekly full and daily incremental)", "AC2 (the plan is filed
  before the first commit)". A bare number makes them stop and look it
  up. In a list of issues, each one gets its own few words: "close #<issue>
  (approvals) and #<issue> (grants)", not "close #<issue> and #<issue>".
- Then only what they need to act on. Evidence, file paths and history
  go below the ask, or are left out.
- A claim you did not check says so: measured, read in the code, or a
  guess.
- At most three decisions in one message, unless they ask for all of
  them; hold the rest for the next.
- A decision reads cold, without this session: its first sentence says
  what the thing is in plain words; then a concrete example of what
  happens today and what would happen after; then why it matters, or
  that it barely does; then the options, lettered, your recommendation
  first with its reason. A sentence or two per part is enough.
- A recap or reminder restates a pending question in full, or does not
  re-ask it. A proposed edit is shown as a diff.
- A status is three lines: what changed, what is waiting on them, and
  what comes next.
- When they ask you to clarify, re-ask the same question one level
  simpler, with an example.

<!-- ai-pdlc-seed-end -->

### How the skills are installed here

This repo does not use the `dj-pdlc` plugin. The skills are installed as project skills under `.claude/skills/`, invoked as `/dj-pdlc-<name>`, and the documents they cite (CONSTITUTION.md, GOVERNANCE.md, FACTORS.md, the templates and the reviewer briefs) are in `.claude/skills/references/`. This note overrides the Process block's mention of the plugin. The five reviewer agents are in `.claude/agents/`.


## Where knowledge lives

This file is a map, never a manual: a rule that outgrows a pointer moves
to the file that owns it, with the pointer left behind. The tree:

- `CONTEXT.md`: the glossary (A.6).
- `docs/brainstorm/`: approved brainstorm snapshots.
- `docs/prd/<slug>.md`: the PRD, evergreen, one per milestone or per
  project.
- `docs/architecture/<slug>.md`: the architecture, paired with its PRD
  by slug.
- `docs/adr/`: decisions that met the ADR bar.
- `docs/generated/`: docs derived from code (D.5), never hand-edited.
- `docs/references/`: vendored third-party reference docs, so dependency
  knowledge is readable from the repo.
- The configured tracker: work items, including deferred work.

Directories appear when the first artifact lands.

## Repo rules

Repo articles, cited in reviews like constitution articles:

- **R.1 [name].** [Domain policy or a hard-won fact the code cannot say,
  stated plainly. Keep lean: would removing it cause mistakes?]
