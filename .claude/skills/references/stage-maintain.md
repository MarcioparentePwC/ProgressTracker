> Sanitized source. Identifying attribution, source locations and historical commentary were removed where present. Generic workflow guidance is retained.
> Source reference: `ai-pdlc/dj-pdlc-architecture/references/stage-maintain.md`. Original SHA-256: `85d952a9771b9fd220d8a7ded75a987eeac97b1f5fd9f4e37222c12920b52ecd`.

# Maintain

The loop closes. Deterministic detection watches production; a breach
invokes the agent with no person in the invocation path, and what it
finds re-enters the pipeline as the next intent. Step: maintain (the
pipeline table in README.md says who looks).

## What changes

Maintenance stops being a reactive backlog. Control bands
(`bands-yaml.md`) encode what healthy looks like per metric, including
operating cost; the detection script is version controlled, unit tested,
and entirely deterministic, with no model in the detection path. The
tiers say what a breach may do: log at one sigma, diagnose read-only at
two, propose at three. Propose is an allowlist of routes: a PR into
review, a pre-approved runbook (rollback rehearsed at ship), or filing
an intent; the agent proposes and a person acts.

Garbage collection widens the watch from the live system to the
repository itself, because agents replicate whatever patterns exist and
drift compounds. Codebase-health bands (`bands-yaml.md` carries
examples) drive scheduled headless runs, under GOVERNANCE.md's Modes
section, that scan for drift from constitution and repo articles and
open cleanup PRs through the propose tier's pull-request route. Each
such PR is behavior-preserving, sized within B.4, enters at the README's
trivial tier, and cites the article it restores. Debt is paid this way
continuously, in small increments, rather than in bursts; deferred
tracker work (`debt.md`) is a standing garbage-collection target.

## How to execute

- **maintain**: invoke the `dj-pdlc-maintain` skill. Pick metrics with
  stable baselines from `bands-yaml.md`, set the bands, wire the trigger
  (a scheduled workflow or a webhook), and route each tier.
- **Closing the loop**: a diagnosis is written as an intent from
  `intent.md` at the repository home in the README, where the product
  lead triages it like any other intent. Fix now, schedule, or dismiss;
  dismissals tune the bands.
- **Incidents become evals**: when a fix ships, the incident gets a
  permanent eval in the repo's suite, so the class of failure cannot
  quietly return.
- **On call in channels**: incidents arriving through chat get the same
  treatment; a small bounded fix arrives as a PR through review,
  anything larger is written up as an intent.

## Where decisions land

Tier boundaries live in version-controlled config; the propose allowlist
above is the agent's whole action surface, and production access stays
with people. Invocations, findings, and triage decisions are logged. The
ops review at the maintain step covers the bands themselves, including
the operating cost they track.

## How to measure

Time from band breach to an intent in the triage queue. The share of
findings that become merged fixes. Repeat incidents of the same class,
which should fall as each fix adds an eval.
