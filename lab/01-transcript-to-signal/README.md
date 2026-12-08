# Transcript to signal

A small prototype of a "next best action" system. It reads sales call snippets, has an LLM pull out a few facts, and uses plain rules to decide what should happen to each contact next.

```mermaid
flowchart LR
  A["Call snippets"] --> B["LLM pulls out facts (JSON)"] --> C["Rules pick the action"] --> D["signals.csv"]
```

## Example output

```
Anna Weber   -> Stop emails. Find the new contact and update CRM.
Mehmet Kaya  -> Hold all marketing. Sales is negotiating.
Lisa Braun   -> Send case studies and alert the account executive.
Tom Fischer  -> Add to win-back nurture sequence.
```

## How it works

1. **Get the data.** Four made-up call snippets from construction companies. In a real setup these come from Salesforce, a call recorder or BigQuery.
2. **Ask the LLM.** Each snippet goes to Claude with a prompt asking for specific facts as JSON: did the contact leave, are they mid-negotiation, how interested are they. JSON means the code can read the answer reliably.
3. **Apply the rules.** Simple if/then rules turn those facts into an action. Contact left, stop the emails. Negotiating, hold marketing. Very interested, alert sales.
4. **Save.** Everything goes to a CSV. In production this would update the CRM or trigger the email tool.

## Why the LLM and the rules are kept apart

The LLM only pulls out facts. Plain rules make the decisions.

- The rules are easy to read, change and audit. Lifecycle or marketing can change what happens without touching the AI part.
- If the AI gets something wrong, you can see exactly where.
- Each rule can be tested against a holdout group and switched off if it doesn't work.

## Run it

Practice mode, no API key needed (fakes the LLM with keyword checks):

```bash
python3 transcript_to_signal.py --mock
```

Real mode:

```bash
pip install anthropic
export ANTHROPIC_API_KEY="your-key"
python3 transcript_to_signal.py
```

## Ideas to extend it

- Add a snippet that mentions a competitor and a rule that alerts sales.
- Read transcripts from a CSV or BigQuery instead of the hardcoded list.
- Push the action to HubSpot or Salesforce instead of a CSV.

Built with AI coding tools.
