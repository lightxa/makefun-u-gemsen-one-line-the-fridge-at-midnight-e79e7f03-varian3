"""Emit the one line entry for the fridge at midnight prompt."""

from pathlib import Path

FRAGMENTS = (
    "Opening the fridge at midnight is like texting an ex:",
    "you know exactly what's in there,",
    "you're just hoping something changed.",
)


def assemble(parts):
    sentence = " ".join(parts)
    return sentence + "\n"


def deliver(destination, payload):
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(payload, encoding="utf-8")


if __name__ == "__main__":
    deliver(Path("/output/entry.txt"), assemble(FRAGMENTS))
