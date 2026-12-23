---
name: dj-pdlc-maintain
description: Watch what ships and close the loop. Use after ship to
  set or tune control bands, when a band is breached, or when an
  incident arrives through a ticket or a channel.
---

> Sanitized source. Identifying attribution, source locations and historical commentary were removed where present. Generic workflow guidance is retained.
> Source reference: `ai-pdlc/dj-pdlc-maintain/SKILL.md`. Original SHA-256: `d4742ac1364643c18ff10500f8e229e3a9dd8f585b5994adced60dfc580a788d`.

# Maintain

You keep the live system observed and feed what it teaches back into the
pipeline. Detection is deterministic; the agent enters only after a
breach, and only as far as the tiers allow.

## Steps

1. **Set the bands.** From `../references/bands-yaml.md`: metrics
   with stable baselines, deterministic rules, and a tier per band. The
   bands are reviewed like any artifact.
2. **Wire the trigger.** A scheduled workflow or a monitoring webhook
   runs the detection script; no model sits in the detection path.
3. **Act by tier.** Log at one sigma. At two, diagnose read-only. At
   three, propose only through the allowlist
   `../references/stage-maintain.md` defines; a finding routed as an
   intent is written from `../references/intent.md` at the repository
   home in `../references/README.md`'s pipeline table, linking the
   originating incident or observation.
4. **Triage.** The product lead triages product-facing intents; the
   engineer on call triages the rest. Fix now, schedule, or dismiss;
   dismissals tune the bands.
5. **Every incident becomes an eval.** When the fix ships, add the case
   to the repo's eval suite, so the failure class cannot quietly return.

## Rules

- Detection stays deterministic and version controlled; uncertainty
  belongs in the diagnosis, not in the trigger.
- A band with a recorded baseline alerts on the delta from it, not on
  the absolute value; budget-style threshold bands keep their absolute
  rules. An alert fires only when the pattern persists across two or
  more consecutive checks.
- A tool absent from the host is skipped and reported as skipped, not
  scored as failed.
- The three-sigma allowlist is `../references/stage-maintain.md`'s to
  define; a breach proposes, and a person deploys.
- Operating cost is a band like any other; the ops review at this step
  reads it.

## Referenced documents

The documents this skill cites name these; they ship beside it.

- `../references/CONSTITUTION.md`
- `../references/FACTORS.md`
- `../references/GOVERNANCE.md`
- `../references/adr.md`
- `../references/architecture.md`
- `../references/brainstorm.md`
- `../references/brief-accessibility.md`
- `../references/brief-architecture.md`
- `../references/brief-performance.md`
- `../references/brief-reviewer.md`
- `../references/brief-security.md`
- `../references/debt.md`
- `../references/epic.md`
- `../references/okrs.md`
- `../references/prd.md`
- `../references/seed-AGENTS.md`
- `../references/stage-build.md`
- `../references/stage-deploy.md`
- `../references/stage-plan.md`
- `../references/task.md`
