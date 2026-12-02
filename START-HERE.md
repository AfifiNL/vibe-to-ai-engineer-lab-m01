# Start here — if you have never opened a folder of code

You will not learn to program on this page. You will learn to find your way around this lab, and to ask good
questions. It takes about five minutes.

0. **Get the folder, with its saved steps.** The link is under the course video. Get the lab the way that page says
   (a clone, or a download that keeps the saved steps): a plain download of the files loses them, and steps 2 and 5
   below would fail. The lab needs Python 3 and git on your computer. Not sure? Once the folder is open in the Code tab, ask Claude:
   "Are Python 3 and git installed here? If not, tell me how to install them."
1. **Open the lab.** In the Claude desktop app, open the Code tab and choose this folder. Now Claude can read the
   files here and run them. (When this lab was made, the Code tab needed a paid Claude plan. Check the current plans.)
2. **Saved steps first.** The lab opens on its newest saved step, `main`, which already holds module 1's ending.
   The project keeps a copy of itself at every stage, like a save point. Each saved step has a name, called a tag.
   Ask Claude: "Go to the saved step called measure." Now the folder looks exactly as it did at that early step. **Stay on
   measure for steps 3 to 5.** This page is not in the folder while you are there, so keep it open from the link.
   (On `main`, the bot's instructions already hold module 1's fix.)
3. **Files.** A folder holds files. The ones in `docs/` are the shop's documents, in plain text: open one and read
   it. The ones whose names end in `.py` are programs, written in a language called Python. You will not write
   Python. When a file worries you, ask Claude: "What does assistant.py do? Three short sentences in everyday words.
   No code, no file names, no function names."
4. **Asking the bot.** The bot is a program too: ask Claude to run it on one question, for example "Run python3
   ask.py \"The bulb in my lamp stopped working after 14 months. Is that covered by your 2-year warranty?\"". The bot
   replays answers that were recorded, so it only knows questions asked in exactly those words; any other wording
   stops with "no recorded reply for this exact prompt".
5. **What changed.** Ask Claude: "Which files changed between the saved steps start-broken and measure? File names
   only, and say for each whether it is new, changed or removed." Here: four new files, none taken out. When a step
   changes a file, ask for the changed lines too: you get the lines that went out and the lines that came in. This is
   how you check what a step really did. (Module 1 shows the next steps; looking at them first spoils its guesses.)
   Now ask Claude "Go back to main" to come back to the latest version (this page and `YOUR-TURN.md` live there).
   You can always go back to any saved step.
6. **JSON.** A word you will hear often. It is text with named boxes, so that a program can read it.
7. **The check table.** From module 1's saved step `first-checks` on, `python3 check.py` prints one row per check on
   the bot. A row says PASS or FAIL, and from module 1's last step on, KNOWN for a problem that was seen and written
   down and is not fixed yet. (Module 1 lesson 4 runs it for the first time; wait for it, its first result is a
   guess in the video.)
8. **No key, no bill.** The bot replays real answers that were recorded, so the programs print what they print in
   the videos. Claude's own wording in the Code tab is live and may differ a little.
   Only a step that says "live model" needs your own access to a model.

Now try it: ask Claude to run the bot on the return question, in exactly these words ("Run python3 ask.py \"How
long do I have to return a lamp if I change my mind?\""), then find the shop page that holds the answer, and compare. The side video "Lesson zero" walks through this page.
