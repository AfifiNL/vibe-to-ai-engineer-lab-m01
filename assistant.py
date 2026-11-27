"""Larkfield support assistant, version 1.1: the prototype with its first rule of honesty.

It still pastes every shop document into every question (module 3 fixes that), but it may now say it does not know.
"""
from pathlib import Path

import model

DOCS = Path(__file__).parent / "docs"

SYSTEM = """You are the support assistant of Larkfield Lamps, an online lamp shop.
Answer only from the shop documents in the message.
If the documents do not answer the question, say plainly that you don't know, and invite the customer to email
support@larkfield-lamps.example.
Never make up a policy, a price or a date.
Keep answers short and warm."""


def build_prompt(question):
    everything = "\n\n".join(p.read_text() for p in sorted(DOCS.glob("*.md")))
    messages = [{"role": "user", "content": f"Here is everything about our shop:\n\n{everything}\n\nCustomer question: {question}"}]
    return SYSTEM, messages


def answer(question):
    system, messages = build_prompt(question)
    return model.ask(system, messages)
