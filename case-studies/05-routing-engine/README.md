# Inbound routing engine

**11 min** · median first response, down from 4 hours

## Business problem
Leads came in through different tools and inboxes and got shared out evenly, no matter what kind of account it was or which rep covered it. An enterprise lead could land with a mid-market rep, and a lead ready to buy could sit for hours behind an unqualified one.

## The solution
I built an automation that reads each lead along with the account behind it, including the source, the company size and other basic company details. It works out which segment the lead belongs to and routes it round-robin to the reps who cover that segment and territory. The lead also enters an automated drip sequence straight away.

## Business impact
The first reply went from 4 hours to 11 minutes, and 95% of leads were answered inside the target time.

## Workflow
```mermaid
flowchart LR
  S0["Lead from any source"]
  S1["Source, company size, account details"]
  S2["Matched to segment and territory"]
  S3["Round robin to those reps"]
  S4["Drip sequence starts"]
  S5["Rep with full context"]
  S0 --> S1 --> S2 --> S3 --> S4 --> S5
```

## Stack
`n8n` · `HubSpot` · `Node` · `Slack`

## Artifacts
<!-- Add sanitized pieces here as you pull them out: n8n/Make JSON exports, Clay table column specs,
     prompts, SQL/dbt models, scripts, screenshots with names blurred. Put files in this folder. -->
_Coming soon: sanitized workflow export and prompts._
