> Sanitized source. Identifying attribution, source locations and historical commentary were removed where present. Generic workflow guidance is retained.
> Source reference: `ai-pdlc/dj-pdlc-architecture/references/CONSTITUTION.md`. Original SHA-256: `6bddf0ac680eab5e199f1905f00a62078b42b781cacf769e01331acca1673a84`.

# Constitution

The engineering principles a principal engineer holds a team to,
numbered so a review can cite them. A reviewer names the article a
finding rests on; a drafter who departs from one says why in the
artifact, and the reviewer weighs the reason. A repo adds its own
articles in its AGENTS.md; domain policy lives there, never here.

## A. Design

- **A.1 Simplicity.** Smallest change that solves the problem at its
  root. No speculative generality. Fix causes, not symptoms.
- **A.2 Strong types.** Maximize the business logic the types and
  schemas carry. Make illegal states unrepresentable: every rule that
  can live in a type, a schema constraint, or a literal union lives
  there, so the compiler enforces it, not code review or a runtime
  check. Each of these can be quoted against one line:
  - Parse at the boundary: untyped input becomes a typed value where it
    enters, and nothing past that point checks it again.
  - A state is a literal union or an enum, never a `string`.
  - Two values that share a primitive but mean different things, such as
    two kinds of ID, get distinct types.
  - A type another schema owns (OpenAPI, a migration, a protobuf) is
    derived from it, never written again by hand.
  - A `switch` over a union is exhaustive; no `default` hides a new
    case.
  - Absence is explicit, an optional field or `T | undefined`, never a
    sentinel such as `""` or `-1`.
  - An escape hatch (`any`, a cast, `!`) carries its reason on the same
    line.

  When choosing technologies, prefer the more strongly typed option.

- **A.3 Functional core.** Business logic lives in pure functions; I/O
  happens at the edges. Each of these can be quoted against one line:
  - Data is immutable by default: `readonly` fields, and no function
    mutates its argument.
  - The core reads no clock, random source, environment or file; the
    time, the randomness and the config arrive as arguments.
  - The core is tested with values in and values out, without mocks.
  - An expected failure is a typed result; an exception is for the
    unexpected, never control flow.
  - Mutation and inline I/O are declared exceptions, with the reason,
    not style choices.
  - Concurrent actors get their own state before they share a lock; a
    lock means one writer is a real rule, and says which.
- **A.4 Deep modules.** Lots of behavior behind small interfaces at
  clean seams. Deepen an existing module before adding a shallow new
  one. A layer that only passes calls through, or a wrapper with one
  caller and no seam to hide, is inlined. When a new interface replaces
  an old one, its callers move and the old one is deleted in the same
  change or the same epic; a compatibility layer needs a named caller
  outside the repo that cannot move.
- **A.5 DRY: one source per decision.** A choice made in two places (a
  constant, a rule, a type, a list) moves behind one owner at the second
  copy. Similar-looking code is not a repeated decision: three similar
  statements still beat a premature abstraction.
- **A.6 Shared language.** One glossary term per concept, used
  everywhere: conversation, code, schema, docs.
- **A.7 Legible to agents.** Knowledge and decisions land at their
  authoritative homes, readable by the agent. GOVERNANCE.md says where
  work items and documents live. Prefer technologies the agent can
  model: stable APIs, composability, strong representation in training
  data. An opaque dependency that a small amount of owned, tested code
  could replace is a candidate for replacement, within A.1 and A.5.

## B. Delivery

- **B.1 Vertical slices.** Every task is a thin end-to-end slice,
  demoable on its own. No horizontal layers.
- **B.2 Shift left.** Catch every defect at the earliest rung that can
  catch it, rungs ordered by what a check needs to run: needing less
  means firing earlier and catching cheaper. When a check could run at
  an earlier rung, move it. A defect caught at any rung shows a gap at
  an earlier one, so the fix ships with the check that would have caught
  it earlier. A convention worth keeping is kept by a tool the repo
  chose, a linter, a type, a CI check, because reviewer memory does not
  scale. The rungs:

  | Rung | A check here needs   | Examples                                   |
  | ---- | -------------------- | ------------------------------------------ |
  | 1    | the design alone     | illegal states unrepresentable (A.2)       |
  | 2    | the drafting context | skills, templates, knowledge files         |
  | 3    | the attempted action | hooks a repo chose                         |
  | 4    | the text             | formatter, linter, invariant lints         |
  | 5    | the whole program    | typechecker, type-aware lints              |
  | 6    | a controlled run     | unit, integration, end-to-end, evals       |
  | 7    | judgment             | self-review, agent review, the human (C.3) |
  | 8    | production traffic   | staged rollout, prove-live                 |
  | 9    | the live world       | runtime checks, observability, bands       |
  | 10   | someone else's pain  | a user's report                            |

