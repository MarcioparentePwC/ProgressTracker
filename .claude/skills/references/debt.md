---
kind: tracker-template
---

> Sanitized source. Identifying attribution, source locations and historical commentary were removed where present. Generic workflow guidance is retained.
> Source reference: `ai-pdlc/dj-pdlc-architecture/references/debt.md`. Original SHA-256: `f8997d3585da6cb22a9718c09307fbadddf74fb0c6455325e7772d2da1dc1e63`.

- **One item per deferred finding or accepted deviation,** typed by its
  underlying work; the native assignee field holds the accountable
  owner.
- **A dismissal and its reason stay on the item.**
- **Review-local minor batches stay in the originating review,** as
  GOVERNANCE.md requires; they are never filed here.
- **Shape:** GOVERNANCE.md's Writing standard.

## Finding

- **Severity:** Critical, Major, or Minor.
- **Location:** [file:line, or the artifact section].
- **Summary:** one sentence, as the review recorded it.

## Failure scenario

- **Given:** concrete input or state.
- **Then:** the broken output it produces.

## Why deferred

- **Reason:** why the fix did not ship with the originating change.
- **Unmet:** the article or invariant the deferral leaves unmet.

## Origin

- **Review:** link the originating review comment.
- **Reviewed:** the PR or item it reviewed.
