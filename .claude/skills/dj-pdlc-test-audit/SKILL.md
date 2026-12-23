---
name: dj-pdlc-test-audit
description: Weigh an existing test suite for value, and propose which
  tests to cut, move or fix. Use when a module's suite has grown faster
  than the behavior it pins, after a change that added many tests, or as
  a scheduled hardening pass.
---

> Sanitized source. Identifying attribution, source locations and historical commentary were removed where present. Generic workflow guidance is retained.
> Source reference: `ai-pdlc/dj-pdlc-test-audit/SKILL.md`. Original SHA-256: `ddd255ec339a5b01b034d6d056357e06147ca80c8ff44c697831a4d79dd6866b`.

# Test audit

A test earns its upkeep by catching a plausible break, as B.3 counts
one, that nothing else catches: the unique kill the tdd skill defines.
This skill holds tests that already exist to that bar, one module at a
time, and hands a person proposals with evidence. Every verdict comes
from a run of `matrix.ts`, the script beside this file, and every test
proposed for cutting has first had its own chance to show a unique kill.

## Steps

1. **Scope one module.** Its production files, every test file that
   exercises them, and the checks the repo runs. Read the root and
   scoped AGENTS.md first, then the route or parser that hands the
   module its inputs, so you know which inputs can actually arrive.
2. **Write the spec** as an untracked file in the repo,
   `.test-audit/spec.json`, shaped as `matrix.ts`'s header shows: the
   command that runs one test by name, every test name in scope, each
   repo check a mutant could trip, and the mutants. For each behavior
   the production code has, write the plausible wrong change as a file
   and an exact `from` and `to`: an off-by-one at each bound, a check
   removed, a wrong reason or index for each place one is set, stopping
   at the first item. Where the repo has a mutation tool, its mutants
   join the list.
3. **Run it.** `bun <this skill's directory>/matrix.ts <spec>` from the
   repo root. It refuses a red baseline; a test that fails on the
   current code is a possible bug to report, never a test to cut.
4. **Defend every test in the cut set.** A test lands in the cut set
   when no mutant on the list is caught by it alone, which may only mean
   nobody wrote its mutant. For each one, read its name, its inputs and
   its assertions, and write up to three mutants aimed at it, each
   marked `"defends": "<test name>"`: the change this test would catch
   and its neighbours would not. Look where its inputs or assertions
   differ from every other test's, because the difference is what it
   could uniquely catch. Run the script again. A test with a held
   defence is a KEEP.
5. **Read the verdicts off the final output.**
   - KEEP: the test is UNIQUE, or one of its defences held. Name the
     kill.
   - CUT: the test is still in the cut set after its defences. Record
     the defences tried and what caught each.
   - MOVE: the test is UNIQUE, but reaches its kill only through an
     export, a flag or a wrapper that no production caller uses. Search
     for non-test callers to confirm. The case moves to the boundary the
     caller uses, and the seam goes with it.
   - FIX: the test's name or its criterion promises a break the script
     shows it does not catch. Change the input until it does.
   - GAP: each mutant the script lists as a gap, a break that ships
     silently.
6. **Hand the proposals to a person.** For every verdict other than
   KEEP: the test's name and file, its lines of the script's output, the
   defences tried, the non-test callers of any seam, and why the test
   exists (`git log -S` on its name). Edit nothing until the person has
   decided each one; then the accepted batch goes in one PR, and the
   script runs again on it, less the cut tests, with no new gap.

## Rules

- Slow, static, or looking like implementation is not a reason to cut.
  The run decides.
- A few proposals with complete evidence beat a large inventory.