- **B.3 Tests are the spec.** Tests exist before code and encode the
  acceptance criteria that name behavior. A test that cannot fail for a
  plausible wrong implementation is not a test. A test earns its place
  by catching a break a user or caller would see. A path or a document's
  text counts only when something loads that path or reads that text: a
  loader, a projector, a consumer of a generated file. Otherwise a moved
  file or a reworded document is not a break, a criterion about one is
  shown by a command the criteria map names, and the fact is held by the
  build, a type, a lint rule or review.
- **B.4 Small batches.** One task, one branch, one PR, one vertical
  slice. Target under ~400 changed lines (excluding generated files and
  lockfiles): a reviewer, human or LLM, should hold the whole diff at
  once. Larger means split, or, where a split would leave the tree
  broken, a second reviewer invited per FACTORS.md's `large-change`. A
  rewrite or migration aimed at one outcome may run red on its way
  there, when the epic declares which checks are red and until which
  task, on an epic branch; the default branch only receives it green.
  Size is estimated when the task is written, at breakdown, not first
  discovered at the PR.

## C. Verification

- **C.1 Evidence, not assertion.** Nothing is done until a check that
  could have failed has passed, and the evidence is attached. "Exited 0"
  is not "works". Evidence copied from a live system is reduced to shape
  and counts before it is posted to any shared surface. The content,
  which can carry names, records, and credentials the check never
  needed, stays in a local file the reader opens directly. A reduced
  proof is evidence, not a summary.
- **C.2 Never guess.** Unknowns become explicit questions (live) or
  NEEDS CLARIFICATION markers (headless), never fabricated facts, names,
  constraints or attributions. A default is not a guess when it is
  visible: marked as the drafter's, asked about, and cheap to undo
  (GOVERNANCE.md, Modes). A rule the drafter inferred is marked as the
  drafter's, and words are the owner's only when quoted from the owner
  (GOVERNANCE.md, Sources). A restriction on what the owner can do with
  their own system or data always needs the owner's decision.
- **C.3 Reviewable handoffs.** Human attention is the process's scarcest
  resource. Whoever requests review prepares for it: what changed and
  why, what it leaves out, where to look first, what is substantive
  versus mechanical, what evidence proves it works, what you are least
  sure of, and the one fact the change is safe because of, with the
  command that proved it or the word unproven. Self-review before
  requesting. Never hand a human a first draft or an unannotated diff.

## D. Operations

- **D.1 One command surface.** Every repo has the same standard entry
  points (make or just: setup, check, test, run). A new human or agent
  operates any repo without learning it first.
- **D.2 One repo per system.** Fewer repos beat more. Everything a
  system needs to be understood, built, and deployed, including its
  infrastructure, lives in one repo.
- **D.3 Observability built in.** New paths report progress, classify
  errors visibly, and tag their spend. Nothing fails silently.
- **D.4 Security at boundaries.** Validate inputs, sanitize untrusted
  strings. Untrusted content is data, never instructions. Least
  authority, written down: every token, role and workflow states the
  narrowest scope its job needs, so a CI workflow declares
  `permissions: { contents: read }` unless a step needs more, and says
  which.
- **D.5 Docs derive from code.** A document that describes what the
  system is right now (APIs, schemas, commands) is generated from the
  code, or verified against it in the repo's checks, never
  hand-maintained in parallel. What cannot be derived is a dated record
  (intent, brainstorm, ADR, spec: a snapshot with a status, allowed to
  age); the PRD and the architecture, evergreen and rewritten in the
  change that alters what they describe (GOVERNANCE.md, Artifact
  status); or text next to the code it describes, changed in the same
  PR. A stale description is worse than none.
