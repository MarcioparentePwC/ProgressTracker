---
kind: tracker-template
---

> Sanitized source. Identifying attribution, source locations and historical commentary were removed where present. Generic workflow guidance is retained.
> Source reference: `ai-pdlc/dj-pdlc-architecture/references/epic.md`. Original SHA-256: `2f0eacb524308b6fc6d3b7fd55cdfd4b4c2e887c5b7c48239aa890562d6f26a2`.

- **Native relationships carry membership and blocking order;** the body
  never lists children or their states.
- **The epic owns shared scope and completion criteria;** its children
  own their own requirements.
- **Shape:** GOVERNANCE.md's Writing standard; every rule and decision
  ends with its tag, per GOVERNANCE.md's Sources.

## Goal

One paragraph: what exists when this epic is done that does not exist
now. A diagram, where the Writing standard calls for one, follows: the
components and the tracer-bullet path through them.

## Context

- **Architecture:** link the approved architecture.
- **Contract:** a component epic states its component's contract once,
  so its children stop restating it.
- **Ships alone:** whether this epic delivers anything on its own, in
  one sentence.
- **Branch:** the default branch, or the epic branch and, in one line,
  the reason no task can land on the default branch alone. The person
  decides at breakdown.
- **Declared red:** none, or, on an epic branch, each check the epic
  runs red and the task that turns it green (B.4). Without an epic
  branch it is none, and every task lands green.

## Out of scope

| Not here            | Where                     |
| ------------------- | ------------------------- |
| [neighbouring work] | [issue or "its own epic"] |

## Done when

- Every task shipped with prove-live evidence linked.
- Lessons landed (the learn skill).
- [any epic-level post-condition]
