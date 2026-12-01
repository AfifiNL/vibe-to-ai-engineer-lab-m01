# Your turn — module 1

Everything here runs on recorded answers: no key, no bill. Open this folder in the Claude app's Code tab and type the
prompts as written. "Saved steps" are git tags; ask Claude to go to one ("Check out the tag first-checks").
This page lives in the latest version of the lab: after a visit to a saved step, ask "Check out main" to see it again.
New to code folders? Read `START-HERE.md` first.

## The module task

**In the lab.** Go to the saved step `first-checks` and run the checks:

    Check out the tag first-checks, run python3 check.py, and show the output exactly as printed. Do not edit any file.

Guess first how many of the seven lines say FAIL. Then read one trap rule:

    Show me questions.json in plain words: which two questions the documents cannot answer, and the phrases that count as an honest answer.

**On your own app.** Write two questions that your documents cannot answer. Ask each one three times. Write down
every rule the app states that you never wrote.

## More, lesson by lesson

1. *Lesson 1.* At `start-broken`, ask the bot two ordinary questions of your own choice from `questions.json` (the
   recorded ones only: a new question needs a live model). Find the shop page that holds each answer.
2. *Lesson 2.* Go to the saved step `baseline` and run `python3 baseline/grade.py`. Then open
   `baseline/results.json` and read five answers to the student-discount question. Do you agree with the grade of each?
3. *Lesson 3.* At `measure`, run `python3 cost.py`. Ask Claude: "What would a thousand questions cost if we sent only
   docs/02-shipping.md?" For your own app, fill in: tokens in × price in + tokens out × price out, × requests a day ×
   30. Write the date next to the price you used.
4. *Lesson 4.* Ask Claude: "What changed in assistant.py between the tags first-checks and done?" Then write, for
   your own app, the phrases a good answer to each of your two trap questions must contain.

## The examiner

Paste this into the Chat tab of the Claude app. It asks, you answer, it marks.

    You are examining me on module 1 of a course on making AI prototypes production-ready. Ask me five questions,
    one at a time, and wait for my answer each time. Cover: why a language model can state a rule that no document
    contains; why one extra line in the instructions can make that worse; what a token is and why sending every
    document with every question costs money and time; what a check is and why a "trap" question is useful; why one
    passing answer is a first check and not proof. After each answer, say in two sentences what was right and what
    was missing. Do not give the full answer until I have tried. At the end, give me a mark out of five and the one
    idea I should review. Use plain words.
