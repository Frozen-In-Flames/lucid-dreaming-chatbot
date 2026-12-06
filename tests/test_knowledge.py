"""Tests for Claim 1: the knowledge base answers the core questions,
and Claim 5 (knowledge side): unknown questions get the exact fallback.
"""

import unittest

from lucid_dreaming.knowledge import (
    ANSWER_BENEFITS,
    ANSWER_FLYING,
    ANSWER_LEARN,
    ANSWER_TIPS,
    ANSWER_WHAT,
    FALLBACK,
    get_answer,
)


class TestKnowledgeExact(unittest.TestCase):
    def test_all_five_exact_wording(self):
        cases = [
            ("What is lucid dreaming?", ANSWER_WHAT),
            ("What are the benefits of lucid dreaming?", ANSWER_BENEFITS),
            ("How can I learn lucid dreaming?", ANSWER_LEARN),
            (
                "I had a lucid dream last night where I was flying. "
                "It was amazing!",
                ANSWER_FLYING,
            ),
            (
                "I'm having trouble learning lucid dreaming. Any tips?",
                ANSWER_TIPS,
            ),
        ]
        for question, expected in cases:
            with self.subTest(question=question):
                self.assertEqual(get_answer(question), expected)


class TestKnowledgeReworded(unittest.TestCase):
    def test_case_and_punctuation_variants(self):
        cases = [
            ("WHAT IS LUCID DREAMING?", ANSWER_WHAT),
            ("what is lucid dreaming", ANSWER_WHAT),
            ("What is lucid dreaming???", ANSWER_WHAT),
            ("  What   is lucid dreaming?  ", ANSWER_WHAT),
            ("WHAT ARE THE BENEFITS OF LUCID DREAMING?", ANSWER_BENEFITS),
            ("How can I learn lucid dreaming", ANSWER_LEARN),
            ("HOW CAN I LEARN LUCID DREAMING?", ANSWER_LEARN),
        ]
        for question, expected in cases:
            with self.subTest(question=question):
                self.assertEqual(get_answer(question), expected)

    def test_rewordings(self):
        cases = [
            ("What is a lucid dream?", ANSWER_WHAT),
            ("Define lucid dreaming", ANSWER_WHAT),
            ("What are the benefits?", ANSWER_BENEFITS),
            ("Why lucid dream?", ANSWER_BENEFITS),
            ("How do I learn lucid dreaming?", ANSWER_LEARN),
            ("How to learn lucid dreaming?", ANSWER_LEARN),
            ("I flew in a lucid dream last night", ANSWER_FLYING),
            ("Any tips for learning lucid dreaming?", ANSWER_TIPS),
            ("I am having trouble learning lucid dreaming", ANSWER_TIPS),
        ]
        for question, expected in cases:
            with self.subTest(question=question):
                self.assertEqual(get_answer(question), expected)

    def test_keyword_fallback_rewordings(self):
        cases = [
            ("tell me about the benefits of lucid dreams", ANSWER_BENEFITS),
            ("how can I learn to lucid dream", ANSWER_LEARN),
            ("I was flying in a dream last night, it was amazing",
             ANSWER_FLYING),
            ("I am having trouble learning, any tips?", ANSWER_TIPS),
            ("what is lucid dreaming and how does it work?", ANSWER_WHAT),
        ]
        for question, expected in cases:
            with self.subTest(question=question):
                self.assertEqual(get_answer(question), expected)


class TestKnowledgeFallback(unittest.TestCase):
    def test_gibberish_returns_exact_fallback(self):
        self.assertEqual(get_answer("asdf qwer zxcv"), FALLBACK)
        self.assertEqual(
            get_answer("I don't know the answer to that question."),
            FALLBACK,
        )

    def test_empty_message_returns_exact_fallback(self):
        self.assertEqual(get_answer(""), FALLBACK)
        self.assertEqual(get_answer("   "), FALLBACK)
        self.assertEqual(get_answer("..."), FALLBACK)

    def test_unknown_question_returns_exact_fallback(self):
        self.assertEqual(
            get_answer("What is the capital of France?"), FALLBACK
        )
        self.assertEqual(
            get_answer("How do I bake bread?"), FALLBACK
        )

    def test_fallback_text_is_exact(self):
        self.assertEqual(
            FALLBACK, "I don't know the answer to that question."
        )


if __name__ == "__main__":
    unittest.main()
