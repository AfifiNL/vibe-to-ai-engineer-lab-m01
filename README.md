# Larkfield support assistant — lab for module 1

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
