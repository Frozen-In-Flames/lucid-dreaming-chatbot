"""Fixed knowledge base for the Lucid Dreaming Chatbot.

The content is the article's stated content, quoted verbatim: the three
exact-match questions and answers from the printed chatbot code, plus the
two further question-and-answer pairs printed in the article's claimed
sample output. Source article: "The Dreamer's Awakening: How
Consciousness Shapes Our Reality in a Simulated Universe" by Aries Hilton
(Edition 175, May 30, 2023):
https://www.linkedin.com/pulse/dreamers-awakening-how-consciousness-shapes-our-reality-aries-hilton/

The matching is normalized (lowercase, strip punctuation, collapse
whitespace) plus a small keyword fallback for rewordings. This repairs the
printed code's exact-string-equality matching, which fails on any
rewording, different case, or extra punctuation.
"""

import re

FALLBACK = "I don't know the answer to that question."

DMT_NOTE = (
    "This program does not cover that topic. The article this chatbot is "
    "built from discusses DMT in its story section, \"The Dreamer's "
    "Journey\": "
    "https://www.linkedin.com/pulse/dreamers-awakening-how-consciousness-"
    "shapes-our-reality-aries-hilton/"
)

ANSWER_WHAT = (
    "Lucid dreaming is a state of consciousness in which you are aware "
    "that you are dreaming. This allows you to control your dreams and "
    "explore different scenarios and outcomes."
)

ANSWER_BENEFITS = (
    "There are many benefits to lucid dreaming. Some of the benefits "
    "include:\n"
    "* Increased creativity\n"
    "* Improved problem-solving skills\n"
    "* Enhanced self-awareness\n"
    "* Reduced stress and anxiety\n"
    "* Increased happiness and well-being"
)

ANSWER_LEARN = (
    "There are many different ways to learn lucid dreaming. Some of the "
    "most common methods include:\n"
    "* Reality testing: This involves regularly checking to see if you "
    "are dreaming. You can do this by looking at your hands, trying to "
    "push your finger through your palm, or trying to read something "
    "twice. If you are dreaming, your hands will look strange, you will "
    "not be able to push your finger through your palm, and you will not "
    "be able to read the same thing twice.\n"
    "* Dream journaling: This involves writing down your dreams as soon "
    "as you wake up. This will help you to become more aware of your "
    "dreams and to identify patterns in your dreams.\n"
    "* Wake back to bed (WBTB): This involves waking up in the middle of "
    "the night and then staying awake for a short period of time before "
    "going back to sleep. This will increase your chances of having a "
    "lucid dream.\n"
    "* MILD (Mnemonic Induction of Lucid Dreams): This involves using a "
    "mantra or visualization to induce a lucid dream. For example, you "
    "might repeat the mantra \"I will know I am dreaming\" to yourself "
    "before you go to sleep.\n"
    "\n"
    "If you are interested in learning more about lucid dreaming, there "
    "are many resources available online and in libraries. You can also "
    "find lucid dreaming groups and forums where you can connect with "
    "other people who are interested in lucid dreaming."
)

ANSWER_FLYING = (
    "That sounds like an amazing experience! Lucid dreams can be a lot "
    "of fun. I'm glad you had a good time."
)

ANSWER_TIPS = (
    "There are a few things you can do to improve your chances of "
    "learning lucid dreaming. First, make sure you are getting enough "
    "sleep. Second, practice reality testing regularly. Third, keep a "
    "dream journal. And finally, be patient. It takes time to learn "
    "lucid dreaming."
)

