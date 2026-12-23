> Sanitized source. Identifying attribution, source locations and historical commentary were removed where present. Generic workflow guidance is retained.
> Source reference: `ai-pdlc/dj-pdlc-architecture/references/FACTORS.md`. Original SHA-256: `0cf8823a9eefd536c5124d430a0498cd26b4af9912f820528f62e78d07387ca9`.

# Factors: when to invite a specialist or review deeper

Factors are the risk signals in a change that a principal engineer would
notice before reading a line of the diff. A firing factor does up to two
things. Its Specialist column names who to invite alongside the
fresh-context reviewer every step gets; `none` means the ordinary
reviewer is enough. Its Depth column says how deep the review goes:
`base` is that one reviewer, `adversarial` adds the second pass
GOVERNANCE.md's Review discipline describes, and `second reviewer` adds
another fresh reader for the size alone. `one pass` is base depth with
the red pass folded into the green review. The handoff names every
firing factor, so the reviewer reads with it in mind. New factors are
added by pull request here.

| Factor                   | Fires when the change...                                                               | Specialist    | Depth           |
| ------------------------ | -------------------------------------------------------------------------------------- | ------------- | --------------- |
| `migration`              | alters a database schema or migrates data                                              | none          | adversarial     |
| `data-destruction`       | deletes or overwrites live data, or does anything irreversible                         | none          | adversarial     |
| `security-surface`       | touches auth, sessions, crypto, secrets, permissions, input parsing, or outbound sends | security      | adversarial     |
| `pii`                    | collects, moves, or exposes personal data                                              | security      | base            |
| `new-dependency`         | adds a dependency or takes a major-version bump                                        | security      | base            |
| `api-break`              | changes a published contract others depend on (API, event format, shared schema)       | architecture  | base            |
| `new-module`             | adds a module or changes an interface between modules                                  | architecture  | base            |
| `infra`                  | touches IaC, CI/CD workflows, deploy config, or containers                             | none          | base            |
| `money`                  | touches payments, billing, or spend paths (including LLM budgets)                      | none          | adversarial     |
| `concurrency`            | shares state across threads, processes, or jobs: locks, retries, queues, racing writes | none          | adversarial     |
| `perf-surface`           | touches hot paths or code whose cost grows with input size                             | performance   | base            |
| `a11y-surface`           | changes what a person sees or operates: UI, styles, focus, motion, or control labels   | accessibility | base            |
| `large-change`           | exceeds the size threshold below                                                       | none          | second reviewer |
| `constitution-exception` | the artifact says why it departs from a constitution article                           | none          | base            |
| `small-change`           | is code under the size threshold below and fires no other factor in this table         | none          | one pass        |

Some factors are mechanical (a path under `migrations/`, a lockfile
diff, a line count) and a repo can detect them with a script; the rest
are judgment, and when the agent is unsure whether one fires, it says so
and lets the reviewer decide.

`large-change` fires at 500 changed lines or 15 files, excluding
generated files and lockfiles. The threshold sits deliberately above
article B.4's target: the target is where you aim, the factor is where a
second reviewer starts to earn their time.

`small-change` fires under 200 changed lines, with the same exclusions.
Its depth, `one pass`, means the tests and the code take one review,
after green, in place of a separate red pass. The red commit still lands
first. On small code changes the separate red pass found almost no
defects while adding a round to every one. It applies to the implement
skill's inner loop only: documents keep their own review at any size,
because a short doc diff can carry a design defect.

A repo that wants other numbers says so in its AGENTS.md; breakdown's
size estimate reads both.
