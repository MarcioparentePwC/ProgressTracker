---
kind: tracker-template
---

> Sanitized source. Identifying attribution, source locations and historical commentary were removed where present. Generic workflow guidance is retained.
> Source reference: `ai-pdlc/dj-pdlc-architecture/references/task.md`. Original SHA-256: `ac2f9517bce316ac5edf2738cca3fd373f5844a9685e0fbc014cc4a6489d470d`.

- **One shape:** every non-epic type (feature, bug, chore); the tracker
  adapter sets the native type.
- **Two readers:** the approver reads Summary and Acceptance criteria;
  the executor reads everything.
- **Shape:** GOVERNANCE.md's Writing standard; every rule and decision
  ends with its tag, per GOVERNANCE.md's Sources.

## Summary

- **After this:** what exists that does not exist now.
- **Why now:** what this unblocks or proves.
- **The demo:** the one command, or AC, a reader can picture.
- **Least sure:** the one or two parts the drafter would look at
  hardest.
- **Not here:** the neighbours an eager executor might build; Out of
  scope names where they live.
- **Size:** ~N files, ~M changed lines, generated files and lockfiles
  excluded, counted from the contract and the criteria; name the files.
  Over the target: the split, or the one-line reason it cannot split.
  Past the `large-change` threshold: the argument for landing it whole,
  which the approver reads with the number.

A diagram, where the Writing standard calls for one, goes here.

## Defect

Bug tasks only; delete the section otherwise.

- **Now:** what happens, with the reproduction.
- **Expected:** what should happen.
- **Must not change:** behavior to preserve, verified by existing tests.
- **Repro test:** [test file and test name], failing before any fix.

## Acceptance criteria

- **Six is the default:** more is usually two tasks; a task that carries
  more says why in its Summary.
- **One runnable check per row:** one table per theme; an AC with
  several cases is one row per case under the same id.
- **Every expected value was produced:** the command is in Verification;
  the executor pastes what it actually got.

| AC  | Given                     | When     | Then                       |
| --- | ------------------------- | -------- | -------------------------- |
| AC1 | [concrete state or input] | [action] | [concrete expected output] |
| AC2 | ...                       | ...      | ...                        |

Inputs longer than a cell go in a fenced block under the table, named by
AC id.

## Contract

What this task adds or changes: code first, then tables.

```
[the route, signature, trait, type, or schema, as it will read in the
repo]
```

| Setting or rule | Value                                    |
| --------------- | ---------------------------------------- |
| [name]          | [value, or "per ARCH x.y, no deviation"] |

<details>
<summary><b>Context and evidence</b></summary>

- **Implements:** architecture sections and ADRs, by anchor.
- **Code paths as of [date]** (re-check them): what exists, what is a
  stub, what is absent.
- **Pins as of [date].**

</details>

<details>
<summary><b>Verification</b></summary>

One command per AC, expected result included, run by executor and
reviewer alike.

| AC  | Command   | Expected   |
| --- | --------- | ---------- |
| AC1 | [command] | [observed] |

If a naive re-run silently no-ops (dedup keys, exists-by short-circuits,
done-status rows), say so and give the exact unblock recipe.

</details>

<details>
<summary><b>Out of scope</b></summary>

| Not here            | Where                     |
| ------------------- | ------------------------- |
| [neighbouring work] | [issue or "its own task"] |

</details>

<details>
<summary><b>Execution notes</b></summary>

Use native fields where available, otherwise this section:

- **Executor model:** one of the values the breakdown skill lists.
- **Files owned:** the files this task will touch, so parallel sessions
  stay off each other's.
- **Departures:** constitution article and the reason, if any.

</details>
