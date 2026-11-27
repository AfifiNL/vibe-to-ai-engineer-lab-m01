"""Ask the assistant one question:   python ask.py "Can I return a lamp after three weeks?" """
import sys

import assistant

print(assistant.answer(" ".join(sys.argv[1:]) or "Hello"))
