---
kind: architecture
status: draft
upstream: docs/prd/[slug].md   # only when a PRD exists
# exceptions:              # constitution exceptions, justified
#   - {article: D.2, why: "one line"}
---

> Sanitized source. Identifying attribution, source locations and historical commentary were removed where present. Generic workflow guidance is retained.
> Source reference: `ai-pdlc/dj-pdlc-architecture/references/architecture.md`. Original SHA-256: `e63df1d7f40769b3c0d5b60a11e3b6dc6bbb3280a91dc56ec744a382d90e73d6`.

# Architecture: [name]

## For the reviewer

Deleted at approval; rewritten each round, never a log of rounds.

**Assumptions I made**, as the handoff skill's step 2 says.

| #   | Question    | Recommended | Line      |
| --- | ----------- | ----------- | --------- |
| 1   | [or "none"] | [answer]    | [section] |

- **Decision asked:** approve this architecture for breakdown.
- **Look first at:** [section].
- **Least sure:** [one or two items, or "nothing"].
- **Open questions:** [list or "none"].

Shape: GOVERNANCE.md's Writing standard. Every rule and decision ends
with its tag, per GOVERNANCE.md's Sources.

## Context

- **Serves:** the PRD requirement, in two sentences.
- **Constraints:** what shaped this design.

A diagram, when this design spans more than two components, goes here,
per GOVERNANCE.md's Writing standard, the Diagrams rule.

## Contract

```
[the types, signatures, schema, or state machine, as it will read in
the repo; terminal states enumerated as a literal union]
```

| Setting or rule | Value                                             |
| --------------- | ------------------------------------------------- |
| Error taxonomy  | [the typed results; which failures are retryable] |

## Structure

- **Modules and interfaces:** between them, per A.4.
- **What each hides:** the module's private state.
- **Main-path data flow:** the request paths, in order.

## Invariants

- **Checkable rule:** stated so a linter or a type can verify it.
- **Covers:** dependency directions, forbidden edges, boundary
  validation.
- **Enforced by:** [the linter, type, or check that verifies it].

## Threat map

The security reviewer starts here. One row per boundary a lower-trust
principal could cross; "none" with its reason when nothing lower-trust
reaches the system.

| Principal | Can do by design | Boundary                 | Strongest control         | Where            | Source                             |
| --------- | ---------------- | ------------------------ | ------------------------- | ---------------- | ---------------------------------- |
| [who]     | [its actions]    | [what it must not reach] | [the check that stops it] | [file or module] | [tag, per GOVERNANCE.md's Sources] |

## Interaction contract

- **Flows and states:** how the system delivers the PRD's Experience
  section, or the design lead's UX intent where there is no PRD.
- **Accessibility:** how those flows meet the bar the PRD's
  Accessibility line sets: the names, focus moves and announcements a
  person who cannot see or cannot use a pointer depends on.
- **On failure:** how the system produces what the PRD's States line
  says the user sees, or what the user sees where there is no PRD.

## Operability

- **Surfaces:** progress, errors, spend, per D.3.
- **Prove-live query:** what ship's check will look for.

## Alternatives considered

- **Each alternative:** the one reason it lost.
- **Hard to reverse:** gets its own ADR.
