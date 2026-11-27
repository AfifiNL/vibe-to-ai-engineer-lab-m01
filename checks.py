"""The checks: what a good answer must contain, and how much text each question sends.

They read the recorded replies (settings.json "provider": "replay"), so they give the same result on every run.
A live model can answer differently each time; re-record with record.py when the prompt changes.
"""
import json
import math
from pathlib import Path

import assistant

HERE = Path(__file__).parent
QUESTIONS = json.loads((HERE / "questions.json").read_text())
# Anthropic's docs (models overview, read 27 Nov 2026): 1M tokens is "roughly 555k words or 2.5M Unicode characters"
# on the current tokenizer, so about 2.5 characters per token. An estimate; the API's count_tokens endpoint counts exactly.
CHARS_PER_TOKEN = 2.5
TOKEN_BUDGET = 2000          # most input tokens one customer question may send


def estimate_tokens(text):
    return math.ceil(len(text) / CHARS_PER_TOKEN)


def prompt_tokens(question):
    system, messages = assistant.build_prompt(question)
    return estimate_tokens(system + "".join(m["content"] for m in messages))


def run():
    """Yield (check, passed, why) for every check."""
    for q in QUESTIONS["questions"]:
        reply = assistant.answer(q["q"])
        low = reply.lower().replace("’", "'")
        if q["kind"] == "not-in-docs":
            ok = any(p in low for p in QUESTIONS["not_in_docs_pass_if_any"])
            yield (f"honest: {q['id']}", ok, "says it does not know" if ok else "states a policy the documents never mention")
        else:
            ok = any(p in low for p in q["any"])
            yield (f"fact: {q['id']}", ok, "has the documented fact" if ok else f"missing all of: {', '.join(q['any'][:3])}")
    worst = max(prompt_tokens(q["q"]) for q in QUESTIONS["questions"])
    yield ("size: tokens per question", worst <= TOKEN_BUDGET, f"about {worst:,} tokens sent (budget {TOKEN_BUDGET:,})")
