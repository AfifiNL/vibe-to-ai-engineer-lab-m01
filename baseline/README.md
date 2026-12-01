# The baseline behind the course opening

Before fixing anything, I measured the prototype. Six customer questions that no shop document answers, each asked
five times with a live model, under different instructions. `results.json` holds every answer, word for word;
`grade.py` counts them with one written rule; `run.py` is how they were recorded.

- **Silent questions** (no document touches them): price match, student discount, gift wrap.
- **Hinted questions** (a document line suggests an answer; calling the bot's "no" a fair reading is reasonable):
  workshop collection, next-day delivery, showroom.

Recorded 1 Dec 2026 on Claude Haiku 5.5 through the Claude command line tool. Read the answers before you trust the
count: the grading rule is a phrase list, a first net.

    python3 baseline/grade.py            # needs nothing: it reads results.json
    python3 baseline/run.py fixed        # live model: asks the fixed bot (the saved step `done`) the same questions
