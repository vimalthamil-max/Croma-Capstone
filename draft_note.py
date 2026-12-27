
import json
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent
RESULTS_FILE = BASE_DIR / "results.json"
FAKE_REPLY_FILE = BASE_DIR / "data" / "fake_reply.json"
AI_DIR = BASE_DIR / "ai"

PROMPT_FILE = AI_DIR / "prompt.txt"
NOTE_FILE = AI_DIR / "note_draft.txt"


def load_json(file_path):
    """Read a JSON file."""
    with file_path.open("r", encoding="utf-8") as file:
        return json.load(file)


def build_craft_prompt(results):
    """Build a CRAFT prompt using the actual analysis results."""

    by_source = results["by_source"]

    context = f"""
Croma has supplied six weeks of sales data from Web, App and Marketplace.
The cleaning pipeline received {results['rows']['received']:,} rows,
kept {results['rows']['kept']:,} rows and rejected
{results['rows']['rejected']:,} rows.

Marketplace Weeks 4, 5 and 6 were rejected because of header mismatches.
Do not treat the available Marketplace data as a complete six-week series.
"""

    role = """
You are a careful business analyst preparing a weekly sales review
for Croma management.
"""

    action = f"""
Prepare a short management note using only the supplied results.

Channel results:
{json.dumps(by_source, indent=2)}

App resend analysis:
{json.dumps(results['app_resend'], indent=2)}

Marketplace alias what-if:
{json.dumps(results['alias_whatif'], indent=2)}

Product join validation:
{json.dumps(results['join_check'], indent=2)}

Category revenue:
{json.dumps(results['net_by_category_inr'], indent=2)}

Claim verdicts:
{json.dumps(results['claims'], indent=2)}

Explain the channel performance using total net revenue,
net revenue per active week and net revenue per order.

Mention the App resend risk and Marketplace header mismatch.
Do not present the Marketplace alias what-if as confirmed revenue.
Do not make causal claims or invent explanations.
"""

    output_format = """
Use the following sections:
1. Overall performance
2. Channel comparison
3. Data-quality concerns
4. Recommended next steps

Use concise paragraphs and bullet points where appropriate.
Show revenue in INR and identify the metric behind every comparison.
"""

    tone = """
Professional, factual, concise and suitable for senior management.
Clearly distinguish confirmed results from limitations and what-if analysis.
"""

    return f"""
CRAFT PROMPT

CONTEXT:
{context}

ROLE:
{role}

ACTION:
{action}

FORMAT:
{output_format}

TONE:
{tone}
"""


def main():
    AI_DIR.mkdir(exist_ok=True)

    # Load analysis results
    results = load_json(RESULTS_FILE)

    # Build and save the CRAFT prompt
    prompt = build_craft_prompt(results)
    PROMPT_FILE.write_text(prompt, encoding="utf-8")

    print("CRAFT prompt saved:", PROMPT_FILE)

    # Fake mode is the default. No API key is required.
    fake_reply = load_json(FAKE_REPLY_FILE)

    try:
        note = fake_reply["choices"][0]["message"]["content"]
    except (KeyError, IndexError, TypeError) as error:
        raise ValueError(
            "fake_reply.json does not contain "
            "choices[0].message.content"
        ) from error

    if not isinstance(note, str) or not note.strip():
        raise ValueError("The fake AI response is empty or invalid.")

    NOTE_FILE.write_text(note.strip() + "\n", encoding="utf-8")

    print("Fake AI note saved:", NOTE_FILE)
    print("Draft note generation completed successfully.")


if __name__ == "__main__":
    main()
