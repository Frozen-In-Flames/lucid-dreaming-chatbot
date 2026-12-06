"""Scripted demo runner for the Lucid Dreaming Chatbot.

Replays the bundled demo conversation from demo/conversation.txt
through the chatbot and prints the full exchange. The first line of
the conversation file is the dreamer's name; the next five lines are
the article's five sample input/output pairs, verbatim. A fixed seed
makes the story and scenario choices reproducible, so the recorded
transcript is stable. Nothing is written to disk by a plain replay: to
record the transcript, use --record-demo, which writes
demo/transcript.md.

The transcript is one scripted run, not a measured result.
"""

import os

from .chatbot import (
    DISCLAIMER,
    GOODBYE_LINES,
    GREETING_LINES,
    Chatbot,
    EXIT_WORDS,
    normalize,
)

DEMO_SEED = 20230530  # the article's publication date, May 30, 2023


def demo_dir():
    return os.path.join(
        os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "demo"
    )


def load_conversation(path):
    """Return (name, messages) parsed from a demo file.

    Lines starting with '#' are comments. The first remaining line is
    the dreamer's name; the rest are the user messages, in order.
    """
    lines = []
    with open(path, encoding="utf-8") as handle:
        for raw in handle:
            line = raw.strip()
            if not line or line.startswith("#"):
                continue
            lines.append(line)
    return lines[0], lines[1:]


def transcript_lines():
    """The full demo transcript as a list of lines."""
    name, messages = load_conversation(
        os.path.join(demo_dir(), "conversation.txt")
    )
    bot = Chatbot(name=name, seed=DEMO_SEED)
    lines = []
    lines.append("# Lucid Dreaming Chatbot: demo transcript")
    lines.append("")
    lines.append(
        "Scripted demo conversation, replayed through the chatbot with "
        "a fixed seed. The first five questions are the article's own "
        "sample input/output pairs, verbatim."
    )
    lines.append("")
    for line in GREETING_LINES:
        lines.append(f"Lucid Dreaming Chatbot: {line}")
    lines.append("")
    lines.append(f"Lucid Dreaming Chatbot: {DISCLAIMER}")
    lines.append("")
    lines.append("Lucid Dreaming Chatbot: What is your name?")
    lines.append(f"You: {name}")
    lines.append("")
    for message in messages:
        lines.append(
            "Lucid Dreaming Chatbot: What do you want to know about "
            "lucid dreaming?"
        )
        lines.append(f"You: {message}")
        if normalize(message) in EXIT_WORDS:
            for line in GOODBYE_LINES:
                lines.append(f"Lucid Dreaming Chatbot: {line}")
            break
        for reply in bot.respond(message):
            lines.append(f"Lucid Dreaming Chatbot: {reply}")
        lines.append("")
    lines.append("")
    lines.append(
        "Note: this transcript is one scripted run with a fixed seed, "
        "not a measured result. No user study exists, so the claim that "
        "the chatbot helps people explore their subconscious stays "
        "UNPROVEN."
    )
    return lines


def main(record=False):
    lines = transcript_lines()
    text = "\n".join(lines) + "\n"
    if record:
        path = os.path.join(demo_dir(), "transcript.md")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(text)
        print(f"Recorded demo transcript to {path}")
        return 0
    print(text, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
