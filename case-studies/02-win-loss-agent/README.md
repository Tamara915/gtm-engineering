# Win/loss agent

**Flagged early** · live deals showing the patterns that lost the last ones

## Business problem
Our pipeline grew every quarter, but we were losing far more deals than we were winning, and nobody could explain why. Every lost deal had a reason logged in the CRM, but those reasons were too generic to learn anything from.

## The solution
I built an agent that reads 18 months of closed deals and works out why we won some and lost the rest. It finds the patterns behind the losses, then checks them against the deals we won. Those patterns now run against live deals in the pipeline, and when a deal starts showing them, the rep gets an alert that says what to do about it.

## Business impact
Win rate has gone up since it went live. Reps see which of their open deals are at risk while there is still time to do something about it, and every alert says why the deal is at risk and what to do next.

## Workflow
```mermaid
flowchart LR
  S0["18 months of closed deals"]
  S1["Why we won or lost each one"]
  S2["The patterns behind the losses"]
  S3["Checked against the wins"]
  S4["Run against live deals"]
  S5["Rep alerted, with what to do"]
  S0 --> S1 --> S2 --> S3 --> S4 --> S5
```

## Stack
`Node` · `TypeScript` · `SQLite` · `Salesforce` · `AI agents` · `Claude Code`

## Artifacts
<!-- Add sanitized pieces here as you pull them out: n8n/Make JSON exports, Clay table column specs,
     prompts, SQL/dbt models, scripts, screenshots with names blurred. Put files in this folder. -->
_Coming soon: sanitized workflow export and prompts._
