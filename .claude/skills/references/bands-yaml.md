> Sanitized source. Identifying attribution, source locations and historical commentary were removed where present. Generic workflow guidance is retained.
> Source reference: `ai-pdlc/dj-pdlc-architecture/references/bands-yaml.md`. Original SHA-256: `a5b74101cc2c5ddd7ee7ebc21862b66f0df2f7ef86c8b6f7bdedb3950a6d4942`.

# bands.yaml seed

The control-band seed the maintain step copies into a repo as
`bands.yaml`.

```yaml
# Control bands the maintain step watches. Detection is deterministic
# and version controlled; no model sits in the detection path. Tiers
# say what a breach may do; "propose" routes are an allowlist. See
# stage-maintain.md.
metrics:
  - metric: ci_test_failure_rate
    baseline: rolling_30d
    rules: western_electric
    tiers:
      1sigma: {action: log}
      2sigma: {action: diagnose, tools: read-only}
      3sigma: {action: propose, routes: [pull_request, intent]}
  - metric: post_deploy_5xx_rate
    baseline: rolling_30d
    rules: western_electric
    tiers:
      1sigma: {action: log}
      2sigma: {action: diagnose, tools: read-only}
      3sigma: {action: propose, routes: [runbook:rollback, intent]}
  - metric: monthly_operating_cost_usd
    baseline: budget
    rules: threshold
    tiers:
      warn: {action: log}
      over: {action: diagnose, tools: read-only}
      critical: {action: propose, routes: [intent]}
  # Codebase health: garbage-collection bands. The practice is
  # stage-maintain.md's to define.
  - metric: doc_freshness_failures
    baseline: zero
    rules: threshold
    tiers:
      warn: {action: log}
      over: {action: propose, routes: [pull_request]}
  - metric: invariant_lint_violations
    baseline: zero
    rules: threshold
    tiers:
      warn: {action: log}
      over: {action: propose, routes: [pull_request, intent]}
  - metric: tracked_debt_entries
    baseline: rolling_90d
    rules: threshold
    tiers:
      warn: {action: log}
      over: {action: propose, routes: [pull_request, intent]}
```
