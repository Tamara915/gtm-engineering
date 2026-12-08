# AI research agents

**+38%** · SQL to opportunity conversion

## Business problem
Reps were spending hours on accounts that didn't show buying intent. The CRM data was thin, and our enrichment tools returned firmographics but nothing on account fit or intent.

## The solution
I built AI agents that research each account the way a rep would, check what they find against our ICP, and write a score back into the CRM.

## Business impact
60,000 accounts researched and kept up to date, and 38% more qualified leads turned into real opportunities.

## Workflow
```mermaid
flowchart LR
  S0["Account list"]
  S1["AI research agents"]
  S2["Fit + intent scoring"]
  S3["CRM write-back"]
  S4["Prioritised outreach"]
  S0 --> S1 --> S2 --> S3 --> S4
```

## Stack
`Clay` · `AI agents` · `Python` · `Enrichment` · `Scoring`

## Artifacts
<!-- Add sanitized pieces here as you pull them out: n8n/Make JSON exports, Clay table column specs,
     prompts, SQL/dbt models, scripts, screenshots with names blurred. Put files in this folder. -->
_Coming soon: sanitized workflow export and prompts._
