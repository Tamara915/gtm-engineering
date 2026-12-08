# Multi-touch attribution

**$1.1M** · spend reallocated to what closes

## Business problem
We were deciding where to spend based on whichever channel someone touched last. Marketing and finance argued about what was working because neither side could prove it.

## The solution
I built a model in SQL and dbt that connects every touchpoint to closed revenue, and put it in a dashboard anyone can open.

## Business impact
$1.1M of spend moved to the channels that actually close deals.

## Workflow
```mermaid
flowchart LR
  S0["Every touchpoint"]
  S1["dbt models"]
  S2["Multi-touch weighting"]
  S3["Live dashboard"]
  S4["Budget decisions"]
  S0 --> S1 --> S2 --> S3 --> S4
```

## Stack
`dbt` · `SQL` · `HockeyStack`

## Artifacts
<!-- Add sanitized pieces here as you pull them out: n8n/Make JSON exports, Clay table column specs,
     prompts, SQL/dbt models, scripts, screenshots with names blurred. Put files in this folder. -->
_Coming soon: sanitized workflow export and prompts._
