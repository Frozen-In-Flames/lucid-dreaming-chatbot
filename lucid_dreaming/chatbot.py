"""Conversation loop and routing for the Lucid Dreaming Chatbot.

The loop follows the article's stated algorithm, repaired: greet the
user, explain the three things the program does (answer questions, tell
a story, generate a dream scenario), read each line, route it to the
knowledge base, the story bank, or the generator, print the reply, and
repeat until the user types "quit" or "bye", at which point print a
goodbye and exit cleanly. The exit command is added because the printed
loop has none. Unknown questions print the article's exact fallback.
"""

import random

from .generator import generate_nested_scenario, generate_scenario
from .knowledge import (
    DMT_NOTE,
    FALLBACK,
    STORIES,
    get_answer,
    normalize,
)

NAME = "Lucid Dreaming Chatbot"

GREETING_LINES = [
    "Hello, I am the Lucid Dreaming Chatbot.",
    "I can do three things:",
    "  1. Answer questions about lucid dreaming.",
    "  2. Tell you a first-person lucid dream story.",
    "  3. Generate a random dream scenario for you, including a "
    "dream within a dream.",
    "Ask me a question, ask for a story, or ask for a dream scenario.",
    "Type quit or bye when you want to stop.",
]

DISCLAIMER = (
    "Note: this program is not a medical device. It does not diagnose, "
    "treat, or prevent any condition, and it does not induce lucid "
    "dreams. It is not a substitute for professional help. Its answers "
    "are educational text, not medical advice."
)

GOODBYE_LINES = [
    "Goodbye, sweet dreams.",
]

EXIT_WORDS = {"quit", "bye"}

STORY_TRIGGERS = {"story", "stories", "tale", "tales"}
NESTED_PHRASES = (
    "dream within a dream",
    "dream inside a dream",
    "dream in a dream",
    "nested dream",
    "nested scenario",
    "dream within a dream scenario",
)
SCENARIO_TRIGGERS = (
    "dream scenario",
    "generate a dream",
    "give me a dream",
    "deal me a dream",
    "new dream",
    "random dream",
    "dream for me",
)


class StoryBank:
    """The three article stories, dealt without repetition until exhausted.

    Stories are shuffled into a deck; each request draws the next card.
    When the deck is empty it is reshuffled and dealing continues, so a
    request after exhaustion repeats from the bank rather than failing.
    """

    def __init__(self, rng=None):
        self.rng = rng if rng is not None else random
        self._deck = []
        self._reshuffle()

    def _reshuffle(self):
        self._deck = list(STORIES)
        self.rng.shuffle(self._deck)

    def next_story(self):
        if not self._deck:
            self._reshuffle()
        return self._deck.pop()


class Chatbot:
    """One chatbot session: a name, a story bank, and a random source."""

    def __init__(self, name="Dreamer", seed=None):
        self.name = name or "Dreamer"
        if seed is None:
            self.rng = random
        else:
            self.rng = random.Random(seed)
        self.stories = StoryBank(self.rng)

    def _is_nested_request(self, normalized):
        return any(phrase in normalized for phrase in NESTED_PHRASES)

    def _is_scenario_request(self, normalized):
        if normalized in ("dream", "scenario", "dream me", "surprise me"):
            return True
        return any(phrase in normalized for phrase in SCENARIO_TRIGGERS)

    def respond(self, message):
        """Route one user line to an answer. Returns a list of lines."""
        normalized = normalize(message)
        if not normalized:
            return [FALLBACK]
        words = set(normalized.split())
        if "dmt" in words:
            return [DMT_NOTE]
        if words & STORY_TRIGGERS or "tell me a story" in normalized:
            return [self.stories.next_story()]
        if self._is_nested_request(normalized):
            return self._nested()
        if self._is_scenario_request(normalized):
            return [generate_scenario(self.name, rng=self.rng)]
        answer = get_answer(message)
        if answer != FALLBACK:
            return answer.split("\n")
        return [FALLBACK]

    def _nested(self):
        return generate_nested_scenario(self.name, rng=self.rng)


def run_chat(input_stream, output_stream, name=None, seed=None):
    """Run the interactive loop. Returns 0 on a clean exit."""
    bot = Chatbot(name=name, seed=seed)
    out = output_stream.write

    def say(text=""):
        out(text + "\n")

    for line in GREETING_LINES:
        say(line)
    say()
    say(DISCLAIMER)
    say()
    if bot.name == "Dreamer" and name is None:
        out("What is your name? ")
        output_stream.flush()
        typed = input_stream.readline()
        if typed:
            typed = typed.strip()
            if typed:
                bot.name = typed
        say()
    while True:
        out("What do you want to know about lucid dreaming? ")
        output_stream.flush()
        line = input_stream.readline()
        if not line:
            break
        message = line.strip()
        if normalize(message) in EXIT_WORDS:
            break
        for reply in bot.respond(message):
            say(reply)
        say()
    for line in GOODBYE_LINES:
        say(line)
    return 0
