> Sanitized source. Identifying attribution, source locations and historical commentary were removed where present. Generic workflow guidance is retained.
> Source reference: `ai-pdlc/dj-pdlc-architecture/references/stage-deploy.md`. Original SHA-256: `8da40a261e1fe4e97a941a154d4a596a6a8de01fdab1de2532920e2598c0e762`.

# Deploy

Review runs in both directions, and the agent prepares everything up to
the production release and hands the release itself to a person. Step:
ship (the pipeline table in README.md says who looks).

## What changes

GOVERNANCE.md's Review discipline section owns the
reviews-both-directions rule; what changes here is the plumbing: every
PR gets the same read with findings ranked by severity, and the agent
addresses comments on its own PRs. Deployment and rollback are tools the
agent can operate inside the boundaries the repo sets per environment:
free in development, prepared for a person to authorize in production.

## How to execute

- **ship**: invoke the `dj-pdlc-ship` skill. Deploy through the standard
  surface, prove live with observable outcomes, post the evidence
  reduced per C.1: shape and counts on the PR, content in a local file
  only.
- **Reviews both ways**: the review skill runs the fresh-context read
  and the specialists FACTORS.md names; the findings are ranked, so a
  repo that wants CI to act on the tally can. Findings the drafter fixes
  are verified by their finder.
- **Production release**: the agent prepares the release and says what
  it needs; a named person authorizes it. A repo that wants that held
  mechanically writes its own hook, keyed to whatever its release
  authorization looks like.
- **Rollback is rehearsed**: one command, exercised regularly, so
  Maintain can call it when a control band is breached.

## Where decisions land

The agent acts up to the production release and a person takes it from
there. Branch protection, where the repo has it, turns everything the
agent writes into a PR; per-environment boundaries set what it may do on
the way. The review and the decision ride the PR.

## How to measure

Time to first review (minutes, not days) and the share of review
comments resolved without a human touching the branch. Prove-live gaps
caught at ship versus escaping to production. DORA measures from the CI
and deployment tooling.