# Each entry: (canonical question, answer, extra normalized phrasings).
# The two sample-output entries (flying, tips) are printed in the article
# as the chatbot's behavior even though the printed code cannot produce
# them; they are implemented here as knowledge entries, which is the best
# faithful version of what the article says the chatbot does.
KNOWLEDGE = [
    (
        "What is lucid dreaming?",
        ANSWER_WHAT,
        [
            "whats lucid dreaming",
            "what is a lucid dream",
            "define lucid dreaming",
            "what does lucid dreaming mean",
            "what is lucid dreaming exactly",
        ],
    ),
    (
        "What are the benefits of lucid dreaming?",
        ANSWER_BENEFITS,
        [
            "benefits of lucid dreaming",
            "what are the benefits",
            "whats good about lucid dreaming",
            "why lucid dream",
            "what are the benefits of lucid dreams",
        ],
    ),
    (
        "How can I learn lucid dreaming?",
        ANSWER_LEARN,
        [
            "how do i learn lucid dreaming",
            "how to learn lucid dreaming",
            "how can i learn to lucid dream",
            "how do i lucid dream",
            "how can i learn lucid dreaming please",
        ],
    ),
    (
        "I had a lucid dream last night where I was flying. It was amazing!",
        ANSWER_FLYING,
        [
            "i had a lucid dream last night where i was flying",
            "i flew in a lucid dream last night",
            "i was flying in my dream last night it was amazing",
            "i had a lucid dream where i was flying",
        ],
    ),
    (
        "I'm having trouble learning lucid dreaming. Any tips?",
        ANSWER_TIPS,
        [
            "im having trouble learning lucid dreaming",
            "any tips for learning lucid dreaming",
            "tips for learning lucid dreaming",
            "i cant learn lucid dreaming any tips",
            "having trouble learning lucid dreaming any tips",
        ],
    ),
]

# The three first-person stories from get_random_story() in the printed
# code, kept verbatim in wording. The printed code never calls the
# function, so the stories are dead code as printed; v1 wires them in.
STORIES = [
    "I once had a lucid dream where I was flying. I flew over the city "
    "and saw all the beautiful sights. It was an amazing experience.",
    "I once had a lucid dream where I was talking to my dead grandmother. "
    "We talked about our lives and she told me how proud she was of me. "
    "It was a very emotional experience.",
    "I once had a lucid dream where I was solving a problem in my life. "
    "In the dream, I was able to see the problem from a different "
    "perspective and I was able to come up with a solution. When I woke "
    "up, I was able to apply the solution to my real life problem and it "
    "worked!",
]

_NON_WORD = re.compile(r"[^a-z0-9]+")
_WHITESPACE = re.compile(r"\s+")


def normalize(text):
    """Lowercase, strip punctuation, collapse whitespace."""
    lowered = text.lower()
    cleaned = _NON_WORD.sub(" ", lowered)
    return _WHITESPACE.sub(" ", cleaned).strip()


def _has(words, stem):
    """True if any token starts with the stem (learn, learning, learns)."""
    return any(word.startswith(stem) for word in words)


def _keyword_answer(normalized):
    """Small keyword fallback mapping common rewordings to entries.

    Checked in order, most specific first, so a tips question does not
    fall through to the general learn entry and a benefits question does
    not fall through to the general what-is entry.
    """
    words = set(normalized.split())
    if "dmt" in words:
        return None  # handled by the DMT note, not the knowledge base
    if (_has(words, "fly") or "flew" in words) and (
        "dream" in words or "lucid" in words
    ):
        return ANSWER_FLYING
    if (_has(words, "trouble") and _has(words, "learn")) or (
        "tips" in words and ("lucid" in words or _has(words, "learn"))
    ):
        return ANSWER_TIPS
    if _has(words, "benefit"):
        return ANSWER_BENEFITS
    if _has(words, "learn") and "lucid" in words:
        return ANSWER_LEARN
    if "what" in words and "lucid" in words:
        return ANSWER_WHAT
    return None


def get_answer(question):
    """Return the knowledge-base answer for a question, or the fallback.

    An empty message returns the fallback, never a fabricated answer.
    """
    normalized = normalize(question)
    if not normalized:
        return FALLBACK
    for canonical, answer, variants in KNOWLEDGE:
        if normalized == normalize(canonical):
            return answer
        for variant in variants:
            if normalized == variant:
                return answer
    keyword = _keyword_answer(normalized)
    if keyword is not None:
        return keyword
    return FALLBACK
