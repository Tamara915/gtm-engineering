# Event-driven campaigns

**Pre-booked** · exec calendars, filled before each event

## Business problem
Our executives arrived at conferences with no meetings booked and no idea who was worth meeting.

## The solution
Before each event I scrape the web for the attendee list, pick out the accounts worth targeting, and run campaigns to book meetings while there's still time. I also built a briefing tool that tells each exec who they're meeting and why that account matters.

## Business impact
Execs arrived with full calendars instead of working the floor and hoping. Every meeting got followed up automatically afterwards.

## Workflow
```mermaid
flowchart LR
  S0["Attendee list scraped"]
  S1["Target accounts identified"]
  S2["Pre-event campaigns"]
  S3["Exec briefing tool"]
  S4["Meeting tracked"]
  S5["Automated follow-up"]
  S0 --> S1 --> S2 --> S3 --> S4 --> S5
```

## Stack
`Lovable` · `Claude Code` · `Clay` · `Custom tool` · `Lemlist`

## Artifacts
<!-- Add sanitized pieces here as you pull them out: n8n/Make JSON exports, Clay table column specs,
     prompts, SQL/dbt models, scripts, screenshots with names blurred. Put files in this folder. -->
_Coming soon: sanitized workflow export and prompts._
