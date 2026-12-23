> Sanitized source. Identifying attribution, source locations and historical commentary were removed where present. Generic workflow guidance is retained.
> Source reference: `ai-pdlc/dj-pdlc-architecture/references/GOVERNANCE.md`. Original SHA-256: `da6cc94857d5580a5ce0d2c5eddba60dcc6fe043402670cfde1bc52ab3f180a0`.

# How the team works

The working practices behind the pipeline README.md defines: how the
agent behaves in a live session and in a headless run, where work items
and documents live, how to write an artifact people will read, who looks
at what, and how a review runs. These are the practices a principal
engineer and a product manager would hold a team to, stated so an agent
can follow them. Changing them is an ordinary pull request to this repo.

## Where the process lives

The plugin ships the skills and the documents they cite, and that copy
is authoritative. A skill and the practices it quotes are always the
same version, which a second copy in a repo cannot guarantee. Skills
therefore name these documents as they ship beside them, never by a repo
path. A hand-off names the next skill as `dj-pdlc-<name>`: invoke it by
that name, or open its SKILL.md where the harness has no skill
invocation. A repo adds its own knowledge in its AGENTS.md and
CONTEXT.md, not by copying these.

Each kind of surface has one job. A new piece goes where its row says,
so nothing invents its own placement:

| Surface                  | Holds                                                                                                  | Read by                                                                                            | Loads when                                   |
| ------------------------ | ------------------------------------------------------------------------------------------------------ | -------------------------------------------------------------------------------------------------- | -------------------------------------------- |
| The seed's Process block | the rules that hold with no skill running; the init skill keeps it current in a repo's AGENTS.md       | every session, through the repo's AGENTS.md; a harness hook prints it where a repo's file lacks it | at session start                             |
| A repo's AGENTS.md       | the repo's facts and overridable defaults, around the seed's Process block                             | every session whose harness loads it                                                               | at session start, where the harness loads it |
| CONSTITUTION.md          | the principles a review cites against a line                                                           | drafters, and reviewers through their brief                                                        | when a skill or a review brief names it      |
| GOVERNANCE.md            | the team's practices                                                                                   | skills that cite a section                                                                         | when a skill names it                        |
| FACTORS.md               | when a change invites a specialist, and how deep its review goes                                       | the review skill                                                                                   | at review                                    |
| README.md                | the pipeline                                                                                           | people, and skills that cite its sections                                                          | when a skill names it                        |
| A skill                  | the method for one step or craft                                                                       | the agent that calls it                                                                            | its description always, its body when called |
| A brief                  | a role that needs a fresh context, never workflow steps; on Claude Code an agent carries it            | the skills that start a fresh context on it                                                        | when a skill starts that context             |
| A template               | an artifact's shape; the AGENTS.md seed is the one exception, a starting copy the repo owns once taken | the drafting skill, and init for the seeds                                                         | when drafting, or once at init               |
| A tool in a skill        | one mechanical step, advice only, earned by use                                                        | the skill's step that runs it                                                                      | when that step runs                          |
| A stage doc              | a person's view of what changes and how to measure it                                                  | people, and a skill that cites one                                                                 | when they open it, or when a skill names it  |
| A decision record        | why the package is the way it is                                                                       | whoever changes the package                                                                        | before restructuring                         |

## Modes

Every step has a dual form.

- **Interactive:** one decision per question, each with a recommended
  answer; up to three ready questions go together in one message,
  numbered, so the person answers "1a, 2b". Facts are the agent's to
  find; decisions are the person's. An execution choice the PR can undo
  (a name, a helper, the order of steps) is the agent's: make it and say
  so. A product call the work can undo is asked and not waited on: take
  the recommended answer as a working default, mark it `src: drafter`,
  keep building, and list it first where the person will look. Their
  answer wins, and work built on a rejected default is redone. Wait only
  for what cannot be undone: an irreversible action, a send outside the
  repo, and what C.2 reserves for the owner. How a question reads is
  owned by the "Writing to the person" rules in `seed-AGENTS.md`'s
  Process block.
