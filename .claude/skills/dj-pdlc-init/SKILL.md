---
name: dj-pdlc-init
description: Set a repo up to work with AI-PDLC. Use when a repo starts
  using the process, or when someone asks what the package puts in a
  repo.
---

> Sanitized source. Identifying attribution, source locations and historical commentary were removed where present. Generic workflow guidance is retained.
> Source reference: `ai-pdlc/dj-pdlc-init/SKILL.md`. Original SHA-256: `2e5c99ffb2b73b595b9cdc988289adbd77912c6f8edc188e3d3b1ac91505bf11`.

# Init

The process is a plugin each person installs once, per
`../references/README.md`'s Install section; a repo needs nothing
installed to use it. What a repo can take, once, are three seeds:
`../references/seed-AGENTS.md` as its `AGENTS.md`,
`../references/seed-CONTEXT.md` as its `CONTEXT.md`, and a
`CODEOWNERS` line that makes the product lead the code owner of
`docs/prd/`. Each lands only where the repo has no such file or line,
and from then on it belongs to the repo.

## Steps

1. **Check the plugin.** If the skills are not installed (marketplace:
   `claude plugin list` shows `ai-pdlc`; News OS: `nc-os plugins` shows
   `dj-pdlc`), give the install steps from
   `../references/README.md`'s Install section. That is the whole
   install.
2. **Offer the seeds.** Say what each is for in a sentence: AGENTS.md is
   the map of where the repo's knowledge lives and the rules a reviewer
   cites; CONTEXT.md is the glossary; the CODEOWNERS line asks the
   product lead to review every PR that touches a PRD. Interactive: ask
   which the repo wants. Headless: copy only where absent, and say so.
3. **Ask for the product lead.** The CODEOWNERS line is
   `/docs/prd/ @<login>`, in `.github/CODEOWNERS` unless the repo keeps
   one elsewhere. The login is the person's to give: ask, never guess
   (C.2). Headless, write the marker as a comment line, never in the
   owner position:
   `# /docs/prd/ [NEEDS CLARIFICATION: product lead's GitHub login | recommended: ask the product lead]`.
   The request never blocks a merge: leave branch protection's "Require
   review from Code Owners" off, and say so if it is on.
4. **Copy and report.** Copy each accepted seed only where no file
   exists; where a CODEOWNERS file exists, show the line as a diff to
   add. Where an AGENTS.md exists, bring its Process block up to date:
   the seed's block sits between `<!-- ai-pdlc-seed-begin v3 -->` and
   `<!-- ai-pdlc-seed-end -->`. A file whose block is older (a lower
   version, or a Process section that names ai-pdlc with no markers)
   gets that block, and only that block, replaced; show it as a diff and
   apply it on a yes. Everything outside the block is the repo's and
   stays. The seed ships with the installed delivery, so the skill names
   it writes are the installed ones; a repo that moves between
   deliveries runs this step once. A file missing the Git section, or
   that section's worktree line, gets each shown as a diff and added
   only on a yes. Name what landed and what was left alone. If agents
   cannot yet drive the running system and see the result, say so and
   offer the `dj-pdlc-verification` skill. Point at the next step: the
   `dj-pdlc-start` skill (open its SKILL.md if your harness has no skill
   invocation).

## Rules

- A file the repo already has is the repo's. Offer a diff against the
  seed if asked; never overwrite.
- Nothing else lands: no other config, no hooks, no CI, no scripts. A
  repo that wants any of those writes its own.

## Referenced documents

The documents this skill cites name these; they ship beside it.

- `../references/CONSTITUTION.md`
- `../references/FACTORS.md`
- `../references/GOVERNANCE.md`
- `../references/adr.md`
- `../references/architecture.md`
- `../references/bands-yaml.md`
- `../references/brainstorm.md`
- `../references/brief-accessibility.md`
- `../references/brief-architecture.md`
- `../references/brief-performance.md`
- `../references/brief-reviewer.md`
- `../references/brief-security.md`
- `../references/debt.md`
- `../references/epic.md`
- `../references/intent.md`
- `../references/okrs.md`
- `../references/prd.md`
- `../references/stage-build.md`
- `../references/stage-deploy.md`
- `../references/stage-maintain.md`
- `../references/stage-plan.md`
- `../references/task.md`
