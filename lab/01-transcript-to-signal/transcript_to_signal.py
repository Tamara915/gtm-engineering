"""
Transcript-to-signal prototype
==============================

What it does, in 4 steps:
  1. GET DATA    - load a few sales call snippets (fake examples here)
  2. ASK THE LLM - turn each snippet into clear facts (JSON)
  3. APPLY RULES - decide the next best action from those facts
  4. SAVE        - write the results to a CSV file

Run it:
  pip install anthropic
  export ANTHROPIC_API_KEY="your-key"
  python3 transcript_to_signal.py

No API key? Run it in practice mode (uses fake LLM answers):
  python3 transcript_to_signal.py --mock
"""

import csv
import json
import sys

# ---------------------------------------------------------------
# STEP 1: GET DATA
# In real life this would come from Salesforce, Gong or BigQuery.
# Here we use made-up snippets from a construction marketplace.
# ---------------------------------------------------------------
TRANSCRIPTS = [
    {
        "contact": "Anna Weber",
        "company": "Weber Bau GmbH",
        "text": "Honestly I'm leaving Weber Bau at the end of the month. "
                "My colleague Jonas will take over procurement.",
    },
    {
        "contact": "Mehmet Kaya",
        "company": "Kaya Elektro",
        "text": "We're in the middle of finalising the contract with your sales team. "
                "Please don't send us more offers right now, it's confusing.",
    },
    {
        "contact": "Lisa Braun",
        "company": "Braun Hochbau",
        "text": "We publish around 20 tenders a month and the bid comparison feature "
                "looks really useful. Can you send me some examples?",
    },
    {
        "contact": "Tom Fischer",
        "company": "Fischer Dach",
        "text": "We used the platform last year but haven't bid on anything since. "
                "The projects weren't really in our region.",
    },
]

# ---------------------------------------------------------------
# STEP 2: ASK THE LLM
# The prompt tells the model exactly which facts to pull out
# and to answer only in JSON, so our code can read it.
# ---------------------------------------------------------------
PROMPT = """You read sales call transcripts for a construction tendering platform.
Pull out these facts and answer ONLY with JSON, no other text:

{
  "contact_left_company": true or false,
  "mid_negotiation": true or false,
  "interest_level": "high", "medium" or "low",
  "main_reason": "one short sentence"
}

Transcript:
"""


def ask_llm(text):
    """Send one transcript to Claude and get the facts back as a dict."""
    import anthropic

    client = anthropic.Anthropic()  # reads ANTHROPIC_API_KEY
    response = client.messages.create(
        model="claude-haiku-5-5",
        max_tokens=300,
        messages=[{"role": "user", "content": PROMPT + text}],
    )
    answer = response.content[0].text.strip()
    # Models sometimes wrap JSON in ```json fences. Keep only the {...} part.
    answer = answer[answer.find("{"): answer.rfind("}") + 1]
    return json.loads(answer)  # turn the JSON text into a Python dict


def fake_llm(text):
    """Practice mode: simple keyword checks instead of a real LLM."""
    t = text.lower()
    return {
        "contact_left_company": "leaving" in t,
        "mid_negotiation": "finalising the contract" in t,
        "interest_level": "high" if "useful" in t else "low",
        "main_reason": "practice answer (no LLM used)",
    }


# ---------------------------------------------------------------
# STEP 3: APPLY RULES (the guardrails)
# The LLM gives facts. Simple, readable rules decide what to do.
# Keeping this separate means marketing can change rules
# without touching the AI part.
# ---------------------------------------------------------------
def next_best_action(facts):
    if facts["contact_left_company"]:
        return "Stop emails. Find the new contact and update CRM."
    if facts["mid_negotiation"]:
        return "Hold all marketing. Sales is negotiating."
    if facts["interest_level"] == "high":
        return "Send case studies and alert the account executive."
    return "Add to win-back nurture sequence."


# ---------------------------------------------------------------
# STEP 4: RUN EVERYTHING AND SAVE TO CSV
# ---------------------------------------------------------------
def main():
    use_mock = "--mock" in sys.argv
    rows = []

    for item in TRANSCRIPTS:
        facts = fake_llm(item["text"]) if use_mock else ask_llm(item["text"])
        action = next_best_action(facts)

        rows.append({
            "contact": item["contact"],
            "company": item["company"],
            "left_company": facts["contact_left_company"],
            "mid_negotiation": facts["mid_negotiation"],
            "interest": facts["interest_level"],
            "reason": facts["main_reason"],
            "next_best_action": action,
        })
        print(f"{item['contact']:<12} -> {action}")

    with open("signals.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)

    print("\nSaved results to signals.csv")


if __name__ == "__main__":
    main()
