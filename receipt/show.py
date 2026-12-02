"""Show one real request and its reply, saved by receipt/record.py. No key and no model call:

    python3 receipt/show.py request     the request, with each shop document shortened to its first line
    python3 receipt/show.py reply       the reply of the first run: its blocks, why it stopped, its usage
    python3 receipt/show.py compare     the model's own count (the receipt) beside the lab's estimate, all runs
"""
import json
import math
import sys
from pathlib import Path

HERE = Path(__file__).parent
DATA = json.loads((HERE / "switzerland.json").read_text())
CHARS_PER_TOKEN = 2.5                      # the lab's estimate since module 1 (checks.py): about 2.5 characters a token


def estimate(text):
    return math.ceil(len(text) / CHARS_PER_TOKEN)


def show_request():
    req = DATA["request"]
    print(f"model:      {req['model']}")
    print(f"max_tokens: {req['max_tokens']}")
    print("system:")
    for line in req["system"].splitlines():
        print(f"  {line}")
    print("messages:")
    for m in req["messages"]:
        print(f"  role: {m['role']}")
        print("  content:")
        lines = m["content"].splitlines()
        docs = [i for i, line in enumerate(lines) if line.startswith("# ")]
        if docs:
            for line in lines[:docs[0]]:
                if line.strip():
                    print(f"    {line}")
            ends = docs[1:] + [next(i for i, line in enumerate(lines) if line.startswith("Customer question:"))]
            for a, b in zip(docs, ends):
                body = "\n".join(lines[a:b])
                print(f"    {lines[a]}   [{len(body):,} characters]")
        for line in lines:
            if line.startswith("Customer question:"):
                print(f"    {line}")
    text = req["system"] + "".join(m["content"] for m in req["messages"])
    print(f"\nIn all: {len(text):,} characters of text for a question of {len(DATA['question'])} characters.")


def first_run():
    return next(r for r in DATA["runs"] if "reply" in r)


def show_reply():
    r = first_run()["reply"]
    print("content:")
    for i, b in enumerate(r["content"]):
        if b["type"] == "text":
            print(f"  block {i + 1}: text")
            for line in b["text"].splitlines():
                print(f"    {line}")
        elif b["type"] == "thinking":
            shown = b.get("thinking") or ""
            print(f"  block {i + 1}: thinking ({'empty: by default this model does not return its thinking text' if not shown.strip() else shown[:80]})")
        else:
            print(f"  block {i + 1}: {b['type']}")
    print(f"stop_reason: {r['stop_reason']}")
    u = r["usage"]
    print("usage:")
    for k in ("input_tokens", "output_tokens", "cache_creation_input_tokens", "cache_read_input_tokens"):
        if k in u and u[k] is not None:
            print(f"  {k}: {u[k]:,}")
    for k, v in (u.get("output_tokens_details") or {}).items():
        if v is not None:
            print(f"  output_tokens_details.{k}: {v:,}")


def show_compare():
    req = DATA["request"]
    sent = estimate(req["system"] + "".join(m["content"] for m in req["messages"]))
    print(f"Recorded {DATA['recorded']} with the anthropic package {DATA['sdk']}, model {req['model']}.\n")
    print(f"{'RUN':4} {'IN: RECEIPT':>12} {'IN: ESTIMATE':>13} {'OUT: RECEIPT':>13} {'OF IT THINKING':>15} {'OUT: ESTIMATE':>14} {'FIRST WORD':>11}")
    for run in DATA["runs"]:
        if "error" in run:
            print(f"{run['run']:<4} failed: {run['error'][:60]}")
            continue
        r = run["reply"]
        text = "".join(b.get("text", "") for b in r["content"] if b["type"] == "text")
        first = run["seconds"]["first_word"]
        thinking = (r["usage"].get("output_tokens_details") or {}).get("thinking_tokens")
        print(f"{run['run']:<4} {r['usage']['input_tokens']:>12,} {sent:>13,} {r['usage']['output_tokens']:>13,} "
              f"{thinking if thinking is not None else '-':>15} {estimate(text):>14,} "
              f"{(str(first) + ' s') if first is not None else 'none':>11}")
    print("\nRECEIPT: counted by the model's service. ESTIMATE: worked out by this lab from the length of the text.")
    print("OUT: RECEIPT counts every token the model wrote, thinking included; OUT: ESTIMATE counts only the visible text.")
    print("Every run stopped with: " + ", ".join(sorted({r["reply"]["stop_reason"] for r in DATA["runs"] if "reply" in r})) + ".")


if __name__ == "__main__":
    what = sys.argv[1:] or ["request", "reply", "compare"]
    for i, w in enumerate(what):
        if i:
            print()
        {"request": show_request, "reply": show_reply, "compare": show_compare}[w]()
