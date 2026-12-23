---
kind: architecture
status: draft
upstream: docs/prd/pipeline-canary.md
---

# Architecture: Repository health pipeline canary

## Context

- **Serves:** The pipeline-canary PRD.
- **Constraints:** Local-only, disposable, and static.

## Contract

```text
RepositoryHealth {
  branch: string
  latestCommitSubject: string
  status: "pipeline test passed"
}
```

| Setting or rule | Value |
| --------------- | ----- |
| Error taxonomy | Git metadata unavailable fails generation with a nonzero exit |

## Structure

- **Modules and interfaces:** `generate_canary.py` reads Git metadata and writes `canary.json` plus `index.html`.
- **What each hides:** Git command invocation and static-page rendering.
- **Main-path data flow:** Git branch/subject -> generator -> static files -> local page.

## Invariants

- Generated branch and subject match Git for the worktree.
- Status is exactly "pipeline test passed".

## Threat map

No lower-trust principals in the local test surface.

## Interaction contract

- A local static server serves the page.
- Failure states are generation failures, not user-facing application states.

## Operability

- **Surfaces:** local HTTP response and static page.
- **Prove-live query:** page contains all three required values.

## Alternatives considered

- Shell-only report: weaker evidence capture.
