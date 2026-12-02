# Larkfield support assistant — lab for module 1

> **Get this lab with its saved steps: clone it, do not download a ZIP.** A ZIP has no saved steps, and the lessons
> use them. `git clone https://github.com/AfifiNL/vibe-to-ai-engineer-lab-m01` (branch `main`), or in the Code tab of the Claude desktop app ask Claude: "Clone
> https://github.com/AfifiNL/vibe-to-ai-engineer-lab-m01 into my Documents folder, then open it." You need Python 3 and git. All six labs, and where to start:
> https://github.com/AfifiNL/vibe-to-ai-engineer-labs

An invented online lamp shop, Larkfield Lamps, wants an assistant that answers customer messages. This folder is that
assistant as most first versions are built: every shop document pasted into every question, and a prompt that asks the
model to sound confident.

- `python ask.py "Do you deliver to Switzerland?"` asks one question.
- `docs/` are the shop's documents, `data/orders.csv` its (invented) orders.
- `model.py` is the one door to the model; `settings.json` chooses replay (recorded real replies) or a live model.

The git tags mark the saved steps shown in the course: `start-broken`, `measure`, `first-checks`, `done`, and
`baseline` (the same code as `done`, plus the `baseline/` folder: the measurement behind the course opening).

Tasks for viewers, and a prompt that makes Claude examine you on module 1, are in `YOUR-TURN.md`.
Never opened a folder of code? `START-HERE.md` is for you.

## Deep track D1: one real request (saved step `receipt`)

`receipt/switzerland.json` holds one real request of the prototype (its instructions, every shop document, the
question "Do you deliver to Switzerland?") and three real replies from the Anthropic API, recorded on 2 Dec 2026.
`python3 receipt/show.py request`, `reply` and `compare` print them with no key and no model call; `compare` puts the
model's own count (the receipt) beside this lab's estimate from the length of the text. `receipt/record.py` records
them again (needs `pip install anthropic` and your own key in the environment variable `ANTHROPIC_API_KEY`; never put a
key in this folder).

Licence: MIT (`LICENSE`). Larkfield Lamps, its staff, customers and orders are invented.
