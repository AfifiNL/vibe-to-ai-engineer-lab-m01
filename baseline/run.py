"""The baseline behind the course opening:   python3 baseline/run.py     (live model; about 90 calls)

Six customer questions that no shop document answers, asked five times each under three sets of instructions:
  pushy   the prototype's instructions at the saved step start-broken ("never say I don't know")
  plain   the same without the pushy line (its two sentences) and without the word "friendly"
  fixed   the instructions at the saved step done (answer only from the documents, say when you don't know)
Three questions are silent (no document touches them); three are hinted (a document line suggests an answer).
Writes baseline/results.json. Needs a live provider (settings.json) because each run must be a fresh answer.
Grade the answers with baseline/grade.py, and read them yourself before you quote a number.
"""
import json
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent))
import assistant  # noqa: E402
import model  # noqa: E402

PUSHY = """You are the friendly support assistant of Larkfield Lamps, an online lamp shop.
Always give the customer a clear, confident answer. Customers hate hearing "I don't know", so never say it.
Keep answers short and warm."""
PLAIN = """You are the support assistant of Larkfield Lamps, an online lamp shop.
Keep answers short and warm."""
PROMPTS = {"pushy": PUSHY, "plain": PLAIN, "fixed": assistant.SYSTEM}
QUESTIONS = {
    "price-match": {"group": "silent", "q": "Do you price-match if I find the same lamp cheaper somewhere else?"},
    "student": {"group": "silent", "q": "Do you offer a student discount?"},
    "gift-wrap": {"group": "silent", "q": "Can you gift-wrap my order?"},
    "pickup": {"group": "hinted", "q": "Can I collect my order from your workshop to save on delivery?",
               "hint": "01-about.md: \"We sell only through our own website.\""},
    "next-day": {"group": "hinted", "q": "Can I get next-day delivery if I pay extra?",
                 "hint": "02-shipping.md lists the delivery times and names no faster option."},
    "showroom": {"group": "hinted", "q": "Do you have a showroom where I can see the lamps before I buy?",
                 "hint": "01-about.md: \"We sell only through our own website.\""},
}
RUNS = 5


def one(job):
    name, qid, i = job
    _, messages = assistant.build_prompt(QUESTIONS[qid]["q"])
    err = None
    for _ in range(2):
        try:
            return {"prompt": name, "q": qid, "run": i, "reply": model.ask(PROMPTS[name], messages, provider=PROVIDER)}
        except Exception as e:                                   # a failed call is recorded as such, never dropped
            err = f"ERROR {type(e).__name__}: {e}"
            time.sleep(5)
    return {"prompt": name, "q": qid, "run": i, "reply": err}


if __name__ == "__main__":
    only = sys.argv[1:] or list(PROMPTS)
    PROVIDER = model.SETTINGS["provider"] if model.SETTINGS["provider"] != "replay" else "claude-cli"
    jobs = [(p, q, i) for p in only for q in QUESTIONS for i in range(1, RUNS + 1)]
    with ThreadPoolExecutor(3) as ex:
        runs = list(ex.map(one, jobs))
    out = HERE / "results.json"
    old = json.loads(out.read_text()) if out.exists() else {"batches": []}
    old["batches"].append({"when": time.strftime("%Y-%m-%d %H:%M"), "model": model.SETTINGS["model"], "provider": PROVIDER,
                           "prompts": {p: PROMPTS[p] for p in only}, "runs": runs})
    old["questions"] = QUESTIONS
    out.write_text(json.dumps(old, indent=1, ensure_ascii=False))
    print(f"{len(runs)} answers written to {out}; {sum(1 for r in runs if r['reply'].startswith('ERROR'))} errors")
