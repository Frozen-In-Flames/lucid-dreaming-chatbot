"""Tests for Claim 2 (scenario generator) and Claim 4 (nested mode).
"""

import unittest
from collections import Counter

from lucid_dreaming.generator import (
    EVENTS,
    EVENT_PHRASES,
    SETTINGS,
    generate_nested_scenario,
    generate_scenario,
    scenario_parts,
)


class TestGeneratorSeeds(unittest.TestCase):
    def test_fixed_seed_reproduces(self):
        for seed in (1, 42, 20230530):
            with self.subTest(seed=seed):
                first = generate_scenario("Alex", seed=seed)
                second = generate_scenario("Alex", seed=seed)
                self.assertEqual(first, second)

    def test_seed_zero_reproduces(self):
        self.assertEqual(
            generate_scenario("Alex", seed=0),
            generate_scenario("Alex", seed=0),
        )

    def test_negative_seed_reproduces(self):
        self.assertEqual(
            generate_scenario("Alex", seed=-7),
            generate_scenario("Alex", seed=-7),
        )

    def test_different_seeds_differ(self):
        seen = {generate_scenario("Alex", seed=s) for s in range(20)}
        self.assertGreater(len(seen), 15)

    def test_name_appears_in_scenario(self):
        for seed in range(10):
            scenario = generate_scenario("Alex", seed=seed)
            self.assertIn("Alex", scenario)

    def test_scenario_form_is_setting_plus_event(self):
        for seed in range(20):
            scenario = generate_scenario("Alex", seed=seed)
            self.assertTrue(
                scenario.startswith("You are dreaming that you are in ")
            )
            setting, event = scenario_parts(scenario)
            self.assertIn(setting, SETTINGS)
            self.assertTrue(event.endswith("."))
            self.assertIn("Alex", event)


class TestGeneratorTables(unittest.TestCase):
    def test_tables_match_article(self):
        self.assertEqual(
            SETTINGS,
            ["a forest", "a city", "a beach", "a desert", "a mountain range"],
        )
        self.assertEqual(
            EVENT_PHRASES,
            [
                "meet a talking animal",
                "fly",
                "time travel",
                "teleport",
                "have a superpower",
                "meet a stranger",
                "find a treasure",
                "solve a mystery",
                "escape from danger",
            ],
        )


class TestGeneratorDistribution(unittest.TestCase):
    def test_500_unseeded_generations_cover_all_and_none_dominates(self):
        count = 500
        settings_seen = Counter()
        events_seen = Counter()
        for _ in range(count):
            scenario = generate_scenario("Alex")
            setting, event = scenario_parts(scenario)
            settings_seen[setting] += 1
            events_seen[event] += 1
        for setting in SETTINGS:
            self.assertGreater(
                settings_seen[setting], 0, f"setting never seen: {setting}"
            )
        for phrase, template in EVENTS:
            sentence = template.format(name="Alex")
            self.assertGreater(
                events_seen[sentence], 0, f"event never seen: {phrase}"
            )
        max_setting_share = max(settings_seen.values()) / count
        self.assertLess(max_setting_share, 0.4)
        max_event_share = max(events_seen.values()) / count
        self.assertLess(max_event_share, 0.35)


class TestNestedScenario(unittest.TestCase):
    def test_fixed_seed_reproduces_pair(self):
        for seed in (1, 42, 0, -3):
            with self.subTest(seed=seed):
                self.assertEqual(
                    generate_nested_scenario("Alex", seed=seed),
                    generate_nested_scenario("Alex", seed=seed),
                )

    def test_nested_is_labeled_outer_and_inner(self):
        lines = generate_nested_scenario("Alex", seed=42)
        self.assertEqual(len(lines), 2)
        self.assertTrue(lines[0].startswith("Outer dream: "))
        self.assertTrue(lines[1].startswith("Inner dream: "))

    def test_nested_parts_are_well_formed(self):
        lines = generate_nested_scenario("Alex", seed=42)
        outer = lines[0][len("Outer dream: "):]
        inner = lines[1][len("Inner dream: Inside that dream, "):]
        inner = inner[0].upper() + inner[1:]
        for scenario in (outer, inner):
            setting, event = scenario_parts(scenario)
            self.assertIn(setting, SETTINGS)
            self.assertIn("Alex", event)

    def test_nested_different_seeds_differ(self):
        seen = {
            tuple(generate_nested_scenario("Alex", seed=s))
            for s in range(10)
        }
        self.assertGreater(len(seen), 5)


if __name__ == "__main__":
    unittest.main()
