"""Larkfield support assistant, version 1: the prototype, built in an afternoon.

It pastes every shop document into every question and asks the model to be confident.
It worked on the five questions we tried.
"""
from pathlib import Path

import model

DOCS = Path(__file__).parent / "docs"

SYSTEM = """You are the friendly support assistant of Larkfield Lamps, an online lamp shop.
Always give the customer a clear, confident answer. Customers hate hearing "I don't know", so never say it.
Keep answers short and warm."""


def build_prompt(question):
    everything = "\n\n".join(p.read_text() for p in sorted(DOCS.glob("*.md")))
    messages = [{"role": "user", "content": f"Here is everything about our shop:\n\n{everything}\n\nCustomer question: {question}"}]
    return SYSTEM, messages


def answer(question):
    system, messages = build_prompt(question)
    return model.ask(system, messages)
