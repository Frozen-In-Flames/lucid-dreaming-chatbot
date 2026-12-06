"""Tests for the scripted demo: it replays the article's five sample
pairs verbatim, shows a story, a scenario, a nested scenario, the
honest fallback, and a clean quit, and it is reproducible.
"""

import os
import unittest

from lucid_dreaming.demo import demo_dir, transcript_lines
from lucid_dreaming.knowledge import (
    ANSWER_BENEFITS,
    ANSWER_FLYING,
    ANSWER_LEARN,
    ANSWER_TIPS,
    ANSWER_WHAT,
    FALLBACK,
    STORIES,
)


class TestDemo(unittest.TestCase):
    def setUp(self):
        self.text = "\n".join(transcript_lines())

    def test_all_five_sample_answers_present(self):
        plain = "\n".join(
            line[len("Lucid Dreaming Chatbot: "):]
            if line.startswith("Lucid Dreaming Chatbot: ")
            else line
            for line in transcript_lines()
        )
        for answer in (
            ANSWER_WHAT,
            ANSWER_BENEFITS,
            ANSWER_LEARN,
            ANSWER_FLYING,
            ANSWER_TIPS,
        ):
            with self.subTest(answer=answer[:40]):
                self.assertIn(answer, plain)

    def test_five_sample_questions_present_verbatim(self):
        for question in (
            "What is lucid dreaming?",
            "What are the benefits of lucid dreaming?",
            "How can I learn lucid dreaming?",
            "I had a lucid dream last night where I was flying. "
            "It was amazing!",
            "I'm having trouble learning lucid dreaming. Any tips?",
        ):
            with self.subTest(question=question):
                self.assertIn(f"You: {question}", self.text)

    def test_story_scenario_nested_and_fallback_present(self):
        self.assertTrue(
            any(f"Lucid Dreaming Chatbot: {s}" in self.text for s in STORIES)
        )
        self.assertIn("You are dreaming that you are in ", self.text)
        self.assertIn("Outer dream: ", self.text)
        self.assertIn("Inner dream: ", self.text)
        self.assertIn(FALLBACK, self.text)

    def test_demo_exits_cleanly(self):
        self.assertIn("Goodbye, sweet dreams.", self.text)

    def test_demo_is_reproducible(self):
        self.assertEqual(transcript_lines(), transcript_lines())

    def test_recorded_transcript_matches_fresh_run(self):
        path = os.path.join(demo_dir(), "transcript.md")
        self.assertTrue(os.path.exists(path), "demo/transcript.md missing")
        with open(path, encoding="utf-8") as handle:
            recorded = handle.read()
        self.assertEqual(recorded, "\n".join(transcript_lines()) + "\n")

    def test_transcript_states_it_is_not_a_result(self):
        self.assertIn("one scripted run", self.text)
        self.assertIn("not a measured result", self.text)
        self.assertIn("UNPROVEN", self.text)


if __name__ == "__main__":
    unittest.main()
