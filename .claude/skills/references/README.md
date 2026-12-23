> Sanitized source. Identifying attribution, source locations and historical commentary were removed where present. Generic workflow guidance is retained.
> Source reference: `ai-pdlc/dj-pdlc-architecture/references/README.md`. Original SHA-256: `c5030893f97d29994671658bba564de2b2c2d53c4e7342f6d71c1e83175c316a`.

# AI-PDLC

A principal engineer and a product manager on your team, as skills for
your coding agent. They help you build great software products
efficiently: with the right information in front of you at each step,
and in the right way, by the engineering principles that hold up. The
product manager half knows what a sharp intent, a real problem
statement, a PRD and a well-sliced epic look like, and asks the
questions that get there. The principal engineer half knows what a sound
architecture, a contract, a test suite that is the spec, a reviewable PR
and a proven deploy look like, and reviews your work with fresh eyes,
findings ranked, reasons given. Both tell you what they see and what
they would do. Neither stops you. Every decision is yours.

<!-- prettier-ignore-start -->
<!-- cycle-begin: generated from the pipeline table by scripts/pipeline-gen.sh -->
*Zoom in: [Plan](../local-956240fe1bdde008/stage-plan.md) · [Build](../../02_Development_Practices/local-f611811d694caf83/stage-build.md) · [Deploy](../../06_Governance_and_Security/local-5c6d3868a3d528b4/stage-deploy.md) · [Maintain](../../07_Observability/local-016b6fee018fd91e/stage-maintain.md)*
<!-- cycle-end -->
<!-- prettier-ignore-end -->

The pipeline is a loop, not a line. Anything can start it: a person with
an idea, a ticket, an incident, a metric that drifted in production.
Each step leaves a durable artifact the next step reads, so a second
session, a colleague or a reviewer can pick the work up without the
conversation that produced it. Maintain watches what shipped and files
the next intent.

## The pipeline

<!-- prettier-ignore-start -->

<!-- pipeline-begin: generated from the pipeline table by scripts/pipeline-gen.sh -->
<!-- pipeline-end -->

<!-- prettier-ignore-end -->

_Each labeled arrow is a review: a fresh-context read of the artifact
before the next step builds on it. The person named in the last column
is the one whose call it is._

| Stage                         | Step                                            | Artifact                  | Home               | Review              | Who should look                             |
| ----------------------------- | ----------------------------------------------- | ------------------------- | ------------------ | ------------------- | ------------------------------------------- |
| [Plan](../local-956240fe1bdde008/stage-plan.md)         | intent             | intent                    | docs/intents/      | intent review       | the product lead                            |
| [Plan](../local-956240fe1bdde008/stage-plan.md)         | brainstorm     | brainstorm.md             | docs/brainstorm/   | brainstorm review   | the product, design and engineering leads   |
| [Plan](../local-956240fe1bdde008/stage-plan.md)         | prd                   | prd.md                    | docs/prd/          | PRD review          | the product lead                            |
| [Plan](../local-956240fe1bdde008/stage-plan.md)         | architecture | architecture.md           | docs/architecture/ | architecture review | the engineering lead                        |
| [Plan](../local-956240fe1bdde008/stage-plan.md)         | breakdown       | epic + tasks              | tracker            | slicing + AC review | the tech lead                               |
| [Build](../../02_Development_Practices/local-f611811d694caf83/stage-build.md)       | contract         | schemas, APIs, types      | repo PR            | contract review     | the engineer                                |
| [Build](../../02_Development_Practices/local-f611811d694caf83/stage-build.md)       | tests           | red test suite            | PR, first pass     | test review         | the engineer, with a fresh-context reviewer |
| [Build](../../02_Development_Practices/local-f611811d694caf83/stage-build.md)       | code            | green implementation      | PR, second pass    | code review         | the engineer, with a fresh-context reviewer |
| [Deploy](../../06_Governance_and_Security/local-5c6d3868a3d528b4/stage-deploy.md)     | ship                 | live system               | PR comment         | prove-live check    | the engineer                                |
| [Maintain](../../07_Observability/local-016b6fee018fd91e/stage-maintain.md) | maintain         | control bands + incidents | repo + monitoring  | ops review          | the engineer                                |

Homes are directories in the repo: the reviewed artifact lands where its
row says, so every later step can read it. Work items live in the
tracker; GOVERNANCE.md says how. Roles are generic; a repo names the
people in its AGENTS.md if it wants to.

