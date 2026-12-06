"""Tests for Claims 3 and 5 (story bank, routing, honest failure) and
the conversation loop: clean exit on quit/bye, empty input handled.
"""

import io
import unittest

from lucid_dreaming.chatbot import Chatbot, StoryBank, run_chat
from lucid_dreaming.knowledge import (
    ANSWER_WHAT,
    DMT_NOTE,
    FALLBACK,
    STORIES,
)


class TestStoryBank(unittest.TestCase):
    def test_story_request_returns_an_article_story(self):
        bot = Chatbot(name="Alex", seed=1)
        for _ in range(10):
            story = bot.respond("Tell me a story")[0]
            self.assertIn(story, STORIES)

    def test_all_three_stories_appear(self):
        bot = Chatbot(name="Alex", seed=1)
        seen = {bot.respond("tell me a story")[0] for _ in range(20)}
        self.assertEqual(seen, set(STORIES))

    def test_exhaustion_repeats_rather_than_failing(self):
        bank = StoryBank()
        first_round = [bank.next_story() for _ in range(3)]
        self.assertEqual(sorted(first_round), sorted(STORIES))
        second_round = [bank.next_story() for _ in range(3)]
        self.assertEqual(sorted(second_round), sorted(STORIES))
        for story in second_round:
            self.assertIn(story, STORIES)

    def test_story_triggers(self):
        bot = Chatbot(name="Alex", seed=1)
        for request in ("tell me a story", "a story please", "stories"):
            with self.subTest(request=request):
                self.assertIn(bot.respond(request)[0], STORIES)


class TestRouting(unittest.TestCase):
    def setUp(self):
        self.bot = Chatbot(name="Alex", seed=42)

    def test_knowledge_routed(self):
        self.assertEqual(
            self.bot.respond("What is lucid dreaming?")[0], ANSWER_WHAT
        )

    def test_scenario_routed_and_uses_name(self):
        reply = self.bot.respond("Give me a dream scenario")[0]
        self.assertTrue(
            reply.startswith("You are dreaming that you are in ")
        )
        self.assertIn("Alex", reply)

    def test_nested_routed_and_labeled(self):
        lines = self.bot.respond("Give me a dream within a dream")
        self.assertEqual(len(lines), 2)
        self.assertTrue(lines[0].startswith("Outer dream: "))
        self.assertTrue(lines[1].startswith("Inner dream: "))

    def test_gibberish_is_not_a_story_or_scenario(self):
        reply = self.bot.respond("asdf qwer zxcv")
        self.assertEqual(reply, [FALLBACK])

    def test_empty_message_is_handled_with_fallback(self):
        self.assertEqual(self.bot.respond(""), [FALLBACK])
        self.assertEqual(self.bot.respond("   "), [FALLBACK])

    def test_dmt_gets_the_note_not_instructions(self):
        reply = self.bot.respond("What is DMT?")
        self.assertEqual(reply, [DMT_NOTE])
        self.assertNotIn("obtain", reply[0].lower())
        self.assertNotIn("use dmt", reply[0].lower())


class TestLoopExit(unittest.TestCase):
    def _run(self, text, name="Alex"):
        stream_in = io.StringIO(text)
        stream_out = io.StringIO()
        code = run_chat(stream_in, stream_out, name=name)
        return code, stream_out.getvalue()

    def test_quit_exits_cleanly(self):
        code, out = self._run("What is lucid dreaming?\nquit\n")
        self.assertEqual(code, 0)
        self.assertIn("Goodbye, sweet dreams.", out)

    def test_uppercase_quit_exits(self):
        code, out = self._run("QUIT\n")
        self.assertEqual(code, 0)
        self.assertIn("Goodbye, sweet dreams.", out)

    def test_bye_exits(self):
        code, out = self._run("bye\n")
        self.assertEqual(code, 0)
        self.assertIn("Goodbye, sweet dreams.", out)

    def test_eof_exits_cleanly(self):
        code, out = self._run("What is lucid dreaming?\n")
        self.assertEqual(code, 0)
        self.assertIn("Goodbye, sweet dreams.", out)

    def test_name_prompt_when_no_name_given(self):
        stream_in = io.StringIO("Alex\nGive me a dream scenario\nquit\n")
        stream_out = io.StringIO()
        code = run_chat(stream_in, stream_out, name=None)
        self.assertEqual(code, 0)
        self.assertIn("Alex", stream_out.getvalue())

    def test_greeting_explains_three_things(self):
        _, out = self._run("quit\n")
        self.assertIn("Answer questions about lucid dreaming.", out)
        self.assertIn("Tell you a first-person lucid dream story.", out)
        self.assertIn("Generate a random dream scenario", out)

    def test_disclaimer_in_startup_output(self):
        _, out = self._run("quit\n")
        self.assertIn("not a medical device", out)
        self.assertIn("does not induce lucid dreams", out)


if __name__ == "__main__":
    unittest.main()
