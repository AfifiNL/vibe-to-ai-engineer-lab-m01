"""Record real exchanges with the Anthropic API, so the lab can show them without a key:   python3 receipt/record.py

Needs the official package (pip install anthropic) and an API key in the environment variable ANTHROPIC_API_KEY.
Never put the key in this folder. Each run is billed to that key (a few thousand tokens of the small model).

The request is exactly the prototype's (the saved step start-broken): its instructions, every shop document, and
the customer's question. It is sent three times, streamed, so the time to the first word can be measured. Every
request and every reply is saved as it came in receipt/switzerland.json; receipt/show.py prints them, with no key.
"""
import json
import sys
import time
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent))
import assistant  # noqa: E402
import model  # noqa: E402
from baseline.run import PUSHY  # noqa: E402   the prototype's instructions at start-broken, word for word

QUESTION = "Do you deliver to Switzerland?"
RUNS = 3
OUT = HERE / "switzerland.json"


def request():
    """The request the prototype sends: model, reply ceiling, standing instructions, the conversation so far."""
    _, messages = assistant.build_prompt(QUESTION)          # every shop document, then the question (as at start-broken)
    return {"model": model.SETTINGS["model"], "max_tokens": model.SETTINGS["max_tokens"],
            "system": PUSHY, "messages": messages}


def one(client, req):
    """Send one request, streamed; return the full reply and the seconds to the first event and to the first word."""
    start = time.monotonic()
    first_event = first_word = None
    with client.messages.stream(**req) as stream:
        for event in stream:
            now = time.monotonic() - start
            if first_event is None:
                first_event = now
            if first_word is None and event.type == "content_block_delta" and event.delta.type == "text_delta":
                first_word = now
        reply = stream.get_final_message()
    return {"reply": reply.model_dump(mode="json"),
            "seconds": {"first_event": round(first_event, 2), "first_word": first_word and round(first_word, 2),
                        "total": round(time.monotonic() - start, 2)}}


if __name__ == "__main__":
    import anthropic                                        # pip install anthropic
    client = anthropic.Anthropic()                          # reads ANTHROPIC_API_KEY from the environment
    req = request()
    runs = []
    for i in range(1, RUNS + 1):
        try:
            runs.append({"run": i, **one(client, req)})
        except anthropic.APIError as e:                      # a failed call is recorded as such, never dropped
            runs.append({"run": i, "error": f"{type(e).__name__}: {e}"})
    OUT.write_text(json.dumps({"recorded": time.strftime("%Y-%m-%d %H:%M"), "sdk": anthropic.__version__,
                               "question": QUESTION, "request": req, "runs": runs}, indent=1, ensure_ascii=False) + "\n")
    print(f"{len(runs)} exchanges saved to {OUT.relative_to(HERE.parent)}; "
          f"{sum(1 for r in runs if 'error' in r)} failed")