Steps contract through code are the **inner loop**: run once per task,
fresh context each; a task starts while its blockers are still in
review, stacked on them, so tasks can run as parallel sessions. The PRD
and the architecture are read by every inner-loop run. Their owner and
fact lines are settled there, not reopened; a drafter line stays an open
question (GOVERNANCE.md's Sources).
`src: upstream GOVERNANCE.md#Sources` Tests and code share one PR with
two review passes, or one where FACTORS.md's `small-change` fires: red
first, where a reviewer who did not write the tests reads them against
the acceptance criteria before any implementation exists (the red-pass
section of `brief-reviewer.md` says what it checks); then green, the
full review. The red pass is the cheapest place to learn the tests prove
the wrong thing, which is why it is separate. Under `small-change` the
one pass reads both, after green.

Testing is machinery, not a step: every session verifies its own work
before a person sees it (C.1). Continuous evals test the agent
configuration this package ships (the skills and briefs) the way code is
tested; the cases live in `evals/` (external reference omitted) and their README says
what runs today.

## The loop

Every step is the same three moves.

1. **DRAFT.** The accountable person and the agent produce the artifact,
   in a live session or a headless run.
2. **REVIEW.** A fresh-context reviewer, one who did not draft it, reads
   it against two things: the artifact upstream of it, and the
   constitution (CONSTITUTION.md). Findings come ranked by severity,
   each with a concrete failure scenario. FACTORS.md says when to invite
   a specialist alongside.
3. **APPROVE.** The person in the row's last column reads the review and
   decides: go, change, or stop. The decision is recorded where the
   artifact lives, and the next step reads it.

## Entry: where does work start?

Size the ask first; it decides how much of the pipeline earns its keep.

- **Trivial.** The diff is describable in one sentence. Fix it; PR
  review is the only review, and the seed's "Before any code"
  (`seed-AGENTS.md`) says what the PR writes in place of a work item.
- **Standard.** One task, obvious architecture. Enter at breakdown:
  write one executor-ready task, run the inner loop. A plan approved in
  a session enters here too, before any code is written.
- **Initiative.** Everything else. Enter at the earliest step whose
  artifact is missing.

Enter at any step whose upstream artifacts exist or are obvious. Each
step reads the one before it; when one is missing, say so in one line
and either draft it or carry on with the risk named. For a bug, the
recommendation is a failing repro test before the fix, executed rather
than narrated: it is the one artifact that proves the fix fixed the
thing. Research spikes and prototypes are detours from any step; their
output is an answer, never kept code.

The `start` skill, invoked as
`dj-pdlc-start`, does this sizing with you and hands off to the right
step.

## Zoom in

- The stage playbooks, what changes, how to execute, how to measure:
  [plan](../local-956240fe1bdde008/stage-plan.md), [build](../../02_Development_Practices/local-f611811d694caf83/stage-build.md),
  [deploy](../../06_Governance_and_Security/local-5c6d3868a3d528b4/stage-deploy.md), [maintain](../../07_Observability/local-016b6fee018fd91e/stage-maintain.md).
- [`GOVERNANCE.md`](../local-5d787ff0df5d832d/GOVERNANCE.md): how the team works: modes, where
  work items and documents live, the writing standard, how reviews run.
- [`CONSTITUTION.md`](../../06_Governance_and_Security/local-da55061ff6a723e3/CONSTITUTION.md): the engineering principles
  reviews cite. [`FACTORS.md`](../../06_Governance_and_Security/local-2476cfe313043bdf/FACTORS.md): the risk signals that say
  when to invite a specialist reviewer.
- The skills: the process as invocable skills, one per step
  plus the craft skills, shipped as the `dj-pdlc` plugin so every step
  is invocable as `dj-pdlc-<step>`.
- The reviewer briefs, beside this file: [reviewer](../../06_Governance_and_Security/local-7ffc457d19ac6e13/brief-reviewer.md),
  [security](../../06_Governance_and_Security/local-0effd8a0e0f1e812/brief-security.md), [architecture](../../04_Platform_Architecture/local-b49e8633f0ccbc81/brief-architecture.md),
  [performance](../../02_Development_Practices/local-05989cee78a98d0c/brief-performance.md),
  [accessibility](../../02_Development_Practices/local-ddfe5817e916e2ee/brief-accessibility.md); on Claude Code they ship as
  agents.
- The artifact templates, beside this file: the shape of each artifact,
  [intent](../local-332e8c8bff60b619/intent.md), [brainstorm](../local-b00ae44e312e2b32/brainstorm.md), [prd](../local-f71e18afe83a3895/prd.md),
  [architecture](../../04_Platform_Architecture/local-0e263f8d96a44620/architecture.md), [adr](../../04_Platform_Architecture/local-51ad1d690f8c7a58/adr.md), [epic](../local-082da15e01f2059c/epic.md),
  [task](../../02_Development_Practices/local-08b2bad0a4488b9a/task.md), [debt](../../02_Development_Practices/local-b9103417cc2caa57/debt.md), [okrs](../../05_Success_Measures_and_KPIs/local-20800f607682f3fa/okrs.md).
- Design rationale: `docs/specs/` (external reference omitted). Start with the
  newest decision record.

## Install

The skills, briefs, templates and these documents ship as one plugin.
Each person installs it once per machine, and one version serves every
repo. Two deliveries carry the same content.

**Managed delivery.** The plugin is `dj-pdlc`. An entitled machine
gets it on the next News OS refresh, in every harness News OS supports,
and each skill is invocable as `dj-pdlc-<step>`. `nc-os plugins` shows
it; `nc-os plugins dj-pdlc disable` opts a machine out.

**Claude Code marketplace (everyone else).**

```
claude plugin marketplace add <upstream-repository>
claude plugin install ai-pdlc@ai-pdlc
```

`claude plugin update ai-pdlc@ai-pdlc` takes a newer version.

Nothing is installed into a repo: no CI, no hooks, no config, no
scripts. A repo that wants a starting `AGENTS.md`, `CONTEXT.md` or
`CODEOWNERS` line for its PRDs can take one from the
`init` skill, once, and then it is the
repo's. The seed's Process block carries the rules every session follows
whether or not a skill runs; the marketplace delivery also prints that
block at session start in a repo that names `ai-pdlc` but whose own file
lacks it.

**Switching deliveries.** Install the other one, run its `init` once so
the repo's Process block names the installed skills, then remove the
first: `claude plugin uninstall ai-pdlc@ai-pdlc`, or
`nc-os plugins dj-pdlc disable`.
