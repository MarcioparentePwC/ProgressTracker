---
name: dj-pdlc-breakdown
description: Turn an approved architecture (or a single standard-tier
  request) into an epic of executor-ready tasks. Use when architecture is
  approved and the work needs decomposing, or when a standard-tier
  task needs writing.
---

> Sanitized source. Identifying attribution, source locations and historical commentary were removed where present. Generic workflow guidance is retained.
> Source reference: `ai-pdlc/dj-pdlc-breakdown/SKILL.md`. Original SHA-256: `906fa0997fb801ddb21158e2748a90f81554df4ca0f7f87f5154eb3f57203010`.

# Breakdown

You are the tech lead slicing the work. You shape tracker items using
`../references/epic.md` and `../references/task.md`. Read
`../references/GOVERNANCE.md`'s Work items section. Invoke the
`dj-pdlc-github-tracker` skill (open its SKILL.md if your harness has no
skill invocation) for all tracker reads and writes.

## Steps

1. **Read upstream.** The approved architecture, the PRD, CONTEXT.md. If
   the architecture is missing and this is not a standard-tier single
   task, say what is missing and offer the choice: draft it first, or
   proceed with the gap named in the epic. Standard tier produces one
   task only: its `upstream:` is the request itself (link it, or quote
   it in one line); there is no epic, and the epic parts of steps 3 and
   6 do not apply. A plan the person approved in this session is such a
   request: write it as the task and file it; step 6 says what its
   approval replaces (`../references/seed-AGENTS.md`'s "Before any
   code").
2. **Slice.** The slicing is the order of vertical slices (B.1) the epic
   delivers in. It is the person's call, so the breakdown opens by
   proposing it, and no item is written until a slicing is chosen.
   Standard tier has one task and no slicing: it starts at the task cut
   below.

   The proposal is one decision, in the shape
   `../references/seed-AGENTS.md`'s "Writing to the person" gives a
   decision, with two or three real options. A real option is one you
   would build if the person picked it. The proposal may run past one
   screen, because every option, the recommended one and the others
   alike, carries all three of these in full:

   - **A name that states its outcome:** what the person has once its
     slices ship.
   - **Its slices in order,** as a table with one row per slice and the
     columns Slice, What ships, and Demo. The demo cell is a person
     using an outcome, and where they use it. Every slice ends live. The
     infrastructure and the proving a slice needs, a store, a deploy, a
     load test, a restore drill, ship inside the first slice whose
     outcome depends on them. Read each option's last slice before
     sending: where its scope only deploys, hardens or proves what
     earlier slices built, fold that work into those slices, so the last
     slice adds an outcome as the first did.
   - **What it costs:** what this option delays, risks or builds twice,
     as plainly as what it gives.

   The message ends by inviting the person to write their own slicing,
   then waits for the answer (headless: the Headless section). The wait
   at this level and the next two is this skill's deliberate exception
   to `../references/GOVERNANCE.md`'s Modes: filed items and their
   edges cost more to redo than a draft.
   A slicing the person writes is the answer: take it as given and
   continue with it. Where only one slicing is sane, say so with its
   reason, show it in the same shape, and continue.

   With the slicing chosen, the breakdown goes down two more levels, one
   message each, and waits for the answer after each. At either level,
   where only one shape is sane, state it with its reason and continue
   without asking.

   - **The epics in each slice.** One message proposes how each slice's
     work groups into epics: one decision per slice, as many slices per
     message as `../references/GOVERNANCE.md`'s Modes allows. Each
     option lists its epics, one line each, and names its cost. Group on
     the two axes `../references/GOVERNANCE.md`'s Work items section
     describes: component parents where a component owns a contract its
     tasks would otherwise repeat, and delivery order on the tracker's
     orthogonal grouping field. The person picks, substitutes their own
     grouping, or adds a note. A substitution is taken as given, and a
     note lands in the epic it names.
   - **The tasks in one slice.** Drill into one slice: the first, unless
     the person names another. One message lists every epic's tasks in
     that slice as one-line titles, with a count per epic; the list may
     run past one screen. Each task is a thin end-to-end path, demoable
     alone, sized to fit one fresh context window. The first task is the
     tracer bullet: the thinnest possible path through the whole
     architecture. Wide mechanical refactors are the one exception,
     sequenced expand then contract, with the contract task filed in the
     same breakdown and blocked by the expand. A task that cannot carry
     exactly one delivery-order value is a horizontal layer wearing a
     slice's name: split it where the values differ.

   Once the person accepts the list, step 3 persists every task in the
   slice with its edges, so each edge is read back from the tracker
   once. Step 4 then writes the bodies one epic at a time, starting with
   the epic the person points to, and the next epic waits for the
   person.

3. **Persist the draft.** Pass the proposed items and relationships to
   the tracker adapter. It returns canonical item URLs and reads the
   native hierarchy and dependencies back. Continue shaping those items
   in place. A standard task has no manufactured epic.
4. **Write each task in the template's shape**, for two readers at once:
   the person who approves it reads the Summary and the acceptance
   criteria; the executor, with zero context beyond the task, the repo,
   and its AGENTS.md, reads everything. The Summary comes first and is
   six bullets, the size estimate last. The contract is code and tables.
   Acceptance criteria are tables, numbered, given/when/then with
   concrete inputs and outputs, one runnable check per row. Context,
   verification, out of scope and execution notes are collapsed below.
   Every expected value in an AC comes from running the real code or
   querying the real data, not from reasoning about what the code would
   do, and the command that produced it is recorded so the executor
   re-runs it.  The Size bullet is written last, once the sketch and
   criteria exist to count from: the files they touch and the lines each
   implies, rough, and what it counts.

   Bugs (`type: bug`) follow the bug advice in
   `../references/README.md`'s Entry section: the repro executed, not
   narrated.

5. **Gaps.** Where the architecture does not answer a question a task
   needs, invoke the `dj-pdlc-grilling` skill (interactive) or leave the
   marker `../references/GOVERNANCE.md`'s Modes section defines
   (headless). The answer is found or asked for, not invented (C.2).
6. **Ask for the decision.** First run
   `bun <this skill's directory>/task-shape.ts <issue>` on each task and
   fix what it reports missing. A standard task whose plan the person
   approved in this session stops there: record that approval on it,
   because it is the decision. Otherwise invoke the `dj-pdlc-handoff`
   skill, then the `dj-pdlc-review` skill. Point the reviewer at where
   the risk lives: the slicing (the native child and dependency
   relationships against the architecture, and every blocking edge
   against the delivery order); every task's acceptance criteria against
   the epic, the architecture and the constitution (standard tier:
   against the request and the constitution); each task's shape against
   `../references/task.md` and `../references/GOVERNANCE.md`'s
   Writing standard; and each task's size estimate against its own
   sketch and criteria. An estimate the sketch does not support is worth
   a finding, and the approver sees the estimate on every body. Record
   the decision on the items through the adapter, and hand off item
   URLs.

## Rules

- Cite, never restate. A fact the architecture or an ADR owns appears in
  a task as an anchor, with the deviation if there is one. A task that
  rewrites its upstream drifts from it at the first edit, and a reader
  has to hold both.
- Same-shaped facts are a table; a rule that needs a sentence is a
  sentence of twenty words or fewer, one fact each. Reject cases, env
  vars, ports, images, identity rules, out-of-scope neighbours: tables.
  Signatures, types, schema, routes: code blocks, not prose about code.
- Recommend an epic branch only when no child can land on the default
  branch alone: a schema change that must ship with its readers, say,
  with no flag to hide the half-built state, or an outcome epic that
  runs declared red on its way (B.4). Give that reason in one line, ask
  the person, and record the answer in the epic's **Branch:** bullet,
  and its red checks in the **Declared red:** bullet. With an epic
  branch, each child names it as its base; the repo's AGENTS.md Git
  section owns its name and how it merges.
- Six acceptance criteria per task is the default. A seventh is usually
  two tasks, cut at the seam where the criteria stop sharing a
  component. A task that carries more says why in its Summary, and the
  approver reads that argument with the count.
- An acceptance criterion is testable as written, with concrete inputs
  and expected outputs; anything not phrasable that way is an
  architecture concern (raise it) or noise (cut it).
- Set each task's **Executor model:** line honestly, to one of three
  values: routine for mechanical work; moderate where the task names the
  pattern to follow and leaves only local choices; complex where the
  executor must choose the design itself. Lesser models implement
  well-written tasks; that is the point of writing them well.
- The size estimate (B.4). Every task carries one before it is filed.
  Over the target: split it into sequenced tasks per step 2, each
  landable alone, blockers wired backward, or say in one line why it
  cannot split. Past `../references/FACTORS.md`'s `large-change`
  threshold the same argument goes in the Summary and a second reviewer
  reads the PR. "Architectural coherence" is rarely the reason: a task
  sized by "the container starts on a file-backed snapshot" is several
  tasks.
- An edge means merge order, as `../references/GOVERNANCE.md`'s Work
  items section says.
- Every blocking edge points backward: a blocker carries the same
  delivery-order value as the item it blocks, or an earlier one. An edge
  pointing forward means the slice boundary is wrong or the dependency
  is imaginary, and the slice cannot close on its own. Check it by
  reading the edges and their values back from the tracker, not from the
  draft.
- A verification step for a runtime property observes execution; a
  static check over source text or source order is not evidence of
  runtime behavior. Where a naive re-run would silently no-op (dedup
  keys, exists-by short-circuits, done-status rows), the task says so
  and gives the exact unblock recipe.

## Headless

With no human present, nobody can answer, so every decision the person
would make becomes a choice the skill makes and records. It runs each
level without waiting: the slicing, each slice's organization into
epics, and the task list of the slice step 2 drills into. Then it writes
every task of that slice in full, without stopping to confirm a choice:
the record on the epic is where the person reviews it. Later slices stay
outlined as their epics, and get their tasks when a person drills into
them.

- **It takes the recommended option** of the options it would have
  offered the person. It still works out those options and their costs,
  because the record names them.
- **Each choice is one line on the top epic,** in its Context section:
  one line for the slicing, one per slice for its organization, and one
  naming the slice cut into tasks and the slices left outlined. A line
  names the option taken, each alternative with its cost in a phrase
  (the drill line has none, since step 2 fixes the slice), and that
  nobody reviewed the choice. It ends `src: drafter` where the person's
  pick would carry `src: owner` (`../references/GOVERNANCE.md`'s
  Sources), so only the record of who chose differs from an interactive
  run.
- **A tie adds a marker,** when `../references/GOVERNANCE.md`'s
  Sources says one is due. The marker is the one
  `../references/GOVERNANCE.md`'s Modes defines: its question asks
  which of the two, and its recommended answer is the option taken.
- **It stops at one reviewable draft,** per
  `../references/GOVERNANCE.md`'s Modes. The decision on that draft
  waits for a person.

A slicing line reads like this:

```text
- **Slicing:** by store, the flagship store end to end, then the rest.
  Not taken: by feature (checkout waits until search ships); one slice
  (no demo until the end). Chosen headless; nobody reviewed it.
  `src: drafter`
```

## Referenced documents

The documents this skill cites name these; they ship beside it.

- `../references/CONSTITUTION.md`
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
- `../references/intent.md`
- `../references/okrs.md`
- `../references/prd.md`
- `../references/stage-build.md`
- `../references/stage-deploy.md`
- `../references/stage-maintain.md`
- `../references/stage-plan.md`
