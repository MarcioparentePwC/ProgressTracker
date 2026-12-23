---
name: dj-pdlc-tdd
description: The testing discipline that makes the suite the
  binding spec. Use inside implement's red step, and for any change
  that adds or alters behavior, before writing that behavior.
---

> Sanitized source. Identifying attribution, source locations and historical commentary were removed where present. Generic workflow guidance is retained.
> Source reference: `ai-pdlc/dj-pdlc-tdd/SKILL.md`. Original SHA-256: `acfc2163a696d65cf6d71087d2f61a8b787eba28062fd94e366203f88c7dbe33`.

# TDD

Tests are the spec (B.3). You write them first, red, and they encode the
acceptance criteria so exactly that reading the criteria-to-test map is
mechanical.

## Red

1. One or more tests per acceptance criterion that names behavior; a
   criterion about where files live or what a document says gets no test
   unless something loads that path or reads that text (B.3), and the
   map names the command or check that shows it instead. Each test is
   named for the behavior it pins, in the domain's words: "a batch of
   251 events is rejected at index zero", "an expired token within the
   clock skew is accepted". The name is the first thing a reader sees
   when the test fails, usually long after the issue closed, so it
   should say what broke. A comment inside the test, where one helps,
   says why the case matters or which wrong implementation it kills, and
   like the name it reads without the issue open. The criterion and
   issue numbers live in one place, the PR description: its
   criteria-to-test map lists each criterion, the test names that cover
   it, and each test's unique kill (step 2), checkable line by line. The
   test file carries behavior words only, so
   `test("AC1: 11th request refused")` is written
   `test("an 11th request in the window is refused")`, and
   `// AC2, from #<issue>: kills a window that never resets` is written
   `// Kills a window that never resets`.
2. Hold every test to B.3's bar, and give it a unique kill: a plausible
   code change that this test catches and nothing else does, no other
   test in the suite and no check the repo already runs, such as a
   generated-file diff. Write it in the map's unique-kill column. The
   cheapest wrong implementation that would pass is the one to name, and
   then to kill with a case. A test with no unique kill is merged into
   the test that covers it, or dropped. A new test that catches
   everything an old one catches retires the old one in the same PR.
   Edge cases keep their place by the same rule, because each one's
   unique kill is mishandling its edge: `>=` for `>` at a bound, string
   length counted for UTF-8 bytes.
3. Fixtures start from a real sample, captured from the live system
   read-only and reduced per C.1 before it is committed: personal names,
   identifying values and credentials replaced with stand-ins, every
   field and record kept. A case no real sample reaches is an edited
   copy of one, with a note saying what was edited. When no sample can
   be captured yet, the invented fixture says so in a note, and the
   capture is filed as a task. The note sits where the format allows: a
   comment, or a README beside a format that has none.
4. Cover the edge baseline per type: boundaries, empty sets, idempotent
   re-run, including one after a crash halfway, unicode, the negative
   path, and the budget-exhausted path where budgets exist.
5. A red diff contains tests and typed throwing stubs only, never
   working logic; implementation at red is what the reviewer is there to
   notice, because it means the tests were fitted to the code. The stubs
   and tests pass the repo's static checks, lint and typecheck included
   (an unused stub parameter is a lint failure in many repos), so the
   red diff fails only where the suite says it should.
6. A test that locates one item among several similar ones pins the
   exact expected identifier or index, so a pick-the-first-match
   implementation fails; asserting only that something was located
   rewards the wrong one.
7. Run the suite. Keep the red output; it is the red pass's evidence
   (C.1). Check each assertion in both directions: red now, and green
   after a correct fix. One that is red in both trees will be weakened
   at green and the branch ends with no witness.

## Green

8. The minimal implementation that passes (A.1). Nothing speculative;
   the next criterion is the next reason to write code.
9. Changing a test, a snapshot, or a recorded baseline during green is a
   spec change: flag it on the PR for the red reviewer to read again.
   Silent test edits are how suites rot.
10. Refactor only on green, with the repo's checks run after.

## Rules

- Test volume is not the metric; the map to criteria is.
- Tests that already exist meet the same bar through the test-audit
  skill: invoke the `dj-pdlc-test-audit` skill (open its SKILL.md if
  your harness has no skill invocation).
- A behavior criterion you cannot phrase as a failing test goes back to
  its task as a question, never gets shipped around: either the
  criterion is wrong or the design is, and both are worth knowing now. A
  criterion you cannot make pass as written also goes back to its task
  as a question.
