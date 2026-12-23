---
kind: brainstorm
status: draft
---

# Brainstorm: Pipeline canary

## Intents and alignment

- **Consumes:** Repository health pipeline canary intent.
- **Alignment:** Unaligned to named OKRs because none yet.

## Ideas

### Static generated page

- **The idea:** Generate a static JSON file and HTML page from the local Git branch and commit subject. Status text is embedded locally. This is the simplest credible implementation.
- **Status:** advancing.

### Shell-only report

- **The idea:** Print the fields in a terminal. It is simpler but less observable in a browser.
- **Status:** rejected (the requested canary benefit is weaker; a local page is more readily captured).
