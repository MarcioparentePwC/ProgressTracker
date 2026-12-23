---
name: dj-pdlc-verification
description: Give a repo a way for agents to prove their own changes in
  the running system. Use when agents in a repo cannot yet drive the
  real app or service and see the result, or when the way they do it
  has gone stale.
---

> Sanitized source. Identifying attribution, source locations and historical commentary were removed where present. Generic workflow guidance is retained.
> Source reference: `ai-pdlc/dj-pdlc-verification/SKILL.md`. Original SHA-256: `26d54b5c3c3ab7beb95df836259584c20c8143d5c87219948a044269dee17cd6`.

# Verification

An agent that can run the real system and see what happened closes its
own loop. One that cannot hands every check back to a person. You build
that surface once, so every later session uses it. It belongs to the
repo: a target on its command surface (D.1) and a short page the repo's
AGENTS.md points at, where the repo's agents already look.

## Steps

1. **Interview the repo, not the person.** Read the code for five
   answers: the surface (web, CLI, service, desktop, library); how it
   runs (the documented dev command, ports, seed data, auth); how to
   drive it, existing harnesses first (browser specs, live test suites,
   endpoints you can call, a debug port), a generic recipe only when
   none exists; what evidence it can give (responses, stored rows,
   screenshots, logs); and whether two instances can run side by side.
   Ask the person only what the repo cannot say, such as a credential.
2. **Meet the precondition.** If the system does not run, fix that first
   or report exactly what is missing. A cloud dependency the agent may
   not call gets a local stand-in, fed by fixtures under the tdd
   discipline's fixture rule, which also covers a sample nobody can
   capture yet.
3. **Build the lever.** Extend what exists; add a small tool only for
   what is missing. One command runs one check by name, and fails when
   the name matches nothing, because zero checks passing proves nothing.
   Output is written for the agent reading it: errors say what to do
   instead, `--help` is complete, and anything destructive follows the
   ship skill's dry-run default.
4. **Prove the instance is yours and current.** Before driving, check
   that the running instance was started from this checkout and carries
   this checkout's code. A parallel session's stack, or an image built
   before your last edit, passes every check and proves nothing about
   your change. Start instances that cannot collide with another
   session's; where the system cannot run twice, the tool refuses to
   drive an instance another session started, and the page says so. Stop
   only what you started.
5. **Drive the real path.** Evidence exercises the path a user or caller
   takes, never an internal setter or a test-only endpoint, and shows
   the trigger and the end state together. Break the behavior once,
   watch the check go red, then undo that one edit by hand, never by
   resetting the tree, which takes your change with it: a check that
   cannot fail proves nothing.
6. **Self-drive once.** Launch, check the instance, drive one real
   behavior, capture the evidence, clean up, and confirm the evidence
   survived the cleanup. A surface nobody has run end to end is a draft.
7. **Make it findable.** The page says how to run a check and how to
   write one; AGENTS.md points at it; the target shows in the command
   surface's help. It lands as a PR like any other change.

## When the repo outgrows one page: the feature map

Once the repo has more user-facing features than the page can list, add
an index beside it, with one entry per feature: how a user reaches it,
how to put it back in a fresh state, and the checks that drive each
entry point and read the stored result, not only what the screen shows.
A check that drives one entry point is incomplete when the map lists
others, and an entry point you skipped is reported as skipped. The
entries stay true by being run: a sweep drives every one, fixes a wrong
entry in the map, and reports wrong behavior as a bug, never as a docs
edit. A sweep reports one of three outcomes: clean, changed (one PR of
map and harness fixes), or blocked, naming what stopped it.

## Rules

- Evidence posted to a PR is reduced per C.1.
- The package ships none of this into a repo (init); the repo writes and
  owns its surface.