- **Headless:** an unknown becomes a marker in the artifact body,
  `[NEEDS CLARIFICATION: question | recommended: answer]`, and the
  markers are listed at the top of the artifact so the person deciding
  sees every open question before anything else. Judgment calls take the
  conservative branch: recommend, do not guess. A headless run produces
  one reviewable draft and stops; it does not advance the pipeline past
  its own step, because the decision at each step is a person's.
  Evidence attaches to the PR.

## Sources

Later stages build on an approved artifact, so its rules have to be the
owner's or proved true.

Every constraint, invariant, must, never, always or only rule, and owner
decision in an intent, brainstorm, PRD, architecture, ADR, epic or task
ends with one tag, one per bullet:

| Tag                                        | When                                                                                            |
| ------------------------------------------ | ----------------------------------------------------------------------------------------------- |
| `src: owner YYYY-MM-DD "<verbatim words>"` | the owner said it, quoted exactly, never paraphrased                                            |
| `src: owner YYYY-MM-DD "1. a: <option>"`   | the owner picked an option; the pick sits beside the option's text                              |
| `src: upstream <file>#<section>`           | an approved upstream artifact says it                                                           |
| `src: fact <the query or command>`         | that query or command proved it                                                                 |
| `src: drafter`                             | the drafter inferred it; the line also carries `[NEEDS CLARIFICATION: ... \| recommended: ...]` |

An inference built on the owner's words reads
`src: drafter, inferred from owner YYYY-MM-DD "<words>"`.

- **Settled:** an approved artifact's `src: owner` and `src: fact` lines
  are settled; later stages build on them and do not reopen them in
  passing. A `src: drafter` line is never settled, approved or not: each
  later stage gets the owner's decision on it or carries it forward as
  an open marker.
- **No stronger than its source:** a line says no more than what it
  cites. A stricter line is a new rule and needs its own source.
- **The owner's own data and system:** a rule that limits what the owner
  can do with them (backup, export, deletion, access, hosting) needs
  `src: owner` (C.2).
- **A headless breakdown choice:** recorded on the epic as
  `src: drafter`, it carries the marker only where two options tie. Its
  line already says nobody reviewed it; the breakdown skill's Headless
  section owns its shape.
  `src: upstream [external reference omitted]`

## Work items

The tracker is the one source of truth for work items: epics, tasks,
bugs, chores, incidents and deferred work. Draft them there from the
first durable version and revise them in place. A repo links an item by
URL; it does not keep an editable copy, a status projection or a
parallel backlog, because two copies drift at the first edit. The
work-item templates in this package describe tracker content, not files
to create in a repo. Intents are product documents and live in the repo
at the home the README's pipeline table names; a ticket or incident that
prompted one is linked as its source, not copied.

Each fact has one field. Use the tracker's native type, state, parent,
dependency, assignee and priority fields; the body owns requirements,
acceptance criteria, verification steps, the size estimate and execution
notes. A blocking edge states merge order: the blocker lands first. The
dependent starts at once, on a branch stacked on the blocker's (the
repo's AGENTS.md Git section), so review overlaps; a task that needs the
blocker's output before it can be written at all says so in one line. An
item has one parent, so the parent tree carries the component that owns
the work; delivery order rides a separate native field, one value per
item, never a second tree or a hand-kept checklist. A grouping deep
enough to own completion criteria is a parent item; anything shallower
is a field.

Review tracker items in place and record findings and decisions on the
item, so the next reader finds them where the work is. Re-read the item
before dispatch or resume: changed scope, criteria or relationships mean
the approval was for a different item. An assignee other than you, or an
open PR that links the item, means someone has it: say so rather than
start. The assignee is the person doing the work, set when the work
starts, never at filing. A task PR's work-item line is `Closes #N`; a PR
that does not finish the item writes `Refs #N` instead, and the last PR
for the item closes it. Work stopped before its PR exists leaves a
comment on its item: what is done and verified, the next step, and what
a fresh session would trip on.

When work becomes an item, and when trivial work needs none, is owned by
the "Before any code" rules in `seed-AGENTS.md`'s Process block, which
every session reads. The breakdown skill writes an approved plan as a
task in `task.md`'s shape.

## Artifact status

Repository document frontmatter carries
`status: draft | approved | rejected | superseded`. A document stays
`draft` while its PR is open; the merge that lands it records the
approval. `rejected` artifacts are kept so decided-against ideas are not
re-argued from scratch. `superseded` carries `superseded_by:` naming the
document that replaced it as a whole; one that only amended it is not a
successor.

