# Always-on outbound engine

**25% of leads** · every month, off website signals

## Business problem
When a company looks at certain pages on our website, that tells you something. They're either looking at our product or researching the market. That signal was coming in every day and we were doing nothing with it.

## The solution
I built an agent that identifies every company visiting the site, scores it against our ICP and researches the company in more depth. It weighs that research against other signals to decide whether there's a real reason to reach out, and works out who to contact there. Those contacts go into an always-on campaign, multi-threaded across email and LinkedIn.

## Business impact
It's the best-performing campaign we run. It books meetings every day and brings in around 25% of our monthly leads.

## Workflow
```mermaid
flowchart LR
  S0["Company visits the site"]
  S1["Scored against our ICP"]
  S2["Other signals checked"]
  S3["A reason to reach out"]
  S4["Multi-threaded email + LinkedIn"]
  S5["Meetings booked"]
  S0 --> S1 --> S2 --> S3 --> S4 --> S5
```

## Stack
`Clay` · `Lemlist` · `Slack` · `Claude Code` · `Custom tool` · `LinkedIn`

## Artifacts
<!-- Add sanitized pieces here as you pull them out: n8n/Make JSON exports, Clay table column specs,
     prompts, SQL/dbt models, scripts, screenshots with names blurred. Put files in this folder. -->
_Coming soon: sanitized workflow export and prompts._
