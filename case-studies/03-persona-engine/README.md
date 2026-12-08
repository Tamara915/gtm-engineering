# Synthetic-persona outbound engine

**15 min** · per campaign, down from days of copywriting

## Business problem
Reps were sending the same outbound to every kind of buyer. A CIO and a CFO care about completely different things, and everything we knew about that was sitting unused in our sales calls.

## The solution
I turned our sales call transcripts into five synthetic personas. Each one sets out that buyer's pain points, what matters to them, and what not to raise with them. When a rep adds a lead, it's matched to a persona on job title and company size, and an email and LinkedIn sequence is written from that persona, in English or German.

## Business impact
Writing a campaign went from a few days to a 15-minute review. Reps run their own outbound now instead of waiting on someone to write the copy.

## Workflow
```mermaid
flowchart LR
  S0["Sales-call transcripts"]
  S1["Synthetic persona synthesis"]
  S2["Contact CSV, persona match + enrich"]
  S3["AI writes email + LinkedIn"]
  S4["Human review, compliance, canary"]
  S5["Lemlist"]
  S0 --> S1 --> S2 --> S3 --> S4 --> S5
```

## Stack
`Clay` · `Perplexity` · `Lemlist` · `Anthropic` · `Claude Code` · `Custom tool`

## Artifacts
<!-- Add sanitized pieces here as you pull them out: n8n/Make JSON exports, Clay table column specs,
     prompts, SQL/dbt models, scripts, screenshots with names blurred. Put files in this folder. -->
_Coming soon: sanitized workflow export and prompts._
