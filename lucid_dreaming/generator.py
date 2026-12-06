"""Random dream-scenario generator, merged from the article's two variants.

Variant 1 settings: a forest, a city, a beach, a desert, a mountain
range. Variant 1 events: meet a talking animal, fly, time travel,
teleport, have a superpower. Variant 2 events: meet a stranger, find a
treasure, solve a mystery, escape from danger, fly. The merged table is
the five settings and the nine distinct events. Output form follows the
article: "You are dreaming that you are in {setting}. {event sentence}."
with the dreamer's name used in the event sentence, which repairs the
printed code's unused-name defect (both variants ask for the name and
then never use it).

The generator takes an optional seed so any scenario can be reproduced
exactly. Nested mode generates an outer scenario and an inner scenario
inside it, labeled outer and inner, matching the Alex story's device of
dreaming from within a dream.
"""

import random

SETTINGS = ["a forest", "a city", "a beach", "a desert", "a mountain range"]

# Each event: (event phrase, sentence template using {name}).
EVENTS = [
    ("meet a talking animal", "{name} meets a talking animal."),
    ("fly", "{name} flies through the sky."),
    ("time travel", "{name} travels through time."),
    ("teleport", "{name} teleports to a faraway place."),
    ("have a superpower", "{name} discovers a hidden superpower."),
    ("meet a stranger", "{name} meets a mysterious stranger."),
    ("find a treasure", "{name} finds a buried treasure."),
    ("solve a mystery", "{name} solves a puzzling mystery."),
    ("escape from danger", "{name} escapes from danger just in time."),
]

EVENT_PHRASES = [phrase for phrase, _ in EVENTS]


def _rng(seed):
    """A Random instance for a seed, or the shared module random."""
    if seed is None:
        return random
    return random.Random(seed)


def _pick_scenario(name, rng):
    setting = rng.choice(SETTINGS)
    _, template = rng.choice(EVENTS)
    event_sentence = template.format(name=name)
    return f"You are dreaming that you are in {setting}. {event_sentence}"


def generate_scenario(name, seed=None, rng=None):
    """One dream scenario for the named dreamer.

    A fixed seed always returns the same scenario; different seeds
    return (almost always) different scenarios. Pass rng to share a
    session random source instead of seeding.
    """
    if rng is None:
        rng = _rng(seed)
    return _pick_scenario(name, rng)


def generate_nested_scenario(name, seed=None, rng=None):
    """A nested dream: an outer scenario plus an inner scenario inside it.

    Returns two lines, labeled outer and inner. The same seed reproduces
    the same outer-plus-inner pair.
    """
    if rng is None:
        rng = _rng(seed)
    outer = _pick_scenario(name, rng)
    inner = _pick_scenario(name, rng)
    return [
        f"Outer dream: {outer}",
        f"Inner dream: Inside that dream, {inner[0].lower() + inner[1:]}",
    ]


def scenario_parts(scenario):
    """Split a scenario into (setting, event sentence) for validation."""
    prefix = "You are dreaming that you are in "
    if not scenario.startswith(prefix):
        return None, None
    rest = scenario[len(prefix):]
    setting, sep, event = rest.partition(". ")
    if not sep:
        return None, None
    return setting, event