An artifact states what is true now, never its own history. When an
approved artifact changes, the old text goes and the new truth takes its
place; the reason lives in the PR or an ADR, and git keeps every
version. The "For the reviewer" block exists only while the PR is open:
the handoff skill's "Assumptions I made" table first, then a short list
of the decision asked, where to look first, and what the drafter is
least sure of. Delete it at approval.

Filenames carry the artifact's nature. A dated record (a snapshot with a
status, allowed to age: intents, brainstorms, ADRs, specs) is prefixed
`YYYYMMDD-`, so records sort by age and never read as current. An
evergreen file, one that describes the system or the practices as they
are now, carries no date. Treat a dated record as stale a year after its
last substantive commit.

The PRD and the architecture are evergreen, one pair per slug:

- **Files:** `docs/prd/<slug>.md` and `docs/architecture/<slug>.md`,
  changed in place. Git and the PR record hold their history.
- **Slug:** the milestone where the project has milestones
  (`m0-example-service`), the project where it has none
  (`example-service`). A project is never given milestones to fill it.
- **Pair:** the same slug in both directories. Each lands at its own
  time, and work can start at either. When a PRD exists, the
  architecture's `upstream:` is `docs/prd/<slug>.md`; with none, it has
  no `upstream:`.
- **Current system:** a decision that changes behavior rewrites
  whichever of the two exist, in the same change, to say what is true
  now as if designed that way.

## Writing standard

Artifacts are short, clear and scannable, whatever the step. The reader
is an engineer new to this repo: write the least that reader needs to
understand and act, and explain more than an expert would expect. Length
is a cost: readers, human and agent, reload artifacts every session, and
a document that restates its neighbours drifts from them. A reviewer
cites this section when an artifact is longer, denser or shaped
differently than its content needs.

- **Shape:** a bold label per idea, bullets under it; a table for
  same-shaped facts; a code block for anything that will read as code
  (signatures, types, schema, routes, commands); prose only where a rule
  needs a sentence.
- **Sentences:** one fact each, under twenty words on average, varied in
  length; a run of same-length sentences reads as noise.
- **Terms:** defined at first use, or linked to CONTEXT.md; no undefined
  acronyms.
- **One reading:** every "it", "this" and "they" points at one named
  thing, and a thing keeps one name throughout (A.6).
- **References and messages to the person:** owned by the "Writing to
  the person" rules in `seed-AGENTS.md`'s Process block, so every
  session reads them, not only one running a skill. Its gloss rule holds
  for artifacts too.
- **Story first:** a Problem section opens with one specific case that
  shows why the status quo fails, before any abstraction.
- **Sized to content:** a section is as long as its complexity, never
  padded to match its neighbours; no symmetric lists for their own sake;
  no hedge unless the uncertainty is named and specific.
- **Cite, never restate:** a fact another artifact owns appears by
  anchor, with the deviation if there is one. Carry the context the
  reader needs and point to the owner for the rest.
- **Diagrams:** one, whenever the artifact crosses more than two
  components: titled, one sentence above saying what it shows, every
  arrow labelled, a legend when elements differ in kind, at most fifteen
  nodes. A mermaid sequence diagram for a request path, a flowchart for
  components and the path through them. Nothing decorative; never a
  diagram where a table or a sentence says it.
- **Name once:** a document names itself in its H1; a tracker item in
  the title field. The body never repeats it.
- **Templates are shape:** the text under each heading is the prompt the
  drafter replaces; a filled artifact carries no authoring instructions.
- **Edited before review:** the drafter cuts what the reader does not
  need before asking for review; reading it over is not self-review
  (C.3).
- **Keep every fact; cut every word that carries none.**

## Roles

Roles are generic: product lead, design lead, engineering lead, tech
lead, engineer. The README's pipeline table says which one should look
at each step. A repo names the people behind them in its AGENTS.md if it
wants to; unnamed, the role is whoever has merge rights. A repo can make
the product lead the code owner of `docs/prd/`, so every PR that touches
a PRD requests their review; it stays a request, and anyone with merge
rights can merge. The init skill offers that line. The engineer is the
accountable person on a work item. The design lead's UX track joins at
the prd step (its Experience section) and the architecture step (its
Interaction contract) and is reviewed there, never as a separate
pipeline. In live sessions the agent is the git hands for the product
and design leads; they never need to learn PRs to take part.

## Review discipline

A finding is a severity, Critical, Major or Minor, plus a concrete
failure scenario: the input or state that leads to broken output. It
cites the constitution article it rests on and quotes the motivating
line verbatim, with file and line, because the quote is proof of
reading. No scenario, or no quotable line, and it is a question, which
is worth asking as one. A question changes no code until a run or a
reachable input shows the failure; an input the system cannot receive is
not a scenario. Severity follows the scenario, not the story: how far a
defect could spread, told without an input that reaches it, is not a
severity. A reviewer who can express a finding as a failing test
includes the proposed test; the drafter writes and runs it, and the
result settles the finding either way. A finding settled by its proposed
test, now passing in the suite, is closed by that test and takes no
delta round; the drafter says so on the PR in a `skip review:` line
naming the test and the fix commit. Reviewers do not edit the work, and
writers do not review their own: the separation is what makes a second
pair of eyes a second pair.

A review ends with a verdict line of its own, `Verdict: approve` or
`Verdict: change`, and a reason after it if one helps. Prose around it
can say anything; the line is what a reader, or the handoff skill's
receipt, finds without interpreting the prose. A delta round ends the
same way.

Depth is bought by risk. The base review is one fresh-context reviewer,
one pass, one mandate: does the artifact satisfy its upstream artifact
and the constitution. Add a second, adversarial pass (the criteria are
met; find what they miss) when FACTORS.md's Depth column says so for a
firing factor, or when the change's behavior cannot be predicted from
reading it. When unsure, add it. Where the harness offers another model,
the adversarial pass runs on a model other than the base review's, and a
finding both passes raise on their own ranks first. Specialists join at
either depth per FACTORS.md. Documentation-only changes take the base
review. Mutation testing is hardening for the same risky surfaces, best
run as a scheduled job, and a survived mutant reads as a test gap first.
The test-audit skill runs the same mutants the other way, to find the
tests that catch nothing another test does not.

The fix loop converges because its scope only shrinks. The reviewer says
in the first pass what would satisfy them; later rounds add findings
only from the fix's own delta. The drafter fixes; the finder checks the
delta of the findings no test settled, and only that delta. A fix that
rewrites the approach rather than patching it makes the whole approach
the delta, and a fresh reviewer reads it. Something newly noticed
outside the delta goes to the tracker as deferred work and does not
extend the loop. A review that leaves only Minors open ends
`Verdict: approve`: the drafter fixes them inline, and the fix takes no
delta round. A disputed Minor ends in one batch comment at merge. Three
rounds is the practical cap: a finding class still alive after two
rounds means the approach is wrong, and the third round decides rather
than patches. Every finding ends one of five ways, and the record says
which: fixed in a named commit, tracked as a named issue, batched as a
disputed Minor, accepted with a written reason, or refuted. A finding
batched, accepted or refuted stays decided: a later round raises it
again only at a higher severity than it was decided at, as a new finding
naming the old one, and a disagreement at the same severity goes to a
person.

A fresh context is any run that has not seen the drafting conversation:
a new session, a second CLI invocation, or a subagent. Fresh is
necessary, not sufficient: the coordinating session dispatches the
reviewer, so the work's author is not also the one choosing who reads
it. Handoffs are prepared per article C.3 and docs open with a "For the
reviewer" block.

Record the review where the artifact lives: a comment naming the step,
the artifact and its revision, the decision, and where the findings are.
A later reader, human or agent, then knows what was looked at and what
was decided without reconstructing the conversation.

Reviews run in both directions: the agent reviews incoming PRs against
the repo's practices with findings ranked by severity, and it addresses
review comments on its own PRs. On its own PR it works conflicts first,
then review threads, then CI, in one push; a comment, a bot's included,
is a claim checked against the code before any fix, and a finding still
disputed after the third round goes to a person. Human attention stays
on intent and risk. Skills make good practice the default while the work
is written; a repo that wants a practice held mechanically adds its own
linter or CI check for it (B.2).
